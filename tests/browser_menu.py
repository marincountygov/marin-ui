"""Browser test of menus and tinted states (shared/app-shell.js `.menu`, shared/app-brand.css `--app-tint`), served over
HTTP from this repository and loading tests/fixtures/menu.html: a menu closes when focus leaves it (WCAG 2.4.12), and the
text of every tinted state is at least 7:1 on its tint as the browser draws it, in light and dark mode (WCAG 1.4.6).

Needs Playwright for Python and Chromium.  Run:  python3 tests/browser_menu.py
"""
from __future__ import annotations

import sys
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = "tests/fixtures/menu.html"
CONTRAST = r"""el => {
  const rgb = (c) => { const x = document.createElement('canvas').getContext('2d'); x.fillStyle = c; x.fillRect(0, 0, 1, 1); return [...x.getImageData(0, 0, 1, 1).data].slice(0, 3); };
  const lum = (c) => c.map(v => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; }).reduce((s, v, i) => s + v * [0.2126, 0.7152, 0.0722][i], 0);
  let back = el;
  while (back && /rgba\(0, 0, 0, 0\)|transparent/.test(getComputedStyle(back).backgroundColor)) back = back.parentElement;
  const bg = back ? getComputedStyle(back).backgroundColor : 'white';
  const [a, b] = [lum(rgb(getComputedStyle(el).color)), lum(rgb(bg))].sort((p, q) => q - p);
  return (a + 0.05) / (b + 0.05);
}"""


class Handler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def run(page, base, scheme):
    page.goto(base + FIXTURE)
    page.wait_for_selector("#toggle")
    page.wait_for_timeout(200)

    # Tab past the last item: the menu closes, so its panel cannot cover what gets focus next.
    page.click("#toggle")
    require(page.get_attribute("#toggle", "aria-expanded") == "true", "The menu opens")
    page.focus("#last")
    page.keyboard.press("Tab")
    require(page.evaluate("document.activeElement.id") == "after", "Tab moves past the menu")
    require(page.get_attribute("#toggle", "aria-expanded") == "false" and page.locator("#panel").is_hidden(), "Focus leaving the menu closes it")

    # Shift+Tab from the button out of the menu closes it too; moving inside keeps it open.
    page.click("#toggle")
    page.focus("#first")
    require(page.get_attribute("#toggle", "aria-expanded") == "true", "Moving focus inside keeps the menu open")
    page.focus("#toggle")
    page.keyboard.press("Shift+Tab")
    require(page.get_attribute("#toggle", "aria-expanded") == "false", "Shift+Tab out of the menu closes it")

    # Every tinted state's text is at least 7:1 on its tint, as drawn.
    page.focus("#before")
    page.keyboard.press("Tab")
    page.keyboard.press("Enter")
    page.keyboard.press("Tab")  # keyboard focus on the first item, so :focus-visible applies
    require(page.evaluate("document.activeElement.id") == "first", "Tab moves into the open menu")
    page.wait_for_timeout(400)  # Pico fades colors in over 0.2 s
    checks = {"focused menu item": "#first", "current app tab": "#nav-current", "Beta badge": "#beta", "Alpha badge": "#alpha", "Live badge": "#live"}
    for label, selector in checks.items():
        value = page.locator(selector).evaluate(CONTRAST)
        require(value >= 7, f"{scheme}: {label} text is {value:.2f}:1 on its tint, below 7:1")


def main():
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(Handler, directory=str(ROOT)))
    Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_address[1]}/"
    problems = []
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            for scheme in ("light", "dark"):
                page = browser.new_page(color_scheme=scheme)
                page.on("pageerror", lambda e: problems.append(str(e)))
                run(page, base, scheme)
                page.close()
            browser.close()
    finally:
        server.shutdown()
    require(not problems, f"Page errors: {problems}")
    print("Menu focus and tint contrast browser test (light and dark): PASS")


if __name__ == "__main__":
    try:
        main()
    except AssertionError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        sys.exit(1)
