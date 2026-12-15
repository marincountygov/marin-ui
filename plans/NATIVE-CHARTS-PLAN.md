# Native charts plan

Reviewed 2026-12-10 against the local copy of every repo.

Status 2026-12-15: step 1 is built and merged, and ships in App Shell 3.12.0 with Marin UI 2.5.0 (`marincharts.js`, 11.5 KB compressed, over the 10 KB target because of the result sentence, the Data table and the readout's position and change). Every app but Marin Budget is moving to 3.12.0. Step 2, the Mentions pilot, is next once those merge. The "before and after" measures and the hand tests with VoiceOver and NVDA are part of step 2.

Step 2, 2026-12-15: the Mentions pilot is built and waiting to merge (marin-mentions `native-charts`), with Mentions taken off the Chart.js entry in `approved-dependencies.json` (marin-digital-standards `mentions-native-charts`, merged after Mentions). The measures pass (below). Decided 2026-12-15: the hand tests (VoiceOver, TalkBack, NVDA) move to a future testing plan. Step 2 merges on the measures below, and steps 3 and 4 do not wait for the hand tests. Until they are done, no chart is said to "meet AAA". The old `summary` example is gone from Marin UI's `marincharts.js` and the shell's `marinos.js` (marin-app-shell `chart-space-note`), with a new `audit-actions.py` rule that every chart has Copy, Download and Fullscreen; both go out in the next shared release.

Step 3, 2026-12-15: Pulse and Links are merged (marin-pulse and marin-links `native-charts`), with the text spacing fix (marin-ui and marin-app-shell `chart-text-spacing`). Every label, value and order matches the old charts (Pulse: 47 charts on 27 tabs of 12 sample pages; Links: every chart in 4 Stats views, from the test's data). Chart.js, its license and notice are gone from both. Every chart has Copy, Download and Fullscreen under its heading; Links' PNG buttons are gone. Both hold each chart's space while it loads (Pulse's chart draw moves the page by 0.02 or less, where Chart.js moved it by up to 1.0; Links by 0.001). axe-core: 0 in light, dark, high contrast and 320 px. Found on the way: with WCAG text spacing, long chart labels were cut off. Fixed in `marincharts.js` (marin-ui and marin-app-shell `chart-text-spacing`), so it reaches the apps with the next shared release. Also fixed in Links: the Stats choices scrolled sideways at 320 px with 200% text, and its Short URL tables could not be scrolled by keyboard.

Step 4, 2026-12-15: Census is merged (marin-census `native-charts`). Its report charts come from `marincharts.js`, with each margin of error marked on its bar, each bar's own words ("12.1%", "$120,000") and the margin's level in the line under the axis ("Percent, ± 90% margin of error"), where the old legend had it. Every label, value, margin and order matches the old charts (15 charts in 4 reports: bars and columns, margins on and off, up to 30 places). The app's own sentence is gone: the report's chart sentence is the shared code's. Each chart has Copy, Download and Fullscreen under its heading, so it passes the next release's `audit-actions.py`; its picture for the report's Copy and Download is made as soon as the chart is drawn. Each chart's space is held while it loads (layout shift 0.019, the same as with Chart.js). Chart.js, its license and notice are gone, so the page no longer loads 71 KB of chart code on every visit. axe-core: 0 in light, dark, both high contrast modes and 320 px at 200% text with wide spacing, with the readout and Data table open. Found on the way: at 320 px with 200% text, a bar chart's unit line and a long hyphenated name ("Lagunitas-Forest Knolls") were cut off, and the numbers under the bars could touch. Fixed in `marincharts.js` (marin-ui and marin-app-shell `chart-text-wrap`), so it reaches the apps with the next shared release.

Step 5, 2026-12-15: built and waiting to merge (marin-app-shell and marin-ui `remove-chart-library`). The shell no longer reads `data-chart-lib`: every `[data-chart]` is drawn by `marincharts.js`, and one that still names it gets a warning to remove it. Copy and Download no longer read a Chart.js chart. Pie and stacked charts show their empty words and a warning until step 6. Marin UI's master copy of Chart.js, its license, the Chart.js charts in `shared/app-shell.js` and their test page are gone. The new `audit-charts.py` ships in the shell's `dist/` and fails when an app carries, loads or imports a chart library (Chart.js, D3, ECharts, Highcharts, Plotly and the like), names `data-chart-lib`, or lists one in `package.json` or `THIRD_PARTY_NOTICES.md`; an app's own `assets/chart.js` that calls `marinChart` (Census) passes. The shell and Marin UI run it in their own checks, and `sweep-apps.py` runs it on every repo and lists a `scripts/check.sh` that does not run it, so each app adds the line when it takes the next shared release. Every repo passes it but Marin Budget, which is on hold and keeps its older shell and Chart.js. Merged 2026-12-15.

Shared release, 2026-12-15: Marin UI 2.5.1 and App Shell 3.13.0, installed in every app but Budget, and each app's `scripts/check.sh` runs `audit-charts.py` (branches `release-2-5-1`, `release-3-13-0` and `shell-3-13-0`). Testing the release at 320 px with 200% text and a wide font found two more chart fixes, now in 2.5.1: a series name too wide for the key wraps inside the chart, and names under columns and lines clear the lowest axis number. The sweep lists nothing but Budget. Next: step 6, when Budget comes off hold.

## Goal

Draw every MarinOS chart with our own small SVG code and stop shipping Chart.js. This is the first library to go in the wider work to carry less outside code (now `marin-budget/plans/DEPENDENCY-REDUCTION-PLAN.md`).

## The short version

- Chart.js is the only charting library in use. Every copy is the same file, version 4.5.1: 209 KB, or 71 KB compressed.
- Five apps draw charts with it: Mentions, Links, Census, Pulse and Budget. Docs still carries a copy that nothing loads. Marin UI holds the master copy.
- We already have one shared chart component, `[data-chart]`, written in Marin UI and shipped in App Shell. Pulse uses it for every chart. We change what is inside it instead of starting a new project.
- The apps need only lines and bars. No page the five apps build uses area, donut, scatter, zoom or pan.
- The new code must stay small. If it passes 15 KB compressed, or the pilot is worse than today, we stop and keep Chart.js.

## What we have today

| App | Charts | Kinds | How they are drawn | Needs beyond plain bars and lines | Effort |
|---|---|---|---|---|---|
| Mentions | 6, on Stats | Line, ranked bars | Own code in `assets/app.js` | Redraws as filters change, copies all charts at once, hourly labels | Medium |
| Links | 6, on Stats | Line, ranked bars | Own code in `assets/stats.js` | Two lines on one chart, hidden small counts | Medium |
| Census | Made in Reports, up to 30 bars each | Bars, columns | Own code in `assets/chart.js` | Margin of error marks, value labels, pictures inside reports | High |
| Pulse | 921 on 284 pages | Line, ranked bars, bars, columns | Shared component | Up to 3 series side by side, values below zero on 6 charts | Low |
| Budget | 1,382 on 809 pages, plus charts drawn in its tools | Bars, columns, stacked, pie | Shared component and five files of its own | Selecting bars, bars that are links, pie, up to 57 labels | High. On hold |
| Docs | None | None | Unused copy of Chart.js | Delete it | Very low |

The other repos have no charts.

### Problems to fix on the way

- **Colors too faint.** In light mode, three of the nine shared series colors miss the 3:1 contrast that graphics need: orange (2.25), light blue (2.31) and light gray (2.85). Dark gray misses it on dark cards (2.29). Orange is the second series, so it is on the 162 Pulse charts that have more than one. The second line in Links is 1.91.
- **Values only on hover.** Exact values show in a tooltip that needs a mouse or a tap. Someone using a keyboard cannot reach them on the chart.
- **No data table.** The skills call for a hidden table behind each chart. The shared component, Mentions and Links do not make one. Pulse's budget charts have a table on the page.
- **Dark mode.** The shared component does not redraw when the color scheme changes.
- **Loaded too early.** Census and Links load Chart.js with the page, even when no chart is opened.

## What we will build

### One file

`marin-ui/shared/marincharts.js`, shipped by App Shell as `vendor/marinos/marincharts.js`, the way `card.js` is shared today.

- It stays out of `marinos.js`, which every app loads, because most apps have no charts.
- The shell loads it when the first chart comes into view, from its own folder. Pages no longer name a chart library.
- It has three parts:
  1. **Layout:** takes the data and a width, and returns a list of shapes and words. It never touches the page, so Node can test it.
  2. **SVG painter:** puts those shapes on the page with `createElementNS` and `textContent`.
  3. **Picture painter:** puts the same shapes on a canvas for Copy image and PNG. The picture is ready at once and uses the page's fonts, with no change to the content security policy.

### Two ways to use it

- **In HTML:** `[data-chart]`, with the same attributes and the same data block as now. Pulse's data does not change.
- **In JavaScript:** one call for charts that change with filters. Calling it again redraws the chart.

```js
marinChart(element, {
  title: "Top sources",
  kind: "bars",
  labels: ["Marin IJ", "Point Reyes Light"],
  series: [{ name: "Mentions", values: [120, 85] }],
  format: "number",
  unit: "Mentions"   // optional
});
```

There is no `summary`: the sentence under the title and the readout's words are made from the numbers by code, never by hand or AI.

The data shape is the one `data-inline` already uses. Census adds `margins` and `texts` to a series for margin of error marks and value labels. A missing value is `null`, never zero.

### Chart kinds

| Build now | Build when Budget returns | Do not build |
|---|---|---|
| Line, one or two series | Stacked bars and columns | Area, donut, scatter |
| Horizontal bars, with one or more series | Pie, or bars in its place | Zoom, pan, animation |
| Columns, with one or more series | Selecting bars, and bars that are links | Plugins, themes, general settings |
| Margin of error marks and value labels | | |

### How each chart works

- The card, heading, action buttons and main blue stay as they are.
- Bars show their value at the end. Columns show it when it fits.
- Lines and charts with several series have a readout that works with a mouse, a tap and the arrow keys. Escape closes it. The chart is one tab stop, not one per point.
- Long names wrap onto a second line. They are never cut off.
- The chart redraws when its width, the text size or the color scheme changes.
- A hidden table holds the same numbers and is refilled on every redraw.
- Copy, Download and Expand offer the formats they do now. SVG download starts working, because there is now an SVG to save.

## Accessibility

MarinOS's standard is WCAG 2.2 AA. Charts also meet the AAA rules that apply to them:

| Rule | What it means for a chart |
|---|---|
| 1.1.1 Text alternative | A name and a sentence with the real result, plus the hidden table |
| 1.4.1 Use of color | Series are named and differ by more than color, such as a dashed line |
| 1.4.6 Contrast, AAA | Words are 7:1 |
| 1.4.11 Graphic contrast | Bars and lines are 3:1 against the card, in light and dark |
| 1.4.4 and 1.4.10 Zoom | Nothing is lost at 200% text or 320 px wide |
| 1.4.13 Hover content | The readout can be closed, and stays until the person moves on |
| 2.1.3 Keyboard, AAA | Everything works without a mouse |
| 2.4.13 Focus, AAA | The focus outline is thick and clear |
| 2.5.5 Target size, AAA | Controls are 44 px. The shared action buttons follow their own standard |
| 2.3.3 Motion, AAA | There is no animation |

Windows high contrast mode must work too. Passing an automated scan is not proof. Do not say a chart "meets AAA" until someone has tested it by hand with VoiceOver and NVDA.

Without JavaScript, the tables on Pulse's budget pages still show the numbers. Mentions, Links and Census need JavaScript for their data already, so this plan does not change that.

## Security

- Data reaches the page only as text. No `innerHTML`, no `eval`, no inline styles in markup.
- A chart draws at most 100 bars or 800 points. Past that it draws the first ones and says how many are shown.
- A value that is not a number is treated as missing. A bad data block shows the normal error line.
- The content security policies stay as they are.

Chart.js has been a fixed local copy that pulls in no other packages, so removing it is a modest security gain. The bigger gains are speed, accessibility and one set of chart code.

## Testing

Use the tools we have: Node tests, Playwright and the shell audits.

- **Layout, in Node:** zero, missing, negative, all the same, one value, very large, 57 labels, long names, several series. Axis steps are round numbers.
- **Browser, on one example page in Marin UI:** values match the data, keyboard, 320 px, 200% text, dark mode, high contrast, redraw after hidden, and every Copy and Download format.
- **Old against new:** the same data through both. Labels, values and order must match exactly.
- **By hand, in the pilot:** VoiceOver with Safari, NVDA with Firefox or Chrome, and a phone.

Measure before and after on the pilot: kilobytes loaded, time to draw on a slowed phone profile, and the page's Lighthouse scores. These have not been measured yet.

## Moving the apps

**Both can run at once.** A chart that still has `data-chart-lib` uses Chart.js. A chart without it uses the new code. Each app moves in its own pull request, and undoing that pull request puts the old charts back.

| Step | Work | Repos | Estimate |
|---|---|---|---|
| 1 | Build `marincharts.js`, the example page and the tests. Pick series colors that pass. Update the chart rules (below). Delete the unused copy in Docs | marin-ui, marin-app-shell, marin-docs, marin-skills | 1 day |
| | The new code goes out in a shared release | | |
| 2 | Pilot: Mentions Stats. Measure and test by hand | marin-mentions | Half a day |
| | **Decision: go on, fix, or stop** | | |
| 3 | Pulse, then Links | marin-pulse, marin-links | Half a day |
| 4 | Census, with margin of error marks and report pictures | marin-census | Half a day |
| 5 | Remove Chart.js support from the shell and the master copy from Marin UI. Add an audit that fails if a chart library comes back | Shared repos | 2 hours |
| 6 | Budget, when it is off hold: stacked, pie, selecting, links | marin-budget, marin-ui | 1 to 2 days |

Why Mentions first: it is one public page with both main kinds, filters, dark mode and Copy all. If the new code handles that, Pulse is mostly a rebuild of its pages.

Budget keeps its own older copy of the shell and Chart.js, so step 5 does not break it. It cannot take the newer shell until step 6 is done.

### Go on after the pilot only if

- Every label, value and order matches the old charts.
- `marincharts.js` is 15 KB compressed or less. The target is 10 KB.
- Charts draw as fast as before, or faster, and Lighthouse scores do not drop.
- The accessibility table above passes. The hand tests come later, in their own plan.
- The shared file is one that someone new could read and change.

### Pilot results: Mentions Stats, 2026-12-15

Measured on one fixed copy of the test data, old (main) and new side by side, three runs each.

| Measure | Chart.js | marincharts.js | Pass |
|---|---|---|---|
| Labels, values and order, 6 charts in 2 time ranges | | All 12 the same | Yes |
| Chart code, compressed | 70.5 KB | 11.5 KB | Yes, under 15 KB; over the 10 KB target |
| Opening Stats, CPU slowed 4x (past day / all data) | 213 / 209 ms | 141 / 193 ms | Yes |
| Lighthouse phone, Stats, CPU slowed 16x | 68 to 70 | 73 to 74 | Yes |
| Blocking time | 250 to 410 ms | 150 to 190 ms | Yes |
| Largest paint | 5.1 s | 4.8 s | Yes |
| Layout shift | 0.10 to 0.12 | 0.09 | Yes, once each chart's space is held while it loads (0.27 without) |
| axe-core, light, dark, high contrast, readout and tables open, 320 px at 200% text with wide spacing | | 0 on the charts | Yes. The Stats tab fails contrast in dark high contrast mode, on main too: the shared tab style, not the charts |
| Keyboard: one tab stop a chart, thick outline, not hidden, Escape closes the readout | | Yes | Yes |
| VoiceOver on a Mac, TalkBack on Android, NVDA on Windows | | Not done | Moved to a future testing plan |

What changed in Mentions: the six canvases became empty elements that `marinChart` draws into; the app's own chart theme, sizing, summaries and color-scheme redraw were deleted; the page's Copy on Stats takes each chart's title, its made sentence and `picture()`; each chart's buttons moved under its heading and gained Fullscreen; Chart.js, its license and notice were removed. Learned: an element `marinChart` draws into is empty until the code loads, so the app holds its space with a `min-height` on `:empty` (now in `docs/components.md` and the marinos-optimization skill). Pulse's `[data-chart]` cards should get the same in step 3.

### In each app

1. Save pictures and numbers from the old charts.
2. Switch to the shared component, and delete the app's own drawing code.
3. Remove `summary` from the app's chart data; the component writes the sentence from the numbers.
4. Give every chart the full chart buttons, as on `charts.html`: `<marin-actions context="chart">` right under the chart's heading, with no `actions` list and with `expand` on its card, so it has Copy, Download and Fullscreen. Replace any button of the app's own (Links' PNG Download). The shell's `audit-actions.py` lists a chart that leaves one out, from the next shared release; Census must fix its report charts when it takes that release.
5. Delete `vendor/chart.min.js`, `vendor/CHART_LICENSE.md` and the Chart.js line in `THIRD_PARTY_NOTICES.md`.
6. Update the app's tests, `AGENTS.md` and docs that name Chart.js or look for a `canvas`.
7. Search for `Chart.js`, `chart.min`, `window.Chart`, `getChart` and `data-chart-lib`. Nothing should be left.

## Rules that must change in step 1

Our own guidance says to use Chart.js and bans hand-made SVG, because apps once drew charts their own way and they did not match. The rule stays, with a new target: **every chart comes from the shared component, and no app draws its own.**

- `marin-ui/docs/components.md`, "Charts (canvas)"
- `marin-ui/SYNCING.md`, app-owned libraries
- `marin-app-shell/docs/components.md`, "Charts"
- `marin-skills/marin-app-builder/SKILL.md`, "Charts" and "Stats"
- `marin-skills/app-maintainer/SKILL.md`, third-party code
- `marin-skills/accessibility-review/subskills/web.md`, charts
- `marin-skills/data-visualization-skill`: `accessible-chart-alternatives.md` and `tables-and-dashboards.md`
- `marin-digital-standards/security/dependencies.md`, the chart library example, and `approved-dependencies.json`, the Chart.js entry (approved until 2027-06-30)

Until an app moves, its Chart.js charts are still correct. The rules must say so.

## Done when

- No active repo ships Chart.js, apart from Budget while it is on hold.
- Every chart in the moved apps comes from `marincharts.js`.
- Every moved chart shows the same numbers as before.
- The audit runs in each app's checks.
- This plan is deleted, and what people need to know is in `docs/components.md`.

## What changed from the first draft

- **No new project.** The draft proposed a `marinos-charts` folder with about 15 files. One shared file does the job.
- **The inventory is done.** It is the table above, not a separate `CHART-INVENTORY.md`.
- **No six new documents.** The facts go in `docs/components.md` and the standards we have.
- **Fewer chart kinds.** Progress, area, donut and scatter are out. Nothing uses them.
- **SVG for every chart.** The draft mixed HTML bars and SVG. One way of drawing keeps Copy and Download pictures working.
- **No build-time drawing for now.** SVG has to be laid out for a known width and text size. Pulse's budget pages already have the numbers in tables.
- **AAA is a short list.** It names the rules that apply to charts.
- **A stop rule.** The draft assumed we would finish.
