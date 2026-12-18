# Components

## Required shared CSS classes

Build agents should use these shared classes before inventing new visual patterns:

```text
skip-link
app-header
app-header__inner
app-identity
app-icon
app-card__icon
app-title
app-subtitle
app-title-copy
app-menu-toggle
app-nav
app-main
app-footer
app-footer__feedback
app-feedback
app-page-heading
app-card
app-toolbar
app-actions
app-alert
app-alert--info
app-alert--success
app-alert--warning
app-alert--danger
app-badge
app-status
app-empty
app-table-wrap
app-form-grid
app-field
app-required
app-error
app-help-text
app-field__head
app-field__more
app-field__more-panel
app-choices
app-choices__list
app-choice
app-check
app-range__ends
heading-anchor
docs-toc
doc-updated
sort-button
tab-list
tab-button
page
doc-title
doc-description
doc-action-status
details
topic-filters
topic-links
toc
content
section
hero
lede
meta
```

A short list of cards on a Dashboard fills its rows: use `docs-grid docs-grid--3` (three to a row, one on a narrow screen) and show a whole number of rows (3 or 6 cards, never 5), with a link to the tab for the rest. For a record list use `data-columns` and a `data-limit` that is a multiple of it. Do not add ancillary text such as "25 more.", a count, or a tally of what is left out: the link to the tab is the way to the rest.

**A card title's heading level follows the page, not the card.** Directly under the page's h1 it is an `h2`; under a section's `h2` it is an `h3`. The card draws every level the same size, so never skip one to get a size. The same holds for `.app-search__group`.

Documentation pages add hover/focus anchor links to content headings and use `aria-current="location"` to highlight the section currently in view in the "On this page" navigation.

## App icon

Every app has exactly one icon, defined once and reused in three places — not a generic default in some of them and something distinctive in others:

1. The header `.app-icon` (next to the app title).
2. The favicon, inlined as a `data:image/svg+xml` URI on `<link rel="icon">` — same shape as `.app-icon`'s `<svg>`, wrapped in the standard rounded black square with the gold stroke used across every app today.
3. `marin-os/catalog.json`'s `icon` field for that app (`{ "viewBox": ..., "markup": ... }`), which feeds the cross-app nav dropdown and the marin-os directory page.

Icons are drawn from the vendored Lucide set at `vendor/icons/lucide/` (see `SYNCING.md` for what to copy) — pick the closest stock Lucide icon for what the app does, rather than commissioning a bespoke shape. Use Lucide's own SVG conventions: `viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"`, one `<svg>` per icon, `<path>`/`<circle>`/`<rect>` children copied verbatim from the vendored file. Never load Lucide from a CDN (`unpkg`, `jsdelivr`, `cdnjs`) — see `marin-digital-standards/product-design/runtime-dependencies.md`, which forbids that for any icon library the same way it forbids it for fonts.

If `vendor/icons/lucide/` doesn't yet have the icon an app needs, add that one SVG file (sourced from lucide.dev, ISC-licensed) to `marin-ui`'s vendor folder as part of that app's update — don't mirror the whole Lucide library speculatively, and don't inline a one-off icon that skips the shared vendor folder.

## The `.menu` disclosure component

