#!/usr/bin/env python3
"""Browser test of link context (shared/app-shell.js `marinLinkContext`, shared/app-brand.css `.link-context-*`),
served over HTTP from this repository and loading tests/fixtures/link-context.html.

Needs Playwright for Python and Chromium:  python3 -m pip install playwright && python3 -m playwright install chromium
Run:  python3 tests/browser_link_context.py
"""
from __future__ import annotations

import os
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = "tests/fixtures/link-context.html"
AXE = os.environ.get("AXE_CORE") or next((str(p) for p in [ROOT.parent / "marin-app-shell/tests/vendor/axe-core/axe.min.js"] if p.is_file()), None)


class Handler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def name(page, link_id):
    """The accessible name, as a screen reader gets it."""
    return page.locator(f"#{link_id}").evaluate("""a => a.getAttribute('aria-label') ??
        [...a.childNodes].map(function text(n) { return n.nodeType === 3 ? n.textContent : n.nodeName === 'svg' ? '' : [...n.childNodes].map(text).join(''); }).join('')""").strip()


def visible(page, link_id):
    return page.locator(f"#{link_id}").evaluate("a => { const c = a.cloneNode(true); c.querySelectorAll('.visually-hidden').forEach(e => e.remove()); return c.textContent; }").strip()


def icons(page, link_id):
    return page.locator(f"#{link_id}").evaluate("a => [...a.querySelectorAll('svg[data-link-icon]')].map(s => s.dataset.linkIcon)")


