"""Browser test of tabs (shared/app-brand.css `.tab-button`), served over HTTP from this repository and loading
tests/fixtures/tabs.html: the chosen tab is solid, choosing another moves nothing, and high contrast mode outlines it.

Needs Playwright for Python and Chromium.  Run:  python3 tests/browser_tabs.py
"""
from __future__ import annotations

import sys
from functools import partial
from http.server import ThreadingHTTPServer
from threading import Thread

from playwright.sync_api import sync_playwright

sys.dont_write_bytecode = True
from browser_menu import CONTRAST, ROOT, Handler, require  # noqa: E402

FIXTURE = "tests/fixtures/tabs.html"
GROUPS = {"selected": ("aria-selected", "true"), "pressed": ("aria-pressed", "true"),
          "page": ("aria-current", "page"), "step": ("aria-current", "step")}
BOXES = """id => [...document.querySelectorAll(`#${id} .tab-button`)].map(tab => {
  const box = tab.getBoundingClientRect(); return [box.x, box.y, box.width, box.height]; })"""
STYLE = """([id, n, name]) => getComputedStyle(document.querySelectorAll(`#${id} .tab-button`)[n])[name]"""


def run(page, base, scheme, forced):
    page.goto(base + FIXTURE)
    page.evaluate("document.fonts.ready")
    for group, (name, value) in GROUPS.items():
        label = f"{scheme}{', high contrast' if forced else ''}: {name}"

        def style(number, prop):
            return page.evaluate(STYLE, [group, number, prop])

        if forced:
            require(style(0, "borderTopWidth") != "0px" and style(0, "borderTopColor") != style(1, "borderTopColor"),
                    f"{label}: the chosen tab has no outline")
        else:
            require(style(0, "backgroundColor") != style(1, "backgroundColor"), f"{label}: the chosen tab is not solid")
            ratio = page.locator(f"#{group} .tab-button").first.evaluate(CONTRAST)
            require(ratio >= 4.5, f"{label}: the chosen tab's words are {ratio:.2f}:1")
        require(style(0, "fontWeight") == style(1, "fontWeight"), f"{label}: the chosen tab's words are a different weight")

        before = page.evaluate(BOXES, group)
        page.evaluate("""([id, name, value]) => {
          const [first, second] = document.querySelectorAll(`#${id} .tab-button`);
          first.removeAttribute(name); second.setAttribute(name, value);
        }""", [group, name, value])
        page.wait_for_timeout(300)  # Pico eases colors in over 0.2 s
        require(page.evaluate(BOXES, group) == before, f"{label}: the tabs moved when another was chosen")
    if forced:
        # The focus ring is outside the outline, so a tab that is both shows both.
        page.locator("#selected .tab-button").first.focus()
        page.keyboard.press("Tab")
        tab = page.evaluate("() => { const s = getComputedStyle(document.activeElement); return [s.outlineStyle, s.outlineWidth, s.borderTopWidth, document.activeElement.getAttribute('aria-selected')]; }")
        require(tab == ["solid", "2px", "2px", "true"], f"{scheme}: focus and the chosen tab are not both shown: {tab}")


def main():
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(Handler, directory=str(ROOT)))
    Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_address[1]}/"
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            for scheme in ("light", "dark"):
                for forced in (False, True):
                    page = browser.new_page(color_scheme=scheme, forced_colors="active" if forced else "none")
                    run(page, base, scheme, forced)
                    page.close()
            browser.close()
    finally:
        server.shutdown()
    print("Tabs browser test (light, dark and high contrast): PASS")


if __name__ == "__main__":
    try:
        main()
    except AssertionError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        sys.exit(1)
