# MarinOS brand bundle changelog

## 2.9.0 — 2026-12-18
- `schemas/form.schema.json` is finished (1.0.0, was a 0.1.0 draft): a group of fields (`forms[]`) is drawn in one place, and each field has an id (the control's id), a type (`text`, `number`, `email`, `url`, `tel`, `date`, `time`, `range`, `file`, `select`, `radio`, `checkbox`, `textarea`), a `form.*.label` key, and optional `help`, `more` (longer help behind an info button), `placeholder`, `required`, `error` (the app shows an error line), `value`, `min`, `max`, `step`, `maxLength`, `autocomplete`, `accept` (file only), `ends` (range only) and `choices` (select and radio only). A radio group or checkbox has no info button. The draft's form-level `legend` and `submit` and the per-field `errors` map are gone: neither app needed them, and an app's own checks write its error lines. Why: step 3 of `marin-app-shell/plans/TEXT-SCHEMA-PLAN.md`, built from what Meeting Meter and Marin QR need; the App Shell's `build-text.py` draws the fields.
- New field classes the shell's fields use: `.app-field__head` (label and info button in a row), `.app-field__more` (the 26px round info button) and `.app-field__more-panel`, `.app-choices`, `.app-choices__list` and `.app-choice` (a radio group, each choice a box that is wholly the target, one per row on a phone), `.app-check` (a checkbox and its words as one target) and `.app-range__ends` (the words under each end of a slider). A label, help line and error line inside `.app-field` get their spacing here. Why: Meeting Meter and Marin QR drew these with their own CSS; they now look the same in every app.
- `docs/components.md`: "Forms" describes `form.json`, the field types and what stays out of it (fields a script adds, and screens that are not forms).
- Fixtures: a radio group with no choices, choices on a number, a label that is not a `.label` key, a range with no limits, `accept` on a text field and an info button on a checkbox all fail.

## 2.8.1 — 2026-12-17
- `schemas/text.schema.json` also fails three periods in place of an ellipsis ("Preparing..." is "Preparing…") and "cancelled" or "cancelling" (US spelling: "canceled"). Why: Marin Zipper, the first app to move its words (step 2 of `marin-app-shell/plans/TEXT-SCHEMA-PLAN.md`), had both, beside lines that used the other spelling.
- `docs/components.md`, "Text": a place for words holds words only; code, a line break or a required mark goes in its own element.

## 2.8.0 — 2026-12-17
- New "Wrapped slide" (`.wrapped-grid`, `.wrapped-slide`): a team's year in numbers, one idea per card. Huge numbers that size by their length, a unit ("million") on its own line, seven themes in the new Wrapped palette, each a brighter County color on the same hue with deep navy words (`primary` navy, `secondary` Sunshine, `accent` Sky, `neutral` the card, `warm` Tangerine, `earth` Lime, `coral` Coral), each with a mark color for a highlighted word and the pills. Why bright colors with navy words: white text needs a darker color, which loses the energy of a Wrapped card; navy keeps every pair at 6.8:1 or more. The palette is documented as a Wrapped-only campaign palette in `marin-digital-standards/brand/color.md`. The slide's icon is drawn large in a shape that changes from card to card, and the intro has three color stripes. Comparison slides show two numbers side by side, or one big with a badge; the summary is a set of tiles, each in its slide's theme. Sizes follow the card's width, so one card works in the grid, on a phone and in a full-screen slide show. Every word is 4.5:1 or more in light and dark. The whole card is a button that opens the slide show at that card (`.wrapped-slide__open`, named "Fullscreen: <headline>"); its focus ring uses the card's own color, because the shared blue ring vanishes on a blue card. Documented in `docs/components.md`, tested by `tests/browser_wrapped.py` (axe, 320 px, 200% text, text spacing, forced colors, nothing cut off). Why: step 1 of `marin-pulse/plans/WRAPPED-PLAN.md`; the shared card has one size and no theme colors, and this belongs in one place, not in Pulse's own CSS.
- `scripts/check-contrast.js` checks the text and mark color of all seven Wrapped themes in both themes.
- Five Lucide icons in `vendor/icons/lucide/`: `landmark`, `calendar-days`, `scroll-text`, `heart` and `circle-check`. Why: the Legislative Affairs Wrapped slides use them.

## 2.7.0 — 2026-12-17
- New `schemas/text.schema.json`: the word lists every word a person sees comes from (the App Shell's `src/text.json` and an app's `text.json`). Keys are grouped by where the words show (`page`, `tabs`, `form`, `action`, `status`, `error`, `empty`); an entry is words with named slots (`{app}`), or plural forms, with an optional note for writers. It checks the content rules it can: no period on a label, tab or button, never "view" in one, "Marin County" not "County of Marin", no emoji. A translation is a sibling file with the same keys and its own `lang` (`text.es.json`). Why: step 1 of `marin-app-shell/plans/TEXT-SCHEMA-PLAN.md`, so wording lives in one reviewed file per app and is ready for Spanish.
- New `schemas/tabs.schema.json`: an app's tab lists in `tabs.json` (each list's name and its tabs in order, by text key). The App Shell's `build-text.py` draws them.
- New `schemas/form.schema.json`, a draft: fields, labels, help lines, limits and choices by text key. It is finished with the App Shell's form renderer in step 3 of the plan.
- `scripts/check-text.py` checks the three schemas against `tests/fixtures/text`, `tabs` and `form`, and `scripts/check.sh` runs it.
- `docs/components.md`: a "Text" section (keys, slots, plurals, translations, the one no-JavaScript and loading line with an optional line under each); "Tabs" points at `tabs.json`; a "Forms" section points at the draft schema.
- `docs/components.md`, "Document set outline": on a phone the outline starts closed behind a button that names the set and the document being read (Marin Docs `doc-nav-toggle.js`). Why: on a regulation the open outline was 442px tall above the text; closed it is 78px.

## 2.6.1 — 2026-12-17
- On a phone (720px and under) a document page (`.page`, used by Marin Docs and Marin Brand) has the same space as other pages: 1rem above and at the sides (was 2.5rem and 1.5rem), 2.5rem below (was 4.5rem). Its text now lines up with the header.
- On a phone, "On this page" and the text under it (`.docs-layout`) sit 1rem apart (was 3.5rem).
- Why: step 3 of `plans/MOBILE-HEADER-PLAN.md`, a review of every app at 320, 375 and 720px.

## 2.6.0 — 2026-12-17
- On a phone (720px and under) the app header is one short row: the icon is 32px instead of 52px, the description is left out, and the Menu button sits beside the app name instead of filling a row of its own. Why: the header took 168px of a 375px-wide phone's first screen; it now takes 81px (99px with a Menu button). The description is still in the page's meta description and the MarinOS catalog.
- On a phone, a page has 1rem of space above its content (was 2rem) and 2.5rem below it (was 4.5rem), a page title is 1.5rem (was 1.75rem), and the search has 1rem under it (was 1.5rem). Why: less scrolling before the content starts.
- "On this page" (`.toc`, `.docs-toc`) starts closed where it sits above the content, with a button in its heading that opens it (`.toc__toggle`, added by App Shell 3.17.0). Why: on a Marin Docs procedure the open list was 308px tall before the text began; closed it is 86px.

## 2.5.2 — 2026-12-16
- `shared/app-shell.js` no longer has its own MarinOS menu refresh, status badge, Accessibility score loader or local-server link rewriting. The App Shell does all four, and reads MarinOS addresses from the catalog (App Shell 3.14.0). Why: these copies wrote MarinOS addresses by hand, no app loads this file, and the score loader still read an old address.
- Link context counts the page's own host, `marincounty.gov` and `localhost` as this site; the App Shell adds every MarinOS domain in the catalog.
- The schemas' `$id` is their address on GitHub. Why: the old one named a MarinOS address where Marin UI is not published.
- `docs/components.md`: a link to another app names it with `data-marin-site` (App Shell 3.15.0).

## 2.5.1 — 2026-12-15
- A series name too wide for a chart's key wraps under itself, inside the chart. Why: at 320 px with 200% text, "FY 2024-25" ran past the chart's edge, so a copied picture would cut it.
- A name under a column or line chart that reaches into the axis numbers starts below the lowest of them. Why: at 320 px with 200% text, "−$5M" touched "Salaries and Benefits".
- Chart.js is gone: the master copy (`vendor/chart.min.js`, `vendor/CHART_LICENSE.md`), the Chart.js charts in `shared/app-shell.js` and their test page and stand-in. Every app but Marin Budget draws its charts with `marincharts.js`, through the App Shell; Budget, on hold, keeps its own copy. `scripts/check.sh` runs the shell's `audit-charts.py`, which fails if a chart library comes back. Why: step 5 of `plans/NATIVE-CHARTS-PLAN.md`.
- Chart labels stay inside the chart when a reader widens letter and word spacing (WCAG 1.4.12): `marincharts.js` counts the page's spacing when it measures words, draws the chart again when the spacing changes, and gives bar names at least the width of their longest word, which cannot wrap. Why: in Marin Pulse, "Interdepartmental Charges" was cut off at the left edge with wider spacing.
- Chart words stay whole on a narrow screen with large text: a long name breaks after a hyphen ("Lagunitas-" "Forest Knolls"), the unit line under bars wraps, and the numbers under bars stay inside the chart and never touch. Why: in Marin Census, at 320 px with 200% text, the unit line ("People per household, ± 90% margin of error") and "Lagunitas-Forest Knolls" were cut off.

## 2.5.0 — 2026-12-15
- Charts are drawn by our own small file, `shared/marincharts.js`, as SVG, with no outside library. It draws lines, bars and columns, with margin of error marks and value labels, and the App Shell loads it when the first chart is shown. Why: Chart.js is 71 KB compressed, and the apps need only lines and bars.
- Each chart has a sentence under its title that says the result, and a closed "Data table" under it that sorts by any column and opens for printing (`data-table="none"` leaves it out). Code writes the sentence from the numbers on every redraw; there is no `summary` option, so no sentence is written by hand or by AI. Why: a visible sentence and table help everyone read the numbers, not only screen reader users, and a written sentence goes stale when the data changes.
- Every chart has a readout that works with a mouse, a tap and the arrow keys; Escape closes it, and the chart is one tab stop. It says where the point is ("3 of 30") and, on a line, the change from the point before ("up 4 from Nov 2").
- A chart can name its unit (`unit`, `data-unit`), shown beside the value axis.
- Names under columns never overlap: one that would touch the name before it is left out, and the readout and Data table hold them all.
- Chart series colors are `--app-chart-1` to `--app-chart-6`, all County palette colors, each 3:1 or more on a card in light and dark. Why: the old colors were not palette colors, and three were under 3:1 in light mode (orange 2.25, light blue 2.31, light gray 2.85), and dark gray was 2.29 on dark cards. `scripts/check-contrast.js` now fails a chart color that is off the palette.
- Series are named directly: at a line's end, under the first group of columns, and beside the first row of bars, with a legend when there is no room. Each line has its own dash. Why: the accessibility standard asks for direct labels, patterns or shapes, not a color legend alone, and the brand standard asks for direct labels and no texture fills.
- A chart example page, `charts.html`, shows every kind, and `tests/marincharts.test.js` tests the layout.
## 2.4.2 — 2026-12-11
- A long path or name in `code` wraps. Why: at 320 pixels wide with 200% text, a path in the App Shell's home page was wider than the screen, so the page scrolled sideways.
- The color list on this repo's home page fits a narrow screen. Why: its columns were at least 11 rem, wider than a 320-pixel screen with 200% text.

## 2.4.1 — 2026-12-11
- Captions, small notes under a field and the name of a chosen file use the brand's muted color in dark mode. Why: Pico's own gray won there, at 4.11:1 on a card, and 4.5:1 is the minimum. The accessibility scan that now runs on every app found it.
- The axe-core scans use the one copy in marin-app-shell, and no test downloads its own.