`.menu` / `.menu-toggle` / `.menu-panel` is the shared pattern for any click-to-open dropdown: the MarinOS banner (see `app-shell.md`), and grouped document actions (Share, Download) described in `accessibility-implementation.md`. It is a disclosure pattern (a toggle button plus a hidden panel), not a full ARIA `menu`/`menuitem` widget — that keeps keyboard support simple (Tab reaches the toggle and, once open, the panel's real links/buttons in order; Escape closes and returns focus to the toggle) and avoids the roving-tabindex and arrow-key requirements that `role="menu"` would demand.

```html
<div class="menu">
  <button type="button" class="menu-toggle" aria-expanded="false" aria-controls="example-panel">
    Label
    <svg class="menu-toggle__caret" aria-hidden="true" viewBox="0 0 24 24"><path d="m6 9 6 6 6-6"/></svg>
  </button>
  <div id="example-panel" class="menu-panel" hidden>
    <a href="...">Option one</a>
    <button type="button">Option two</button>
  </div>
</div>
```

`app-shell.js` wires up every `.menu` on the page generically: click toggles the panel (and closes any other open menu), clicking a link/button inside the panel closes it, clicking outside closes it, focus leaving the menu (Tab past its last item, Shift+Tab before its toggle) closes it so the open panel never covers what gets focus next (WCAG 2.4.12), and Escape closes it and returns focus to the toggle. A focused or hovered item has `--app-tint` behind `--app-accent-on-tint` text (7:1 or more). No per-page JavaScript is needed beyond that shared behavior. Give the toggle a second class (`marinos-menu__toggle`) to skin it for its context — `.menu-toggle` itself only supplies layout, not visual style.

## Sortable table columns

**A table has a border, and each cell has one** (1 px `--app-border`), so rows and columns read as a grid. It is the same on the page and in Fullscreen, in every app (Marin Budget is the reference). Give the table its top and left edge and each cell its right and bottom edge (`border-collapse: separate; border-spacing: 0`), so a sticky first column keeps its lines when the rest scrolls. Numbers use tabular figures (`font-variant-numeric: tabular-nums`).

**A table holds one kind of thing, and sorts only where it can.** Group rows by making a table for each group, each with a visible heading and a visually hidden `caption`, not a heading row inside one table. Use `th scope="col"` for column headings and `th scope="row"` for each row's name. A column sorts only when its values are comparable down the column; rows in different units, and a column of unique labels, have no sort.

The row above a table is, in this order: the choice of layout (when there is one), then the table's `<marin-actions context="table">` (Copy, Download, Expand). Share's Copy link copies the address, so the address holds what is on screen, including the layout (`?layout=charts`), and a shared link opens on it. The heading of every page of the same kind is built the same way (the name, then its code in brackets as a link), whether the page is a whole department or a part of one.

A page that builds a document from choices (Marin Budget's Reports) has Copy, Download and Expand above its preview, left aligned under its heading in a toolbar like a tool's (the button that opens a saved file is an icon button in a toolbar at the top), and no Share, because the address cannot hold what was built; the report file (Download) is what is shared. On a Stats tab the buttons that copy and download all the charts keep the standard order: Copy, Download, Share, Expand. The buttons of a chart or a table are 1rem above it, the same as a tool's toolbar is above its list; a line of results is 0.5rem above its buttons. The title of a chart card is the title of every card (1.25rem, bold). A chart has the same buttons in the same order (Copy as an image or text, Download a PNG, Expand, which opens the chart and its buttons together). The section headings of a Dashboard are the size of the section headings of the other pages.

A table on a Stats tab is a table like any other: a block with the same buttons above it (Copy, Download, Expand). Its CSV is read from the table as it is, because it changes with the filters (a table with no list of rows kept for it: `data-download-csv="<id>"` and a block with that id). In a tool's toolbar, Expand is the last button.

Every table has an **Expand** button, last in its row (Lucide `maximize`, which becomes `minimize` while open; named "Fullscreen" and "Exit fullscreen"). It opens the table's block (the buttons above the table and the table together, so Copy, Download and the choice of layout are still there), or for a tool, the results column. It uses the browser's fullscreen where there is one and otherwise covers the page; Escape closes it. A table that scrolls fills the screen below the buttons. Do not add a separate expanded table with different buttons. It opens as a dialog (`role="dialog"`, `aria-modal`, an `aria-label` that names the table or page), Tab and Shift+Tab go round inside it, it says "Fullscreen. Press Escape to exit." and "Exited fullscreen.", and focus returns to the button that opened it. The button's name changes; it does not also carry `aria-pressed`. The shell draws it (`expand` on `<marin-actions>`); Marin Budget's own `shared/table-fullscreen.js` goes when Budget moves to the component.

A chart is selected as a table is (press a bar or slice; drag, Shift or Ctrl for several; the chart's title selects all; the rest fade) and copies as a table of names and amounts from the same Copy menu.

A page of figures that follow a filter column says what the figures are in a "Showing:" line above them, written as the filter column writes it (`Showing: Spending · Adopted budget · FY 2026-27 (1 figure)`). Do not leave a box of numbers without it. A page has one "Showing:" line (the filter choices and the count), after the list of figures and before the buttons. A page opened on one thing from a search is about that thing: its name is the heading (no line for its kind: the list says where it sits), the list under it holds that thing's own facts, each a link (a budget unit: department, division, program, subprogram, fund, function), then its own figure for the filter choices, and the table and the charts hold only its rows (the Summary, which is of the whole department, is not offered). It has no "Showing:" line, because it is a page about one thing and not a filtered list. Figures of a larger thing (a department's total) are not shown on a page about a part of it. There is no row of links back to the results on the page opened: the browser's back button does that. A page of results is grouped by kind (the biggest group first, each with its count), and the address holds the query (`search.html?q=…`).

A large table that people copy from is selected as a spreadsheet is: letters above the columns select a column, numbers beside the rows select a row, the corner selects everything, and pressing a cell selects it (pressing again clears). The selection is painted by one style rule, so rows drawn later are marked too, and it is kept as data (a kind, a row, a column) so a column copies in full, not only the rows on screen. A Copy menu in the row of action buttons above the table copies the selection as Text (a tab between cells, a line between rows, as a spreadsheet pastes) or as CSV, and says what it copied in the `.doc-action-status` beside the buttons ("Copied the column."), or "Select a row, column or cell first." when nothing is selected. Ranges are chosen as in a spreadsheet: drag across cells, or press one cell, row number or column letter and then another with Shift; press with Ctrl (Command on a Mac) to add a range or take one away. A range of cells, several rows, or several columns copies; a mix of the three says "Select rows, columns or one range to copy." The same selection and Copy menu apply to every table of the page (a table that opens levels counts its rows as they are open, and drops a range whose rows are closed). Do not make a column of the table sticky; keep the headings (the letters and the column names) in view as it scrolls, with their bottom borders (`border-collapse: separate`, since collapsed borders scroll away).

Table headings are bold (`thead th { font-weight: 700 }`). A table with more than a few rows lets a reader sort by a column (the sort buttons below) and mark a place in it as a spreadsheet does: pressing a cell tints its row and its column and outlines the cell, and pressing it again clears it. Use `--table-mark` for the tint. Where a table draws only some of its rows at a time (a long list loaded as it scrolls), sort the data, not the rows on the page, and draw from the top again.


Any `<table>` with a sort button in its header sorts with no code of the app's own. Give a `<th>` a `<button class="sort-button" data-sort-key="foo">`, and give each `<tbody>` row a matching `data-sort-foo="value"` attribute for every sortable column:

```html
<table>
  <thead>
    <tr><th scope="col" aria-sort="none"><button type="button" class="sort-button" data-sort-key="name">Name</button></th></tr>
  </thead>
  <tbody>
    <tr data-sort-name="Acme"><td>Acme</td></tr>
  </tbody>
</table>
```

The shell (`marinSortTable`, App Shell 2.22.0) reads and sorts the `data-sort-*` values: numbers as numbers, other values A to Z. The first press sorts one way and the next the other, and the `<th>`'s `aria-sort` follows; give every sortable `<th>` an initial `aria-sort="none"`, or `ascending` on the column the rows start in. Screen readers hear "Sorted by status, A to Z." ("low to high" for numbers, "oldest first" for dates; `data-sort-type="number"` or `"date"` on the button says which when the rows carry no values). On a page with one sortable table and no `<marin-sort>` the address keeps the column (`?sort=name`, `?sort=name-desc`). A table that draws its rows from its data sorts them itself on the table's `marin-sort` event (`{ key, direction }`), and calls `marinSortTable(table)` after drawing a header. An app never sets `aria-sort` or wires `.sort-button` itself.

## Copy, download, file reading and upload

These are not defined in this bundle. They live in `marin-app-shell` 1.21.0 and later (`src/marinos.js`, `src/shell.css`): `marinCopyRich`, `marinCopyText`, `marinDownload`, `marinReadText`, `marinDecodeText`, `marinCleanText` and `marinUpload`, with the `.upload-panel` and `.upload-drop-overlay` styles. Rich copy puts only clean HTML on the clipboard (never a copied, rendered element, which carries this page's fonts and bold weights into a CMS); a CSV download starts with a byte-order mark; a file that is not UTF-8 is read as Windows-1252; an upload is a Browse files button with drop anywhere on the page and one set of messages. Every Copy and Download is one `.menu` button that lists Text, HTML, then Markdown (App Shell 1.22.0 builds them: `marinContentFormats`, `marinFormatMenus`). See the shell's `docs/components.md` and `marin-digital-standards/product-design/text-characters-copy-and-upload.md`.

## Action buttons

Every Compare, Copy, Download, Share, Bookmark, Print, RSS and Expand button in every app is drawn by one component, `<marin-actions>`, from `marin-app-shell` 2.21.0 and later. An app says which actions it wants and what they act on; the shell draws the buttons, menus, words, messages, spacing and keyboard behavior. Do not write these buttons by hand. The markup, the attributes and the script interface are in the shell's `docs/components.md` ("Action buttons"); the rules are in `marin-digital-standards/product-design/interaction-design.md`.

```html
<h1>Road maintenance</h1>
<marin-actions context="page" for="article.content" file-name="road-maintenance"></marin-actions>
```

**One order, everywhere:** Compare, Copy, Download, Share, Bookmark, Print, RSS, Expand. The shell sorts them, whatever order the app lists them in. Sort is its own group before them; Reset sits apart.

| Action | What it is | What it does |
|---|---|---|
| Compare | A toggle on a card, a button in the results toolbar (`scale` icon) | Picks things to compare, and opens the comparison. See "Compare". |
| Copy | A menu (`copy` icon) | Copies in the formats for what it acts on: Text, HTML, Markdown for content; Text (tab-separated), HTML, Markdown, JSON for a table or list; Image, Text, Markdown, JSON for a chart; Text, Markdown for an event; Image for an image. One format is a plain button. |
| Download | A menu (`download` icon) | Saves a file: Text, HTML, Markdown for content (and CSV, JSON for a page with one table or chart); CSV, JSON for a table or list; PNG, SVG, CSV, JSON for a chart; the original file for an image. |
| Share | A menu (`share-2` icon) | Copy link, "Email a link to this page" (worded to make sense on its own), and on a phone that has one, the phone's own share sheet. It replaces the old lone Copy link button. |
| Bookmark | A button (`bookmark` icon) | Tells the person how to add the page to their browser's bookmarks on the device they are using ("Press Command and D to bookmark this page."). No browser lets a page add a bookmark itself, and the app saves nothing. |
| Print | A button (`printer` icon) | Print or save as PDF: opens the browser's print dialog. Its own button, never an item in the Download menu. See "Printing a document". |
| RSS | A link (`rss` icon) | Opens the feed. Shown only when there is a feed; never shown greyed out. |
| Expand | A button (`maximize` icon, `minimize` while open) | Opens a table, chart, image, presentation, map, list or tool at the size of the screen, with its action buttons still above it. Named "Fullscreen" and "Exit fullscreen". |

**Only the designated buttons share the row.** A toolbar holds Sort, a choice of layout, the action buttons and a tool's own buttons, and nothing else: no dropdown, checkbox, search box, count, label or other text. Anything else goes on its own line below the buttons. The shell's `audit-actions.py` lists it (App Shell 2.25.0).

**Every page has one page group,** with at least Share, Bookmark and Print, plus Copy, Download, RSS and Expand where the page has something for them. Where it goes depends on the page:

- **A results page** (a filter column beside a list or table with a results line, `<marin-results>`): in the results toolbar above the results, after Sort and any layout choice. It is the page's only group above the results. There is no separate line of buttons at the top of the page. It is `context="page"` with `for` naming the results; with any other context the shell adds a second group. See "Results header".
- **A home page with a search box** (`<marin-search>`, see "Search"): none. The page has no page group.
- **Every other page:** in one row directly below its H1.

On a results page, **Share, Bookmark and Print stay when another view replaces the list** (Stats, Reports, the page of one record shown in place). Where the view keeps the toolbar, hide Sort and the buttons that act only on the list, not the group; Copy and Download hold what the view shows, or are left out. Where the view hides the toolbar, it has its own toolbar with those three. `audit-actions.py` cannot see this, so check each view.

When a results page or other page has no `<marin-actions context="page">`, the shell adds one with Share, Bookmark and Print in the right place (App Shell 2.24.0), and the shell's `audit-actions.py` lists the page so the app places its own.

**Smaller groups for parts of a page,** each acting only on its part:

| Where | Location | Actions |
|---|---|---|
| A list on a page that is not a results page | In the list's toolbar, after Sort | Copy, Download, Share, Bookmark, RSS, Expand |
| Card | Bottom of the card, right-aligned, icon-only | Compare, Copy, Download, Share, each on its condition (see "Cards") |
| Table | Directly above the table, never below; icon-only | Copy, Download, Expand |
| Chart or image | Top right of the figure, on its caption's line; icon-only | Copy, Download, Expand |
| Presentation | The slide toolbar | Copy, Download, Print, Expand |
| Map | Above the map; icon-only | Copy, Download, Expand |
| Section (opt-in) | Right of the section's H2 | Copy, Share |

**Show only what works.** A button that has nothing to act on is left out, never greyed out. A group needs script, so without script it is empty; print leaves it off.

**Icons only.** Every action button is an icon with no visible word, in every group and at every width. It is named with `aria-label` and `title` ("Copy, choose a format", "Bookmark this page").

**Spacing.** Every button stands on its own with its own border: at least 44 by 44 pixels, at least 8 pixels apart side to side and between rows when the group wraps, 16 pixels between groups, 6 pixels between an icon and its word. The focus ring sits 2 pixels outside the button and the gap leaves room for it. Menu items are 44 pixels high. The sizes are the shell's custom properties (`--action-size`, `--action-gap`, `--action-group-gap`) and an app does not change them.

**Messages.** Each group has a status line beside its buttons that everyone sees and screen readers hear. A success is short and polite ("Link copied.", "CSV file downloaded."); a failure is read at once, shows the `circle-alert` icon with its words, and says what to do ("Couldn't copy. Select the text below and copy it yourself."). A message stays until the next action in that group; it is never cleared on a timer. When a copy fails, the text shows in a box, selected, with focus on it. A card's messages are on the card, below its buttons, so they are in sight in a long list, and name the item. The words are the shell's, the same in every app; an app does not write them.

The older hand-built pieces (`.copy-button` with `data-copy-value`, `data-action="share"`, `.doc-actions` with `data-formats-for`, and `data-fullscreen-target`) are gone (App Shell 2.23.0). Use `<marin-actions>`.

An accordion (`details` that opens a list or a table) is never on a card or on the page of a thing. Where a form or a menu has one, it has a border around it. One inside another is a plain line that opens, not a second box. Its heading is the size of the text around it.

The Next button of a step-by-step flow is not an action button: it is a solid button with its words and a right arrow after them, with a quiet icon-only Previous beside it (see "Step flow" in `marin-app-shell/docs/components.md` and the Buttons section of `marin-digital-standards/product-design/interaction-design.md`).

## Filter column

The column can hold a list of steps instead of filters: see "Steps layout" below.

Every filter column looks the same, so people who learn one app know the next. An app does not write the column's words or markup: it lists its filters in `filters.json`, checked against `schemas/filter-panel.schema.json` (`python3 scripts/check-filters.py filters.json`), and the shell draws the column from it. The schema holds what an app may set (each group's type, visible name, "All …" text and where its choices come from) and leaves out what the shell owns (the word "Filter", the "Search" label, Reset, order, spacing, scrolling and accessibility). Choices come from the app's own data files, so their labels are never typed into a page. Examples that must pass and fail are in `tests/fixtures/filters/`. `marin-mentions` is the reference for how the column looks. The markup the shell draws, top to bottom:

```html
<aside id="filter-panel" class="search-sidebar" aria-labelledby="filter-panel-title">
  <div class="search-panel-header">
    <h2 class="search-panel-title" id="filter-panel-title">Filter</h2>
    <button type="button" class="action-button" data-icon="rotate-ccw" aria-label="Reset filters" title="Reset filters"></button>
  </div>
  <div class="search-input-field">
    <label for="filter-search">Search</label>
    <input type="search" id="filter-search" autocomplete="off">
  </div>
  <fieldset class="search-facet-group">
    <legend>Departments</legend>
    <details class="mm-facet-group">
      <summary>All departments</summary>
      <ul class="search-facet-list">
        <li><label><input type="checkbox"> Assessor <span class="search-facet-count">(4)</span></label></li>
      </ul>
    </details>
  </fieldset>
</aside>
```

- **Title:** "Filter", and only that word (not "Filter Mentions", "Filter software" or "Filter vendors"), with the Reset icon button beside it.
- **Search first,** as a normal field: label "Search" above, a rounded-rectangle box like the selects (not Pico's pill), full width, no `role="search"` wrapper, and no placeholder: the label says what the box is. The schema does not allow a placeholder or another label. Search never goes in the toolbar.
- **Filter names** are plural nouns: "Departments", "Monitors", "Sources". Not "Custodian department" or "Filter by source". Every group shows its name; none is hidden for assistive technology only.
- **Nothing chosen** reads "All" and the plural noun ("All departments", "All statuses"), never "Any status" or "All". The text comes from `allLabel`.
- **Sort is not in the column.** It sits above the results, the way Marin Mentions shows it.
- **Filters are multi-select by default.** Use checkbox groups (`checkbox`, `nested-checkbox`) so people can combine choices: a course or record shows when it has any chosen value in a group (OR), and it must satisfy every group that has a choice (AND). Use a choice of one (`select`, `radio`) only when the choices exclude each other because something confines them: a time range, a year, a version or a budget book. A drop-down for something people could reasonably combine (themes, departments, categories, statuses) is a mistake.
- **A choice of one is a filter too.** Which year, version or measure the results show (for example Recommended or Adopted) goes in the filter column, not in the toolbar: a `.search-facet-group` fieldset with a `<legend>` and one `select`, not collapsed, one always chosen with the latest as the default, above the multi-select filters. Reset restores the default. The toolbar keeps only sort, view and the Copy and Download buttons. It is a dropdown (`select`) in the fieldset, labelled by the legend, with the default selected, not radio buttons, so the column does not grow with the list.
- **Reset does four things.** It deselects every filter and clears the search, puts a choice of one (such as the budget book or the year) back to its default, the latest, even if that means opening another page, collapses every filter group (`details.mm-facet-group` closed again, as on first load), and returns to the first tab (the results tab, not Stats, Data or Notes). It leaves sort and view alone. The address loses its filter and tab parameters, and the results line goes back to the count alone.
- **Collapsed by default.** Each filter is a `details.mm-facet-group` that opens to its checkboxes. Open it on load when the address holds a choice, and say what is chosen in the summary ("3 selected").
- **Spacing:** 1.5rem between fields and groups, 0.6rem between checkbox rows, 0.5rem above and below a group's name, 0.75rem under an open group's list, 24 px checkboxes. Do not add your own list or checkbox spacing in an app.
- **Scrolling:** on a wide screen the column is as tall as the window at most and scrolls on its own (`.search-side`, 1.35.0 and later); the Filter title and Reset button stay at the top while the fields scroll. On a narrow screen the page scrolls it.

**Drawn by the shell.** Put `<div class="search-side" data-filter-column="filters.json" data-filter-name="things"></div>` inside the `.search-layout` and the shell draws the toggle button, the column and the markup above from the file, with no filter HTML in the page (shell code in `shared/app-shell.js`, test page `tests/fixtures/filter-column.html`). The app listens for `marin-filter-change` (`detail.state` holds the search and each group's choice; `detail.source` names the group, `search` or `reset`) and `marin-filter-ready`, and can call `setCounts(groupId, {value: n})` and `reset()` on the element; `filterState` holds the current choices. Choices are kept in the address (`q`, and each group's `param`; a date range uses `param-from` and `param-to`), so a link, Back and reload restore them. A choice of one with `"default": "latest"` starts on its newest value. What the column does for accessibility, so an app does not:
- Search waits for a pause in typing before it sends a change, so an app filters once, not on every key.
- **Results:** put `<marin-results>` above the results, inside the same `.search-layout`, and call `setResults(count)` on the column after filtering, with the count only. The line shows the count and the choices that narrow it and says them once ("12 results, filtered by Themes: Data."); see "Results header". Reset is only in the filter column, beside its title: no Reset button, link or text in the results, the toolbar or a "no results" message.
- Reset leaves focus on the Reset button and says "Filters reset. 12 results." as one message when the app calls `setResults` from its change handler, or "Filters reset." alone if it does not.
- A file that will not load shows "Couldn't load the filters." with a Try again button, announced as an alert, instead of an empty column.
- A date range whose To is before its From is not applied: both fields are marked `aria-invalid`, tied to a visible alert ("The To date must be on or after the From date."), and the results stay as they were until it is fixed.
- No option is ever disabled, even with a count of 0, so it stays in the tab order and reachable by screen reader.
- A field tabbed into view stops below the pinned title row, not under it (`scroll-padding-top` follows the title row's height).
- On a narrow screen Escape closes the open panel and returns focus to the filter button; a closed panel is out of the tab order.
- Every option row is a click target at least 24 px tall and as wide as the column; focus rings use system colors in forced-colors mode, and the toggle, fields, Reset and icons keep their border or stroke (tested).
- **Choices the app supplies:** `"options": {"app": true}` for a group whose choices come from a live feed or are worked out in script. The app calls `setOptions(groupId, [{value, label, count}])` when it has them; the group's name and "All" text still come from the file. A choice held in the address before they arrive stays chosen if it is among them.
- **Optional parts:** leave `search` out of the file for a short list that needs no search box. `"address": false` keeps every choice out of the address bar (a table's own filter). A checkbox or nested group takes `"separator": ","` to read and write its choices as one parameter (`monitors=a,b`), so links shared before the move still work.
- **Nested depth:** a choice whose `path` is shorter than the groups above it sits directly in the group where its path ends (a facet with a single group lists its choices without a second level). `setGroupCounts(groupId, {"Place": 12, "Place / Districts": 5})` shows a count beside a nested group's name, before "(N selected)". `setDisabled(groupId, true)` dims a whole group the current view does not use and takes it out of the tab order; it keeps what it holds.
- **Added later, kept in order:** a column added to the page after it loaded (an app that draws its pages from templates as the address changes) is drawn as it arrives, once; leaving the page takes it away, so a page that should have no filter simply does not contain the `data-filter-column` element. `"order": "data"` on `options` keeps the choices in the order the data file lists them instead of A to Z.
- **Matching and counts are the column's too.** Give each group a `field` (the record field it matches, a dot path; a list counts as each value) and the search `fields`, and `column.filter(records, {skip})` returns the records that fit the search and every group with a choice (OR inside a group, AND across groups); `column.matchesRecord(record, {skip})` tests one. After filtering, call `column.updateCounts(records, {extra, skip})` to show beside every choice how many records it would add: it leaves out the choice's own group (so its other choices stay visible), applies the app's own test `extra(record)` (a time window, a tab) to every count, and `skip: {groupId: [other group ids]}` leaves more groups out of one group's counts. A group with no `field` is the app's to apply. `search.match` is `"phrase"` (the whole search must appear, the default) or `"words"` (every word, in any order). A date range matches on the record's date.
- **Parent and child:** `options.parentField` names the record field that holds another choice's value; that choice is listed under it, indented (a division under its department). They are separate checkboxes: choosing one does not choose the other. A loop of parents is listed flat, so nothing is lost.
- **Group types:** `checkbox` (collapsed with an "All …" summary, or `"collapsed": false` for a short always-showing list with defaults), `nested-checkbox` (`groupBy` one or two fields: a collapsed group for each value, in the data's order, with "(N selected)"), `radio`, `select` (an `allLabel` for "everything", or a `default` for a choice that is never empty, such as a time range) and `date-range`. A radio or select choice marked `"hidden": true` is not listed; the app sets it with `setValue(groupId, value)`, which updates the column and address without sending a change.
- `python3 tests/browser_filter_column.py` checks all of this, including an axe-core scan (with a marin-app-shell checkout next to this repo) and 320 px width.

## Test banner

An app, or a section of an app, that is a design test with data that has not been fully reviewed shows one yellow banner directly under the header navigation, above the page content, on every page of it. Use `.app-test-banner` (in `shared/app-brand.css`: the County's black on gold, readable in light and dark, shown in print too) and this text exactly, with no changes and no extra explanation:

```html
<div class="app-test-banner" role="note">TEST: This is a design test. Data shown has not been fully reviewed and is for test use only.</div>
```

Switch it on in the app's `marin.yml`, never per page by hand:

```yaml
project:
  test: false            # true puts the banner on every page of the app
  test_sections: budget/ # or only on these sections: folders, separated by commas
```

`test` is `true` or `false` and defaults to `false`. `test_sections` is one line of folders separated by commas (the shell reads `marin.yml` as simple key and value lines, so no YAML list) and applies when `test` is `false`. A static page does not read `marin.yml`, so the app's build writes the banner from it. Remove the line (or set `false`) when the data has been reviewed; do not keep the banner on reviewed data. It is not an alert: it never closes, and it does not change focus or move the page.

## Home page

The home page of an app that holds a list of things (a directory of apps, the collections of Docs or Pulse) has one layout in every app, so going from one app's home page to another's does not move anything:

```html
<main id="main" class="container app-main" tabindex="-1">
  <section data-tab-section="directory" aria-label="Collections">
    <marin-search for="#collections" label="Search Marin Pulse"></marin-search>
    <div class="directory-grid" id="collections">
      <!-- BEGIN generated home: python3 vendor/marinos/build-home.py . -->
      <!-- END generated home -->
    </div>
  </section>
</main>
```

- **The page is `main.container.app-main`** (32px above, 16px at the sides, 72px below, no wider than 1280px). Not `docs-main` or `page`: those are for a document and have 40px above and 24px at the sides, so a home page built on them sits 8px off from every other app's.
- **No action buttons.** A home page with a search box has no page group. The shell adds none, and `audit-actions.py` lists one an app writes.
- **The search box comes first** (`<marin-search>`, see "Search"; three quarters of the width, full width on a narrow screen), then the cards. Without JavaScript the cards are all there is. The card titles are `h2`.
- **The cards are `.directory-grid`** (the same grid as `.docs-grid`: columns at least 18rem wide, 1rem apart, no margin under a card), each the shared card (see "Cards") with its icon on and no buttons.
- **The cards come from `home.json`, never typed into the page.** An app lists its cards in `home.json` (in page order: `id`, `label`, `href`, `description`, `icon` with the Lucide name and its shapes, and an optional `badge`), checked against `schemas/home.schema.json`. A description is a short plain noun phrase of at most 60 characters with no period and no link, no add-on clause after a comma, and Marin County or the County rather than County of Marin ("Descriptions" in `marin-digital-standards/content-design/interface-writing.md`, which has one table for app, card and page descriptions); the schema checks the length, the period and the name. The page a card opens uses the card's words as its lede and its meta description, as plain text: never a link inside it. The shell's `audit-descriptions.py` lists a card whose page does not match, and `sweep-apps.py` lists a lede with a link. The shell's `build-home.py` writes them inside the grid between `<!-- BEGIN generated home -->` and `<!-- END generated home -->`, so the page stays static and the cards show with no script. Run `python3 vendor/marinos/build-home.py .` after changing `home.json`; the app's `scripts/check.sh` runs it with `--check`, which fails when the page does not match. A home page that lists records an app builds from its own data (Marin OS's apps from `catalog.json`, Marin Brand's brands) keeps its own generator.
- **An app writes none of this CSS.** Marin OS, Marin Docs and Marin Pulse each carried a copy, and the copies had drifted. `tests/browser_home.py` checks the numbers above.

## Search

Search looks and works the same in every app. The shell draws all of it with `<marin-search>` (App Shell 2.26.0 and later): the box, the count, the results, the matching and the keyboard. An app writes no search script, markup or CSS; `audit-search.py` lists any it finds. This is for a search that finds things and opens them. Narrowing a list already on the page is the filter column's job (see "Filter column").

| Where | What the app writes | What a person gets |
|---|---|---|
| Home page | `<marin-search for="#collections" label="Search Marin Pulse"></marin-search>` | While there is text in the box, the best 8 results replace the element `for` names, the app's own first (in MarinOS, the best match first). With more than 8, a link to all of them. Enter opens the results page. |
| Results page, `search.html` | `<h1 class="page-title">Search</h1><marin-search mode="page" label="Search Marin Pulse"></marin-search>` | Every result, in groups, for the search in the address (`search.html?q=health`). |
| A document set's list page | `<marin-search mode="set" src="search.json" for="#set-groups" label="Search the regulations"></marin-search>` | Every result in the set, in place of the cards. |
| A document set's left navigation | `<marin-search mode="nav" src="search.json" for="#set-groups" label="Search the regulations"></marin-search>` | The same, names only: there is no room for text. |

**What it searches.** A home page and a results page read `search-sources.json`, beside the page, checked against `schemas/search-sources.schema.json`:

```json
{
  "schemaVersion": "1.0.0",
  "app": "Marin Docs",
  "lists": [{ "src": "search-index.json" }, { "src": "data/search-index.json", "app": "Marin Pulse" }]
}
```

A list is `{ base, kinds, sets, entries }`. An entry is `{ k, n, h }` (its kind, name and address) and, when it has them, `a` (other names), `c` (a code), `w` (what it is, and what it is part of: "Division of Health and Human Services"), `d` (a line of text) and `s` (an app's status). Addresses are from the app's own root, or from `base` when the list belongs to another app. `kinds` gives the kinds their order and group headings (Person is headed People).

**Results page.**
- The page is `main.container.app-main`, as a home page is. The H1 is "Search" and the tab title is "Search | Marin Pulse"; the shell puts the search in front of it.
- Top to bottom: the box, the count line (`55 results / matching “health”`), Share, Bookmark and Print, then the groups. The shell draws the buttons, so the page has no `<marin-actions>` of its own.
- **Headings are app names** when the search covers more than one app: "Marin Docs (22)", "Marin Census (1)". The name says where the results open. A search of one app has its kinds as headings: "Organizations (9)". Each is an `h2`.
- **The app's own results come first.** In MarinOS, the group with the best match does.
- **A group lists 10,** then a button with the rest ("Show all 32", or "Show more (100 of 1,455 left)"). A count is never more than a person can reach.
- **A result is three lines at most:** its name as a link, with its code in brackets; what it is, muted; a line of text with the words marked.
- **No Sort.** The order is best match.
- The address holds the search, so Share, Bookmark, Back and reload bring it back.

**The box.** Labelled "Search", with no placeholder and no help text. Down and Up move through the results and Escape clears the box. Pressing Enter never opens a result by itself: it opens the results page, or on a document set moves to the first result. A screen reader hears the count after a pause in typing.

**What it says.** `0 results / matching “xyz”` when nothing matches: a home page keeps its cards, and the results page has a link to the home page. "Loading results…" while the lists load. "Couldn't load search." with a Try again button when none do, and "Some results couldn't load." when one does not. A failed load never reads "0 results".

**Matching.** Every typed word must start a word of the name, the other names, the code or the text; case and accents do not matter. An exact name or code comes first, then a name that starts with what was typed, then other names, then text.

### Results that show where the words are

A search that looks through the text of documents (not only their names) shows, under each result, **a line of the text where the words are**, with the matched words marked, and **marks the same words on the page the result opens**. A result that is only a heading makes a person open page after page to find the sentence; this answers before the click. `<marin-search>` does all of it.

**The snippet.**
- About 170 characters, cut at word boundaries, with an ellipsis (`…`) on a side that continues. It starts about 60 characters before the first word that starts with a typed word, so the match is near the start of the line.
- Every word that starts with a typed word is wrapped in `<mark class="search-hit">`. The whole word is marked, not only the typed part.
- When the words are only in the result's name, show the start of the text instead (same length, no marks). Never show a blank line under a result that has text.
- The snippet is `<span class="search-snippet">` (block, muted, 0.9rem), directly under the name. The name stays the link; the snippet is not. Between them is what the result is (`.app-search__what`); a result inside a document says which (`PMR 35: Probation Period`).
- **Not in a sidebar or a narrow column.** The search box in a left navigation lists names only; there is no room for a line of text. Highlighting on arrival still applies to what it opens.

**The text.**
- The text is not in the small list that finds names. Each set of documents has its own text file (`{ n, p, h, t }`: name, the document it is in, where it opens, the text), named in the list's `sets`, and the search reads it only once a person uses the box. It is used in place of the list's entries of the same kind.
- Only text that is already on a public page is in a text file, and only for documents that are listed.

**Highlighting on arrival.**
- When a result is pressed, the words go to `sessionStorage` under `marin-search-hit` (`{ path, terms, at }`) when the page it opens is on the same domain; nothing is added to the address, so shared links stay clean. A result on another domain (MarinOS apps can live on any domain), which cannot read this one's storage, carries the words after `#` (`#marin-search=…`, after the section when there is one), and the shell takes them out of the address as soon as that page loads (App Shell 3.14.0).
- The page that opens reads them once, if the path matches and they are under two minutes old, wraps each word that starts with a term in `mark.search-hit` inside the page's content (not the navigation, the actions or the pager), and scrolls to the first mark, or stays at the section the address names. Escape clears the marks; reloading shows none.
- Style (in `app-brand.css`, so every app has it): `mark.search-hit` is a tint of the accent on the surface with the normal text color (the pair is checked for contrast in both themes), `.search-snippet` is a muted block line. Do not use the browser's default yellow `mark`.

## Link to another app

A link that opens another MarinOS app on the same subject (an agency in Marin Budget, a monitor in Marin Mentions) is a bordered box like the feedback link, with the destination app's own icon (the `icon` of its `marin-os/catalog.json` entry) and the words "{subject} on {app name}": *Community Development Agency on Marin Budget*. It sits at the end of the tab or section that shows the app's data, never on a Dashboard (a Dashboard section links to its tab).

```html
<p><a class="app-out-link" href="../marin-budget/…" data-marin-site="marin-budget"><svg viewBox="0 0 24 24" aria-hidden="true">…</svg><span>Community Development Agency on Marin Budget</span></a></p>
```

Name the app with `data-marin-site` and give a relative `href`; the App Shell points the link at the app's address in the MarinOS catalog (App Shell 3.15.0). Never type another app's web address.

## Cards

**One card surface, `.app-card`:** a surface background, a 1px border, the standard radius, 1rem of padding, a soft shadow and 1rem below it. Every card in every app is an `.app-card`. An app does not redraw a card's border, radius, background or shadow in its own CSS, and does not make a second card class for the surface (`.logo-card` and the like are only for what is inside a panel). A card has the default padding; a card that holds one main thing (a quiz question, a review) may set more padding on a class of its own, because padding is layout, not surface. A card whose colors change with a state sets `--app-card-bg`, `--app-card-border` and `--app-card-shadow` on itself (for example `transparent`, `transparent` and `none` for a card that fades out its edge), never `background`, `border` or `box-shadow`.

**A reading box is not a card.** A box for reading (an "On this page" list, a document's content, a step's part, a note) is a bordered box with 1.25rem of padding and no shadow (`.toc`, `.content`, `.step-box`), so a page of items and a page of reading look different at a glance. Use a card for a thing a person picks, a box for text a person reads.

**A list of cards** is `.search-results-list` (a column, 1rem apart, no bullets; `.search-results-list--2` and `--3` make two or three columns, one on a narrow screen) or, on a home page, `.directory-grid`. Cards with a description are one column; cards that are a name and a figure are three. A card in a list has no bottom margin of its own. An app does not write these rules. The shell gives a list of cards `role="list"`, because Safari with VoiceOver stops calling a list with no bullets a list.

**The card of a thing** (a place, a job class, a vendor, a story, a course) is drawn by one function, `marinCard` (`shared/card.js`; `vendor/marinos/card.js` in an app). An app passes plain data that follows `schemas/card.schema.json`, and the function decides which parts show. An app never writes the markup or its CSS, and cannot pass HTML. It runs in the browser and in a Node build:

```js
list.innerHTML = marinCards(places.map((place) => ({
  id: place.id,
  name: place.name,
  href: `?place=${encodeURIComponent(place.id)}`,
  figures: [["Population", place.population]],
})), { compare: true });
```

| Part | Field | Shows when |
|---|---|---|
| Name | `name`, `href` | Always. It is the card's only link, to the thing's page. No "Open" or "More" link. A thing with no page is a row in a list or table, not a card. |
| Description | `text` | The data has one. Plain text, about two lines. Never made up. |
| Figures | `figures` | There is no description, and a number identifies the thing. One or two, each a label and a value. |
| Small line | `detail`, `date` | The name cannot tell two cards apart: a date and source, a class code, a vendor. |
| Status | `status` | The data has a status (`open` blue, `done` green, `warning` amber, `danger` red). A card has no other badge: a kind, category or department is text or a filter. |
| Icon | `kind` or `icon` | The list mixes kinds, or the cards are ways into a section (`icons: true`). Every card in the list has one, or none does. |
| Logo | `image` | The thing is a brand. Its logo, above its name. Never a photo or a decoration. |
| Compare | `compare: true` on the list | The list has two things or more. See "Compare". |
| Copy | | The card has a description. |
| Download | `file` | The thing is a file. |
| Share | `href` | The thing has its own address. It shares the thing's page. |

- **A card never opens in place.** It has no accordion and no form controls. Everything else is on the thing's page (see "The page of a thing"). The one exception is Marin Mentions, where a person clips stories: its cards have a checkbox (`select`) and, once clipped, a Release menu (`choice`).
- **The whole card is not a link.** Only the name and the buttons respond, so text can be selected and each target does one thing.
- **The name and the checkbox are targets of 44 by 44 pixels** (WCAG 2.2 AAA, 2.5.5). The shared styles do it.
- **One size of card.** Three sizes of type: the name 1.25rem and bold, the text and figures 1rem, the small line 0.875rem.
- **A kind has one icon in every app:** document `file-text`, event `calendar`, organization `building-2`, person `user-round`, place `map-pin`, program `layers`. A thing with an icon of its own (an app, a course) uses `icon`.
- **`audit-cards.py` lists** an accordion or form control in a card, a name that is not a link, a card written by hand, and the old class names.

A panel that only borrows the surface (a form, a chart, a logo) is an `.app-card` with no `data-card`, and none of this applies to it.

Names on cards and pages are written as a department's are (`shared/display-name.js`: a capital on each word, the short words and acronyms as they are written), not in the capitals the data has.

## Compare

People pick two or three things from a list and see them side by side. The shell draws it (`marinRecordPage`, in its `docs/components.md`). An app names the fields to compare; with fewer than two fields, or a list of fewer than two things, there is no Compare. It is off unless an app asks for it.

- **Pick** with the toggle on each card. Three at most: a fourth says that three is the most, and to remove one. A picked toggle shows a check, so color is not the only sign. What happened is said on the card itself, with a link to the comparison once two are picked, so nobody has to go back to the top of a long list. Filtering and sorting keep the picks.
- **Open** with the Compare button, first among the results toolbar's action buttons. It shows at two picks, and its name says what it does ("Compare 2 job classes").
- **The comparison** is a page: one table, a column for each thing with its name linked, a row for each field, and one "Clear comparison" button.
- **The address holds the picks** (`?compare=0012,0345`), so Back, Share and Bookmark work.
- **Reports keeps the setup.** Choosing measures and building a document is the Reports tool. Compare has one fixed set of fields.

## The page of a thing

Every card opens a page, and every one has the same layout. `marin-census` is the reference. Top to bottom:

1. **The app's section tabs,** when it has them, with the list's tab still current.
2. **The name,** the same words as on the card, as the page's one H1, with its status beside it.
3. **One row of buttons:** Copy, Download, Share, Bookmark, Print, Expand. They act on the whole page.
4. **Facts,** when there are any: a `dl.details` list (see "Facts about a thing"), only rows that have a value.
5. **A section for each topic:** an H2, then its table or text. Tables have grid lines, and tables with the same columns line up.
6. **Related things,** when there are any, as cards.
7. **Source,** last, as a plain section.

No filter column, breadcrumbs, accordions, or text that explains the page. A long record with several kinds of content (a department in Marin Pulse) may have tabs under its name.

- **One permanent address for each thing,** made from its source's own id, never its place in the list. A record kept in the repository may be a file of its own; one loaded live is `?job=0012`, drawn in place by the shell's `marinRecordPage`.
- **Opening it** moves focus to the name and titles the tab "Name | App name".
- **Back** returns to the same filters, sort and scroll, with focus on the card that was opened. The shell does this for a page that is a file of its own too.
- **An address that matches nothing** says so and links to the list.

## Results header

Above the results, every app and page with a filter column stacks the same three things, top to bottom: the tab row (with the Stats toggle), the results line, then the toolbar. The toolbar holds Sort, any layout choice, then the page's action buttons, and nothing else (no dropdown, checkbox, search box or text; anything else goes on its own line below). The buttons are never on a line of their own at the top of the page. `marin-emergency` and the list pages of `marin-budget` are the reference.

```html
<div class="search-results">
  <div class="tab-list">…tabs…</div>
  <marin-results for=".search-results-list" updated="2026-12-09T19:28:00Z"></marin-results>
  <div class="action-toolbar">
    <marin-sort for=".search-results-list" choices="high az" field="Value"></marin-sort>
    <marin-actions context="page" for=".search-results-list" file-name="engagements"></marin-actions>
  </div>
  <ul class="search-results-list">…</ul>
</div>
```

- **The line above the results is one standard, on every page with a list: the shell's `<marin-results>` (App Shell 3.6.0).** It reads `Last updated: Dec 9, 11:28 AM` when the app gives a time (`updated`, from its data file), then `24 results / District 1 / Past week`. The count always says "results", whatever the list holds (`0 results`, `1 result`). After it, ` / ` and only the choices that narrow the list, taken from the filter column (its labels, its order, the search last in quotes): a choice that is on when the page opens, a hidden one, and a checkbox group with every choice or none checked are left out; never "All ..."; a group with many values is cut at three (`+2 more`); no breakdown (that is the Stats tab); no totals. Stats and Compare keep the line of the list they came from. While loading it says `Loading {app name}…`; it is not on a page about one thing. **Regular weight and normal style, nothing bold or italic**; 0.9375rem; the count in the text colour, the rest muted; 1rem above and 0.5rem below. No Clear or Reset. Screen readers hear "24 results, filtered by Places: District 1, Time: Past week." once after a change, without the slashes; "Last updated" is not said again. A list's Copy starts with the line. The app passes only the count (`setResults(count)`) and writes none of its words. The full reference is "Results line" in Marin App Shell's `docs/components.md`; `audit-results.py` lists a line an app writes itself.
- **Sort is the shell's `<marin-sort>`, the toolbar's first group,** never a select in the filter column and never buttons the app writes. `choices` lists the shell's set: `newest`, `oldest` (Lucide `calendar-arrow-down`, `calendar-arrow-up`), `high`, `low` (`arrow-down-wide-narrow`, `arrow-up-narrow-wide`, named "{field}, high to low") and `az`, `za` (`arrow-down-a-z`, `arrow-down-z-a`). An app's own choice comes from script: `marinSort(group, { choices: [{ key: "book", label: "Book order", icon: "list-ordered" }, "high", "az"] })`. The buttons show in the order given, icons only, the chosen one pressed; `default` names the one a page opens on (the first when left out). The shell keeps the choice in the address (`?sort=`, left out for the default), says "Sorted by name, A to Z." to screen readers, and sends `marin-sort` (`{ key, label }`); the app sorts on it, or the shell sorts the list named by `for` itself when its items carry `data-sort-name`, `data-sort-value`, `data-sort-date` (ISO) or, for an own choice, `data-sort-{key}`. `group.value` is the chosen key. Hide the group (`hidden`) on a view that has nothing to sort.
- **A results list offers Sort** whenever a person would want another order: by name (`az`, `za`), by date (`newest`, `oldest`) or by amount (`high`, `low`). Leave it out only when the order is the content (a printed book, a numbered sequence) or the list is always short.
- **The address holds the filters, sort and layout,** so Share's Copy link and a bookmark bring back what is on screen.
- **Every choice in a filter is A to Z by label by default**, in the filter column and in any in-page filter (area types, places, topics). Only a choice with a natural order (years, time ranges) keeps it. An unchecked choice leaves what the filter feeds as well as the list: a built report does not keep an item whose type is unchecked.
- **Service areas, departments and agencies run A to Z** in lists, tables, cards, charts and filter groups, and a list of them opens on "Name, A to Z". A chart titled as a ranking may order by amount; a page that reproduces a printed book keeps the book's order. Charts that keep an order pass it through (Marin Budget's `keepOrder`).
- **Stats shows only what is relevant to the filter.** A whole-book summary sits in a container that is hidden as soon as a search or filter choice narrows the selection (the year is not a filter).

## Steps layout

An app whose whole workflow is a sequence of steps (`marin-chat`, `marin-magic`, `marin-anonymizer`) lists them in the collapsible left column, the same column as the filters, and shows one step at a time. The list is always vertical and always in the column; there is no horizontal variant. The shell does the work (`nav[data-steps]`), so a page needs no script of its own.

```html
<div class="search-layout">
  <div class="search-side">
    <button type="button" class="filter-toggle" data-filter-toggle="steps" data-filter-label="Steps" aria-controls="steps-panel" hidden></button>
    <aside id="steps-panel" class="search-sidebar" data-filter-column-exempt="steps" aria-labelledby="steps-title">
      <div class="search-panel-header"><h2 class="search-panel-title" id="steps-title">Steps</h2></div>
      <nav class="steps" data-steps aria-labelledby="steps-title">
        <ol>
          <li><a href="#gather">1. Gather</a></li>
          <li><a href="#answer">2. Answer</a></li>
        </ol>
      </nav>
    </aside>
  </div>
  <div class="search-results">
    <div class="steps-progress" hidden></div>
    <div class="steps-body">
      <div class="steps-toc-holder" data-steps-toc></div>
      <div class="steps-main">
        <section id="gather" class="step" aria-labelledby="gather-heading">
          <h2 id="gather-heading">Gather</h2>
          <p>One-line intro.</p>
          <div class="step-box"><h3>What you do</h3>…</div>
        </section>
        <!-- one section.step per link, in the same order; the shell adds Previous and Next -->
      </div>
    </div>
  </div>
</div>
```

- **Not a filter column.** `data-filter-column-exempt="steps"` on the `aside` tells the shell's filter-column audit (`audit-filter-column.py`) that this panel is a list of steps, not a hand-written filter column.
- **State is a word first.** The shell writes "Completed", "Current" or "Up next" under each step's name (`.step-state`) and sets `data-step-state` (`complete`, `current`, `upcoming`) and `aria-current="step"` on the current link. Color, weight and a 4 px bar on the left edge only reinforce the word: green bar and green word for completed, accent bar with a tint and bold name for the current step, muted name and a grey bar (the control-border grey, 3:1 or more) for up next. Color is never the only signal (WCAG 1.4.1). `scripts/check-contrast.js` checks each pair in light and dark.
- **Text only.** No circles, no numbers inside shapes, no icons or images in the list. The step label is "1. Name": the number is part of the words.
- **Completed means earlier, unless the app says when.** By default every step before the current one reads as completed, so skipping ahead marks the steps between as completed (`marin-chat`). A tool app, where a step needs real input such as a file, puts `data-steps-complete="app"` on the nav and marks each step itself: `marinSteps(nav).setComplete("upload")` when the file loads and `setComplete("upload", false)` when the person clears it. In that mode a step reads "Completed" only after the app marks it, wherever the person is, and looking ahead completes nothing. Either way nothing is saved, and a reload starts over.
- **A step that needs input shows an empty state.** In an app-marked nav, a step lists the steps it needs in `data-step-needs="upload design"` and holds a `.step-empty` block as a direct child: the app's own message, with a link to the step that gives the input (`<p class="step-empty app-empty"><a href="#upload">Upload a file first</a></p>`). Until every step it needs is completed, the shell sets `data-step-waiting` on the step and shows only its heading, the empty state, and Previous and Next; "On this page" is empty. The empty state never shows otherwise, so without JavaScript and in print each step's own content shows. The step can still be opened at any time. The shell's `audit-steps.py` checks that each step with `data-step-needs` has a `.step-empty` block, that each id it needs is a step, and that the nav is app-marked.
- **Any step, any time.** Every link works at any time, forward or back. On a narrow screen, where the open list sits above the step, choosing a step closes the list so the step is what shows.
- **Previous and Next are part of the layout.** The shell ends every step with them, so a page writes none (a step that already holds its own `.steps-pager` keeps it, with `data-prev-step` and `data-next-step` holding the step id and the buttons `hidden` until the shell shows them). They follow "Step flow" under Buttons: Next is the one solid button, keeps its words and names the next step in lowercase ("Next: analyze"), and ends with a right arrow; Previous is a quiet icon-only button with a left arrow, named "Previous: prepare" by `aria-label` and `title`. The first step has no Previous and the last has no Next; they are left out, never disabled. Why each is built this way (WCAG 2.2 AA): the visible words of Next are its name (2.5.3), the arrows are `aria-hidden` decoration, both targets are 44 px or more with a gap between (2.5.8), the focus ring is 2 px and uses system colors in forced colors (2.4.7, 2.4.11), both keep a border in forced colors, the two sit in a `nav` named "Previous and next step" (not `role="group"`, whose Pico styles stretch and join the buttons), they follow the step's content in the tab order, and there is no keyboard shortcut to collide with others (2.1.4). Changing step moves focus to the step's `h2`, and the progress line is a polite status, so a screen reader hears where it landed.
- **Progress line.** `.steps-progress` is filled with "Step 2 of 6: Analyze" and a native `<progress>` bar that is hidden from screen readers, since the line says the same. Keep it as the first child of `.search-results`: the narrow-screen toggle needs a visible first child to sit beside. With the column open on a wide screen it is kept for screen readers only, because the highlighted step already says where you are. It is not a live region. Instead the current step's `h2` is described (`aria-describedby`) by a hidden "Step 2 of 6", so when focus moves to the heading a screen reader says the heading and the position once, not twice.
- **Page title.** While the steps are on screen the page title is "App: Analyze (step 2 of 6)", where the app is the original title up to " | ". When another tab (About, Updates) is shown the original title comes back (WCAG 2.4.2). Browser history and tabs then tell the steps apart.
- **On this page.** `[data-steps-toc]` is filled with the current step's `.step-box` headings (`h3`), each box given an id of the step plus its heading, and rebuilt when the step changes. Each link has the step's name added as visually hidden text, so "What you do (2. Analyze)" still makes sense read alone. A step with fewer than two boxes has no list. Do not write the list by hand. A link there, or any link to something inside a step, scrolls to that part and moves focus to the part's heading (App Shell 2.24.1); only a change of step moves focus to the step heading.
- **The address.** `#analyze` opens a step and `#analyze-what-you-do` opens the step that holds the box and scrolls to it. Changing step adds a history entry, so Back goes to the step before. Focus moves to the step's `h2` when the person changes step with a link, Next, Previous, or the browser's Back and Forward (a moment after the browser's own focus reset), not on first load. A hash that names another tab leaves the step alone.
- **Without JavaScript** every step shows, the links jump down the page, and Next, Previous and the toggle stay hidden. Print shows every step and hides the list and buttons.
- **Events and the script.** The nav dispatches a bubbling `marin-step-change` ({ detail: { id, index, total, name } }) for an app that needs to react, and `marin-step-complete` ({ detail: { id, complete } }) when the app changes a step's state. `window.marinSteps(nav)` starts a nav added after load and returns `{ go, show, setComplete, isComplete }`; called on a nav the shell already started, it returns the same object, so an app reaches it with `marinSteps(document.querySelector("nav[data-steps]"))` once the shell's script has run.
- **A document set with ordered steps** (the Engage Marin Playbook in Marin Docs) uses this layout too, generated rather than written by hand: one page, the steps in the column, and the pages that belong to a step as its `.step-box` parts (the page title is the box's `h3`; the page's own headings drop to `h4`). Give each box an `id` of the step plus the page's name (`create-campaigns`) so the shell keeps it. Pages that belong to no step stay ordinary document pages with the document layout and left menu; list them as plain links under the steps in the same column, and give their own menu a link back to the steps page. Do not mix both: a step is never a separate page. The old address of a step or page that became a box forwards with a `meta refresh` to `index.html#<step or box id>` (not `redirect.js`, which drops the hash). Marin Docs does this with `"layout": "steps"` in a guide's `lifecycle` config (`scripts/build-guide.js`).
- **Short flows inside one feature** (the Marin Mentions report builder) keep their row of `.tab-button` items until they move to this layout.

Tests: `tests/fixtures/steps.html`, `tests/fixtures/steps-app.html` (app-marked) and `python3 tests/browser_steps.py`.

## Collapsible filter panel

A filter column beside a list of results can be hidden at any width, so the results can use the whole row. `marin-reach` and `marin-mentions` both use it. The requirement is in `marin-digital-standards/product-design/responsive-design.md` ("A filter panel can be collapsed"); this is the implementation. No per-page JavaScript is needed.

```html
<form class="search-layout" aria-label="Filter engagements">
  <div class="search-side">
    <button type="button" class="filter-toggle" data-filter-toggle="engagements" aria-controls="filter-panel"></button>
    <aside id="filter-panel" class="search-sidebar" aria-label="Filter">…search, date and facet fields…</aside>
  </div>
  <div class="search-results">…tabs, summary and results…</div>
</form>
```

The shell (`app-shell.js`) does the rest for every `button[data-filter-toggle]`:

- Draws the Lucide `panel-right-open` icon while the panel is open and `panel-left-open` while it is hidden. Leave the button empty. If you supply your own SVGs, give each `data-filter-icon="open"` or `data-filter-icon="closed"` so the shell can show one at a time. The icons are toggled with the `hidden` attribute, not the `hidden` property, because SVG elements have no `hidden` property.
- Sets `aria-expanded` on the button, `data-open` on the panel (the element named by `aria-controls`) and `data-filters="open"` or `"closed"` on the nearest `.search-layout`. The CSS uses those to hide the panel and, on a wide screen, shrink the column to just the button.
- Starts open on wide screens and closed on screens up to 850 px wide. On a wide screen the person's choice is remembered in this browser (`localStorage` key `marinos.filters.<app id>.<data-filter-toggle value>`, with `<body data-app-id>` as the app id, or the page path if there is none; the page keeps working if storage is blocked). Crossing the 850 px line returns to the default for that width, and a narrow-screen choice is never saved.
- Names the button "Filter" (change it with `data-filter-label`) and adds ", N active" when the app keeps `data-filter-active="N"` on the button (the shell watches the attribute). The button has no visible text, so this is its accessible name; it also sets `title`.
- Dispatches a bubbling `marin-filters-change` event on the layout with `detail: { open, button, panel }` each time the state is set, so an app can measure again anything sized by the results (for example a Leaflet map's `invalidateSize()`); charts that resize with their container need nothing.

Behavior to keep: hiding the panel never clears or changes a filter (the app keeps filtering exactly as before and still says what is active in the results line); the hidden panel is `display: none`, so it leaves the tab order; focus stays on the button when it is used; the button is the first thing in the left column, above the filters (on a narrow screen it sits above the page and the panel opens below it; App Shell 1.15.0 and later puts it beside the tab row instead); open, it sits at the column's right edge. The look is the same as the card icon buttons: a 1 px `--app-border` border, `--app-surface` background, `--app-muted` icon, and an accent border with a faint accent tint on hover. `.search-layout`, `.search-side`, `.search-sidebar` (the panel), `.search-results` and the field and filter styles described next are all defined here.

## Phone numbers

A phone number shown on a page is a link a phone can dial: `<a href="tel:+14154736528">415-473-6528</a>`. The shell adds the phone icon and the hidden word "(phone)" (see "Link context"). The link text is the number as people read it. The `tel:` address is the international form, with `+1` and the ten digits and no spaces, dashes or brackets. An extension is not part of the link; write it after the link as text ("ext. 12"). A number the page cannot dial (a fax line) is plain text with its label.

## Link context: what a link does

A link says what it does before anyone uses it: call, text, email, open a file (and which kind), open a map or feed, or leave the site. `app-shell.js` (`marinLinkContext`) and the App Shell do this for every link on the page with no per-page code. The shell also does it for links an app draws later. An app that draws links without the shell calls `marinLinkContext(container)` after drawing them. Running it twice changes nothing.

| Kind | Found by | Lucide icon | Words |
| --- | --- | --- | --- |
| Phone | `tel:` | `phone`, before | hidden "(phone)" |
| Text message | `sms:` | `message-square`, before | hidden "(text message)" |
| Email | `mailto:` | `mail`, before | hidden "(email)" |
| PDF, Word, text | `.pdf`, `.doc`, `.docx`, `.odt`, `.rtf`, `.txt` | `file-text`, before | visible "(PDF, 4 MB)", "(Word)", "(Text file)" |
| Excel, CSV, TSV | `.xls`, `.xlsx`, `.ods`, `.csv`, `.tsv` | `file-spreadsheet`, before | visible "(Excel)", "(CSV)" |
| PowerPoint | `.ppt`, `.pptx`, `.odp` | `presentation`, before | visible "(PowerPoint)" |
| JSON, GeoJSON | `.json`, `.geojson` | `file-braces`, before | visible "(JSON)" |
| XML, KML, Markdown | `.xml`, `.kml`, `.md` | `file-code`, before | visible "(XML)", "(Markdown)" |
| ZIP | `.zip` | `file-archive`, before | visible "(ZIP)" |
| Image | `.png`, `.jpg`, `.gif`, `.webp`, `.svg` | `file-image`, before | visible "(PNG image)" |
| Calendar | `.ics`, `webcal:` | `calendar-plus`, before | visible "(Calendar file)" / hidden "(calendar)" |
| Feed | `rss`/`atom` type, `.rss`, `/rss.xml`, `/feed` | `rss`, before | hidden "(RSS feed)" |
| Map | Google, Apple, Bing maps, OpenStreetMap, `geo:` | `signpost`, before | hidden "(map)" |
| Outside site | any other host | `external-link`, after | hidden "(external site)" |
| New tab | `target="_blank"` | `external-link`, after | hidden "(opens in a new tab)" |

- **This site** is the page's own host, every MarinOS site's domain in the catalog (the App Shell reads them from `marin-os/catalog.json`), `marincounty.gov` and its subdomains, and `localhost`. Links to them get no outside-site icon.
- **Outside links open in the same tab.** The shell removes `target="_blank"` from them. Only feeds and maps keep a new tab, and they say so. A new tab gets `rel="noopener noreferrer"`; an outside link gets `rel="external"`.
- **File type and size are visible link text,** so everyone sees them: "Adopted budget (PDF, 4.2 MB)". The type is left out when the link text already names it ("Download the CSV"). The size shows only when the data has it: put it on the link as `data-link-size`, in bytes (`4404019`) or as words (`4 MB`). Nothing measures files. A file link gets its MIME `type` when it has none.
- **The icon is decoration:** `aria-hidden="true"`, `focusable="false"`, 1em, the link's own color (hover, dark mode, forced colors). It is kept on one line with the word beside it, and hidden in print. The exception is an email address too long for the line: it wraps, so a narrow screen never scrolls sideways.
- **A link with `aria-label`** gets the same words added to its label, since the label replaces the link's content.
- **When the address does not show the kind** (`download?id=4`), set `data-link-kind` to the file extension (`pdf`) or to `phone`, `sms`, `email`, `feed`, `map`, `calendar` or `external`.
- **Left alone:** links in `header`, `footer`, `nav`, tabs and menus; buttons and links styled as buttons (`role="button"`, `.action-button`, `.primary`, `.secondary`, `.app-link`, `.feedback-link`, the skip link); links that hold only an image or icon, or already draw their own icon; `#` links; and anything inside `data-link-context="off"`.
- **Pages built ahead of time** (Pulse, Docs, budget books) get the same result when the shell loads; they do not write the icons themselves.
- **Code that compares a link's text** (keeping cards already on the page, a test that finds a link by its words) leaves out what the shell adds: `.link-context-type` and `.visually-hidden[data-link-context-part]`. A test finds an outside link by its full name, such as "Story 200 (external site)".

The link icons are copied into `app-shell.js` exactly from `vendor/icons/lucide/`; `scripts/check-link-icons.py` keeps them equal. `tests/fixtures/link-context.html` and `tests/browser_link_context.py` test it.

## On this page (table of contents)

A long page with several sections gets an "On this page" list: a `nav` of links to the sections' `id`s, in a right-hand column on wide screens and above the content on narrow ones. The list marks the section being read, so a reader always knows where they are — no per-page JavaScript needed:

```html
<nav class="docs-toc" aria-label="On this page">
  <h2>On this page</h2>
  <ul>
    <li><a href="#overview">Overview</a></li>
    <li><a href="#problem">Problem</a></li>
  </ul>
</nav>
```

- **Look:** the list is a bordered box (`1.25rem` padding, no shadow) with the heading ruled off from the links, and the links stacked with a `0.25rem` gap in the normal text color. Pointing at a link gives it a soft background and accent text. This is the same look as the Marin Learn notes reader. The page's content (`.content`) is a plain bordered box with no shadow next to it.
- **Current section:** `app-shell.js` sets `aria-current="location"` on the link for the section being read, and the CSS makes that link bold in the normal text color. The current section is the last one whose top has scrolled past a line about a quarter of the way down the window. At the very bottom of the page the last section is current, even when it is too short to reach that line. Only one link is current at a time. Do not rely on color alone: the bold weight is part of the signal.
- **The reading line** is about a quarter of the way down the window. A page made of short sections, such as a Note, can set `data-on-this-page-line="140"` (pixels from the top of the window) on the list, so the section at the top of the window is the current one rather than a short section below it.
- **Every list on the page** with the `.docs-toc` or `.toc` class is wired up, not just the first.
- **A list added after the page loads** (an app that builds its sections with JavaScript) calls `window.marinOnThisPage(nav)` once the sections and the list are in the page. It stops listening by itself when the list is removed.
- **Only list sections that exist.** A section that is hidden or empty gets no link. Section headings in the list use the same words as the headings on the page.
- Name the nav with `aria-label="On this page"` and use the same words for its visible heading.
- **Closed on a phone.** Where the list sits above the content (850px and under for `.toc`, 720px and under for `.docs-toc`), it starts closed, so the page starts with its text. The App Shell keeps the heading's words in `.toc__label` and adds a `.toc__toggle` button beside them that opens and closes the list (`aria-expanded`, `aria-controls`, and `data-toc="open"` or `"closed"` on the box). Only one of the two shows at a time, so a screen reader hears the heading once. On a wide screen the list is always open and the button is hidden. Write only the heading and the list; the shell adds the button (App Shell 3.17.0 and later).

## Inspector panel

An off-canvas panel for editing one item's detail without losing the list behind it — a list stays on screen, a click opens the item's fields in a slide-over panel instead of navigating to a separate page or replacing the list in place. `app-brand.css` provides the shared classes; unlike the patterns above, the open/close/edit behavior stays app-owned because it's coupled to app-specific data (which item, what fields), so there's no generic JavaScript for this one. Promoted from `marin-decision-maker`'s node editor — see that app's `index.html` for a complete reference implementation.

```html
<div id="inspector-overlay" class="app-inspector-overlay" hidden>
  <button id="inspector-backdrop" class="app-inspector-backdrop" type="button" aria-label="Close inspector"></button>
  <section class="app-inspector-panel" role="dialog" aria-modal="true" aria-labelledby="inspector-title">
    <div class="app-toolbar app-inspector-header">
      <div><h2 id="inspector-title">Edit selected item</h2></div>
      <button id="close-inspector" type="button" class="secondary">Close inspector</button>
    </div>
    <article id="item-editor"><!-- render the selected item's fields here --></article>
  </section>
</div>
```

`.app-inspector-panel` slides in from the right on wide viewports and collapses to a bottom sheet under 850px — CSS only, no JS needed for the responsive behavior. The JS the consuming app must supply:

- On open: set `hidden = false`, render the item's fields into the editor, move focus into the panel (the close button is a safe default), and record whatever element triggered the open so focus can return to it on close.
- On close (backdrop click, the close button, or <kbd>Escape</kbd>): set `hidden = true` and return focus to the trigger element recorded on open.
- Trap <kbd>Tab</kbd> focus inside the panel while it's open — cycle from the last focusable element back to the first (and Shift+Tab from the first back to the last) rather than letting focus escape to the page underneath.
- Announce open/close through the page's status region (`#app-status-message` or equivalent) for screen-reader users who won't see the panel animate in.

## Tab sections

Elements sharing a `data-tab-section="name"` value show together and hide together, one group at a time, matched against the URL hash — no per-page JavaScript needed:

**Data is always the last tab.** An app that has a Data tab (the dataset, its release and source, its files and what each measure means) puts it after every other tab, in the same place in every app, so people learn where to look. Places or the main list first, tools such as Reports next, Data last. About and Updates stay in the header navigation, not in the tab row.

```html
<nav class="app-nav" id="app-nav" aria-label="Application navigation">
  <a href="#estimate" aria-current="page">Estimate</a>
  <a href="#about">About</a>
</nav>
<section id="estimate" data-tab-section="estimate">…default view…</section>
<section id="about" class="app-card" data-tab-section="about" hidden>…</section>
```

`app-shell.js` shows whichever group's name matches the current hash, or the first name it finds in the page if the hash is empty or doesn't match anything — so there's no need for an explicit "Home"/default nav tab (see "Standard app nav: About and Updates" below). It also keeps `#app-nav`'s `aria-current="page"` in sync with whichever tab is active, if a `#app-nav` is present. A group can span more than one element (give each the same `data-tab-section` value) when the default view is built from several sibling sections, like a directory page's separate "Apps" and "Docs" grids.

Give every non-default section `hidden` in the static markup — without JavaScript, only the default group is reachable, matching how these are inherently JS-dependent single-page tools already (this is the same tradeoff `marin-magic`'s and `marin-decision-maker`'s own hash-routing already made, not a new one). A docs-shell page that's meant to work fully without JavaScript (see `marin-docs`'s SOP pages) shouldn't use this pattern — those stay as ordinary always-visible sections.

**A control that needs to sit visually among a row of real tabs but doesn't behave like one** (a view toggle rather than a filter/section switch — `marin-mentions`' Stats button, which swaps a list for a set of charts in place, positioned next to its content-type tabs, **beside** the `role="tablist"` element in a shared wrapper row, never inside it, since a tablist may only contain tabs) doesn't get `role="tab"`/`aria-selected` just because of where it sits. Give it `aria-pressed` instead — real toggle-button semantics — and style `[aria-pressed="true"]` the same as `[aria-selected="true"]` for a consistent active look without claiming a keyboard pattern (arrow-key navigation between tabs) the control doesn't implement.

## Accessibility score gauge

`.app-score` shows a Google Lighthouse accessibility score (0-100) as a ring with the number inside and the band word beside it. Build it with `marinScoreGauge(score, { large })` from `shared/app-shell.js` (also on `window`) rather than writing the SVG by hand:

```js
cell.append(marinScoreGauge(96));                  // table-size
panel.append(marinScoreGauge(96, { large: true })); // stacked, bigger
```

Bands follow Lighthouse: good 90-100, needs improvement 50-89, poor 0-49. Color is never the only signal: the number and band word are always printed, and the ring is `aria-hidden` with "Accessibility score 96 out of 100: Good" in visually hidden text. Don't show a gauge for a failed scan or a missing score, and don't describe a score as WCAG conformance; it is automated testing only. `[data-accessibility-scores]` sections already use this for an app's own score.

## Long lists: Show more

A list that can run past about 100 items draws the first batch and a **Show more** button, never every item at once. A page of every item made 168,000 elements in Marin Mentions and 28,000 in Marin Jobs: the browser froze for seconds on a phone and PageSpeed could not score the page. Three apps had each written their own button, with different words.

```html
<ul class="search-results-list" id="results" aria-label="Contracts"></ul>
<p id="more-row" hidden><button type="button" class="action-button" id="more-button" data-icon="chevron-down"><span id="more-label">Show more</span></button></p>
```

- **The words are one thing:** `Show more (100 of 1,455 left)`: the size of the next batch, then how many are left, with thousands separators. Write them into the `span`. The shell draws the arrow before the span (App Shell 2.12.1 and later keeps it even when an app writes the button's own text, but the span is still the right place).
- **A batch is 100 cards**; use fewer only when each card is heavy (Marin Reach uses 50).
- **The count above the list, Select all, Copy, Download, and any total are of every match,** drawn or not. A filter or a sort starts again at the first batch; clipping, selecting or refreshing keeps what is drawn.
- **Draw it once on load.** The data and the filter column arrive in either order, so one step draws, after both are in. Sorting only sorts; the choice of a new order calls the draw itself. Marin Jobs sorted, drew, then drew again when it set up the filters: 200 cards for a list of 100. Drawing once cut blocked time from 242 to 171 ms in local tests. Test it by holding the data back until the filter column is ready and counting the cards added.
- **Add the next batch under what is there** (`insertAdjacentHTML("beforeend", ...)`), so nothing on screen moves or loses its place. When the last batch is drawn the button goes; move focus to the first new item, not back to the top of the page.
- **Nothing hidden is written per item.** A menu with 75 options on every card was 110,000 of Mentions' 168,000 elements: write a card's detail (a menu, a table, a source record) when the card is opened or chosen.
- **A card list under the page title has a heading above it** (a visually hidden `h2`), because the card titles are `h3`.

Marin Budget's Contracts page, Marin Mentions, Marin Jobs and Marin Reach are the working examples.

## Large data: the first items in the page

A list with thousands of items (Marin Mentions has about 4,000 mentions in a file of several megabytes) puts its first items in the page itself. The build writes the newest 100 for the default view into the deployed HTML (`build/first-cards.js` in Marin Mentions, between `<!-- first-cards:start -->` and `<!-- first-cards:end -->`), so the first screen shows with the page and its styles, before any script or data has loaded, and without JavaScript. The page then fetches the full file and replaces them.

- **Why not a small preview file.** A preview file fetched before the full file still scored 67 to 69 on PageSpeed: its estimate of a slow phone counted the first cards as waiting for the large file. Cards in the page score 95 on PageSpeed on a phone and 100 on a computer, with the largest paint at 1.8 seconds on a phone.
- **One function draws a card in both places.** `assets/card.js` runs in the browser and in the build (a small wrapper that works as a script and as `require`), takes what differs as options (the visitor's time zone or Pacific, photos or none) and has no access to the page. The build never rewrites the repository's `index.html`, only the copy it deploys.
- **Say so, and hold what needs everything.** The results line says "Showing 100 of 1,455 results. Loading the rest…" (`shown` and `total` on `<marin-results>`), and the filter column, tabs, Select all, Copy and charts are `inert` (dimmed after 0.4 seconds, so a fast connection does not flicker) until the full file is in. Never filter, count or chart from the first items.
- **Keep them when the full list arrives.** Drawing the same cards again makes new elements, and the browser counts the redrawn first card as a new largest paint, seconds later (Marin Mentions: the card was painted at 1.8 s and again at 9.4 s on a slow phone, so the page scored in the 70s instead of the high 90s). Compare each card to the one on the page (its words, its link, whether it is picked, whether it has a photo; not its markup, because the shell adds attributes to icons) and replace from the first one that differs. A wide screen, which draws photos the built page does not, replaces them.
- **Skip them when they cannot answer.** A link with filters, or one that opens another tab, clears the first items at once.
- **No photos, and room kept for them.** The page as built does not know the screen, so its cards draw no photos (a phone does not load them); a card with one keeps the room it takes on a wide screen (`min-height`), so the cards below do not move.
- **Follow the page's default filter.** The cards built in must be the ones the page shows first with no filters chosen, so they use the same default filter (Marin Mentions: `build/first-cards.js` keeps only "Past 24 hours", the default in `filters.json`). Cards from outside it are replaced when the data arrives and count as a second largest paint.
- **Times are Pacific in the built cards** and the visitor's own once the page draws them.
- **Real content at first paint shows layout shifts that were hidden.** App Shell 2.12.4 reserves the Filters button's column on a phone, which had made the tab row wrap when the button was drawn.

A page that is still large after this draws its list in batches (see "Long lists: Show more").

## Libraries load when they are used

A library that only one feature needs (a spreadsheet reader, a sample-data generator, a map, a zip tool) is fetched when the feature is used: when an Excel file is chosen, when the Map tab opens, when a Synthetic action is picked. Fetch it with a script element, once, and say plainly if it did not load. Marin Magic did this and went from 89 to 100 on a phone, and Anonymizer from 98 to 100. A library that only one tab or view uses (a report builder) is fetched when that view first opens, and files that need each other load in order. On a slow connection, every file fetched with the page delays the data file. Marin Mentions moved its chart library (since replaced by the shell's charts) and its three report files out of the page, 95 KB in all: the first card painted at 1.0 seconds instead of 1.65 on a slow phone, and the full list arrived half a second sooner. A library the first screen needs is `defer`red; a script in the head with no `defer` blocks the page, and `vendor/marinos/audit-a11y.py` (App Shell 2.12.3 and later) notes it.

## Record list

A `[data-record-list]` element loads a JSON file and draws the records that match as the result cards the apps use (see "Cards"). It lets one app's records appear on another app's page without a copy of that app's code. It loads the first time it becomes visible, using the same `hidden` check as the Updates feed, so it works inside a tab section. Key numbers and charts (below) load the same way, and a file used by several of them on one page is fetched once.

```html
<section id="reach" data-tab-section="reach" hidden>
  <div data-record-list data-app-name="Reach" data-noun="engagements"
       data-src="https://reach.example.gov/data/engagements.json" data-records="records"
       data-match="agencies" data-value="Community Development Agency"
       data-title="eventName" data-meta="date,location" data-card-status="status" data-text="project" data-sort="date"></div>
</section>
```

| Attribute | Meaning |
|---|---|
| `data-src` | Required. The JSON address. It can be on another site that allows reading it. `{date:-29}` is the UTC date 29 days ago and `{date:0}` today. |
| `data-records` | Dot path to the list of records. Leave out when the file is the list. |
| `data-match`, `data-value` | Keep a record when this field equals the value, or contains it when the field is a list. Leave out to draw every record. |
| `data-exclude` | `field=value`. Drop the records whose field equals the value (or lists it), before anything is drawn or counted. Key numbers and charts take it too. Use it to leave out one kind of record, such as `sourceType=social`. |
| `data-title` | Required. The field shown as the card heading. |
| `data-link` | A field holding an http or https address. The heading becomes a link to it. |
| `data-link-template` | Instead of `data-link`: an address with `{field}` parts filled from each record (values are encoded), such as `https://example.org/app/?engagement={id}`. Use it when the target app opens one record from its address. |
| `data-meta` | Comma-separated fields shown under the heading, joined by a dash. `field:words` adds words after the value (`redirects:visits` reads "5 visits"). |
| `data-hidden-path`, `data-hidden-text` | A flag that, when true, withholds the list and shows the text instead, for a service that hides small counts. |
| `data-text` | A field shown as a short description under that line. |
| `data-card-status` | A field shown as the card's status. |
| `data-sort`, `data-sort-order` | Sort field, and `desc` (default) or `asc`. |
| `data-limit` | Most cards drawn. Default 24; the status line says how many were left out. |
| `data-empty-text` | Said instead of "No … found." when nothing is left to draw. Use it when a filter (`data-match`, `data-exclude`) can leave a list empty for a reason a person cannot see. |
| `data-src` with several files | Several addresses separated by spaces: their records are joined (a file that cannot be read is skipped unless none can). `data-unique` names the field that makes two records the same one, so a record in two files is drawn and counted once. Key numbers and charts take both. |
| `data-columns` | `2` or `3`: draw the cards in that many columns on a wide screen, one on a narrow one. Pick a `data-limit` that is a multiple of it so the last row is full. |
| `data-group`, `data-group-link`, `data-group-date`, `data-group-noun` | One card for each value of a field (an array field counts each value) instead of one for each record: the value as the heading, how many records it has (`data-group-noun` names them) and the dates they span (`data-group-date`). `data-group-link` is the address the heading links to, with `{value}` replaced by the value. Newest first. Use it for a list of campaigns drawn from their events. |
| `data-timeframe` | The date field. The status line then says how far back the records go, from the oldest: "(last week)", "(last month)", "(last 3 months)" or "(since Jan 5, 2026)". |
| `data-app-name`, `data-noun` | Words for the status lines: "Loading Reach…", "2 engagements.", "No engagements found.", "Reach could not be loaded right now." |

Field names can be dot paths. Values are always set as text, never as HTML. A `YYYY-MM-DD` value is shown as a long date, and a full date and time as the short form the console shows ("Nov 2, 4:12 PM", Pacific time). `marinCard` draws the cards. Tested by `tests/browser_record_list.py`.

## Key numbers

A `[data-key-numbers]` element shows a few numbers as the apps' stat cards (`.mm-stats-kpis`). They are either numbers a service already added up, or numbers counted from the records. It loads the first time it becomes visible.

```html
<div data-key-numbers data-app-name="Links"
     data-src="https://example.org/api/summary?from={date:-29}&to={date:0}"
     data-fields="period_redirects:Visits,tracked_links:Links"
     data-hidden-path="meta.suppressed" data-hidden-text="Too few visits to show."></div>

<div data-key-numbers data-app-name="Mentions" data-src="monitors/marin-cda.json" data-records="items"
     data-compute='[["count","Mentions"],["unique","Unique sources","source"],["count","Social","sourceType","social"]]'></div>
```

A key-number tile is a card: its number is the title (1.25rem, bold, the link) and its words are one line of text under it (1rem, regular). In a key number on a page you build yourself (`.mm-stats-kpi`) the number is first and is the link; the words that name it sit at the base of the card as plain text, not as the link.

`data-src` is required, with `data-fields` or `data-compute`. `data-fields` is `field:Label` pairs; a field is a dot path under `data-path` (default `data`). `data-compute` is a JSON list counted from the records (with `data-records`, `data-match` and `data-value` as in the record list): `["count","Label"]` counts the records, `["count","Label","field","value"]` counts those whose field equals the value, and `["unique","Label","field"]` counts the different values. `data-hidden-path` names a flag; when it is true the numbers are withheld and `data-hidden-text` is shown, for a service that hides small counts. Numbers get thousands separators, and values are set as text.

## Wrapped slide

A team's year in numbers, one idea per card: huge numbers, few words, strong color and big shapes (Marin Pulse, Wrapped). It breaks the card rules on purpose, so it is its own component, not an `.app-card`. Pages are generated from a team's Wrapped file; nobody writes this markup by hand.

```html
<div class="wrapped-grid">
  <section class="wrapped-slide" id="earmarks" data-wrapped-type="metric" data-wrapped-theme="accent" aria-labelledby="earmarks-title">
    <h2 id="earmarks-title">Bringing it home.</h2>
    <div class="wrapped-slide__top">
      <p class="wrapped-slide__eyebrow">Legislative Affairs Wrapped</p>
      <p class="wrapped-slide__pill wrapped-slide__count">03 / 06</p>
    </div>
    <span class="wrapped-slide__art" aria-hidden="true"><svg aria-hidden="true" focusable="false">…landmark…</svg></span>
    <p class="wrapped-slide__metric">
      <span class="wrapped-slide__number" data-wrapped-size="long">$4.9 <span class="wrapped-slide__unit">million</span></span>
      <span class="wrapped-slide__label">in state and federal earmarks</span>
    </p>
    <button type="button" class="wrapped-slide__open" data-slides-start aria-label="Fullscreen: Bringing it home." title="Fullscreen" hidden><svg aria-hidden="true" focusable="false">…maximize…</svg></button>
  </section>
  <!-- one section per slide, in order -->
</div>
```

- **The grid.** `.wrapped-grid` puts cards in as many columns as fit, each at least 20rem, and one column on a phone. A card is at least 22rem tall, so it is close to square in the grid, and grows when its words need it. Cards in a row are the same height. Each card is a `section` with the slide id as its `id` and an `h2`, so `#earmarks` jumps to it without JavaScript.
- **Themes.** `data-wrapped-theme` is `primary`, `secondary`, `accent`, `neutral`, `warm`, `earth` or `coral` (no attribute is `neutral`). Each has a background, a text color for every word, and a mark color for a highlighted word, the unit, the pills and the shapes. A summary tile takes a theme the same way. Never a hex value in the data.
- **The Wrapped palette.** Wrapped slides use a brighter version of each County color, on the same hue, documented as a campaign palette in `marin-digital-standards/brand/color.md`. Bright colors cannot carry white text, so they carry a deep navy from Marin Blue's hue (`--app-wrapped-ink`, `#0b1b2e`). These colors are for Wrapped slides only; nothing else uses them.

| Theme | Background | Words and mark |
|---|---|---|
| `primary` | Navy `#0b1b2e` | white (17.4:1), mark Lime (11.2:1) |
| `secondary` | Sunshine `#ffc21a` (from Gold) | navy (10.7:1) |
| `accent` | Sky `#45a8f7` (from Blue) | navy (6.8:1) |
| `neutral` | the card | body text (16.5:1; 14.4:1 dark), mark the link blue (9.1:1; 8.9:1 dark) |
| `warm` | Tangerine `#ff8a1f` (from Brown) | navy (7.4:1) |
| `earth` | Lime `#c5dc09` (from Green) | navy (11.2:1) |
| `coral` | Coral `#ff7a5c` (from Red) | navy (6.8:1) |

The colors are the same in light and dark mode, and each is 7:1 or more against the dark page. The tokens are `--app-wrapped-<color>` and, per theme, `--app-wrapped-<theme>-bg`, `-text` and `-mark`. `scripts/check-contrast.js` checks text and mark on the background at 4.5:1 in both themes; a pill swaps the two, so it is the same pair.

- **Parts, in markup order.** The `h2` headline first, so a screen reader hears it first. Then `.wrapped-slide__top` and `.wrapped-slide__art`, which CSS `order` draws above the headline. Then the content, then the button that opens it fullscreen. The headline and what follows sit at the foot of the card.
- **Top row.** `.wrapped-slide__eyebrow` (small capitals: the team, or the team and "Wrapped") and a `.wrapped-slide__pill`: the year on the intro and summary, the count ("02 / 06") on the others. The count numbers only metric and comparison slides; the slide show's "Slide 3 of 8" is separate words.
- **Art.** `.wrapped-slide__art` holds the slide's Lucide icon, large, in a shape of the mark color. Its shape changes from card to card (a circle with a halo, a tilted square with a dot, a thick ring), so a grid never repeats one look. It is `aria-hidden` and adds no meaning. The intro also gets three stripes (Tangerine, Sky, Lime) along its foot.
- **Intro slide** (`data-wrapped-type="intro"`). A big two-line `h2` with one word in `.wrapped-slide__mark` ("Legislative Affairs <mark>Wrapped</mark>"), then the description as `.wrapped-slide__text`.
- **Metric slide.** A `p.wrapped-slide__metric` with `.wrapped-slide__number` and `.wrapped-slide__label`. The label reads well after the number.
- **Numbers size by length.** Up to three characters ("38", "40+") a number is the biggest, `clamp(3.5rem, 40cqi, 16rem)`. Four or more ("$4.9", "2026") get `data-wrapped-size="long"`, `clamp(3rem, 28cqi, 11rem)`. A word after the number ("million") goes in `.wrapped-slide__unit`, on its own line at a little under half the size, in the mark color. The generator decides both from the number's display text.
- **Comparison slide.** A `ul.wrapped-slide__metrics` of two `li.wrapped-slide__metric`: two equal numbers side by side, each label under a rule. With `.wrapped-slide__metrics--lead` the first number is the slide and the second sits in a small round badge beside its words ("10 bills signed", then "3 … that we opposed weren't").
- **Summary slide** (`data-wrapped-type="summary"`). A big `h2` with a marked word ("That's a <mark>wrap.</mark>"), then `ul.wrapped-slide__tiles`: one `li.wrapped-slide__tile` per highlighted slide, in that slide's theme, its number in `strong` and its words in `span`. A tile is a size container, so its number fits its own width and never breaks a word. The last tile, `.wrapped-slide__tile--closing`, holds the closing line and hashtag.
- **Sizes follow the card, not the screen.** The card is a size container, so the same markup fills a grid column, a phone, or the whole screen in the slide show with no extra class. Nothing runs past the card at 320 px, 200% text or wide text spacing. The card clips its shapes with `overflow: clip`, never `hidden`.
- **Icons.** From `vendor/icons/lucide/`, inline and `aria-hidden`: `landmark`, `mail`, `calendar-days`, `scroll-text`, `presentation`, `heart`, `circle-check`. Shapes are plain CSS; no images.
- **The card opens fullscreen.** `.wrapped-slide__open` is one button that covers the whole card, so a click or tap anywhere on it opens the App Shell's slide show at that card (`data-slides-start`). It is named "Fullscreen: <headline>" by `aria-label` and `title`, shows the fullscreen icon in the card's corner, tints the card on hover, and draws its focus ring just inside the card's edge. It is `hidden` in the markup and the slide show shows it, so without JavaScript the grid is the whole page and its words can be selected. On a list of Wrapped (one card per team), the same class is an `<a>` named for the Wrapped, so the whole card links to its page.
- **Focus.** The ring is the card's own text color (4.5:1 or more on every theme), because the shared blue ring vanishes on a blue card. In forced colors cards, tiles, pills and buttons keep a border, the stripes are left out, and the ring is `Highlight`.
- **Print.** Each card stays whole on a page and keeps its colors.
- **The slide show** (one card at a time in a full-screen dialog, Previous and Next, `?slide=<id>`) is the App Shell's job, not Marin UI's.

Tests: `tests/fixtures/wrapped.html` (all eight Legislative Affairs slides) and `python3 tests/browser_wrapped.py` (grid, sizes, art hidden, 44 px target, focus ring, nothing cut off at 320 px, text spacing and 200% text, forced colors, axe in light and dark).

## Charts

**Every chart comes from the shared component, and no app draws its own.** `marincharts.js` draws it as SVG, with no outside library. It ships in the App Shell beside `marinos.js` (`vendor/marinos/marincharts.js`; the source is Marin UI's `shared/marincharts.js`), and the shell loads it when the first chart is shown, so a page with no chart never fetches it. Marin UI's `charts.html` shows every kind.

**No app carries a chart library**, and Marin UI holds no copy of one. The shell no longer reads `data-chart-lib`: a chart that names it is drawn by `marincharts.js` and shows a warning to remove it. The shell's `audit-charts.py`, in each app's `scripts/check.sh`, fails when a chart library's file, license, package or notice comes back, or a page loads one (see "Charts" in `marin-app-shell/docs/components.md`). Marin Budget, on hold, keeps its older shell and its copy of Chart.js until it moves.

### In HTML: `[data-chart]`

```html
<div class="mm-stats-grid">
  <div data-chart data-app-name="Mentions" data-src="monitors/marin-cda.json" data-records="items"
       data-chart-title="Mentions over time" data-kind="line" data-date="publishedAt" data-bucket="day"></div>
  <div data-chart data-app-name="Mentions" data-src="monitors/marin-cda.json" data-records="items"
       data-chart-title="Top sources" data-kind="bar" data-group="source"></div>
</div>
```

| Attribute | Meaning |
|---|---|
| `data-src`, `data-records`, `data-match`, `data-value` | As for the record list. |
| `data-chart-title` | Required. The card heading, and the start of the chart's name for screen readers. |
| `data-kind` | `line` (default) counts records per day or month; `bar` ranks values, as horizontal bars. |
| `data-date`, `data-bucket` | Line. The date field, and `day` (default) or `month`. Days and months with nothing stay on the line as zero. Days are Pacific. |
| `data-group`, `data-top` | Bar. The field to rank (a list field counts each value) and the most bars (default 10). |
| `data-sum` | Add up this field instead of counting records, for rows a service already added up by day. |
| `data-axis` | The first column's name in the chart's table, CSV and JSON. Default "Date" for a line, "Name" for bars, "Label" for amounts. |
| `data-series-name` | The column name of the counts. Default the app's name (`data-app-name`). |
| `data-hidden-path` | As for key numbers. When the flag is true the chart is left out, since the key numbers beside it say why. |
| `data-unit` | Optional. What the value axis counts, when the title does not say it ("Mentions per day", "Percent of households"). Shown beside the axis and in the table's caption. |
| `data-table="none"` | Leave out the Data table under the chart. Only when the same numbers are in a table right beside it. |
| `data-empty-text` | Words for a chart with nothing to draw. |
| `data-hide-empty` | Hide a chart drawn from records when there is nothing to draw, instead of saying so. Use it for a teaser chart above a list that already says it is empty. |
| `data-inline` | Instead of `data-src`: the id of a `<script type="application/json">` in the page that holds the amounts (below). Nothing is fetched but `marincharts.js`. |
| `data-kind="columns"` or `"bars"` | With `data-inline`: vertical columns, or horizontal bars. Both start at zero. |
| `data-kind="pie"`, `data-stacked` | Not drawn yet: the chart shows its empty words and a warning. They come with Marin Budget's move. |

**Amounts the page already holds** (a budget) are drawn from a block in the page, so the chart and the table beside it come from the same figures:

```html
<script type="application/json" id="types-spec">{"labels": ["Salaries and Benefits", "Services and Supplies"],
  "series": [{"name": "FY 2025-26", "values": [16125624, 4611103]}, {"name": "FY 2026-27", "values": [17890809, 4911771]}],
  "format": "currency", "unit": "Dollars"}</script>
<div data-chart data-inline="types-spec" data-chart-title="Expenditure by type" data-kind="columns"></div>
```

`format` is `currency` (axis and bar values in $K, $M and $B, the readout and the table in whole dollars, a minus sign for decreases) or `number`. `unit` is the optional axis label. There is no `summary` option: the sentence under the title is made from the numbers (below). A missing value is `null`, never zero: a line has a gap and the table says "No data".

A `[data-chart]` box is empty until the shell runs, then its card's chart area is an empty `div` until `marincharts.js` loads. Hold both in the app's CSS, by kind: `[data-chart]:empty` at about the whole card's height, and `[data-chart] > .app-card > div:empty` at about the chart's (Marin Pulse, on a phone: 19rem for a line, 18rem for a few budget bars, 28rem for ten bars, 24rem for columns, and more on a wide screen).

### In JavaScript: `marinChart`

For a chart that changes with filters. The app draws the card and its heading; the chart goes in the element. Calling it again with new data redraws the same chart.

The element is empty until the chart code has loaded, so hold its space in the app's CSS with a `min-height` near the drawn chart's height, on `:empty` (Mentions: 20rem for a line, 25rem for ten bars). Without it the cards below jump when the chart arrives (Mentions' Stats: layout shift 0.27 without it, 0.09 with it).

```js
const chart = await marinChart(element, {
  title: "Top sources",
  kind: "bars",                // "line", "bars" or "columns"
  labels: ["Marin IJ", "Point Reyes Light"],
  series: [{ name: "Mentions", values: [120, 85] }],
  format: "number",
  unit: "Mentions",              // optional axis label
  table: true,                 // false only when the same numbers are in a table beside it
  axis: "Source",
});
```

A series may also have `margins` (a margin of error for each value, drawn as a line with caps and given as "± n" in the table) and `texts` (each value's label as words, such as "52.4%"). `chart.rows()` gives the table, `chart.picture()` a PNG and `chart.svgText()` an SVG file; the shell's Copy and Download use them.

### What every chart does

- **The result in words, made from the numbers.** A sentence under the title says what the chart shows: each series' total, a line's total and its peak, or the largest value and how many are shown ("Largest: Novato at 61.2%, of 30 shown."). Code writes it from the data on every redraw. It is never written by hand or by AI, and an app cannot pass one: a written sentence goes stale when the data changes. The same rule holds for the readout.
- **Data table.** Under every chart is a closed "Data table" (a native `details`), with the same numbers in a table that sorts by any column. It opens for printing and closes after. It is left out of Copy (the chart's own Copy and Download have the numbers). `data-table="none"` or `table: false` removes it, only when the same table is right beside the chart.
- **Values.** Bars show their value at the end. Columns show it when it fits. A chart draws at most 100 bars or 800 points; past that it draws the first ones and says "Showing the first 100 of 230."
- **Readout.** Every chart has a readout that works with a mouse, a tap and the arrow keys (Home and End too). Escape closes it. It names the point, where it is ("3 of 30") and, on a line, the change from the point before ("up 4 from Nov 2", "same as Nov 2"), all worked out from the data. The chart is one tab stop with a thick focus outline, not one per point, and the readout is spoken.
- **Words.** Long names wrap onto more lines and are never cut off. When a name cannot fit under its column, every few labels are shown and the readout and table hold them all. The words are 7:1 on the card.
- **Size and color.** The chart is drawn again when its width, the text size or the color scheme changes, and when a chart drawn while hidden is shown. Nothing is lost at 320 pixels wide or 200% text: bars put their names above them when there is no room beside.
- **Names and tables.** The SVG is `role="img"`, named by the title and described by the sentence. The Data table holds the same numbers and is refilled on every redraw.
- **Unit.** With a `unit`, columns and lines show it above the value axis and bars show it under the numbers, wrapped when long.
- **Series colors** are `--app-chart-1` to `--app-chart-6`: County palette colors only (`marin-digital-standards/brand/color.md`), each 3:1 or more on a card in light and dark. Light mode is Blue, Black, Brown, Green, Red, Dark Gray; dark mode is the dark-mode accent, Gold, Dark Gray, Green, Red, Light Gray, since Black fails on the dark card and Light Gray and Gold fail on white. In light mode the first three also differ in lightness. `scripts/check-contrast.js` fails a color that is off the palette or under 3:1. Use the fewest series the question needs.
- **Named directly, not by color alone.** Several lines are named at their ends, level with their last point, when there is room; otherwise a legend names them. The first group of columns names its series under each column, and the first row of bars beside each value ("FY 2025-26: $16M"), with a legend in the same order as the bars. Each line also has its own dash. No texture fills, gradients or 3D. In Windows high contrast mode, marks and words take the system colors.
- **Copy and Download.** Put `<marin-actions context="chart" for=".chart-block" expand=".chart-block">` on the block that holds the chart: Copy offers Image, Text, Markdown and JSON, and Download PNG, SVG, CSV and JSON. Every chart has Copy, Download and Fullscreen: never limit them with `actions`, and always set `expand` (`audit-actions.py` lists a chart that does not). The picture and the SVG file have the card's background and the title above the chart, so they explain themselves when pasted. Copying all the charts of a page is an item of the page's Copy and Download menus (Charts, Charts (PNG)), never a separate button.
- **A chart in a report or another preview is the same chart**, from `marinChart`, never drawn another way.
- **Safe.** Data reaches the page only as text (`textContent`, never `innerHTML`); the chart works under a policy of `script-src 'self'; style-src 'self'`.
- **No animation**, no zoom or pan, and no other kinds (area, donut, scatter).

Tested by Marin UI's `tests/marincharts.test.js` (the layout: zero, missing, negative, all the same, one value, very large, 57 labels, long names, several series, narrow, the made sentence, the readout's position and change, the unit) and the App Shell's `tests/browser_charts.py` (values, the sentence, the Data table's sort and print, keyboard, pointer, every Copy and Download format, 320 px at 200% text, dark mode, high contrast, redraw after hidden, a strict content security policy, axe-core).

## Text: where the words come from

Every word a person sees in an app comes from a word list, the app's data or a schema file the shell draws from (home, cards, filters, search, tabs). Page markup and scripts hold keys, not sentences. The rule and why it matters are in marin-digital-standards `product-design/schema-first.md`; how to write the words is `content-design/interface-writing.md`.

- **Word lists** follow `schemas/text.schema.json`. The App Shell's own is `marin-app-shell/src/text.json`; an app's is `text.json` next to its page. Each entry is a key and its words: `"status.filtersReset": "Filters reset."`.
- **Keys** start with where the words show: `page`, `tabs`, `form`, `action`, `status`, `error` or `empty`, then one or more lowerCamel parts (`action.copyLink`).
- **Slots** are named in braces and filled when the words are used: `"Loading {app}…"`. `{app}` is always the app's name. A number in a slot is written the way the page's language writes numbers.
- **Plurals** are forms of one entry, picked by `count`: `{ "one": "{count} result", "other": "{count} results" }`. A language that has more forms (Spanish has `many`) gives them in its own file.
- **A note for writers** goes in the entry, never on the page: `{ "text": "Filters reset.", "note": "Said after Reset filters." }`.
- **The schema checks** what it can: no period at the end of a `tabs`, `action` or `form.*.label` entry, never "view" in one, "Marin County" not "County of Marin", no emoji, no stray spaces, an ellipsis as one character ("Loading…", not "Loading...") and "canceled" with one l. The shell's `build-text.py` adds sentence case and the key checks below.
- **An app may change a shell entry** only where the shell marks it `overridable` (the noun in "No {things} found."). It cannot change other shell wording.
- **Other languages** are sibling files with the same keys and a `lang` (`text.es.json`, `"lang": "es"`). `build-text.py --check` fails when a translation has a key the English list lacks or misses one, and lists keys whose English changed since the translation was made.

In the page, a place for words names its key, and `build-text.py` writes the words in when the app builds, so they show with no script:

```html
<h2 data-text="upload.heading"></h2>
<button type="button" data-text-aria-label="action.clear" data-text-title="action.clear" data-icon="x"></button>
```

A place for words holds words only. Code, a line break or a "required" mark sits in its own element beside a `<span data-text>`, and help text names a button by its words, without bold (Marin Zipper's About section is the example).

In a script, `marinText("status.results", { count: 3 })` gives "3 results." and `marinText.parts(key, { link })` keeps an element in a slot. The App Shell's `audit-text.py` lists words typed into pages, scripts and build scripts; each app starts from a baseline that only goes down.

**No-JavaScript and loading lines.** Every app has the same two: `page.noscript` ("Turn on JavaScript to use {app}.") and `page.loading` ("Loading {app}…"). An app whose people need more adds one line under each, `page.noscriptMore` and `page.loadingMore` (what the tool needs, or how long a large file takes). It adds to the standard line and never replaces it.

## Tabs

A `.tab-list` row of `.tab-button` items switches the view of one page (List, Calendar, Map). The styles are here; the shell draws an icon on a tab that has `data-icon`.

```html
<div class="tab-list" role="tablist" aria-label="Views">
  <button type="button" class="tab-button" role="tab" aria-selected="true">List</button>
  <button type="button" class="tab-button" role="tab" aria-selected="false">Map</button>
</div>
```

- **The chosen tab is solid.** It is marked with `aria-selected="true"`, or `aria-pressed="true"` on a toggle, `aria-current="page"` on a tab that is a link, or `aria-current="step"` in a short flow.
- **Its words are never bold.** Bold words are wider, so the tabs beside them would move each time another is chosen.
- **In high contrast mode the chosen tab has an outline,** because the solid background is gone there. The focus ring is separate and sits outside it.
- **An app writes none of this CSS.**
- **A row of tabs that switches panels comes from `tabs.json`** (`schemas/tabs.schema.json`): each list's id, the key of its name, and its tabs in order, each with an id, the key of its name and an optional icon. The App Shell's `build-text.py` draws the list between `<!-- BEGIN generated tabs: list-id -->` and `<!-- END generated tabs -->`, with `#tab-{id}` buttons that control `#panel-{id}`. The app writes one panel per tab (`<div id="panel-create" role="tabpanel" aria-labelledby="tab-create">`); the shell shows the chosen one and sends `marin-tab`. A toggle beside the tabs (see "Tab sections") stays hand-written.

Tested by `tests/browser_tabs.py`.

## Sub-tabs

A `[data-subtabs]` group inside a tab section splits it into panels. It holds a `[data-subtabs-nav]` of links and `[data-subtab]` panels; each link is `#` plus a panel's `id`, and a link to the tab section itself means the first panel.

```html
<section id="mentions" data-tab-section="mentions" hidden>
  <div data-subtabs>
    <nav data-subtabs-nav aria-label="Mentions sections"><a href="#mentions">Home</a><a href="#mentions-stats">Stats</a></nav>
    <div id="mentions-home" data-subtab>…</div>
    <div id="mentions-stats" data-subtab hidden>…</div>
  </div>
</section>
```

One panel shows at a time: the one the hash names, or contains an element the hash names, else the first. The nav marks the current link with `aria-current="page"`. A hash that names a panel opens its tab section without the shell scrolling to it. Record lists, key numbers and charts in a hidden panel load when it is first shown. Tested by `tests/browser_record_list.py`.

## Forms

A form's fields come from `form.json` (`schemas/form.schema.json`), and the App Shell's `build-text.py` draws them, so every app's fields have the same labels, help lines, required marks, error lines and 24px targets, and their words come from the word lists.

```json
{ "schemaVersion": "1.0.0", "forms": [{ "id": "link", "fields": [
  { "id": "destination-url", "type": "url", "label": "form.destination.label", "placeholder": "form.destination.placeholder",
    "required": true, "error": true, "autocomplete": "url" },
  { "id": "staff-level", "type": "range", "label": "form.staffLevel.label", "more": "form.staffLevel.more",
    "min": 0, "max": 100, "value": 50, "ends": { "min": "form.staffLevel.low", "max": "form.staffLevel.high" } }] }] }
```

- **A group** (`forms[]`) is the fields drawn in one place: `<!-- BEGIN generated form: link -->` and `<!-- END generated form -->`. The page keeps its own `<form>` element, headings, cards and layout around it.
- **A field** is `.app-field`: its label, the control (`id` is the control's id and name), a help line (`help`, `.app-help-text`, always shown and read with the field), more help behind an info button beside the label (`more`, `.app-field__more` with `aria-expanded`, and `.app-field__more-panel`), and an error line (`error: true`, `#{id}-error`, `.app-error`) that the app fills.
- **Types:** `text`, `number`, `email`, `url`, `tel`, `date`, `time`, `range` (with `ends`, the words under each end, `.app-range__ends`), `file` (with `accept`), `select` and `radio` (with `choices`; a radio group is a `fieldset.app-choices` whose legend is the label, each choice a `.app-choice` box), `checkbox` (`.app-check`, the box and its words one target) and `textarea`.
- **Limits:** `required` (the label shows the shell's "required" mark), `min`, `max`, `step` (a whole step gives a phone's number keys), `maxLength`, `autocomplete`, and a starting `value`.
- **Words** are keys: a label is a `form.*.label` key (sentence case, no period), the rest `form.*` keys.
- **Not here:** fields a script adds and removes (a row per person) take their words from `text.json`; a screen that is not a form (a grid, a canvas, a drop zone) keeps its markup and takes its words from `text.json`.

## Form control borders

Text inputs, date inputs, selects, checkboxes and radio buttons take their border from `--app-control-border` (through Pico's `--pico-form-element-border-color`), which keeps the edge of a control at 3:1 or better in both themes (WCAG 1.4.11). Do not use `--app-border` for a control; it is the light divider for cards and tables. `node scripts/check-contrast.js` checks the pair.

## Home screen and offline

The App Shell does this for every app: home-screen install, offline use and updates. An app turns it on with `pwa:` in `marin.yml` (`offline: none`, `shell` or `full`, picked in the spec) and installs the shell again. Never write a worker, manifest or icons of the app's own, and never copy another app's.

- How to turn it on, what install writes and how it is checked: "Install, offline and updates" in `marin-app-shell/docs/integration.md`.
- The rules (the three modes, what is never saved, updates that never lose work): `marin-digital-standards/product-design/home-screen-and-offline.md`.

## Updates feed

The Updates section comes from Marin App Shell (`<marin-app-info>`, "Updates" in the shell's `docs/components.md`). It lists the app's merged pull requests, 10 at a time up to 100. The words follow `marin-digital-standards/content-design/release-notes.md`.

## Security page

Any `[data-security-json="security.json"]` section lazy-loads that file (same origin, same repo — no cross-repo call, unlike Updates) the first time it becomes visible and renders only the `publicSecurity` block from it: profile, last-reviewed date, controls, and data declarations. It never renders the rest of the document, so internal configuration (exceptions, CSP directives, monitoring detail) stays out of the public page.

```html
<section id="security" class="app-card" data-tab-section="security" data-security-json="security.json" hidden>
  <h2>Security</h2>
  <h3>Application security</h3>
  <p data-security-status class="app-help-text" role="status" aria-live="polite" aria-atomic="true">Loading security information&hellip;</p>
  <div data-security-content></div>
</section>
```

Both `[data-security-status]` and `[data-security-content]` are required inside the section. An app with no `security.json` yet gets a plain "not yet published" status, not an error. Visibility is detected the same way as Updates (the section's `hidden` attribute), so it works with the tab-sections pattern or any custom hash routing. Link to files with **relative** paths (`.well-known/security.txt`, `security.json`), never root-absolute ones: apps are GitHub Pages project sites under `/<repo>/`, so `/.well-known/…` resolves to the org root and 404s.

## Document set outline (left navigation of documents)

A document that belongs to a set (a page of a guide, a regulation in a manual, a procedure in a collection) has one left navigation that shows the set, its groups and its documents, with the one being read marked. It is the same on every kind of document, so a person who learns it on one finds it on the next. A course and its lessons use it the same way: the course is the set, and its lessons are the documents. Marin Docs is the reference (`marin-docs/scripts/doc-nav.js` and `marin-docs/doc-nav.css`).

**Three levels.**

1. The set: its title, linking to the list page of the set. A set whose first group already links to its start page (a guide's Overview) may leave the title out.
2. Groups inside the set: a guide's parts, a manual's sections, a collection's departments. A set with few documents (about 8 or fewer) is one plain list with no group names.
3. Documents in each group: one link each, in the order the source gives (not alphabetical, unless the set has no order of its own). The document being read has `aria-current="page"` and is bold. Exactly one link per page is current.

The sections of the document being read are not in this navigation. They stay in the right column, "On this page" (see above), so the left navigation is the same on every page of the set.

**The data.** The navigation is built from what the set already knows, never a new list to keep by hand:

```
{ "set":    { "name": "Personnel Management Regulations", "href": "./" },
  "groups": [ { "name": "Section 1: General and Administration",
                "items": [ { "label": "PMR 1: Purpose & Authority", "href": "pmr-1.html", "current": false } ] } ] }
```

The build reads the order and the groups from the data it already uses (a guide's `groups`, the `hasPart` order of a manual, the department of a procedure) and writes the markup, so there is nothing to keep in step. The navigation needs no script; the only script is the phone button below.

**Markup.** `<aside class="doc-nav" aria-label="…">`. A group is a `<div>` with an `<h2>`, or, in a long set (the 29 regulations), a `<details>` with a `<summary>` that is open only for the group holding the current document. Do not remove the `details` behavior with script; it works without JavaScript.

**Layout.** Three columns on a wide screen: navigation 14rem, content, "On this page" 15.5rem, with the navigation sticky and scrolling inside its column when it is taller than the screen. Under 850px the navigation sits above the content in a bordered box. On a phone (720px and under) the box starts closed, like "On this page": a full-width button at its top (`.toc__toggle doc-nav__toggle`, `aria-expanded`, `aria-controls` on the groups) names the set and, under it, the document being read, and opens the rest (`data-doc-nav="open"` on the box). Wider, the button is hidden and the navigation is always open. A small script adds the button (`marin-docs/doc-nav-toggle.js`, loaded by the markup `doc-nav.js` writes); without JavaScript the navigation stays open. At 375px the closed box is 78px tall (442px open on a regulation). A view that needs the full width (a flow chart) hides both side columns.

**Search inside the set.** Under the set title there is a search that looks only through that set: `<marin-search mode="nav" src="search.json" for="…">` (see "Search"). A set's list page has the same search above its cards, with `mode="set"`. The text is in one file for the set, built with the pages. Only listed documents are in the file: a document left off the lists is left off the search too.

**Previous and next.** At the foot of a document in an ordered set (every page of a guide, every regulation in the manual, every listed procedure), a `nav.doc-pager` with a Previous and a Next link, each with the title of the document it goes to (`marin-docs/scripts/doc-pager.js`). The order is the set's own order, crossing group boundaries (the last regulation of one Section is followed by the first of the next). The first document has no Previous and the last has no Next; a set of one draws nothing. A page in the "Reference" group (a glossary) is part of the set but not in its order, so it has no pager and the pager of the last document does not run into it.

**Do not** add a second set of links to the same set in the page (the pager above is the one allowed), write the navigation by hand into a page, or put the sections of the current document under it.

## Document set landing page

The list page of a set of documents (the regulations, the guides, the procedures) is the front door to it: a person sees what is in the set, and can search the whole set. Marin Docs is the reference (`marin-docs/pmrs/`, built by `scripts/build-pmrs.js`).

- **One card for each group of the set**, in the set's order (the four Sections of the regulations), each with the group's name as its heading and its documents listed as links. A card is `.app-card` in `docs-grid docs-grid--2`, one column on a narrow screen. The heading is not a link unless the group has a page of its own. Do not make one card for each document with a summary, and do not hide the documents one click deeper.
- **Only what the data holds.** The names are the data's own. Do not write a summary, a definition or a line of explanation for the cards. A group with no name is a plain list.
- **A search above the cards** (`<marin-search mode="set">`, see "Search") that looks through the whole set. The results replace the cards while there is text in the box.
- **Built from the structured data** the set already has, at build time, as plain HTML, the same data that draws the left navigation (see "Document set outline"). Nothing on the page is written by hand.
- **Spacing.** The source line (the link to where the set comes from) sits 2rem below the cards.
- **A source line is the source and nothing else.** It names the publisher and dataset and links to it. It has no caveat, method note, confidence level or margin-of-error sentence, or definition added to it, on the page or in a copied, downloaded or report version. Put any of that in its own place (a column heading, a Data tab, a measure's definition).
- **A page below the home page has the same shell as the home page**: the header with the app name and the footer (which holds the feedback link), with no breadcrumb. (Marin Budget and Marin Docs are the references.) The left navigation is not drawn on the landing page; the cards are the navigation.
- Only listed documents appear: a document left off the lists is left off the cards, the navigation and the search.

## Printing a document

A document that people print or attach to a case (a regulation, a procedure, a guide page) prints as the document and nothing else. The shared rules are in `shared/app-brand.css` (`@media print`); Marin Docs adds its own navigation and pager to them.

- **Left off the paper:** the navigation (header, left navigation, footer, feedback link, "On this page"), the search boxes, the action buttons and their messages, the previous and next links and the section anchors. `shared/app-brand.css` (`@media print`) leaves off the shared ones and sets the page; the app leaves off only what is its own (Marin Docs' left navigation and pager).
- **What is printed:** the title, the text, the lists and tables, in black on white, filling the page width with no box, border or shadow (`@page` margins of about 2 cm). Headings stay with the text after them (`break-after: avoid`) and paragraphs do not leave one or two lines alone on a page (`orphans: 3; widows: 3`).
- **A link to another site shows its address** in brackets after its text (`a[href^="http"]::after`), because paper has no link. Links inside the app do not.
- **Marked search words are not marked on paper** (`mark.search-hit` has no background).
- **The browser adds** the address of the page, the date and the page numbers. Do not draw them yourself.
- **Print or save as PDF** is the Print button in the page's action buttons (every page has one), and opens the browser's print dialog, where "Save as PDF" is a choice. It is never an item in the Download menu. Do not build a PDF in the app.
- **Test it:** emulate print media and check that the navigation, actions, header and footer are not visible, that the text fills the page, and that a link to another site shows its address; render a PDF of one page and read it.

## Document details

A document that has facts about itself (who prepared it, who approved it, when it applies) shows them in one block near the top, under the title and before the text. Marin Docs is the reference (`marin-docs/scripts/doc-details.js`, used for the regulations; the Overview of a procedure is the same block written by hand).

- **A definition list** (`dl.details`, as in a procedure's Overview) in a `section.doc-details` with an accessible name ("About this regulation"). One row for each fact: the term, then the value.
- **Only what the data holds.** A row appears only when the data has a value for it. Nothing is filled in, worked out, converted or reworded: a date that the source writes as "2005-01" or "02-07-17" is shown as written, and a name keeps the source's own marks. A document with no facts has no block, not an empty one.
- **The terms** are the plain names of what the data says. For dates the data gives a formal name, use the standard's own meaning: "Applies from" (the date the document applies from) and "Version dated" (the date the shown text is valid for). Do not merge two different dates into one row. A document whose text is copied from another source also shows **"Last checked"**: the day the copy was last compared with that source. It is the day of the check, not the date the source changed, and it is a row like the others: shown only when the data records it, never worked out or assumed. Without it the page says nothing about how current the copy is, which is better than a date nobody recorded.
- **Built, not written:** generated from the same data as the page, with one function, so every document of the kind has the same rows in the same order.
- It prints with the document.

## Facts about a thing (definition list)

A list of facts about one thing (the About section of a place or an organization, a document's Overview, a dataset on a Data tab) is a definition list with the class `details`: `<dl class="details"><dt>Name</dt><dd>Value</dd>…</dl>`. It is defined once in `shared/app-brand.css` (a grid of a 10rem term column and the value, one column on a phone), so every app draws it the same way. Marin Docs, Marin Pulse and Marin Census use it.

- **Flat.** Each term is a `<dt>` followed by its `<dd>`, directly inside the `<dl>`. No wrapping `<div>` for each pair, no bordered box, and no class of an app's own (`org-facts`, `facts`) or its own styles for the same list.
- **Only what the data holds.** A row appears only when there is a value. Nothing is filled in or reworded (see "Document details").
- **Not for numbers that belong in a table.** A topic's statistics (an estimate, its margin of error, what it is out of) are a table with a heading for each group, as on a place's page in Marin Census, not a list of terms and values. Where another app shows the same numbers, it uses the same table markup and class names, with every measure the page has, not a chosen few.

## Citing a document

A document that people quote (a regulation, a procedure) has **Citation** in its Copy menu, which copies one line a person can paste into an email, a grievance or a memo. Marin Docs is the reference (`marin-docs/doc-actions.js` gives each `<marin-actions>` its Citation format).

- **The line:** the name of the set the document belongs to, the document or section named the way its own heading names it, the effective date when the data has one, the address, and the day it was copied. For example: `County of Marin, Personnel Management Regulations, PMR 24.3 Formal Grievance (effective 2005-01). https://…/pmrs/pmr-24.html#24-3 (accessed 2026-11-24).`
- **Which part:** the Copy menu's Citation cites the section the address points at when it points at a numbered section (a link that ends `#24-3`), otherwise the whole document. A heading that is not a numbered section (Source) cites the document.
- **At the end of each numbered section: the standard actions, scoped to that section.** A reader who has just read a section is looking at its end, so that is where its actions are, not on the heading and not only in a menu at the top where nobody finds them. It is the same component as the page's own (see "Action buttons"), `<marin-actions context="section">`: a **Copy** menu with **Text**, **HTML**, **Markdown** and **Citation** and a **Share** menu whose Copy link copies the address of the section, all for that section alone. Each button's accessible name says which section ("Copy 24.3, choose a format", "Share 24.3, choose how"). The shell does Text, HTML and Markdown for the element the group names with `for` (`<section id="section-24-3">`), the heading and its text as rich text; the page's script adds Citation as an extra Copy format. Do not make separate "Copy citation" and "Copy text" buttons.
- **Their own status line.** Each section's group has its own status line beside it ("Copied as Markdown.", "Citation copied.", "Link copied.", or the failure), because the status at the top of the page is out of sight from the end of a section. It stays until the next action in that group.
- **Out of what is copied and printed.** The group is a `<marin-actions>`, which the page's own Copy and the print stylesheet already leave out. The Source section and any heading that is not a numbered section have none.
- **How many controls:** a page has only its own sections, so a section group on each is a few dozen at most, the same order of tab stops as the section anchors already are. Only one menu is open at a time. (An earlier version of this section put Citation only in the Copy menu at the top to keep the tab order short, and a later one made two separate buttons. The first hid the function and the second broke the rule that every copy function is a menu item.)
- **Built, not written:** the generator writes the manual's name, the section prefix and the effective date on the actions; the shared script builds the line. Nothing is written by hand into a page.
- A page that cannot copy says so, with the shell's words and a box to copy by hand; it never fails silently.

## Document set glossary

A set of documents that defines terms (the regulations define "Employee", "Probationary Period") has **one glossary page for the set**, built from the set's own list of terms. It is a page of the set, not a shared list across sets: the same word can mean different things in different sets, and a reader of one set wants the definitions that bind it. Marin Docs is the reference (`marin-docs/pmrs/glossary.html`, built by `scripts/build-pmrs.js` from `definitions.jsonld`).

- **The data:** a `DefinedTermSet` with `DefinedTerm`s (`name`, `description`, and `subjectOf`: the section that defines it). The page is built from it and nothing else. Do not hand-write a glossary page for a set whose terms are in data; a hand-written one (the Public Engagement Plan's) is fine until its terms are in data.
- **The page:** the title "Glossary", then terms A to Z in a definition list (`dl.doc-glossary`), a heading for each letter that has a term and an "On this page" list of those letters. Each term's id is its name as a slug, so it can be linked to. The definition is the data's own words, with no added explanation.
- **Where it is defined:** after each definition, a small link to the section that defines it ("PMR 2.1"), taken from `subjectOf`. A term with no such section has no link.
- **In the set:** a "Reference" group in the left navigation, after the groups of documents, holding "Glossary" (and any other page that is part of the set but not in its order). A page in Reference is not in the previous and next order. The list page of the set gets a "Reference" card listing the same links.
- **In the set's search:** each term is an entry in the set's text file, "in Glossary", opened at its entry. A person who types a term finds its definition among the results.
- **Copy, download, print:** like the other pages. It offers the text, HTML and Markdown, and the JSON of the glossary (the terms' data); it has no Citation, because the section that defines a term is the citation.
- **No linking of terms inside the text** unless the set's data says where each use is. A term is not underlined or linked in a regulation just because the word appears.

## Heading sizes

An h1 has one of two sizes, set by two tokens in `shared/app-brand.css`. Nothing else sets an h1 size: an app does not write `font-size` on an h1.

| Use | Class | Token | Size |
|---|---|---|---|
| **App title**: the h1 in the app header | `.app-title` (the shell draws it) | `--app-h1-app` | 1.35rem to 1.75rem |
| **Page title**: the h1 of a page's own content (a document, a guide, a report, a landing page) | `.page-title`, or `.doc-title`, or `.hero h1` | `--app-h1-page` | 1.75rem to 2.25rem |

A page has one h1. The app's home page, and any page that is only the app's tool, has the app title (the h1 in the header) and no second h1 in the content. A page below the home page that has its own title (a guide, a regulation, a procedure, a report) has that title as its one h1, and its header draws the app name as plain text with `title-heading="false"` on `<marin-app-header>` (App Shell 2.9.0 and later). It looks the same; the page's own title is the heading a screen reader finds first, and the app name is still the link home. Section headings (h2 and below) keep their own sizes. `python3 vendor/marinos/audit-h1.py . --fail` (App Shell 2.6.0 and later) lists an app's own CSS that sets an h1 size. An app's own heading class (a gate title, a reader title) sets it with `font-size: var(--app-h1-app)` or `font-size: var(--app-h1-page)` and a media query is not needed, because the tokens already get smaller on a small screen.

## MarinOS menu (banner)

The MarinOS menu in the banner lists the apps from the MarinOS catalog. On a screen 1024px wide or more it opens as a wide panel with the apps in a horizontal grid and more room between them, and "Browse all in MarinOS" along the bottom; on a narrower screen it is a single vertical list. It is the same links and the same disclosure either way: the button reports `aria-expanded`, Escape closes it and returns focus to the button, and the focus order follows the page order. An app marked `"unlisted": true` in the catalog is left out of the menu (App Shell 2.6.0 and later).

## Standard app nav: the app's own tabs only

`#app-nav` holds only the tabs the app genuinely has beyond its default view (for example a multi-step app with Preview and Publish views, or an app with a Data tab). **About, Updates, Security, Accessibility and Tech are not in the header.** The shell puts them in the footer of every app, so people find them in the same place everywhere and the header stays for the task. The footer's first row is the app's links: About first, then the app's own extra links, then Security, Accessibility, Tech and Updates (each only when the app has that section), and Data last. The row below it is one link, `MarinOS`, to the MarinOS homepage; MarinOS itself leaves that row out. An app with no tabs of its own has an empty `#app-nav`, and the shell leaves out the Menu button as well, so the header is just the app's name.

`#app-nav` never includes a link to the app's own default/home view, whether or not that view has its own task-specific name — the header icon/title link (`.app-title-row`, see "App shell" in `app-shell.md`) is the only way back to it.

```html
<!-- An app with no tabs of its own: nothing to write. The shell draws no nav and no Menu button. -->
<marin-app-header app-name="Marin Chat" app-description="Use guided prompts for County work"></marin-app-header>

<!-- An app with its own task tabs lists only those, in a template the shell copies into #app-nav. -->
<marin-app-header app-name="Marin Budget" app-description="…">
  <template data-navigation>
    <a href="#capital">Capital</a>
  </template>
</marin-app-header>
```

The About and Updates sections still exist in the page (`#about`, `#updates`) and the footer links to them; only the header link is gone. The shell's `standard-links` attribute still works for an app that must show a standard page in its header, but the default is none.

Don't add a "Home"/"Start" nav link pointing at the same view the header icon/title already links to — that's a duplicate, not a convenience.

**The header icon/title links to the app's own root URL (`./` on the home page, `body[data-app-root]` below it), not a `#<hash>`.** A hash link to the tab that's already showing doesn't do anything if you're on it but scrolled down — no hashchange fires for a same-hash click, so the page just stays wherever it was scrolled, and clicking it looks like it silently failed. `./` is a real navigation to a clean URL every time, which resets scroll (and all in-page state) on arrival the way "go home" should actually behave. Because `app-shell.js`'s tab-sync only tracks `a[href^="#"]` links (see "Tab sections" above), a `./` link is intentionally outside that system — don't hardcode `aria-current="page"` on it; that status belongs to whichever hash-tab is genuinely active, and `./` isn't one.

**Use "About" — not "Help" — for the app's second, non-task section, everywhere.** This is a single fixed label, not a per-app judgment call: usage instructions, "what this tool is," source/disclaimer content, and anything else that isn't the task itself all belong under one "About" section and heading. The footer link text and the section's own heading must say the same thing ("About" in both). Structure: a plain `<section id="about" class="app-card" data-tab-section="about" hidden>`.

**The default view must be immediately functional.** Whatever tab is shown with no hash (the task itself) should be the working tool — inputs, actions, results — not explanatory copy, source metadata, or how-to instructions sitting above or beside it. Move anything that isn't part of operating the tool into About, even if it's a small block like "where this data comes from" or a topic-link list. A group can span more than one non-adjacent element (give each the same `data-tab-section="about"` value) when About needs to combine usage instructions with metadata like this.

A page below the home page has the same shell as the home page and no breadcrumb. Either it has a `marin-app-info` of its own (About, Security and Updates as sections, as Marin Docs' and Marin Budget's pages do), or its `marin-app-footer` sets `app-url` (`../`) so the footer's About and Updates links open the home page's sections (Marin Pulse, Marin Brand).

## The `doc-updated` line

`<p class="doc-updated">Updated August 18, 2026 at 5:15 PM PDT</p>` shows when a document or tool page's content last changed. This should reflect the page's actual last-commit date and time, not a value typed once and left stale — see each consumer's own tooling for how it keeps this in sync (for example, a `scripts/stamp-updated-dates.js` that derives the value from `git log`, run before committing and checked in CI). `marin-ui` only owns the class's styling here, not a syncing mechanism, since that depends on each consumer's own content/build process — `marin-docs` and `marin-expense` currently carry the canonical copy of that script; copy from one of them rather than reinventing it.

Pin `America/Los_Angeles` explicitly (County of Marin is a Pacific-time organization) with `timeZoneName: "short"` so PST/PDT render correctly across the DST boundary — don't hardcode "PT". Including minutes trades a small amount of CI reliability for real precision: a "dirty" (uncommitted) file is stamped with the moment the script runs, but a "clean" (already-committed) file is checked against its actual commit timestamp, so if more than about a minute passes between running the script and finishing `git commit`, the two can disagree by a minute and fail the CI check. Recovery is the same either way: re-run the script and recommit. Run the script as the very last step before committing to minimize this gap.

## Shared CSS implementation

`shared/app-brand.css` is the executable source of truth. Do not copy a second CSS implementation into this specification. Consumers must vendor the complete versioned bundle and record the installed release in `BRAND_VERSION`.

The shared CSS must include OS-controlled light and dark tokens, the MarinOS banner, icon/title treatment, gold title-copy border, cards, the in-flow feedback link, Docs heading anchors, active table-of-contents state, responsive behavior, print behavior, visible focus, and reduced-motion handling.

`--marin-gold` fails contrast as a foreground color (1.91:1 against white) — it's a background/decorative-border accent only (the title-copy border and `.callout`-style left-border stripes above are the sanctioned uses), never text, an icon fill, or a border implying meaning on its own. Use `--app-accent` for anything that needs to read as interactive or semantically meaningful. See `marin-digital-standards/brand/color.md`.

## Stylesheets that import stylesheets

A browser keeps a file by its address, so a page's `styles.css?v=<stamp>` does not refresh the files that stylesheet imports. Every `@import` carries the same stamp (`@import url("../shared/styles.css?v=<stamp>")`), written by the build after everything else (`scripts/stamp-css.js`), and the stamp is made from the styles with the stamps taken out, so it only changes when a style does.
