#!/usr/bin/env python3
"""Browser test of the card in shared/app-brand.css (.search-results-list, .app-card[data-card] and its parts), served over HTTP
from this repository and loading tests/fixtures/cards.html.

Needs Playwright for Python and Chromium:  python3 -m pip install playwright && python3 -m playwright install chromium
The axe-core scan uses the copy in a marin-app-shell checkout next to this repo, or AXE_CORE; without either it is skipped and says so.
Run:  python3 tests/browser_cards.py
"""
from __future__ import annotations

from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import os
from pathlib import Path
from threading import Thread

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = "tests/fixtures/cards.html"
AXE = os.environ.get("AXE_CORE") or next((str(p) for p in [ROOT.parent / "marin-app-shell/tests/vendor/axe-core/axe.min.js"] if p.is_file()), None)


class Handler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def style(page, selector, *props):
    return page.eval_on_selector(selector, "(e, props) => { const c = getComputedStyle(e); return props.map(p => c[p]); }", list(props))


def run(page, base, scheme):
    page.set_viewport_size({"width": 1200, "height": 800})
    page.goto(base + FIXTURE)
    # The three sizes, the same in every app.
    require(style(page, "[data-card=one] .app-card__title", "fontSize", "fontWeight") == ["20px", "700"], "The name is 1.25rem and bold")
    require(style(page, "[data-card=one] .app-card__text", "fontSize", "fontWeight") == ["16px", "400"], "The text is 1rem and regular")
    require(style(page, "[data-card=one] .app-card__detail", "fontSize", "fontWeight") == ["14px", "400"], "The byline is 0.875rem and regular")
    require(style(page, "[data-card=two] .app-card__figures dd", "fontSize", "fontWeight") == ["16px", "400"], "A figure is 1rem and regular")
    for target in (".app-card__select", "[data-card=one] .app-card__title > a"):
        box = page.eval_on_selector(target, "e => e.getBoundingClientRect().toJSON()")
        require(box["width"] >= 44 and box["height"] >= 43.9, f"{target} is a target of 44 px or more: {box}")
    # The list: a column with a 1rem gap, no bullets, cards with no bottom margin of their own.
    require(style(page, "#plain", "display", "flexDirection", "rowGap", "listStyleType") == ["flex", "column", "16px", "none"], "The list is a column with a 1rem gap and no bullets")
    require(style(page, "#plain > li", "marginBottom", "listStyleType") == ["0px", "none"], "A card in the list has no margin of its own")
    # A row: the checkbox, then the body filling the rest, with the status at the right of the name.
    boxes = page.eval_on_selector_all("[data-card=one] > *", "els => els.map(e => e.getBoundingClientRect().x)")
    require(boxes[0] < boxes[1], "The checkbox and the body sit in a row")
    head = page.eval_on_selector_all("[data-card=one] .app-card__head > *", "els => els.map(e => e.getBoundingClientRect().x)")
    require(head[0] < head[1], "The status sits to the right of the name")
    # The card surface has defaults, and the three custom properties are the one way to change it.
    plain = style(page, "#plain-card", "backgroundColor", "borderTopColor", "boxShadow")
    hooked = style(page, "#hooked-card", "backgroundColor", "borderTopColor", "boxShadow")
    require(plain[0] != "rgba(0, 0, 0, 0)" and plain[1] != "rgba(0, 0, 0, 0)" and plain[2] != "none", f"A card has its surface by default: {plain}")
    require(hooked == ["rgba(0, 0, 0, 0)", "rgba(0, 0, 0, 0)", "none"], f"A card can change its colors through the three custom properties: {hooked}")
    require(style(page, "#hooked-card", "borderTopWidth", "paddingTop") == ["1px", "16px"], "The hooked card keeps its border width and padding")
    # Two columns.
    require(style(page, "#two-columns", "display") == ["grid"], "The two-column list is a grid")
    cols = page.eval_on_selector_all("#two-columns > li", "els => els.map(e => e.getBoundingClientRect().x)")
    require(cols[0] < cols[1], "The two-column list puts its cards side by side")
    # A narrow screen: stacked, the checkbox at the top, nothing wider than the screen, at 320 px (and so at 400% zoom).
    page.set_viewport_size({"width": 320, "height": 800})
    require(style(page, "[data-card=one]", "flexDirection") == ["column"], "A card stacks on a narrow screen")
    stacked = page.eval_on_selector_all("[data-card=one] .app-card__select input, [data-card=one] .app-card__body", "els => els.map(e => { const r = e.getBoundingClientRect(); return [r.x, r.y]; })")
    require(stacked[0][1] < stacked[1][1] and abs(stacked[0][0] - stacked[1][0]) < 1, "The checkbox and the body stack, lined up on the left")
    require(page.evaluate("document.documentElement.scrollWidth <= window.innerWidth"), "No horizontal scroll at 320 px")
    cols = page.eval_on_selector_all("#two-columns > li", "els => els.map(e => e.getBoundingClientRect().y)")
    require(cols[0] < cols[1], "The two-column list is one column on a narrow screen")
    if not AXE:
        print(f"SKIP: axe-core scan ({scheme}; no marin-app-shell checkout next to this repo).")
        return
    page.set_viewport_size({"width": 1200, "height": 800})
    page.add_script_tag(path=AXE)
    found = page.evaluate("axe.run(document.querySelector('main'), { runOnly: ['wcag2a', 'wcag2aa', 'wcag21aa', 'wcag22aa'] })")["violations"]
    require(not found, f"axe-core ({scheme}): {[(v['id'], [n['target'] for n in v['nodes']]) for v in found]}")


def main():
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(Handler, directory=str(ROOT)))
    Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_port}/"
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        for scheme in ("light", "dark"):
            context = browser.new_context(color_scheme=scheme)
            page = context.new_page()
            errors = []
            page.on("pageerror", lambda error: errors.append(str(error)))
            run(page, base, scheme)
            require(not errors, f"Page errors ({scheme}): {errors}")
            context.close()
        browser.close()
    server.shutdown()
    print("Cards: all checks passed (light and dark).")


if __name__ == "__main__":
    main()