## 2.4.0 — 2026-12-10
- Tabs (`.tab-list`, `.tab-button`) are styled here, moved from the App Shell, and cover tabs that are links or steps. Why: Marin Mentions carried its own copies for those.
- The chosen tab is no longer bold. Why: bold words are wider, so the other tabs moved about 4 pixels each time one was chosen.
- The chosen tab has an outline in high contrast mode. Why: the solid background is gone there, and bold was the only sign left.

## 2.3.1 — 2026-12-10
- Remove the old Updates loader from `shared/app-shell.js` and its section in the docs. Why: no page loaded it, and Marin App Shell 3.8.0 draws Updates from merged pull requests, so the copy here described commits and had drifted.

## 2.3.0 — 2026-12-09
- The footer is the app's links on one row, then one MarinOS link on the row below. Footer links are always underlined, the open section's link is bold, and links keep their color in Windows high contrast mode. Why: the footer led with eight MarinOS links, which looked like the app's own pages, and a link shown only by color is harder to find.

## 2.2.0 — 2026-12-08
- A card may have a logo (`image`), and an icon drawn on a grid other than 24 by 24 (`icon.viewBox`). Why: the brands in Marin Brand Center are known by their logos, and one app's icon in the MarinOS directory is drawn on a 48 by 48 grid.
- A long word with a link icon, a long badge and a document page fit a 320-pixel screen with 200% text. Why: file names and web addresses in Marin Brand Center and themes in Marin Learn were wider than the screen.

## 2.1.3 — 2026-12-08
- Long words wrap in a card, on the page of a thing and in the feedback link, and the last word of a card's name wraps with its icon. Why: at 320 pixels wide with 200% text, real names ("Phytosanitary", "Transportation") were wider than the screen, so the page scrolled sideways.
- A table that scrolls in its own box no longer makes the page scroll sideways. Why: the hidden words for screen readers on its links ("external site") stuck out past the box.

## 2.1.2 — 2026-12-08
- The app's name in the header goes under its icon when there is too little room beside it. Why: at 320 pixels wide with 200% text, the status badge could be wider than the screen, so every page scrolled sideways.

## 2.1.1 — 2026-12-08
- The MarinOS banner's button wraps. Why: at 320 pixels wide with 200% text it was wider than the screen, so every page scrolled sideways.

## 2.1.0 — 2026-12-08
- Links have their own color, `--app-link`, which is 7:1 or more in light and dark. Why: Pico's stock blue, 5.1:1 and 6.8:1, won over the brand's.
- A card's name and checkbox are targets of 44 by 44 pixels.
- The Compare rules: a picked card shows a check, and says what happened on the card. Every other card message is on the card too.

## 2.0.0 — 2026-12-08
- One function, `shared/card.js`, draws every card in every app from plain data (`schemas/card.schema.json`) and decides which parts show. A card's name opens its page, and a card never opens in place. Why: each app wrote what is inside its cards, and they had drifted in parts, buttons, links and accordions.
- Add the standards for Compare and for the page of a thing. Why: pages opened from cards had no shared layout, and two rules disagreed about how a thing's facts are listed.
- Remove `.mm-card`, `.directory-card` and `.app-card--secondary`, and the record list's `data-image`; its `data-badge` is now `data-card-status`. An app moves to `marinCard` in the pull request that installs App Shell 3.0.0.

## 1.59.1 — 2026-12-08
- A home page search lists the app's own results first, as the results page does (App Shell 2.26.1). Why: a search for "health" in Marin Docs showed only Marin Pulse results.

## 1.59.0 — 2026-12-08
- Search has one layout in every app, drawn by the shell's `<marin-search>`: "Search" in `docs/components.md`, the `.app-search` styles and `schemas/search-sources.schema.json`. Results sit under the name of the app they open, every app has a results page, and a result says what it is. Why: apps had five versions of the search, only one had a results page, and Marin Census results were headed "Statistics".
- Remove the `.home-search` styles. An app keeps its copy until it installs App Shell 2.26.0, and moves to `<marin-search>` then.

## 1.58.3 — 2026-12-08
- Only the designated buttons share a toolbar: Sort, layout and the action buttons. A dropdown, checkbox, field or text goes on its own line below. Why: Marin Mentions had a dropdown among its action buttons.
- The filter column no longer adds a Reset filters button to the results when nothing matches. Why: Reset belongs only in the filter column, beside its title.

## 1.58.2 — 2026-12-07
- A results page keeps Share, Bookmark and Print when another view replaces the list. Why: with one group in the toolbar, a view that hides the toolbar or its buttons leaves the page with none.

## 1.58.1 — 2026-12-07
- The "Offline use" guidance says to wait for a weak connection once: a page opened from the saved copy gets its other files from it right away, and only its data tries the network. Why: in Marin Emergency's check on GitHub, the saved list took 20 seconds to show when every file waited, and 10 seconds after.

## 1.58.0 — 2026-12-07
- A long email address wraps instead of making a narrow screen scroll sideways; its icon no longer keeps it on one line. Why: Marin Emergency's contact pages scrolled sideways on a 320-pixel phone.
- `docs/components.md` has an "Offline use" section: a service worker that tries the network first, cache names per app, and what the page says. Why: Marin Emergency is the first app that works offline, and the next one should do it the same way.
- Vendor the Lucide icons `heart-handshake` and `store`. Why: Marin Emergency uses them for its app icon and its Vendors card.

## 1.57.0 — 2026-12-07
- On a results page, Sort and the action buttons sit together in one toolbar above the results, with no separate line of buttons at the top. A home page with a search box has no action buttons. A results list offers Sort where another order helps. Why: two rows of buttons made people look in two places, and buttons on a search home page had nothing to act on.

## 1.56.1 — 2026-12-04
- `app-shell.js` no longer sorts tables itself; the shell's `marinSortTable` does it. `app-brand.css` drops the `.steps-pager .action-button` size rule; the shell's action buttons are already 44 px square. Why: both copied what the shell does, and the two could drift.
- The demo page is on Marin App Shell 2.23.0, has a page group of action buttons below its heading, and `scripts/check.sh` runs `audit-actions.py`. Why: every page has one, and the check keeps hand-built action and sort buttons out.

## 1.56.0 — 2026-12-04
- Remove the older hand-built action pieces now that every app uses `<marin-actions>` (App Shell 2.23.0): the `.copy-button` styles (and its Updates feed look), `.doc-actions` and `.doc-action`, and in `app-shell.js` the `[data-copy-value]` Copy and `data-action="share"` handlers and their copy helpers. The Updates feed's Copy and Share come from the shell. `.doc-action-status` stays. Why: no app uses them, and keeping them let new work build buttons by hand.

## 1.55.0 — 2026-12-04
- Sort comes from the shell's new `<marin-sort>` (App Shell 2.22.0): `docs/components.md` ("Results header", "Sortable table columns") shows it in the toolbar and lists its choices, its icons, its words, the address it keeps and what it says to screen readers. Table headers sort the same way, say the new order and keep it in the address. Why: each app drew its Sort buttons by hand with inline icons, and only some kept the order in the address or said anything when it changed.
- Vendor the Lucide icons `arrow-down-a-z`, `arrow-down-z-a`, `arrow-down-wide-narrow`, `arrow-up-narrow-wide`, `calendar-arrow-down`, `calendar-arrow-up` and `list-ordered`. Why: the shell can only draw icons that are bundled here.
- `<marin-sort>` is left off the printed page, like the action buttons.
- Every action button is an icon only: the page and list groups no longer show a word beside each icon on wide screens ("Action buttons" in `docs/components.md`). Why: one look for every group, as Sort, layout and table buttons already were; each button keeps its name in `aria-label` and `title`.

## 1.54.1 — 2026-12-04
- Every tinted state meets WCAG 2.2 AAA contrast (7:1). Add `--app-tint` (the accent at 14% on the surface) and `--app-tint-soft` (8%, for hover), and use them behind every tinted state: focused and hovered menu items, the current and hovered app tab, the current topic, the current step, the Beta badge, the filter toggle and the Updates copy button on hover. `--app-accent-on-tint` is darker in light mode (7.59:1 on the tint, was 6.54:1) and lighter in dark mode (7.69:1, was 6.48:1). The Beta badge uses it (was 4.97:1 in light mode). The Alpha badge's text is darker (7.73:1, was 6.66:1) and the Live badge's is darker in light mode and lighter in dark mode (7.59:1 and 7.47:1, were 5.33:1 and 6.05:1). The filter toggle's text takes `--app-accent-on-tint` on hover (the muted text was 6.8:1). Menu items and app tabs now mix the tint with the surface instead of with transparent, so the tint is the same wherever they sit. Why: a WCAG 2.2 AAA review of the action buttons found menu items at 6.5:1.
- `scripts/check-contrast.js` holds every tinted pair to 7:1 and fails a rule that mixes its own accent tint instead of using the tokens.
- A `.menu` closes when focus leaves it (Tab past its last item, Shift+Tab before its toggle). Why: an open panel stayed over the page and could cover what got focus next (WCAG 2.4.12, Focus Not Obscured).
- Add `tests/browser_menu.py` and `tests/fixtures/menu.html` (run by `scripts/check.sh --browser` and the filter panel workflow): a menu closes when focus leaves it, and every tinted state's text is at least 7:1 as the browser draws it, in light and dark mode.

## Docs, 2026-12-04 (no version change)
- `docs/components.md` ("Action buttons") names Share's email item "Email a link to this page". Why: a link's words have to say what it does on their own (WCAG 2.4.9), and "Email" did not.

## 1.54.0 — 2026-12-04
- `docs/components.md` has one "Action buttons" section for every Copy, Download, Share, Bookmark, Print, RSS and Expand button: the order (Copy, Download, Share, Bookmark, Print, RSS, Expand), where each group goes (below the H1 of every page, above results, at the bottom of a card, above a table, chart, image or map), which actions each place shows, the words beside the icons, the spacing (44 by 44 pixels, 8 pixels apart) and the messages. The buttons come from the shell's new `<marin-actions>` component (App Shell 2.21.0). It replaces the "Copy-to-clipboard buttons", "Copy link button" and older "Action buttons" sections, and the table, chart, results, print and citation rules now name Share, Print and Expand. Why: each app put these buttons together by hand, so their order, menus and messages drifted, and many pages had none.
- Share replaces the lone Copy link button: a menu with Copy link, Email and, on a phone, the phone's own share sheet. Print is its own button, no longer the last item of the Download menu. Why: people asked to share by email, and Print was hidden in a menu about files.
- The print styles in `shared/app-brand.css` now cover every page: page margins, black on white, no action buttons, messages, section anchors or test banner, headings kept with their text, no lone lines, a link to another site shows its address, and marked search words are not marked. They came from Marin Docs' `doc-nav.css`, which keeps only its own navigation and pager. Why: every page now has a Print button, so every page has to print cleanly.
- Vendor the Lucide icons `bookmark`, `share-2`, `image` and `circle-alert`. Why: Bookmark, Share, copying an image and failure messages need them.
- `docs/app-shell.md`'s document page uses `<marin-actions>` instead of a hand-built Share menu.
- The demo page is on Marin App Shell 2.20.0 and `scripts/check.sh` runs `audit-links.py`. Why: the demo now shows link context as apps get it.

## 1.53.0 — 2026-12-03
- Link context: every link says what it does. A phone, text, email, map or feed link gets a Lucide icon before its words and hidden words for screen readers ("(phone)"). A file link gets its type icon and its type and size as visible words ("Adopted budget (PDF, 4.2 MB)"), plus its MIME `type`. A link to another site gets the `external-link` icon after its words, hidden "(external site)" and `rel="external"`, and opens in the same tab; only feeds and maps keep a new tab, and say so, with `rel="noopener noreferrer"`. MarinOS apps and marincounty.gov count as this site. `app-shell.js` adds `marinLinkContext(container)` and runs it on the page; `app-brand.css` adds `.link-context-icon` and `.link-context-nowrap`. `docs/components.md` ("Link context") has the full list and what is left alone. Why: people could not tell a link that dials a phone, downloads a 4 MB spreadsheet or leaves the site from one that opens a page.
- The Updates feed, record list and group cards, Lighthouse results and SBOM links that `app-shell.js` draws no longer set `target="_blank"`; they open in the same tab like every outside link.
- Vendor the Lucide icons `phone`, `mail`, `file-spreadsheet`, `presentation`, `file-braces`, `file-code`, `file-image`, `calendar-plus` and `external-link`. `scripts/check-link-icons.py` keeps the copies in `app-shell.js` equal to these files; `tests/browser_link_context.py` tests names, icons, tabs, wrapping, print and axe-core.
- `scripts/check.sh --browser` and the filter panel workflow run `tests/browser_steps.py`, with axe-core in the workflow. Why: the steps tests, including the app-marked ones added in 1.52.0, only ran when someone ran them by hand.

