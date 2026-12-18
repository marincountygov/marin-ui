#!/usr/bin/env python3
"""Browser test of the Wrapped slide in shared/app-brand.css (.wrapped-grid, .wrapped-slide and its parts), served over HTTP
from this repository and loading tests/fixtures/wrapped.html.

Needs Playwright for Python and Chromium:  python3 -m pip install playwright && python3 -m playwright install chromium
The axe-core scan uses the copy in a marin-app-shell checkout next to this repo, or AXE_CORE; without either it is skipped and says so.
Run:  python3 tests/browser_wrapped.py
"""
from __future__ import annotations

from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import os
from pathlib import Path
from threading import Thread

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = "tests/fixtures/wrapped.html"
AXE = os.environ.get("AXE_CORE") or next((str(p) for p in [ROOT.parent / "marin-app-shell/tests/vendor/axe-core/axe.min.js"] if p.is_file()), None)
SPACING = "* { line-height: 1.5 !important; letter-spacing: 0.12em !important; word-spacing: 0.16em !important; } p, li { margin-bottom: 2em !important; }"


class Handler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def no_overflow(page, label):
    require(page.evaluate("document.documentElement.scrollWidth <= window.innerWidth"), f"No horizontal scroll ({label})")
    clipped = page.evaluate("""() => [...document.querySelectorAll('.wrapped-slide *')].filter(e => {
        const card = e.closest('.wrapped-slide').getBoundingClientRect(); const r = e.getBoundingClientRect();
        return r.width && (r.left < card.left - 0.5 || r.right > card.right + 0.5); }).map(e => e.className || e.tagName)""")
    require(not clipped, f"Nothing runs past its card ({label}): {clipped}")
    # Words wider than their box, or a card whose words run past its foot, would be cut off by the rounded clip.
    spill = page.evaluate("""() => [...document.querySelectorAll('.wrapped-slide *')].filter(e => {
        if (e.closest('.wrapped-slide__art')) return false;
        const r = e.getBoundingClientRect(); const card = e.closest('.wrapped-slide').getBoundingClientRect();
        return e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).display !== 'inline' || r.bottom > card.bottom + 0.5;
        }).map(e => (e.closest('.wrapped-slide').id + ' ' + (e.className || e.tagName)))""")
    require(not spill, f"No words are cut off ({label}): {spill}")
    # A word broken across lines ("millio" / "n") in a summary tile's number.
    broken = page.evaluate("""() => [...document.querySelectorAll('.wrapped-slide__tile strong')].filter(e => {
        const range = document.createRange();
        const text = e.firstChild; if (!text || text.nodeType !== 3) return false;
        let at = 0; for (const word of e.textContent.split(' ')) { range.setStart(text, at); range.setEnd(text, at + word.length);
          const tops = new Set([...range.getClientRects()].map(r => Math.round(r.top))); at += word.length + 1; if (tops.size > 1) return true; }
        return false; }).map(e => e.textContent)""")
    require(not broken, f"No word in a tile breaks in two ({label}): {broken}")


