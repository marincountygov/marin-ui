# Mobile header plan

Make the app header lighter on phones: a smaller icon and no description line. Then review the rest of the UI on small screens for other light fixes.

## Goal

On a phone, the header takes too much of the first screen. The icon is 52px (3.25rem), the gold bar sits beside a two-line title block, and the description adds one or two more lines. On small screens the header should be one short row: small icon, app name, Menu button.

## Where things live

- Header styles: `marin-ui/shared/app-brand.css` (`.app-icon`, `.app-title-copy`, `.app-subtitle`, and the `@media (max-width: 720px)` block).
- Header markup: `marin-app-shell/src/marinos.js` (`MarinAppHeader`), which draws `.app-subtitle` from the `app-description` attribute.
- Shell copy of the styles: `marin-app-shell/dist/marinos.css`, built from the locked Marin UI copy (sync with `scripts/sync-ui.sh`).
- Tests that check the header: `marin-app-shell/tests/browser_smoke.py`, `marin-app-shell/tests/browser_icon_strokes.py`, `marin-os/tests/browser_app_shell.py` (expects `.app-icon` and `.app-subtitle` to exist).

## Decisions

- CSS only. No page or attribute changes. `app-description` is set on thousands of pages across apps; it stays in the markup and still shows on wider screens.
- Hide the description with `display: none` at 720px and under, so screen readers on phones skip it too. The same words are in the page's meta description and the MarinOS catalog, so nothing is lost.
- Use the existing 720px breakpoint, the one the Menu button already uses. No new breakpoint.
- Keep the icon (it is the app's mark), just smaller: 2rem (32px).
- Menu button sits beside the title on phones, not full width (decided 2026-12-17).
- The description is hidden on phones only (720px and under), not on tablets up to 850px (decided 2026-12-17).

## Steps

1. Done (Marin UI 2.6.0, App Shell 3.17.0). Header on phones (720px and under): 32px icon, no description, tighter gaps and padding, Menu button beside the name (it moves under the name only when the name leaves it less than 10rem). Header height at 375px: 168px to 81px, 99px with a Menu button.
2. Done (same releases), with two changes from the first draft:
   - Page space (`.app-main` 1rem top, 2.5rem bottom), page title (`--app-h1-page` 1.5rem) and search spacing (`.app-search` 1rem, and the shell's kept place to match) as planned.
   - "On this page": not a `<details>`. The boxes are written by app generators (Marin Docs, Marin Brand) and the shell's steps, so the shell adds a `.toc__toggle` button to each box's heading instead, with no app changes. It starts closed at 850px and under for `.toc`, 720px and under for `.docs-toc`. Closed box at 375px: 308px to 86px.
   - Footer: left as it is. Its links already sit side by side in rows (About, Security, Accessibility, Tech, then Updates); two columns would make it taller.
3. Done (Marin UI 2.6.1, App Shell 3.17.0, Marin Docs). Reviewed 18 apps (Budget left out, on hold) at 320, 375 and 720px, light and dark, home and one inner page each, with App Shell 3.17.0 swapped in. Single-page tools (Anonymizer, CSV, Magic, Meeting Meter, QR, Zipper) have only a home page. Marin Emergency stops at its password page, which has no shell header.
   - Fine everywhere: no sideways scroll, no axe-core errors (WCAG 2.2 AA tags) at 375px in either theme, header 81px.
   - Fixed: document pages (`.page`: Marin Docs procedures and regulations, Marin Brand's brand pages) kept the old space on phones, 2.5rem above and 1.5rem at the sides, so their boxes sat inside the header's line. Now 1rem, the same as other pages.
   - Fixed: the wide space between the Docs outline, "On this page" and the text (2.5rem in Marin Docs' `.doc-layout`, 3.5rem in the shared `.docs-layout`) is 1rem on phones.
   - Together: at 375px the text of a Docs regulation now starts 72px higher, a Brand page's 64px higher.
   - Kept (decided 2026-12-17): the MarinOS bar above the header is 59px tall: its 44px menu button plus 7px above and below. Taking out the space would push the button's focus ring off the top of the screen, and the button stays 44px like every other button.
   - Step 7 (decided 2026-12-17): Marin Docs' outline (`.doc-nav`) is open on phones and 442px tall at 375px, above "On this page". It will start closed, like "On this page".
   - Kept (decided 2026-12-17): Marin Mentions' five tabs beside the filter button wrap to two rows at 375px and three at 320px. No scrolling tab row; every tab stays in sight.
   - Kept (decided 2026-12-17): results toolbars (Mentions, Jobs, Census, Learn, Software) wrap to two to four rows of buttons at 375px. No folding of the buttons into a menu on phones.
   - Left as is: at 320px a long app name and its status badge wrap to two lines (Anonymizer, Brand Center), header 102px. That is the designed fallback.
   - Left as is: the closed boxes in Links and QR ("Tracking", "Which websites can I use?") open only from their text line (16px tall in a 32px box). They pass the 24px target rule by spacing.
4. Optional: merge the screen-size cutoffs. The shared styles switch at 480, 576, 640, 720, 768 (48rem) and 850px. Fold them into two or three (for example 480, 720 and 850) so it is clear why the layout shifts. Check every app at each old cutoff before and after.
5. Tests: done. In the shell, `tests/browser_smoke.py` (phone header and "On this page") and `tests/browser_first_paint.py` (the search's kept place on a phone). In marin-os, `tests/browser_app_shell.py` checks that `.app-subtitle` is hidden and the icon is 32px at 390 and 320px, and the description shows at 1440px.
6. Done (2026-12-17). Marin UI 2.6.1 and App Shell 3.17.0 merged; `v3.17.0` tagged. Every app but Marin Budget (on hold) has 3.17.0 installed on a branch, with all its checks passing; left: merge those branches.
   - Release test (320px, 200% text, Verdana, light and dark, every app): no new problems from this release. These apps already scroll sideways at that size with 3.16.2 too, from their own styles: Anonymizer, CSV, Emergency (password page), Meeting Meter, QR, Zipper, and MarinOS's Tech page; Links has one action button wider than the screen inside a box that scrolls.

7. Done (Marin Docs, 2026-12-17). Marin Docs' outline (`.doc-nav`) starts closed on phones (720px and under). `doc-nav-toggle.js` adds a full-width button at the top of the box (the shell's `.toc__toggle` look) that names the set and, under it, the document being read; it opens the set title, the search and the groups (`data-doc-nav="open"`). Wider, the button is hidden and the outline is open; without JavaScript it stays open. `scripts/doc-nav.js` writes the script line, so every generated page has it; the Public Engagement Plan pages, which have no generator, got the same line. The shell's `marinOnThisPage()` was not reused: it needs an `h2` and a list directly in the box, which the outline does not have, and changing it would need a shell release for one app. Closed at 375px: 78px (was 442px open on a regulation). Standard: "Document set outline" in `docs/components.md`. Test: `marin-docs/tests/browser_search.py` checks the closed box, its words and the button at 320px.

## Accessibility checks

- axe-core (wcag2a, wcag2aa, wcag21a, wcag21aa, wcag22aa) on a home and inner page per app, light and dark, at 375px. Zero violations.
- Reflow at 320px and 200% zoom: no sideways scroll, title not cut off.
- Menu button and app name link stay at least 24px targets.
- Focus ring on the app name link is not clipped by the tighter spacing.
- Text spacing override and forced colors (high contrast) still show the gold bar and title.
- Keyboard order unchanged: skip link, app name, Menu.