## 1.52.0 — 2026-12-03
- Steps layout: a tool app can say when a step is completed. With `data-steps-complete="app"` on the nav, a step reads "Completed" only after the app calls `marinSteps(nav).setComplete(id)` (and stops when it calls `setComplete(id, false)`); looking ahead completes nothing. A step lists the steps it needs in `data-step-needs` and holds a `.step-empty` block with the app's own message and a link to the step that gives the input; until those steps are completed the shell shows only the step's heading, that message, and Previous and Next. `marinSteps(nav)` returns `{ go, show, setComplete, isComplete }`, and the same object when called again on a started nav (it returned nothing before). The nav also dispatches `marin-step-complete`. `docs/components.md` ("Steps layout") describes it; `tests/fixtures/steps-app.html` and `tests/browser_steps.py` test it. Why: in Marin Magic and Marin Anonymizer a step needs a file, so "completed means earlier" would say Upload is done when nothing was uploaded. A nav without the attribute (Marin Spec) works as before.
- The demo page is named Marin UI and its browser tab title is "Marin UI | Marin County". Why: the shell's header check now asks every home page for that ending.

## 1.51.0 — 2026-12-02
- Add `.app-out-link`, a link to another app: the feedback link's bordered box with the destination app's icon and "{subject} on {app name}". `docs/components.md` ("Link to another app") says where it goes. Why: Marin Pulse's tabs linked out to Marin Mentions and Marin Budget with plain text links that read like part of the data.
- Add `schemas/home.schema.json`: the cards on an app's home page (id, label, address, description, Lucide icon, optional badge), in page order. `scripts/check-home.py` checks the examples in `tests/fixtures/home/` and, given a path, an app's own `home.json` (it also rejects an id or address used twice). `docs/components.md` ("Home page") says the cards come from `home.json` and the shell writes them. Why: Marin Pulse's and Marin Docs' cards were typed into each page, so their order, wording and icons could drift. Nothing changes on screen. `marin-app-shell` takes this in its next release.
- A card's `description` is at most 60 characters, ends with no period and does not say "County of Marin" ("Descriptions" in marin-digital-standards). Why: Marin Pulse's cards had grown long, with a second clause after a comma.
- `docs/components.md` ("Home page") says a search over marin-data's list takes the County's kinds and group headings from the file's `kinds` list. Why: Marin Pulse, Marin Docs and Marin OS each kept their own list of kinds, which would have dropped people, projects and events.

## Docs, 2026-12-02 (no version change)
- `docs/components.md` no longer describes a docs page's About and Updates links next to a breadcrumb in `.header-inner`; it says how a page below the home page reaches them (its own `marin-app-info`, or `app-url` on its footer), and that the app name links to `body[data-app-root]` below the home page. Why: that header was retired in 1.50.0.

## 1.50.0 — 2026-12-02
- Remove the standalone Docs header: `.site-header`, `.header-inner`, `.docs-brand-icon`, `.breadcrumb-nav` and `.breadcrumb-nav a`. Also remove `.docs-breadcrumb`, `.docs-description` and `.app-logo`, which no page used. Why: every app draws the shared header (`marin-app-header`), including Marin Pulse's and Marin Brand's generated pages, which were the last to draw the old breadcrumb header. `scripts/check.sh` and the shell's `audit-header.py` keep it from returning. Nothing changes on screen. The demo's `vendor/marinos/` is App Shell 2.16.0 and `scripts/check.sh` runs `audit-header.py`.
- `docs/app-shell.md` is rewritten around the App Shell tags (`marin-os-banner`, `marin-app-header`, `marin-app-footer`, `data-app-root`) and the document page layout, with no hand-built banner, header or footer and no breadcrumb. `docs/components.md` drops the removed classes from its list.

## Docs, 2026-12-02 (no version change)
- Remove `templates/app` and `templates/docs`, the hand-built banner, header and footer pages. Nothing read them: apps start from `marin-app-template`, and the footer audit rejects a hand-built footer. The README, `docs/app-shell.md` and the pull request checklist no longer name them.

## Docs, 2026-12-02 (no version change)
- `docs/app-shell.md` says that an app running the App Shell writes `<marin-app-footer>` (generators too) and names `audit-footer.py`, including its check of generator scripts. Why: the page showed only the standalone hand-built footer, so a reader building an app or a generator copied it.

## 1.49.0 — 2026-12-02
- Remove `.site-footer` and `.footer-inner`. The Docs shell's alternate header (`.site-header`) now has the same footer as every app: `.app-footer` with `.app-footer__inner`. `docs/app-shell.md` and `templates/docs/index.html` show it. Why: every app draws the shared footer (`marin-app-footer`), and this second, older footer was only still taught here. **Breaking for a page that still uses `.site-footer`:** change it to `.app-footer`/`.app-footer__inner`, or better, use `<marin-app-footer>` from App Shell. `marin-app-shell` takes this in its next release.

## Demo page, 2026-12-02 (no version change: the demo's shell copy is not part of the shipped bundle)
- The demo page's `vendor/marinos/` is App Shell 2.15.2 (was 2.12.0), and `scripts/check.sh` runs `audit-footer.py`. Why: the copy still drew the retired floating Feedback button and the old footer, so the demo showed what apps no longer do.

## 1.48.0 — 2026-12-02
- `.app-feedback` is a bordered box in the page flow (no `position: fixed`, no shadow, an icon beside the text), and the new `.app-footer__feedback` row holds it directly above the footer. `docs/app-shell.md` and `templates/*` show the new markup (the `message-square` icon, "Share your {app name} feedback", no `target="_blank"`). Why: the shared footer in `marin-app-shell` 2.14.0 draws the feedback link this way, and the old text-only floating button was still in the CSS, the docs and the templates. **Visible change:** a page that still uses the old fixed button markup loses its floating button; move it into the row above the footer. `marin-app-shell` takes this in its next release and drops its own override.

## 1.47.0 — 2026-12-02
- Add the Lucide `message-square` icon (ISC) to `vendor/icons/lucide/`. Why: the feedback link in the shared footer is labeled with it, and the shell can only draw icons that are bundled here. `marin-app-shell` embeds it in its next release.

## Documentation, 2026-12-02 (no version change: docs are not part of the shipped bundle)
- `docs/components.md` "Steps layout": a document set with ordered steps can use the layout as one generated page, with its pages as boxes. Why: the Engage Marin Playbook in Marin Docs moved its lifecycle onto the shared steps layout, and the rules for it (box ids, reference pages, forwarding old addresses) were not written down anywhere.

## Documentation, 2026-12-02 (no version change: docs are not part of the shipped bundle)
- `docs/components.md` "Large data: the first items in the page": keep the first items when the full list arrives. Why: Marin Mentions redrew its first card when `data.json` arrived, which made a second, much later largest paint and a live Lighthouse score of 72–74 instead of the high 90s.

## 1.46.0 — 2026-12-02
- Add the Lucide `smartphone` and `monitor` icons (ISC) to `vendor/icons/lucide/`. Why: the MarinOS Quality page's Phone and Desktop tabs are labeled with them, and the shell can only draw icons that are bundled here. `marin-app-shell` embeds them in its next release.

## Documentation, 2026-12-02 (no version change: docs are not part of the shipped bundle)
- `docs/components.md` "Large data: the first items in the page" replaces "Large data: preview first". Why: a small preview file fetched before the full file still scored 67 to 69 on PageSpeed; the first items written into the page when it is built scored 99 to 100.

## Documentation, 2026-12-02 (no version change: docs are not part of the shipped bundle)
- `docs/components.md` "Large data: preview first" and "Libraries load when they are used". Why: Marin Mentions drew its first cards only after a several-megabyte file, then, with a preview, still scored 67 because both files were requested together; and five apps loaded libraries most visitors never used.

## Documentation, 2026-12-02 (no version change: docs are not part of the shipped bundle)
- `docs/components.md` "Long lists: Show more": a list that can run past about 100 items draws a batch at a time with one button and one wording (`Show more (100 of 1,455 left)`), counts and exports every match, and writes a card's detail only when it is opened. Why: Marin Mentions drew 1,455 cards with a 75-option menu on each (168,000 elements) and could not be scored, Marin Jobs drew 28,000, and three apps had each written their own button.

## 1.45.0 — 2026-12-01
- A card title can be an `h2` and look like the `h3` it replaces, in `.docs-grid`, `.directory-grid`, `.app-card--secondary` and `.home-search__group`. `docs/components.md` says the level follows the page. Why: Lighthouse found cards with an `h3` directly under the page's h1 in Marin Docs, Pulse and Budget, and apps had no way to fix the level without changing how the card looks.
- `templates/app/index.html` hides the status line visually. Why: a visible one pushes the page down when an app writes a loading message to it.
- Open Sans no longer carries its width axis (`wdth`), which nothing used. All characters and weights 300 to 800 stay, and the file goes from 280 KB to 160 KB. The file name is unchanged. Why: it was the largest file every app loads.

## 1.44.0 — 2026-11-26
- The home page layout is shared. `.home-search` and its results (`.home-search__group`, `.results-line__*`, `.home-search__what`), `.directory-grid` (the same grid as `.docs-grid`, with no margin under a card), `.directory-card` and `.directory-card__badges` are in `shared/app-brand.css`, and `docs/components.md` "Home page" says a home page is `main.container.app-main`. `tests/fixtures/home.html` and `tests/browser_home.py` check the numbers in light and dark, wide and narrow, and with axe-core. Why: the MarinOS, Marin Docs and Marin Pulse home pages each had their own copy of the search styles, and Docs and Pulse used the document layout (`docs-main`: 40px above, 24px at the sides) where MarinOS used the app layout (32px above, 16px at the sides), so the search box and the cards jumped 8px when going from one to the other.

## Documentation, 2026-11-25 (no version change: docs are not part of the shipped bundle)
- `docs/components.md` "Steps layout": the steps panel carries `data-filter-column-exempt="steps"` so the filter-column audit does not list it. Why: the audit lists every `search-sidebar` that is not drawn from `filters.json`, and the steps list is not a filter.

## Documentation, 2026-11-26 (no version change: docs are not part of the shipped bundle)
- `docs/components.md` "Heading sizes": a page below the home page that has its own title has that title as its one h1, and its header draws the app name as plain text (`title-heading="false"`, App Shell 2.9.0). Why: every inner page of Marin Docs (guides, regulations, procedures) had two h1s, the app title and the page's own, and demoting the page title would have flattened its headings.