def run(page, base, scheme):
    page.set_viewport_size({"width": 1200, "height": 900})
    page.goto(base + FIXTURE)
    # A grid of several columns, the cards in a row the same height.
    tops = page.eval_on_selector_all("#grid > .wrapped-slide", "els => els.map(e => e.getBoundingClientRect().toJSON())")
    first_row = [r for r in tops if abs(r["y"] - tops[0]["y"]) < 1]
    require(len(first_row) >= 3, f"Several columns on a wide screen: {len(first_row)}")
    require(len(tops) == 8, f"Eight slides: {len(tops)}")
    require(len({round(r["height"]) for r in first_row}) == 1, f"Cards in a row are the same height: {[r['height'] for r in first_row]}")
    # The big number is far bigger than the words, and the theme sets the colors.
    number = page.eval_on_selector("#meetings .wrapped-slide__number", "e => parseFloat(getComputedStyle(e).fontSize)")
    label = page.eval_on_selector("#meetings .wrapped-slide__label", "e => parseFloat(getComputedStyle(e).fontSize)")
    require(number >= 40 and number >= 2.5 * label, f"The number is oversized: {number}px against {label}px")
    colors = page.eval_on_selector_all(".wrapped-slide", "els => els.map(e => getComputedStyle(e).backgroundColor)")
    require(len(set(colors)) >= 6, f"The themes give different backgrounds: {colors}")
    # The count sits above the heading on screen, after it in the reading order.
    order = page.evaluate("""() => { const h = document.querySelector('#meetings h2').getBoundingClientRect().y;
        const c = document.querySelector('#meetings .wrapped-slide__count').getBoundingClientRect().y; return c < h; }""")
    require(order, "The count shows above the heading")
    # A short number is bigger than a long one, and the unit after a number is smaller again.
    short = page.eval_on_selector("#comment-letters .wrapped-slide__number", "e => parseFloat(getComputedStyle(e).fontSize)")
    unit = page.eval_on_selector("#earmarks .wrapped-slide__unit", "e => parseFloat(getComputedStyle(e).fontSize)")
    require(unit < short / 2, f"The unit is smaller than the number: {unit} against {short}")
    # The art is decoration, hidden from screen readers.
    require(page.eval_on_selector_all(".wrapped-slide__art", "els => els.every(e => e.getAttribute('aria-hidden') === 'true')"), "The art is aria-hidden")
    # The Fullscreen button: hidden in the markup; once the slide show shows it, it covers the card, with a ring in the card's own color.
    require(page.is_hidden("#earmarks .wrapped-slide__open"), "The card's Fullscreen button is hidden until the slide show shows it")
    page.eval_on_selector("#meetings .wrapped-slide__open", "e => e.hidden = false")
    box = page.eval_on_selector("#meetings .wrapped-slide__open", "e => e.getBoundingClientRect().toJSON()")
    card = page.eval_on_selector("#meetings", "e => e.getBoundingClientRect().toJSON()")
    require(abs(box["width"] - card["width"]) < 3 and abs(box["height"] - card["height"]) < 3, f"The card's Fullscreen button covers the card: {box} {card}")
    page.focus("#meetings .wrapped-slide__open")
    page.keyboard.press("Shift+Tab")
    page.keyboard.press("Tab")
    ring = page.eval_on_selector("#meetings .wrapped-slide__open", "e => { const c = getComputedStyle(e); return [c.outlineStyle, c.outlineColor, c.color]; }")
    require(ring[0] == "solid" and ring[1] == ring[2], f"The focus ring is the card's text color: {ring}")
    # One column on a phone, as tall as its content, nothing cut off at 320 px (and so at 400% zoom), with wide text spacing too.
    page.set_viewport_size({"width": 320, "height": 800})
    xs = page.eval_on_selector_all("#grid > .wrapped-slide", "els => els.map(e => e.getBoundingClientRect().x)")
    require(len({round(x) for x in xs}) == 1, "One column on a phone")
    no_overflow(page, "320 px")
    page.add_style_tag(content=SPACING)
    no_overflow(page, "320 px, text spacing")
    page.goto(base + FIXTURE)
    page.set_viewport_size({"width": 640, "height": 800})
    page.evaluate("document.documentElement.style.fontSize = '200%'")
    no_overflow(page, "200% text")
    if not AXE:
        print(f"SKIP: axe-core scan ({scheme}; no marin-app-shell checkout next to this repo).")
        return
    page.goto(base + FIXTURE)
    page.set_viewport_size({"width": 1200, "height": 900})
    page.add_script_tag(path=AXE)
    found = page.evaluate("axe.run(document, { runOnly: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'] })")["violations"]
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
        context = browser.new_context(forced_colors="active")
        page = context.new_page()
        page.goto(base + FIXTURE)
        border = page.eval_on_selector("#meetings", "e => getComputedStyle(e).borderTopStyle")
        require(border == "solid", f"Cards keep a border in forced colors: {border}")
        context.close()
        browser.close()
    server.shutdown()
    print("Wrapped slide: all checks passed (light, dark and forced colors).")


if __name__ == "__main__":
    main()