def run(page, base):
    page.goto(base + FIXTURE)
    page.wait_for_function("typeof window.marinLinkContext === 'function'")

    expected = {
        "phone": "415-473-6528 (phone)",
        "sms": "Text us (text message)",
        "email": "Email the help desk (email)",
        "pdf": "Adopted budget (PDF, 4.2 MB)",
        "pdf-query": "Strategic plan (PDF)",
        "xlsx": "Budget schedules (Excel, 2 MB)",
        "csv-named": "Download the CSV",
        "pptx": "Briefing slides (PowerPoint)",
        "json": "Places data (JSON)",
        "md": "Read me (Markdown)",
        "zip": "Everything (ZIP)",
        "ics": "Add the meeting to your calendar (Calendar file)",
        "external": "California state government (external site)",
        "external-tab": "State agencies (external site)",
        "external-pdf": "State report (PDF) (external site)",
        "feed": "News feed (RSS feed, external site, opens in a new tab)",
        "map": "San Rafael (map, external site, opens in a new tab)",
        "county": "County departments",
        "app": "Marin Docs",
        "internal-tab": "Full report (opens in a new tab)",
        "labelled": "State website (external site)",
        "plain": "A page",
        "hash": "Back to top",
        "button": "Open",
        "off": "No context here",
        "kind": "Annual report (PDF)",
    }
    for link_id, words in expected.items():
        require(name(page, link_id) == words, f"#{link_id} is named {name(page, link_id)!r}, expected {words!r}")

    # File words are visible; contact and outside-site words are not.
    require(visible(page, "pdf") == "Adopted budget (PDF, 4.2 MB)", f"PDF words show: {visible(page, 'pdf')!r}")
    require(visible(page, "phone") == "415-473-6528", "Phone words are hidden")
    require(visible(page, "external") == "California state government", "External words are hidden")

    # Icons: one before for the kind, one after for leaving the site or a new tab; none on plain or skipped links.
    for link_id, where in {"phone": ["start"], "email": ["start"], "pdf": ["start"], "csv-named": ["start"], "external": ["end"],
                           "external-pdf": ["start", "end"], "feed": ["start", "end"], "map": ["start", "end"],
                           "internal-tab": ["end"], "county": [], "app": [], "plain": [], "hash": [], "button": [], "off": []}.items():
        require(icons(page, link_id) == where, f"#{link_id} icons {icons(page, link_id)}, expected {where}")
    require(page.evaluate("[...document.querySelectorAll('svg[data-link-icon]')].every(s => s.getAttribute('aria-hidden') === 'true' && s.getAttribute('focusable') === 'false')"), "Icons are hidden from screen readers")
    require(page.evaluate("[...document.querySelectorAll('svg[data-link-icon]')].every(s => s.closest('.link-context-nowrap'))"), "Every icon is glued to a word")

    # Outside links open in the same tab; feeds and maps keep a new tab with noopener.
    require(page.get_attribute("#external-tab", "target") is None, "An outside link no longer opens a new tab")
    for link_id in ("feed", "map"):
        require(page.get_attribute(f"#{link_id}", "target") == "_blank", f"#{link_id} keeps its new tab")
        require({"noopener", "noreferrer", "external"} <= set(page.get_attribute(f"#{link_id}", "rel").split()), f"#{link_id} rel")
    require(page.get_attribute("#internal-tab", "rel") == "noopener noreferrer", "A new tab gets noopener noreferrer")
    require(page.get_attribute("#external", "rel") == "external", "An outside link is rel=external")
    require(page.get_attribute("#county", "rel") is None and page.get_attribute("#app", "rel") is None, "marincounty.gov and MarinOS apps are this site")

    # File links say their type to the browser.
    require(page.get_attribute("#pdf", "type") == "application/pdf", "PDF type")
    require(page.get_attribute("#xlsx", "type").endswith("spreadsheetml.sheet"), "Excel type")

    # Running again, or on content drawn later, changes nothing it already did.
    before = page.inner_html("main")
    page.evaluate("marinLinkContext(document)")
    require(page.inner_html("main") == before, "Running twice changes nothing")
    page.evaluate("document.getElementById('late').innerHTML = '<a id=\"late-link\" href=\"mailto:a@example.org\">a@example.org</a>'; marinLinkContext(document.getElementById('late'))")
    require(name(page, "late-link") == "a@example.org (email)", "Content drawn later gets context")

    # The trailing icon stays on the line of the last word at a narrow width.
    page.set_viewport_size({"width": 320, "height": 640})
    require(page.evaluate("""(() => { const a = document.getElementById('long'); const icon = a.querySelector('svg[data-link-icon=end]');
        const word = icon.parentElement.firstChild; const r = document.createRange(); r.selectNodeContents(word);
        return Math.abs(r.getBoundingClientRect().top - icon.getBoundingClientRect().top) < 12; })()"""), "The icon does not wrap alone")
    require(page.evaluate("document.documentElement.scrollWidth <= window.innerWidth"), "No horizontal scroll at 320px")

    # Icons follow the link color.
    require(page.evaluate("[...document.querySelectorAll('svg[data-link-icon]')].every(s => getComputedStyle(s).stroke === getComputedStyle(s.closest('a')).color)"), "Icons use the link color")

    # Print hides icons and keeps the words.
    page.emulate_media(media="print")
    require(page.evaluate("[...document.querySelectorAll('svg[data-link-icon]')].every(s => getComputedStyle(s).display === 'none')"), "Print hides icons")
    page.emulate_media(media="screen")

    if not AXE:
        print("SKIP: axe-core scan (no marin-app-shell checkout next to this repo).")
        return
    page.add_script_tag(path=AXE)
    result = page.evaluate("axe.run(document.querySelector('main'), { runOnly: ['wcag2a', 'wcag2aa', 'wcag21aa', 'wcag22aa'] })")
    found = [(v["id"], [n["target"] for n in v["nodes"]]) for v in result["violations"]]
    require(not found, f"axe-core: {found}")


def main():
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(Handler, directory=str(ROOT)))
    Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_address[1]}/"
    try:
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch()
            page = browser.new_page()
            errors = []
            page.on("pageerror", lambda error: errors.append(str(error)))
            run(page, base)
            require(not errors, f"Page errors: {errors}")
            browser.close()
    finally:
        server.shutdown()
    print("Link context browser test passed.")


if __name__ == "__main__":
    main()