## 1.43.0 — 2026-11-26
- `.app-card` takes its background, border color and shadow from three custom properties, `--app-card-bg`, `--app-card-border` and `--app-card-shadow`, with the same values as before as the defaults. A card with a state (Meeting Meter's summary fades its edge while idle) sets them on itself instead of redrawing the surface. `docs/components.md` "Cards" says so, and says padding is layout, so a card that holds one main thing may be roomier on a class of its own. Why: the last five cards that redrew their own surface (Docs' SOP cards, Brand's logo cards, Learn's quiz and review panels, Meeting Meter's idle summary) could not use `.app-card` without losing a state or some padding. Nothing changes where the properties are not set.

## 1.42.0 — 2026-11-25
- Add the record card and its list to `shared/app-brand.css`: `.search-results-list` (a column, 1rem apart, no bullets), `.mm-card` and its parts (`__select`, `__body`, `__title`, `__text`, `__byline`, `__meta`, `__image`) at the three sizes the standard states: the name 1.25rem and bold, the text 1rem, the small lines 0.875rem. `docs/components.md` "Cards" says what a card is (`.app-card`, one variant, never redrawn by an app), what a reading box is, and how a record card is built. `tests/fixtures/cards.html` and `tests/browser_cards.py` check it in light and dark, narrow, and with axe-core. Why: Mentions, Budget, Pulse, Reach, Census, Jobs and Software each carried their own copy of the same rules, and the copies had drifted: Mentions and Pulse set no title size, Budget and Census set 1.25rem bold, Reach used a different title margin, the small lines were 0.9375rem where the standard says 0.875rem, and the text margin was 0.5rem or 0.25rem. Pulse's stylesheet said the rules "belong in marin-ui". The small lines are now 0.875rem and the title margin 0.25rem in every app.

## 1.41.0 — 2026-11-25
- An h1 has one of two sizes: `--app-h1-app` (the app title, 1.35 to 1.75rem) and `--app-h1-page` (a page's own title, 1.75 to 2.25rem, on `.page-title`, `.doc-title` and `.hero h1`). The landing-page `.hero h1` was up to 3.5rem and `.doc-title` was Pico's 2rem. Why: apps set h1 sizes of their own (Learn 2.25rem, Mentions 1.75rem, Budget 1.5rem, the docs landing pages 3.2rem), so the same kind of heading looked different from app to app.
- `.app-main` has 4.5rem of bottom padding, up from 3rem, the same as `.page` and `.docs-main`. Why: the last card on an app page sat too close to the footer, while the Marin Pulse pages had room.
- On screens 1024px wide or more the MarinOS menu opens as a wide panel with the apps in a horizontal grid and more spacing; narrower screens keep the vertical list.
- `.app-menu-toggle[hidden]` and `.app-nav[hidden]` stay hidden: an app with nothing in its header menu has no Menu button. Why: About and Updates leave the header (they are in every app's footer), so many apps have no tabs of their own.

## 1.40.0 — 2026-11-25
- Add the Steps layout: `nav.steps[data-steps]`, `.step`, `.step-box`, `.steps-progress`, `.steps-body` and `.steps-pager` in `shared/app-brand.css`, and the behavior in `shared/app-shell.js` (`marinSteps`, the `marin-step-change` event). One step shows at a time in the collapsible left column; each step in the list says "Completed", "Current" or "Up next" in words, with a bar on the left edge, color and weight to reinforce it; the "Step 2 of 6" line has a progress bar; "On this page" is built from the current step's boxes; any step can be opened at any time. No circles, numbers in shapes or icons. Every step ends with Previous and Next, made by the shell (a `nav` named "Previous and next step"; Next shows its words and an arrow, Previous is icon-only and named by `aria-label`; both 44 px or more, kept out rather than disabled at the ends). The page title names the step ("App: Analyze (step 2 of 6)") while the steps are shown and goes back to the original on another tab; the current heading is described by its position instead of the progress line being a live region, so a screen reader announces a step change once; Back and Forward move focus to the step heading. The up-next bar is the control-border grey (3:1 or more, no longer an advisory pair), and on a narrow screen choosing a step closes the open list. Completed means earlier than the current step, and nothing is saved. `.filter-toggle[hidden]` now stays hidden. `scripts/check-contrast.js` has the new pairs, and `tests/fixtures/steps.html` with `tests/browser_steps.py` checks it in light and dark, narrow, without JavaScript and in print. Why: the six-step flow in Marin Spec was its own code and styles, and the standard only described it in words, so the next step-by-step app would have copied it. The layout is vertical and collapsible only; a horizontal variant was left out on purpose.

## Documentation, 2026-11-25 (no version change: docs are not part of the shipped bundle)
- `docs/components.md` "Facts about a thing (definition list)": a list of facts is `dl.details` (already in `shared/app-brand.css`), flat, with no app-specific class or styles. Why: Marin Pulse's About section used its own `org-facts` list and Marin Census's Data tab its own `facts` box, so the same list looked different in each app and in Marin Docs. Both now use `details`. The same section says statistics are a table for each topic, shown the same wherever they appear.

## 1.39.0 — 2026-11-24
- In Windows forced colors, a checked checkbox or radio is drawn with the browser's own control (`appearance: auto`), so its state shows. Pico's white mark had no background to show against once forced colors replaced it, so every checked box in the filter column looked unchecked. Outside forced colors nothing changes.

## Documentation, 2026-11-24 (no version change: docs are not part of the shipped bundle)
- `docs/components.md`: a source line is the source and nothing else, with no caveat, method note or margin-of-error sentence added. Why: Marin Census added "Margins of error are at the 90% confidence level" to its source, and every app reads the same line the same way.
- `docs/components.md` "Charts (canvas)": a chart in a report or other dynamic preview is the same Chart.js card as Marin Mentions' (title, legend, described canvas, hidden table, PNG button), never a second renderer. Why: Marin Census first drew its own SVG charts, so they looked and copied differently from every other app.
- `docs/components.md` "Tab sections": Data is always the last tab. "Sortable table columns": a table has a border and each cell has one, the same on the page and in Fullscreen, in every app. A table holds one kind of thing: group rows with a table for each group (heading and caption), and sort only a column whose values are comparable.

## 1.38.0 — 2026-11-24
- Add `mark.search-hit` and `.search-snippet` to `shared/app-brand.css`: a search result can show a line of the text where the words are, with the matched words marked, and the same words are marked on the page the result opens. The mark is a tint of the accent on the surface with the normal text color, never the browser's default yellow. `scripts/check-contrast.js` checks the pair in light and dark mode. The behavior (`marinSearchSnippet`, `marinSearchHighlight`) is in the App Shell. Why: Marin Docs and the MarinOS home search each carried a copy; every app's search can now use the same one. The standard is "Search results that show where the words are" in `docs/components.md`.

## 1.37.0 — 2026-11-20
- The filter column does the matching and the counting. The file names the record field each group looks at (`"field": "themes"`, a dot path such as `"venue.name"`; a list of values counts as each value) and the fields the search reads (`search.fields`, with `search.match` of `"phrase"` or `"words"`). The column then has `matchesRecord(record, {skip})`, `filter(records, {skip})` and `updateCounts(records, {extra, skip})`: OR inside a group, AND across groups, the search, a date range on the record's date, a count beside every choice that leaves out its own group, and group totals that count each record once. A group with no `field` (a time range, a tab) stays the app's own. Why: five apps each wrote about 15 to 20 lines of the same matching and counting; one shared copy is tested once.

## Documentation, 2026-11-20 (no version change: docs are not part of the shipped bundle)
- `docs/components.md` "Filter column": filters are multi-select (checkbox groups) by default. A choice of one (`select`, `radio`) is only for choices that exclude each other, such as a time range, a year, a version or a budget book. Why: Marin Learn's Themes started as a drop-down and had to become checkboxes; a person should be able to combine themes, departments or statuses.

## 1.36.0 — 2026-11-20
- Add `schemas/filter-panel.schema.json`, `scripts/check-filters.py` and example files in `tests/fixtures/filters/`: an app lists its filter column in `filters.json` (search, then groups of checkboxes, a radio choice, a drop-down or a date range) and the shell will draw the column from it. The schema has no placeholder, no search label and no title for the column, and requires each group to have a visible name and an "All …" text. Why: the column's wording was typed into every app's page and had drifted ("All title groups", "Any status", a hidden legend in one app and a visible "Sources" in the next, a different placeholder in each). This release holds the rules; the shell renderer and the app changes follow.
- The shell draws the filter column from `filters.json`: `[data-filter-column]` in `shared/app-shell.js`, with the choices kept in the address and the events and methods listed in `docs/components.md`. Accessibility built in: search waits for a pause before announcing, Reset announces once and keeps focus, no option is ever disabled, a field tabbed into view stops below the pinned Filter title (WCAG 2.2 Focus Not Obscured), Escape closes the open panel on a narrow screen, option rows are full-width click targets of at least 24 px, and focus rings use system colors in forced-colors mode. Why: the shell, not each app, owns the words and the behavior. New `tests/browser_filter_column.py` and `tests/fixtures/filter-column.html` check it (light and dark, 320 px, forced colors, axe-core); the pinned-title and Escape checks were each confirmed by breaking the code on purpose.
- The filter column schema and renderer also cover what Marin Mentions and Marin Budget need: `nested-checkbox` (groups inside groups from a data file), an always-showing `checkbox` list with defaults, a `select` with a default instead of an "All" choice, hidden choices the app sets with `setValue`. Why: Mentions' monitors and sources are two levels deep and its Time choice has no "All"; Budget's Show and Years are open lists with defaults.
- Filter column: `setResults(count)` and `[data-filter-results]` (the column says "N results." once, "No results." with a Reset filters button at 0, and "Filters reset. N results." after Reset); a load failure shows "Could not load the filters." with Retry as an alert; a date range that ends before it starts is not applied and shows an alert with `aria-invalid` and `aria-describedby`. Why: each app had to write and remember its own result count, empty state and error text, and a failed file left an empty column with only a console error. Forced-colors borders and strokes are now tested too. Each of these was confirmed by breaking the code on purpose.
- Filter column, from migrating Marin Learn: a `[data-filter-column]` added to the page later is drawn as it arrives (once), and `options.order: "data"` keeps the choices in the data file's order. Why: Learn draws its catalog from a template when the address changes, and its Theme list has an order that is not A to Z.
- A filter group inside another (`.mm-facet-group .mm-facet-group`) is indented 0.75rem. Why: with Place and its Districts at the same left edge, a group read as a sibling of the facet that holds it.
- Filter column, from migrating Marin Mentions: `search` is optional; `"address": false`; `"separator": ","` so links with `monitors=a,b` still work; `options: {"app": true}` also for nested groups; choices with a shorter `path` sit directly in the group where it ends; `setGroupCounts` and `setDisabled`. Why: Mentions has a second filter panel with no search that must not touch the address, shared links that join choices with commas, facets with one group and facets with two, group totals beside group names, and a Time choice that does not apply while a report is open.
- `options: {"app": true}` in the filter column schema and `setOptions(groupId, [{value, label, count?}])` on the column: for a group whose choices the app fetches or works out itself. What is chosen is kept; a chosen value that is not among the new choices is dropped. Why: Marin Jobs builds its pay bands and title groups from a live feed, so there is no file to point `from` at.
- `options.parentField` in the filter column schema: a choice whose parent field names another choice is listed under it, indented (`.search-facet-children`), as a separate checkbox. Why: Marin Mentions lists a division under its department. A loop of parents is listed flat instead of lost; the checker also confirms the field exists in the data.
- Filter option rows (`.search-facet-list label`) are now as wide as the column, and radio buttons in a group are sized like checkboxes. Why: only the words were clickable, not the row.
- `docs/components.md` "Filter column": no placeholders, every group shows its name, nothing chosen reads "All" and the plural noun, and sort sits above the results, not in the column.

## 1.35.1 — 2026-11-17
- The pinned Filter title and Reset button in the scrolling filter column sit on the page background and no longer let a checkbox show above them. Why: with Marin Mentions' real list, a checkbox peeked out above the title and the title sat in a slightly whiter box than the page.

## 1.35.0 — 2026-11-17
- The filter button is named "Filter" ("Filter, 3 active"), not "Filters", the same word as the panel title. Why: the panel title, the button and the panel's landmark name should all say the same thing. A button can still set its own name with `data-filter-label`.
- The filter column (`.search-side`) scrolls on its own on a wide screen: at most as tall as the window, with the Filter title and Reset button pinned at the top. Why: a long panel (Monitors and Sources in Marin Mentions) could only be scrolled by scrolling the whole page. Narrow screens are unchanged.
- Filter groups: 0.6rem between checkbox rows (was 0.45rem), 0.5rem above and below a group's name (was 0.25rem), 0.75rem under an open group's list, and a visible focus ring on a group's name. Why: the rows inside collapsed groups looked jammed together.
- Add `.app-test-banner` to `shared/app-brand.css` and a "Test banner" section to `docs/components.md`: one yellow banner under the header navigation for an app or section that is a design test with unreviewed data, switched on by `project.test` or `project.test_sections` in `marin.yml`. Why: Marin Docs' Budget section shows figures that have not been fully reviewed and needs one standard way to say so.

## 1.34.0 — 2026-11-03
- `[data-record-list]` takes `data-link-template`: each card's link built from the record's fields (`https://…/?engagement={id}`). Why: a Marin Docs Reach card opens that engagement's details in Marin Reach.
- Add the Dashboard section styles (`.org-dashboard`, `.org-dash`, `.org-dash__list`, `.org-dash__more`): one section per row, each set apart by a bottom border. Why: they were in Marin Docs' own stylesheet; a page's styles come from here.
- `[data-chart]` drawn from records takes `data-hide-empty`: with nothing to draw the chart is hidden instead of saying so. Why: a Marin Docs Dashboard shows an app's first chart above its list, and the list already says when it is empty.
- `[data-record-list]`, `[data-key-numbers]` and `[data-chart]`: `data-src` may name several files separated by spaces, with `data-unique` naming the field that makes a record the same record in more than one file. Why: a Marin Docs agency page shows the mentions of the agency and of its divisions together, as Marin Mentions does.
- `[data-record-list]` takes `data-empty-text`, said instead of "No … found." when a filter leaves nothing to draw. Why: a Marin Docs organization whose only mentions are social posts shows none, and should say why.
- Add `.docs-grid--3` (a three-column card grid, one column on a narrow screen) and `data-columns` (2 or 3) for `[data-record-list]`. Why: a short list of cards on a Marin Docs Dashboard fills its rows. `docs/components.md` also says short card lists show whole rows and carry no ancillary text such as "25 more."
- `[data-record-list]`, `[data-key-numbers]` and `[data-chart]` take `data-exclude` (`field=value`): records whose field equals the value are left out before anything is drawn or counted. Why: Marin Docs leaves social posts out of the Mentions it shows for a County organization.
- Add `.app-card--secondary` to `shared/app-brand.css`: the same card, quieter, with a smaller icon, title and description. Why: Marin Learn's Help cards and Marin Docs' organization and service area lists already used it, each from its own stylesheet; it is now defined once here. See "Cards" in `docs/components.md`.
- `[data-chart]` also draws amounts the page already holds: `data-inline` names a JSON block in the page, `data-kind="columns"` or `"bars"` draws vertical columns or horizontal bars from zero, `data-stacked` stacks the series, and the block's `format` (`currency` or `number`) sets the axis, tooltips and text summary. Series are named in a legend and use colors that stay apart for people who see color differently. Why: Marin Docs shows the County budget as charts beside the tables, from the same figures, with nothing to fetch. See "Charts" in `docs/components.md`.
- `[data-record-list]` takes `data-timeframe` (the date field): its status line says how far back the records go, for example "Showing 3 of 50 mentions (last week)." Why: Marin Docs shows the latest mentions, and a count alone does not say how old they are.
- `[data-chart]` with `data-inline` also draws `data-kind="pie"`: the first series as shares of a whole, with each slice and its share in the legend, and the amount and percentage in the tooltip. Why: Marin Docs shows a service area's spending as the share each department takes.
- `[data-record-list]` takes `data-group` (with `data-group-link`, `data-group-date`, `data-group-noun`): one card for each value of a field, with its count and the dates it spans, linking to a filtered page. Why: Marin Docs shows the campaigns an agency runs in Marin Reach, each linking to Reach filtered to that campaign.
- `[data-record-list]` no longer prints a plain count under its heading ("7 engagements."). The status line shows only what a person cannot see: "Showing 24 of 50 mentions" when the list is cut off, and the timeframe when `data-timeframe` is set. Why: the cards are there to count.

- Add three components that show another app's published data the way that app shows it: `[data-record-list]` (result cards: badge, linked heading, date and source line, optional description and picture), `[data-key-numbers]` (stat cards, from a service's totals or counted from the records) and `[data-chart]` (line and bar chart cards drawn with Chart.js from the page's own copy). See "Record list", "Key numbers" and "Charts" in `docs/components.md`. Why: Marin Docs pages for County organizations show an app's records and statistics in tabs, without a copy of that app's code or an embedded page. Fields are attributes, so any app's records can use them. They load when first visible, fetch a file shared by several of them once, set values as text (only http and https addresses become links or pictures), and say plainly when nothing matched, a service withheld small counts or the source could not be read. Tested by `tests/browser_record_list.py`. Also sub-tabs (`[data-subtabs]`, `[data-subtab]`): a tab section can hold panels switched by the hash, so an app's tab can have Home and Stats. Tab sections now open when the hash names an element inside one, as the shell already did.

## 1.33.1 — 2026-11-02

- Add the Lucide `route` icon (ISC) to `vendor/icons/lucide/`. It is the app icon for Marin Spec, which uses one icon in its header, its favicon and its `marin-os` catalog entry.

## 1.33.0 — 2026-11-02

- The solid button (the main action of a screen, `.primary`, a form's submit button, and the Next and Previous buttons of a step flow) is now Marin Blue (`#0777cf`) with white text in light mode, and the accent `#8fcaff` with dark text in dark mode. It was Pico's stock blue (`#0172ad`), which is not a brand color. Why: `--pico-primary` was already set to Marin Blue, but Pico's `:root:not([data-theme=dark])` rule outranks a plain `:root` rule and sets the button fill through `--pico-primary-background`, which this bundle never overrode. New tokens `--app-primary-bg`, `--app-primary-bg-hover` and `--app-on-primary` carry the three colors, and `scripts/check-contrast.js` now checks them in both themes (4.62:1 and 6.63:1 in light, 10.62:1 and 12.99:1 in dark). Link and text colors are unchanged.

## 1.32.1 — 2026-10-29

- Documentation only. The "Share button" section of `docs/components.md` is now "Copy link button": the button that copies the page address is named Copy link and uses the `link` icon, never a share icon or the word "Share". No CSS or script changes.

## 1.32.0 — 2026-10-29

- `shared/app-shell.js` copies through the browser's copy event, the same as Marin App Shell 1.21.0's `marinCopyRich`, instead of copying a hidden, rendered element. Why: the old method put the page's fonts, sizes and bold weights on the clipboard as inline styles, and a CMS turned a copied bold heading into `<strong>`. The Copy and Share buttons (`data-copy-value`, `data-copy-html`, `data-action="share"`) keep working the same and now fall back to the plain-text copy when the rich copy fails.

## 1.31.1 — 2026-10-28

- Documentation only. Add a Copy, download, file reading and upload section to `docs/components.md` that points to where the helpers are defined (Marin App Shell 1.21.0) and states the rules: rich copy puts only clean HTML on the clipboard, a CSV download starts with a byte-order mark, files that are not UTF-8 are read as Windows-1252, and Copy and Download menus list Text, HTML, then Markdown. No CSS or script changes.

## 1.31.0 — 2026-10-28

- The "On this page" list (`.toc`) is now a bordered box with a ruled heading and a stacked list of links in the normal text color, the same as the Marin Learn notes reader. The current section is bold, and pointing at a link gives it a soft background. It was a plain list with a line down its left side. At narrow widths it still moves above the content.
- The page content (`.content`) is now a plain bordered box with no shadow. Pico gave it a soft shadow.

## 1.30.0 — 2026-10-27

- The filter column's fields and filter groups are now part of this bundle: `.search-input-field` (with a rounded-rectangle search box instead of Pico's pill), `.search-facet-group`, `.search-facet-list` (0.45rem between rows, 24 px checkboxes), `.search-facet-count` and `.mm-facet-group` (a collapsed group that opens to its checkboxes). New "Filter column" section in `docs/components.md` gives the order, wording and spacing. Why: `marin-mentions` and `marin-docs` each kept a copy "in step by eye", and the copies had drifted: the catalog page in `marin-docs` had a different search placeholder that was cut off, an open list of 40 departments, wider row spacing, and a "Custodian department" title. One owner means every filter column looks the same. Apps can delete their own copies of these rules once they install a shell release that carries this version.

## 1.29.2 — 2026-10-23

- `scripts/check-contrast.js` now covers the colors of the new button kinds in `marin-app-shell`: the chosen tab, accent text when pointed at on the page, a pressed chip or button, a grouped button's hover tint, and danger text on the page. The border of quiet buttons and chips is listed as advisory, since the icon or text names the control. Why: the checklist asks for a pair whenever a component puts one token color on another. Writing the pairs found that plain `--app-accent` text on its 14% tint is 3.8:1 in light mode and on its 8% hover tint is 4.2:1; those states must use `--app-accent-on-tint` (the shell now does, in 1.18.0).

## 1.29.1 — 2026-10-23

- The narrow-screen "Menu" button (`.app-menu-toggle`) is now a quiet button: no fill, a visible border, and an accent border and text when pointed at, focused or open. It was Pico's solid secondary button, which no other button in the MarinOS apps uses any more, and the template's markup no longer needs the `secondary` class. Why: only a button that submits a form is solid; every other button is quiet (`marin-digital-standards/product-design/interaction-design.md`).

## 1.29.0 — 2026-10-22

- Add 35 Lucide icons to `vendor/icons/lucide/`: arrow-down, arrow-left, arrow-right, arrow-up, chevron-left, chevron-right, chevrons-left, chevrons-right, clock, compass, download, ellipsis, eye, eye-off, folder-open, funnel, grip-vertical, map-pin, maximize, minimize, pencil, plus, printer, redo-2, refresh-cw, rotate-ccw, rss, settings, share, signpost, sticky-note, trash, undo-2, upload, x. Why: secondary buttons across the MarinOS apps are icon-only, and every app was pasting its own copy of these shapes. `marin-app-shell` embeds them from here so an app can write `data-icon="download"` and get the same drawing everywhere. Each file is the stock Lucide SVG with only its shapes kept, in the format of the files already here.

## 1.28.2 — 2026-10-22

- Documentation only. Add an Action buttons section to `docs/components.md` that points to where the secondary buttons, button groups and spaced groups are defined (Marin App Shell 1.15.0 and 1.16.0), and note that the shell now puts the filter button beside the tab row on narrow screens. Why: the buttons moved out of this bundle's description of its own look, and readers of this page would not otherwise know where they are.

## 1.28.1 — 2026-10-22

- Add the Lucide `panel-left-open` and `panel-right-open` icons to `vendor/icons/lucide/`. They are the two icons the filter panel toggle (1.28.0) draws. `marin-app-shell` embeds its icons from these vendored files rather than hand-drawing geometry in script, so the shell needs them here before it can ship the toggle. The bundle's CSS and script are unchanged.

## 1.28.0 — 2026-10-22

- New collapsible filter panel, so a filter column beside a list of results can be hidden at any width with no per-page JavaScript. A `button.filter-toggle[data-filter-toggle]` at the top of the column controls the panel named by `aria-controls`: `app-shell.js` draws the Lucide `panel-right-open` / `panel-left-open` icon, sets `aria-expanded`, `data-open` and `data-filters`, starts open on wide screens and closed up to 850 px, remembers a wide-screen choice per app in `localStorage`, names the button "Filters" plus ", N active" from `data-filter-active`, and fires a `marin-filters-change` event so an app can resize anything sized by the results. `shared/app-brand.css` owns the layout shell (`.search-layout`, `.search-side`, `.search-sidebar`, `.search-results`) and the button's look, which matches the card icon buttons. Why: `marin-reach` and `marin-mentions` each carried their own copy of this CSS and script (kept in step "by eye"), including two bugs found in the copies: an SVG icon swapped through the `hidden` property never changes, and a bare SVG draws as a filled black square. One owner means one fix. Requirement: `marin-digital-standards/product-design/responsive-design.md`. Documented in `docs/components.md`.
- `scripts/check-contrast.js` checks the toggle's icon on its hover tint.
- New `tests/browser_filter_panel.py` with a fixture page (`tests/fixtures/filter-panel.html`), run in CI by `.github/workflows/check-filter-panel.yml`: icons and their swap, state attributes, Enter and Space, the hidden panel leaving the tab order, the active count in the name, the saved choice per app and toggle, the narrow-screen default, the change event, supplied icons, blocked storage, and light and dark. It fails if the icon swap uses the `hidden` property, if the SVG loses its stroke styling, or if storage errors are not caught (each checked by breaking the code on purpose). Tests are not part of the shipped bundle, so this does not change the version.

## 1.27.0 — 2026-10-15

- The "On this page" list can set where the reading line sits with `data-on-this-page-line` (pixels from the top of the window). By default the line is still about a quarter of the way down, which marks the wrong section on a page made of short sections: with a section at the top of the window, a short section just below it was marked instead. Marin Learn's Notes pages use a line of 140 pixels. Pages that do not set it behave as before. No CSS or color changes.

## 1.26.0 — 2026-10-15

- The "On this page" table of contents (`.docs-toc` / `.toc`) now works for more than one list on a page, and for a list added after the page loads. `shared/app-shell.js` exposes `window.marinOnThisPage(nav)` for apps that build their sections with JavaScript; Marin Learn's Notes pages did and had to carry their own copy of this code. The last section is now current when the reader reaches the bottom of the page, even if it is too short to scroll up to the usual line, so a short final section such as "Sources" is not skipped. The pattern is now written up in `docs/components.md`. No CSS or color changes.

## 1.25.0 — 2026-10-14

- The MarinOS banner (the bar at the top of every app) now has the same background and text colors as the footer, in light and dark mode: a surface-colored bar with muted text and a line under it, instead of solid black with white text. The "MarinOS" menu button takes the bar's text color and turns accent blue with an underline on hover, like the footer links.

## 1.24.0 — 2026-10-13

- The Alpha status badge in dark mode now uses the County-approved black text on a solid gold background (about 11:1) instead of gold text on a gold-tinted dark surface. Marin App Shell had been carrying this as its own override since 1.2.2; adopting it here lets the shell drop that override when it refreshes its Marin UI baseline. Light mode is unchanged.
- Fix the dark-mode Alpha and Beta badge overrides, which never took effect: they sat earlier in the file than the base `.app-status` rules with the same specificity, so light mode's colors were used in dark mode. They now sit after the base rules. The Beta badge in dark mode now uses the lighter blue `--app-accent` text the contrast check already assumed (6.5:1) instead of light mode's darkened blue.
- `scripts/check-contrast.js` can now take a different background per theme, and checks the Alpha badge pair that way.

## 1.23.0 — 2026-10-13

- Form control borders now reach 3:1 contrast. Text inputs, date inputs, selects, checkboxes and radio buttons had a border of about 1.4:1 in light mode (Pico's default `#cfd5e2`) and 1.2 to 2.7:1 in dark mode, below the 3:1 WCAG 1.4.11 asks for the edge of a control. A new `--app-control-border` token (`#737d8c` light, `#7a8896` dark, 4.1:1 and up on every surface) now feeds `--pico-form-element-border-color` in both themes. `--app-border` stays the light divider for cards and tables.
- `scripts/check-contrast.js` checks the control border against the page, soft page and card in both themes.

## 1.22.0 — 2026-10-06

- `shared/app-shell.js` gives every `[role="tablist"]` the ARIA tabs keyboard pattern with no per-page JavaScript: one tab in the Tab order at a time (the selected one, or the first), Left/Right (Up/Down for `aria-orientation="vertical"`) with wrap, Home/End, and selection on focus. An app that handles those keys itself calls `preventDefault()` and the shared handler stands down.
- Lighten `--app-bg-soft` (the page background behind cards) from `#f6f7f8` to `#fdfdfe` in light mode. Accent-blue links directly on the page background, outside a card, were 4.30:1, short of AA's 4.5:1; they are now 4.54:1. Cards stay distinct from the page through their border. Dark mode is unchanged.
- New `scripts/check-contrast.js`: checks the real color-token pairs (text, links, tints, status badges, focus ring, score ring) in both light and dark mode and exits non-zero on a miss. Run it against `shared/app-brand.css` or any bundle with the same tokens. Runs in CI (`.github/workflows/check-contrast.yml`).

- Fix low-contrast accent text on accent-tinted backgrounds: the current header-nav link (`.app-nav a[aria-current="page"]` / hover), hovered or focused menu items (`.menu-panel`), the hovered Updates "Copy" button, and the current `.topic-filters` link used raw `--app-accent` on a 8-14% tint of itself, only ~3.6-4.2:1 in light mode (AA needs 4.5:1; a Lighthouse color-contrast failure). They now use the new `--app-accent-on-tint` token: a darker blue in light mode (~6.2-6.6:1) and the unchanged accent in dark mode (~7.3:1).

## 1.21.0 — 2026-10-05

- Add the `.app-score` accessibility score gauge (with `.app-score--large`): a ring whose arc is the Lighthouse accessibility score, the number inside, and the band word beside it. Bands match Lighthouse's own: good 90-100, needs improvement 50-89, poor 0-49. New `--app-score-good` / `--app-score-needs-improvement` / `--app-score-poor` tokens with dark-mode values, all at 4.5:1 or better on the card surface in both themes, and forced-colors support. Color is never the only signal: the number and band word are always printed.
- `shared/app-shell.js` exposes `window.marinScoreGauge(score, { large })` to build the gauge, and the `[data-accessibility-scores]` loader now uses it for an app's own score instead of plain text, with a "Lighthouse results" link to PageSpeed Insights' own report for the tested address.

## 1.20.0 — 2026-10-05

- `shared/app-shell.js` gains a `[data-accessibility-scores]` section loader: it reads MarinOS's shared Google Lighthouse results (`data/lighthouse.json`, keyed by catalog id) the first time the section becomes visible and shows that app's score and test date in `[data-accessibility-content]`, with progress in `[data-accessibility-status]`. The app is found by `data-accessibility-app-id` on the section or `<body data-app-id>`.
- A failed scan is never shown as a low score: the last successful result stays visible with its date, an old result is marked out of date, and an app with no score says so.

## 1.19.0 — 2026-10-02

- Add three new `.app-status[data-status="..."]` variants — `alpha`, `beta`, `live` — for MarinOS's new app-maturity status (see `marin-os`'s `#status` page). Unlike the existing variants (hardcoded hex, light-mode only), these are built from this bundle's own `--app-warning`/`--app-accent`/`--app-success` tokens, so they're the first `.app-status` set that actually adapts to dark mode. Contrast was checked numerically (WCAG relative-luminance formula) against the real token values in both themes, not eyeballed: raw `--app-warning`/`--app-accent` at the chosen background tint land at 4.3:1/3.8:1 in light mode, short of AA's 4.5:1, so `alpha`/`beta` darken their light-mode text procedurally (`color-mix(... black)`) to 6.7:1/5.0:1; both revert to the raw token in dark mode (`shared/app-brand.css`'s dark `@media` block), where the token's own dark-mode value already clears AA (5.3:1/6.5:1) as plain text color. `live`'s `--app-success` token needed no adjustment or override in either theme (5.3:1 light, 6.1:1 dark).
- `shared/app-shell.js`'s MarinOS banner dropdown (every consumer's "MarinOS" menu) now shows each app's status badge next to its name, reusing the same `.app-status` component — it previously rendered icon + name only. App name gets its own `.marinos-menu__name` (flex: 1, ellipsis-truncates instead of wrapping/pushing the badge around) so the badge (`.marinos-menu__status`, `margin-left: auto`) sits flush right consistently regardless of name length. Only covers consumers still on this bundle's own `shared/app-shell.js` — apps that have moved to the separate `marin-app-shell` web-component system (`vendor/marinos/marinos.js`, tracked via `marin.yml`'s `platform.shell`, not `platform.marin-ui`) need the equivalent change made in that project instead; this repo has no visibility into or control over that one.
- Each app's own `.app-title` (its name in its own header) now also gets its own status badge, not just the banner dropdown — `renderOwnStatusBadge()` reuses the exact same catalog fetch the menu already does (no second request), finds the current page's own entry by URL, and appends `.app-status.app-title__status` after the name. Idempotent against the existing stale-while-revalidate re-render (removes its own previous badge before adding the current one, so it can't stack duplicates). An app not listed in `catalog.json` (MarinOS itself — it doesn't list itself) gets no badge from this mechanism; that one-off case is handled with a plain hardcoded badge in that app's own `index.html` instead, same as its Security table already hardcodes a synthetic self-entry.
- The banner toggle's own `MarinOS<sup>ALPHA</sup>` — a hardcoded, static label describing the MarinOS banner/menu system itself, unrelated to any one app's catalog status — is now `MarinOS <span class="app-status marinos-banner__status" data-status="alpha">Alpha</span>`, the same badge component everything else uses, instead of one-off `<sup>` text. Consumers need their own `index.html` markup updated to match (this bundle has no templating to push that through automatically); `.marinos-banner sup`'s CSS is left in place in case any consumer hasn't updated its markup yet.
- Fix `renderOwnStatusBadge()` never being able to find "self" when testing locally: it compared the current page's full URL against each catalog entry's real production URL, which can't match on `localhost` (or any non-production origin) even after deploying for real — confirmed directly, this made the previous entry's whole feature untestable outside of mocking the fetch. Now prefers `<body data-app-id="...">` (matching `catalog.json`'s own `id` field) when present, falling back to the URL comparison otherwise. Consumers should add `data-app-id` to their own `<body>` tag to get a locally-verifiable badge; this bundle can't add that to every consumer's markup itself.
- Local QA convenience: `CATALOG_URL` now resolves to `http://localhost:8935/catalog.json` whenever the page itself is running on `localhost`/`127.0.0.1`, falling back to the real production URL everywhere else — so local edits to `catalog.json` (or to this file) can actually be seen locally before deploying, instead of every status-badge feature only ever reflecting whatever's already live in production. Requires a local `marin-os` checkout served with CORS enabled (`Access-Control-Allow-Origin: *`) on port 8935, since a plain `python3 -m http.server` doesn't send that header and the cross-port fetch gets blocked without it.
- `renderOwnStatusBadge()`'s badge is now a real link (`<a>`, not `<span>`) to MarinOS's `#status` section, where Alpha/Beta/Live are explained — consistent with the ask that a status badge should be able to answer "what does this mean?" on click, not just display text. `.app-status`/`.app-badge` gained an explicit `text-decoration: none` so this (and any future link use) doesn't pick up a stray underline on top of the pill styling.
- `.app-title-row` (the app name/icon/subtitle block in each app's own header) is no longer one single link wrapping everything — only the app name itself links now (to `./`), so the icon and subtitle aren't awkwardly clickable too, and the status badge next to the name can be its own separate link to a different destination (`#status`) without the invalid-HTML problem of nesting a link inside a link. New `.app-title__link` class keeps that name-link looking like plain heading text (inherits color, no underline until hover/focus) the same way `a.app-title-row` used to for the whole row — a bare `.app-title a` rule was considered and rejected, since its higher specificity would've also overridden `.app-title__status`'s own badge color. Consumers' own `index.html` markup needs updating to match (plain `<div class="app-title-row">` instead of `<a href="./" class="app-title-row">`, with the name wrapped in `<a class="app-title__link" href="./">`); this bundle has no templating to push that through automatically.
- The local-dev URL swap (above) now covers links, not just the catalog fetch — `isLocalDev`/`MARINOS_HOMEPAGE_URL` moved to the top of the file (file-wide, not just inside the menu-fetch block) and `renderOwnStatusBadge()`'s badge href now reads from `MARINOS_HOMEPAGE_URL` instead of a second hardcoded production string. A new, unconditional pass also rewrites any static `<a href="https://marincountygov.github.io/marin-os/">` on the page (the footer's "MarinOS"/"Status" links, hardcoded per consumer) to the local URL when testing locally — confirmed directly, without this the footer and badge still pointed at production even while every other local-QA piece worked, since neither is driven by the catalog fetch those pieces share.
- Status links (the own-badge link above, and the footer's "Status" link in every consumer) point at MarinOS's `#status` section, not its bare homepage — the bare-homepage destination was tried in between and didn't stick. The local-dev rewrite pass above is now a prefix match (`a[href^="https://.../marin-os/"]`, replacing only that matched prefix) instead of an exact-string match, so it correctly rewrites both the footer's bare "MarinOS" link and its `#status`-suffixed "Status" link to their local equivalents without needing a separate rule for each.

## 1.18.2 — 2026-09-30

- Restore the `.app-footer__local`/`.app-footer__app-name`/`.app-footer__nav`/`.app-footer__platform` rules (plus their `max-width: 720px` mobile overrides) that `marin-app-template` 1.2.1 introduced for the expanded footer (app name + About/Security/Accessibility/Updates on one line). That template's CHANGELOG said these were added to `shared/app-brand.css`, but they were only ever added to the template's own vendored copy, never brought into this repo — so `shared/app-brand.css` still had the old single-link footer rules (including a `font-weight: 600` on the whole footer, not just the MarinOS platform link). Consumers that vendored the bundle before the template existed, or resynced from here since, got a footer that fell back to unstyled block stacking with everything bold. Caught via `marincountygov/marin-brand`, whose footer regressed to exactly that the moment it synced this bundle's (until now, wrong) copy.

## 1.18.1 — 2026-09-30

- Fix `--docs-max-width` (1180px) not matching `--app-max-width` (1280px): the MarinOS banner (`.marinos-banner__inner`) always uses `--app-max-width`, but every docs-shell container (`.header-inner`/`.footer-inner`, `.page`, `.docs-main`) used the narrower `--docs-max-width`, so on any docs-shell page (breadcrumb-only header, not the full app-header) the black banner's left edge never lined up with the breadcrumb/content below it — visible on brand sub-pages (marincountygov/brand) and any SOP/guide/search page in marin-docs. `--docs-max-width` now reads `var(--app-max-width)` directly so the two stay identical by definition instead of two numbers someone has to remember to keep in sync.

## 1.18.0 — 2026-09-26

- Add a Security section renderer to `shared/app-shell.js`. Any `[data-security-json="path"]` section lazy-loads that same-origin `security.json` the first time it becomes visible and renders only its `publicSecurity` block (profile, last-reviewed date, controls, data declarations) — never the full document. A 404 shows "No security information has been published for this application yet" instead of an error, and all values are HTML-escaped. Documented in `docs/components.md` under "Security page."
- The `internal` profile is labelled "For County staff" in the renderer's fallback label map.
- These changes shipped in 1.17.4's files without a version bump, so consumers' recorded `BRAND_VERSION` understated what they actually contained. This release brings the recorded version in line with the shipped files; consumers only need `BRAND_VERSION` and `marin.yml`'s `platform.marin-ui` updated.
- Sync note: `scripts/sync-consumer.sh` also overwrites `vendor/pico.min.css`, and `marin-anonymizer` deliberately ships a custom, pruned one — for that consumer copy only `BRAND_VERSION`, `shared/app-brand.css`, and `shared/app-shell.js`.

## 1.17.4 — 2026-09-25

- Fix the Updates feature's per-entry Copy button rendering as a bare text link in some consumer apps (reported on marin-magic's live site): the scoped fix that restyled it into a real button (padding, border, background) had only ever been added to marin-mentions' own local stylesheet, not the shared bundle, so every other consumer never got it. Moved the fix into `shared/app-brand.css` itself, scoped to `#updates .copy-button` (so every other, genuinely icon-only use of `.copy-button` elsewhere on a page is unaffected), and removed marin-mentions' now-redundant local copy. Rebuilt it to use only this bundle's own `--app-*`/`--pico-border-radius` tokens rather than a consumer's Pico theme variables (`--pico-secondary-*`) — those aren't defined in every consumer's vendored base stylesheet (marin-anonymizer's is a pruned custom stylesheet, not real Pico), so the old marin-mentions-only version would have rendered unstyled there too even if copied over as-is.
- Also: `shared/app-brand.css` had drifted out of this session's sync routine — only `shared/app-shell.js` was being kept in sync across the 7 consumer apps, even though `app-brand.css` changes (like this one) need the same treatment. Re-synced `app-brand.css` to all 7 consumers as part of this fix; both shared files should be synced together going forward whenever either changes.

## 1.17.3 — 2026-09-25

- The Updates feature's per-entry Copy button now copies rich formatting (bold title, date on its own line, then the bullet list) instead of flat plain text — matching how this project's own news-item copy already formats a paste into email/docs. Added a new generic `[data-copy-html]` opt-in to the shared copy-to-clipboard handler (falls back to the existing plain-text `[data-copy-value]` copy if the rich copy fails), so any consumer app can opt a copy button into rich formatting the same way.
- Each Updates entry's copied text/HTML (Copy button — not the rendered card) now leads with its app name (from `[data-app-name]`) in bold with a ✨ in front ("✨ **App Name updates**"), a blank line, then the update itself, ending with a bold "👉 **Visit App Name**" link to that app's own site (`https://marincountygov.github.io/<repo>/`) — so an entry copied or shared on its own still says which app it's about, without adding anything to the page itself.
- Fix the Visit-app-site link (and the app-name kicker) not actually reaching the clipboard on a plain-text paste: the rich copy used `execCommand("copy")` against a real DOM selection, and browsers derive that plain-text flavor themselves from the selection's visible text — a link's `href` is dropped, keeping only its label. Copy-to-clipboard buttons with `[data-copy-html]` now use the async Clipboard API (`navigator.clipboard.write` with a `ClipboardItem`) to write the exact `text/plain` and `text/html` content asked for, falling back to the old `execCommand` technique and then plain `writeText` only for browsers without that support.
- Fix an extra blank line between the bullet list and the Visit-app-site link in the copied rich HTML: a `<br>` was added unconditionally before that link, doubling up with `<ul>`'s own block spacing when a bullet list was present. The `<br>` is now only added when there's no bullet list to provide that break itself.
- The copied kicker line now reads "✨ **App Name updates — _Sep 25, 2026_**" (sparkle emoji, "App Name updates" in bold, the date bold *and* italic — nested the same way this project's own news-digest header nests its date inside its bold wrapper) and the copy no longer repeats the per-title date line right under the title, since the kicker already carries the date. The rendered card itself is unchanged — it still shows its own date under the title, as before.

## 1.17.2 — 2026-09-25

- Fix the Updates feature's commit-body rendering: it treated every raw line of a commit body as its own bullet, but this project's own commit convention is hard-wrapped prose paragraphs, not markdown bullet lists — a wrapped sentence was rendering as several unrelated-looking `<li>` fragments, split at arbitrary ~72-character wrap points instead of real sentence boundaries. Every body now renders as a `<ul>` with one `<li>` per actual point: for a genuine bullet list (`-`/`*`-prefixed lines), that's each bullet, with a non-prefixed line right after one correctly merged back in as that bullet's own wrapped continuation rather than treated as a new item; for prose, the wrapped lines are reflowed into one block first, then split into real sentences (a regex that keeps abbreviations, decimals/version numbers, and dotted names like "Node.js" intact, verified directly against this project's own actual commit text).
- Fix the Copy button's copied text to include the date (was title + body only, no date).
- Fix `escapeHtml()`: it didn't escape `"`, but its result gets embedded inside a double-quoted `data-copy-value="..."` attribute — any commit title or body containing a literal `"` (not rare — e.g. a quoted phrase like `"Marin County"`) broke that attribute and corrupted the surrounding markup. This was a pre-existing bug, not introduced by the above; now matches the complete `escapeHtml()` other consumers already use (e.g. marin-mentions' own `assets/app.js`).

- Fix Marin Zipper's icon: `vendor/icons/lucide/zipper.svg` was a mislabeled copy of Lucide's real `file-archive` icon (verified against the actual published icon — same path data) — renamed to `file-archive.svg`. It also carried a customized `stroke-width="1"`, different from Lucide's real default of `2` and every other vendored icon in this bundle; fixed to `2`. Every consumer previously worked around the old file's thin weight with a per-instance override (`style="stroke-width:1"` on the `<svg>`, or a wrapping `<g stroke-width="1">`) — those overrides are no longer needed and were removed, so the icon now renders at the same standard weight as every other icon, matching its real appearance on lucide.dev.

## 1.17.0 — 2026-09-25

- `shared/app-shell.js`'s Updates feature: strip a leading Conventional Commits-style prefix (`fix:`, `feat(scope):`, etc.) from each commit title before display, so raw commit-message convention doesn't leak to a non-technical reader — this is text cleanup, not real plain-language rewriting, since a static client-side page has no way to genuinely rewrite arbitrary text at view time. Also add a Copy button to each update entry, reusing the existing `[data-copy-value]` mechanism and copy-button markup already documented in `docs/components.md`.

## 1.16.3 — 2026-09-22

- Vendor Chart.js (`vendor/chart.min.js`, `chart.js@4.5.1`'s UMD build, MIT licensed, license alongside at `vendor/CHART_LICENSE.md`) — first consumer is `marin-mentions`' Stats tab. Unlike the font/Pico/icon files, this one is opt-in per app: only copy it into a consumer if that app actually renders charts, not as part of every routine brand-bundle sync.
- Document the Chart.js canvas pattern in `docs/components.md` (`role="img"` plus a data-driven `aria-label` recomputed on every render, not a static caption — canvas has no accessible content of its own) and, in "Tab sections," how to handle a control that sits visually among tabs without following the tabs pattern (`aria-pressed`, not `role="tab"`/`aria-selected`) — both drawn directly from `marin-mentions`' Stats implementation.

## 1.16.2 — 2026-09-19

- Make the MarinOS nav-dropdown's `catalog.json` cache stale-while-revalidate instead of cache-instead-of-fetch: previously, once a browser had a cached copy, it never fetched again until the 6-hour TTL expired, so a `catalog.json` fix (like the 1.16.1 MarinDocs icon) could take up to 6 hours to reach a returning visitor with no way to tell it was stale. Now the cache still renders instantly, but a background fetch always runs and re-renders if the result differs, so fixes land on next load.

## 1.16.1 — 2026-09-18

- Fix the Open Sans rollout from 1.16.0: pointing `--pico-font-family-sans-serif` at `--app-font-body` did nothing because the vendored `pico.min.css` build never reads that variable — Pico's own `body` rule sets no `font-family` at all, so body text was silently still falling back to the browser default rather than Open Sans (or the documented Arial/Verdana fallback chain). Add `font-family: var(--app-font-body);` directly to `app-brand.css`'s own `body` rule, which is the rule that's actually in effect. No visual change to headings (still Jost via `h1`–`h6`/`.app-title`).

## 1.16.0 — 2026-09-18

- Finish the Open Sans rollout: `shared/app-brand.css` already vendored the font file but never loaded it — add its `@font-face`, a new `--app-font-body` token, and point `--pico-font-family-sans-serif` at it so body/UI text actually renders in Open Sans instead of the system-font-only stack it fell back to. Jost is unaffected and stays the heading font. Matches the standard already stated in `marin-digital-standards/brand/typography.md`, which this bundle wasn't actually implementing yet.
- Adopt Lucide as the icon system, self-hosted the same way as fonts (see `marin-digital-standards/brand/iconography.md`). Add `vendor/icons/lucide/` with the first five icons in use (`radar`, `chevron-down`, `copy`, `check`, `link`) plus Lucide's ISC `LICENSE`; redraw `.menu-toggle__caret` and the documented copy-button icons in `docs/components.md` using the real Lucide path data instead of the previous hand-drawn approximations. Documented the new "one icon, three places" convention (header `.app-icon`, favicon, `marin-os/catalog.json`) in `docs/components.md`'s new "App icon" section — no more generic-favicon-but-distinctive-nav-icon split.
- Update `SYNCING.md`'s bundle file list to include the new `vendor/fonts/open-sans/` files and `vendor/icons/lucide/`, and fix its stale references to the archived `marinappsbrand` repo (now `marin-ui`).

## 1.15.0 — 2026-08-26

- Remove `position: sticky` from `.site-header` — no page-level header or nav should pin to the viewport while scrolling. `.toc`'s sticky offset drops from `top: 5.5rem` (tuned to clear the old sticky header) to `top: 1rem`, matching `.docs-toc`; the sidebar TOC itself stays sticky, a different pattern from a persistent top bar. Documented as a hard rule in `docs/app-shell.md` and `marin-digital-standards/product-design/responsive-design.md`.
- Fix `.app-main` to size itself from the shared `--app-max-width` token instead of Pico's own breakpoint-based `.container` class (510/700/950/1200/1450px) — header, banner, footer, and content were never actually sharing one width or alignment. `--app-max-width` also moves from 1120px to 1280px for more usable content width. (`body`'s background and `.app-card`'s shadow were both experimented with during this change — tried `--app-bg`, then no property, then a flat `#ffffff`; and the card shadow was removed — but both landed back on their original values, `--app-bg-soft` and the `0 1px 2px` shadow, so there's no net change to either.)
- Document that `--marin-gold` is background/decorative-border only (1.91:1 as a foreground against white — fails even the 3:1 non-text minimum) — traced from a live WAVE contrast report against the SOP flow chart's decision-gateway marker, which used gold as a border and icon fill. Fixed in `marin-docs/sop/styles.css` (swapped to `--app-accent`) and added to `marin-app-builder`'s review checklist so it doesn't ship unnoticed again.
- Drop `font-weight: 700` from `.app-feedback` — the text-only Feedback button reads at normal weight now, platform-wide.

## 1.14.0 — 2026-08-18

- Document the current `doc-updated` convention: date and time, pinned to `America/Los_Angeles` with `timeZoneName: "short"` (not a hardcoded "PT") so it renders PST/PDT correctly across the DST boundary. `marin-docs` and `marin-expense` are the two consumers using it today — this doesn't affect the Updates feed's live commit timestamps, which correctly render in each visitor's own browser timezone instead and were left alone.

## 1.13.0 — 2026-08-14

- Add the "Inspector panel" pattern (`.app-inspector-overlay`/`.app-inspector-backdrop`/`.app-inspector-panel`/`.app-inspector-header`), promoted from `marin-waymaker`'s node editor: an off-canvas panel for editing one item without losing the list behind it, sliding in from the right on wide viewports and collapsing to a bottom sheet under 850px. Only the CSS is shared — open/close/focus-trap/render stays app-owned since it's coupled to app-specific data. Documented in `docs/components.md` with the full JS behavior contract (focus management, Escape, backdrop click, live-region announcements).

## 1.12.0 — 2026-08-14

- Collapse the Updates section back to one description instead of two: `[data-updates-repo]` sections can now add `data-app-name="App Name"`, and `app-shell.js` uses it to settle the status line on "App Name release notes." once commits finish loading, replacing the generic "Latest commits loaded." Removed the separate static description paragraph added in 1.10.0/1.11.0 from all seven consumers now that the status line carries it.
- `marin-magic`: moved the "Build clean HTML from tabular data" tagline and "Supported output" card out of the default view and into About — the default view is now only the upload tool, with a proper `<h2>` heading in place of the plain form `<label>` it had before.

## 1.11.0 — 2026-08-14

- Add "Home" as the first `#app-nav` link, pointing at the default view's hash, for apps whose default view has no task-specific tab of its own (`marin-magic`, `marin-os`, `marin-docs`, `marin-expense`). Apps whose default view already is a named task tab (`marin-waymaker`'s Builder, `marin-cupa-fees`'s Estimate, the template's Start) are left alone — a second link to the same content would be a duplicate, not a convenience. Documented the distinction in "Standard app nav."
- Standardize the Updates section: heading is always literally "Updates" (was "Latest updates," or in `marin-magic`'s case "Latest MarinMagic commits"), with a one-line "*App name* release notes." description underneath.

## 1.10.0 — 2026-08-14

- Standardize on "About" as the single, fixed label for every app's non-task nav tab — replacing "Help," and dropping the earlier Help-vs-About content-type distinction (1.9.0) that let each app pick either. Applied to `marin-magic`, `marin-waymaker`, `marin-expense`, and `marin-app-template` (the four apps still labeled "Help").
- Document that the default (no-hash) tab must be immediately functional — inputs, actions, results — not explanatory copy or metadata alongside the tool. `marin-expense`'s Overview and Topics sections moved out of the default lookup view and into About, since they're context about the data, not part of looking it up.

## 1.9.0 — 2026-08-14

- Add generic tab sections: elements sharing `data-tab-section="name"` show/hide together, matched to the URL hash, with `#app-nav` `aria-current` kept in sync — no per-page JavaScript needed. Lets a page read as one section at a time (Help shows only Help, Updates shows only Updates) instead of everything stacking under whatever's already visible.
- Fix the Updates feed: filter out merge-PR commits (noise, not a real change) and render a multi-line commit body as a list instead of one run-together paragraph.
- Document Help-vs-About: use whichever fits the content, but the nav label and the section heading must say the same thing.

## 1.8.0 — 2026-08-14

- Add a generic Updates feed: any `[data-updates-repo="repo"]` section lazy-loads that repo's recent commits from the GitHub API and renders them, detecting visibility via the section's `hidden` attribute so no per-page JavaScript or tab-routing integration is needed. Promoted out of `marin-magic`'s hand-written, per-app implementation — same treatment as the earlier sort/copy/share promotions.
- Document the standard app nav: Help + Updates tabs, no "Home" (a tab shouldn't just point back to what's already showing by default).
- Fix `marin-magic`/`marin-waymaker`: neither page loaded `shared/app-shell.js` at all (vendored but never referenced by a `<script>` tag), so the MarinOS banner dropdown had no click handler. Also removed each app's own duplicate hand-written mobile-nav-toggle logic, which would otherwise double-fire against `app-shell.js`'s version now that it's loaded.

## 1.7.2 — 2026-08-13

- Fix: the MarinOS banner's catalog cache key wasn't versioned, so a browser that had already cached `catalog.json` before the 1.7.1 `icon` field was added kept serving icon-less entries for up to 6 hours (the TTL never noticed the shape changed). Bumped the cache key to invalidate immediately; documented bumping it again alongside any future catalog shape/rendering change.

## 1.7.1 — 2026-08-13

- Render the per-app icon (`{viewBox, markup}`) in dynamically-rendered MarinOS banner menu entries, matching `marinos/catalog.json`'s new `icon` field. Closes the "text-only, no icon" gap from 1.7.0 — verified byte-for-byte identical output to the existing static fallback markup for all three current entries.

## 1.7.0 — 2026-08-13

- The MarinOS banner menu now refreshes itself from `marinos/catalog.json` at load (cached in `localStorage` for 6 hours), instead of every app hardcoding the same static list of links. A new app added to `catalog.json` now appears in every other app's banner automatically — no more hand-editing every consumer repo. Falls back untouched to the page's static links if the fetch fails, times out (4s), or the page can't reach `marincountygov.github.io` (e.g. local `file://` testing) — confirmed GitHub Pages serves `catalog.json` with `access-control-allow-origin: *`, so the cross-origin fetch itself is unrestricted. The current page excludes itself from its own rendered menu.

## 1.6.0 — 2026-08-13

- Add the "Docs shell, alternate header/footer" pattern (`.site-header`/`.site-footer`/`.header-inner`/`.footer-inner`/`.docs-brand-icon`/`.breadcrumb-nav`/`.doc-title`/`.doc-description`/`.doc-actions`/`.doc-action`/`.doc-action-status`/`.details`/`.topic-filters`/`.topic-links`/`.page`/`.toc`/`.hero`/`.lede`/`.meta`), promoted from CSS that `marindocs` and `marin-expense` each independently duplicated in full (~90 identical lines in each). `templates/docs/index.html` now uses this pattern, since it's the one real MarinOS documentation products actually use — kept alongside the original `app-header`-based Docs shell rather than replacing it.
- Alias `.content`/`.section`/`.details` to the existing `.docs-content`/`.docs-section`/`.docs-details` rules, since the two Docs shell variants styled them identically under different names.
- Add generic Share-button behavior (`button[data-action="share"]` copies the page URL, reports through `.doc-actions .doc-action-status`) to `app-shell.js`, promoted from identical per-page code in both consumers.

## 1.5.0 — 2026-08-13

- Add generic sortable table columns: a `<thead>` `.sort-button[data-sort-key]` sorts `<tbody>` rows by their matching `data-sort-*` attribute, no per-page JavaScript needed. Promoted out of `marin-expense`'s page-specific implementation.
- Add generic copy-to-clipboard buttons: any `button[data-copy-value]` copies and shows feedback, announcing through `#app-status-message` or a page-supplied `[data-copy-status]`. Also promoted out of `marin-expense`.
- Add the `.doc-updated` class (styling only — each consumer owns keeping its date in sync). Previously duplicated as page-specific CSS in `marindocs` and `marin-expense`.

## 1.4.2 — 2026-08-12

- Add `margin-bottom: 1rem` to `.app-card` and `margin: 1rem 0` to `.app-alert` so stacked cards/alerts in normal page flow (a form workflow, a stack of program sections) get vertical separation without page-specific CSS. Neutralized in the two known grid contexts that already provide spacing via `gap` (`.docs-grid > .app-card`, `.demo-grid > .app-card`, `.demo-stack > .app-alert`), so directory-card grids and the marin-ui demo page are unaffected.

## 1.4.1 — 2026-08-12

- Fix `.app-feedback` to use the same pill shape (`border-radius: 999px`) as every other action button (`.doc-action`, `.menu-toggle`, `.view-toggle`) instead of Pico's smaller default corner radius.
- Link the "MarinOS" text in the standard footer (`.app-footer__inner`) to `https://marincountygov.github.io/marinos/`, styled to match the surrounding footer text with an accent color on hover.

## 1.4.0 — 2026-08-07

- Add the shared `.menu` disclosure-dropdown component (toggle button + panel, generic open/close/outside-click/Escape behavior in `app-shell.js`).
- Turn the MarinOS banner into a click-to-open dropdown listing every current app/docs product with its icon, plus a "Browse all in MarinOS" link, instead of a plain link to the directory.
- Reset Pico's default `nav { justify-content: space-between }` to `flex-start` sitewide; components that need space-between set it explicitly.
- Reset Pico's default `margin-bottom` on `[type="button"]`, `[type="reset"]`, and `[type="submit"]` to `0`.

## 1.3.1 — 2026-08-07

- Fix `app-shell.js` "On this page" active-section tracking so it skips headings inside a `hidden` container instead of treating their zero-value bounding rect as "in view." This surfaced when a page toggles between two content panels (for example a text/flow view switch) and the inactive panel's headings were being reported as the current section.

## 1.3.0 — 2026-08-07

- Add an `ALPHA` superscript tag next to the MarinOS wordmark in the banner, styled small and muted so it reads as a status marker rather than a second heading.

## 1.2.0 — 2026-08-07

- Add the MarinOS icon to the banner, colored to match the banner text.
- Use the MarinOS icon as the shared favicon (inline SVG data URI, no separate icon file).

## 1.1.0 — 2026-08-06

- Remove the manual color-mode toggle and follow the operating-system preference.
- Replace app logotype and official-label blocks with product icons and gold-bordered title copy.
- Require sentence case instead of all-caps interface styling.
- Link directory card headings and remove duplicate “Open” links.
- Standardize a text-only Feedback button on every page.
- Add hover/focus heading anchors and active “On this page” tracking for Docs.
- Document WAVE Firefox testing over HTTP and local-page extension permissions.

## 1.0.0 — 2026-08-05

- Establish the versioned consumer bundle.
- Add the text-only MarinOS banner.
- Standardize the footer as non-interactive `MarinOS` text only.
- Add shared App and Docs layout primitives.
- Add generic App and Docs shell templates.
- Add reusable theme and responsive-menu behavior.
