"""Browser test of charts.html, the chart example page: every chart is drawn, with its values and its hidden table; the
readout works with the keyboard; nothing scrolls sideways at 320 pixels wide with 200% text; light, dark and high
contrast; and axe-core finds nothing.

The page uses the App Shell next to this repo (../marin-app-shell/dist) when there is one, so a chart change is tested
before its release; otherwise the installed vendor/marinos/. The shell's own tests/browser_charts.py tests Copy, Download
and the rest in depth. The axe-core scan uses the copy in that shell checkout, or AXE_CORE; without either it is skipped.

Needs Playwright for Python and Chromium.  Run:  python3 tests/browser_charts.py
"""
from __future__ import annotations

import mimetypes
import os
import sys
from functools import partial
from http.server import ThreadingHTTPServer
from threading import Thread

from playwright.sync_api import sync_playwright

sys.dont_write_bytecode = True
from browser_menu import ROOT, Handler, require  # noqa: E402

SHELL = ROOT.parent / "marin-app-shell/dist"
AXE = os.environ.get("AXE_CORE") or next((str(p) for p in [ROOT.parent / "marin-app-shell/tests/vendor/axe-core/axe.min.js"] if p.is_file()), None)
CHARTS = ["line-two", "line-gap", "ranked-block", "margins", "types-block", "many"]


def shell_route(route):
    name = route.request.url.split("/vendor/marinos/", 1)[1].split("?")[0]
    target = SHELL / name
    if target.is_file():
        route.fulfill(status=200, content_type=mimetypes.guess_type(str(target))[0] or "application/octet-stream", body=target.read_bytes())
    else:
        route.continue_()


def run(page, base, scheme, forced):
    label = f"{scheme}{', high contrast' if forced else ''}"
    page.goto(base + "charts.html")
    for chart in CHARTS:
        page.wait_for_selector(f"#{chart} .marin-chart svg .marin-chart__mark", timeout=10000)
    downloads = page.eval_on_selector_all("#margins [data-marin-action=download] + .menu-panel button", "els => els.map((e) => e.textContent)")
    require(downloads == ["PNG", "SVG", "CSV", "JSON"], f"{label}: an app's chart offers every download: {downloads}")
    require(page.locator("#many rect.marin-chart__mark").count() == 57, f"{label}: all 57 columns are drawn")
    rows = page.eval_on_selector("#margins .marin-chart table", "t => [...t.rows].map((r) => [...r.cells].map((c) => c.textContent))")
    require(rows[1] == ["San Rafael", "52.4% (± 2.1)"], f"{label}: margins in the table: {rows[1]}")
    page.locator("#margins rect.marin-chart__mark").first.hover()
    hovered = page.locator("#margins .marin-chart__readout").inner_text()
    require("1 of 4" in hovered and "52.4% (± 2.1)" in hovered, f"{label}: hovering a bar reads it: {hovered}")
    page.mouse.move(0, 0)
    sentences = page.eval_on_selector_all(".marin-chart__summary", "els => els.map((e) => e.checkVisibility() && e.textContent)")
    require(len(sentences) == len(CHARTS) and all(sentences), f"{label}: every chart says its result under the title: {sentences}")
    require(page.locator("#margins .marin-chart__summary").inner_text() == "Largest: Mill Valley at 70.8%, of 4 shown.", f"{label}: the sentence is made from the numbers")
    closed = page.eval_on_selector_all("details.marin-chart__data", "els => els.map((d) => d.checkVisibility() && !d.open)")
    require(len(closed) == len(CHARTS) and all(closed), f"{label}: every chart has a closed Data table: {closed}")
    words = page.eval_on_selector_all("#ranked-block svg text", "els => els.map((e) => e.textContent).join(' ')")
    require("Marin" in words and "Journal" in words and "120" in words, f"{label}: names and values: {words}")
    gaps = page.eval_on_selector("#line-gap path.marin-chart__line", "p => (p.getAttribute('d').match(/M/g) || []).length")
    require(gaps == 3, f"{label}: missing days leave gaps in the line ({gaps} pieces)")

    plot = page.locator("#line-two .marin-chart__plot")
    plot.focus()
    page.keyboard.press("ArrowRight")
    readout = page.locator("#line-two .marin-chart__readout")
    require(readout.is_visible() and "News:" in readout.inner_text() and "Social:" in readout.inner_text(), f"{label}: the readout names both series")
    require("1 of 30" in readout.inner_text(), f"{label}: the readout says where it is: {readout.inner_text()}")
    page.keyboard.press("ArrowRight")
    require("2 of 30" in readout.inner_text() and " from Nov 1" in readout.inner_text(), f"{label}: and the change from the day before: {readout.inner_text()}")
    page.keyboard.press("Escape")
    require(not readout.is_visible(), f"{label}: Escape closes the readout")

    if forced:
        fill = page.eval_on_selector("#ranked-block rect.marin-chart__mark", "e => getComputedStyle(e).fill")
        require(fill in ("rgb(0, 0, 0)", "rgb(255, 255, 255)"), f"{label}: bars take the system text color: {fill}")
    elif AXE:
        page.add_script_tag(path=AXE)
        found = page.evaluate("axe.run(document.querySelector('main'), { runOnly: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'] })")["violations"]
        require(not found, f"axe-core ({label}): {[(v['id'], [n['target'] for n in v['nodes']][:3]) for v in found]}")
    else:
        print(f"SKIP: axe-core scan ({label}; no marin-app-shell checkout next to this repo).")

    page.set_viewport_size({"width": 320, "height": 800})
    page.evaluate("document.documentElement.style.fontSize = '200%'")
    page.wait_for_timeout(400)
    wide = page.evaluate("[document.documentElement.scrollWidth, window.innerWidth]")
    require(wide[0] <= wide[1], f"{label}: no sideways scroll at 320 px and 200% text: {wide}")


def main():
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(Handler, directory=str(ROOT)))
    Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_address[1]}/"
    if not SHELL.is_dir():
        print("SKIP: no marin-app-shell checkout next to this repo; testing the installed shell.")
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            for scheme in ("light", "dark"):
                for forced in (False, True):
                    context = browser.new_context(color_scheme=scheme, forced_colors="active" if forced else "none", viewport={"width": 1100, "height": 900})
                    if SHELL.is_dir():
                        context.route("**/vendor/marinos/**", shell_route)
                    page = context.new_page()
                    errors = []
                    page.on("pageerror", lambda exc, errors=errors: errors.append(str(exc)))
                    run(page, base, scheme, forced)
                    require(not errors, f"Page errors: {errors}")
                    context.close()
            browser.close()
    finally:
        server.shutdown()
    print("Charts browser test (light, dark and high contrast): PASS")


if __name__ == "__main__":
    try:
        main()
    except AssertionError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        sys.exit(1)
