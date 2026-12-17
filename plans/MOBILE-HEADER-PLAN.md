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
3. Next. Light UI review at 320px, 375px and 720px, light and dark, on each app's home and one inner page. List anything else found here before fixing it:
   - The MarinOS banner above the header (height, wrap).
   - Tabs and filter button row.
   - Cards, results line, toolbar.
   - Marin Docs' procedure pages: the wide space between the left navigation box, "On this page" and the content.
   - Only light changes: spacing, sizes, hiding repeated text. No layout rewrites.
4. Optional: merge the screen-size cutoffs. The shared styles switch at 480, 576, 640, 720, 768 (48rem) and 850px. Fold them into two or three (for example 480, 720 and 850) so it is clear why the layout shifts. Check every app at each old cutoff before and after.
5. Tests: done in the shell (`tests/browser_smoke.py`: phone header and "On this page"; `tests/browser_first_paint.py`: the search's kept place on a phone). Still to do with step 6: `marin-os/tests/browser_app_shell.py` checks that `.app-subtitle` is hidden at a phone width and shown on a wide screen. It runs against marin-os's own copy of the shell, so it goes in with marin-os's install of 3.17.0.
6. Release: merge Marin UI 2.6.0, then App Shell 3.17.0 (tag after merge), then move apps onto it in the next shared release. Leave marin-budget out while it is on hold.

## Accessibility checks

- axe-core (wcag2a, wcag2aa, wcag21a, wcag21aa, wcag22aa) on a home and inner page per app, light and dark, at 375px. Zero violations.
- Reflow at 320px and 200% zoom: no sideways scroll, title not cut off.
- Menu button and app name link stay at least 24px targets.
- Focus ring on the app name link is not clipped by the tighter spacing.
- Text spacing override and forced colors (high contrast) still show the gold bar and title.
- Keyboard order unchanged: skip link, app name, Menu.
