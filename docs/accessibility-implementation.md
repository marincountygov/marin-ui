# Accessibility implementation

> The underlying *requirements* below are canonically defined in [marin-digital-standards/accessibility](https://github.com/marincountygov/marin-digital-standards/tree/main/accessibility) (mapped to WCAG 2.2 success criteria). What follows here is the corresponding **implementation** — the actual markup, CSS, and JS patterns Marin UI provides to satisfy those requirements. If the two ever disagree, `marin-digital-standards` is the source of truth for what's required; this document is the source of truth for how Marin UI currently implements it.

All generated apps must conform to WCAG 2.2 Level AA. This is not optional. Treat accessibility as an implementation requirement, not a cleanup task.

Build agents must satisfy these requirements:

## Structure and semantics

Use semantic HTML before ARIA.

Required:

```text
one main landmark
proper heading order
labels for all form controls
button elements for actions
anchor elements for navigation
table markup only for tabular data
fieldsets and legends for grouped form options
lists for list content
```

Do not use clickable `div` or `span` elements.

Do not remove native outlines unless replacing them with an equally visible `:focus-visible` style.

## Keyboard accessibility

Every interactive element must be reachable and operable with keyboard alone.

Required checks:

```text
Tab reaches all controls in logical order
Shift+Tab works in reverse order
Enter/Space activate buttons
Escape closes dialogs, popovers, and transient panels
focus moves into opened dialogs
focus returns to the triggering control when dialogs close
no keyboard traps
focused content is not hidden behind sticky headers or overlays
```

### Tabs

Elements with `role="tab"` follow the full ARIA tabs pattern, not just the roles. `shared/app-shell.js` (and the App Shell) provides the keyboard behavior for any `[role="tablist"]` with no per-page JavaScript, so an app only needs the correct markup and its own click handling:

```text
the tablist contains only role="tab" children
one tab is in the Tab order (tabindex="0"): the selected tab, or the first if none is selected
the other tabs have tabindex="-1"
Left/Right arrows move between tabs and wrap around
Home/End move to the first/last tab
moving to a tab selects it when switching is cheap (a filter); otherwise Enter/Space selects
```

A view toggle or link that sits next to the tabs for layout (a "Stats" button) goes beside the `role="tablist"` element, inside a wrapper that carries the row's layout, never inside the tablist itself. Give it `aria-pressed`, not `role="tab"`. See `components.md` ("Tab sections") and `marin-mentions`' `#content-tab-row` for a working example.

### Collapsible filter panel

The Filters button (`button.filter-toggle[data-filter-toggle]`, see `components.md`) has no visible text, so its accessible name is its label: "Filters", plus ", N active" from `data-filter-active`. It exposes `aria-expanded` and `aria-controls`, keeps the same name in both states (the state is `aria-expanded`, and the icon changes with it), and keeps focus when used. A hidden panel is `display: none`, so it is out of the keyboard order and the accessibility tree. Hiding the panel does not change the filters, so the page still says what is active. Anything the results' width controls (a map) listens for `marin-filters-change` and measures again.

### Hidden file inputs

A file input hidden behind a styled button still needs an accessible name, and should stay out of the Tab order so the visible button is the only stop:

```html
<button type="button" id="choose-files-button">Choose files</button>
<input id="file-input" class="visually-hidden" type="file" multiple
       tabindex="-1" aria-label="Choose files to add">
```

## WCAG 2.2-specific interaction requirements

Build agents must account for WCAG 2.2 additions, especially:

```text
focus not obscured
dragging movements must have non-drag alternatives
pointer targets must be large enough or have adequate spacing
users must not re-enter the same information unnecessarily
authentication must not rely on cognitive-function tests alone
help/contact mechanisms must remain consistent where present
```

For micro-apps, use a minimum practical pointer target of:

```css
button,
[role="button"],
input,
select,
textarea,
.app-nav a {
  min-height: 44px;
}
```

## Color and contrast

All text must meet WCAG 2.2 Level AA contrast.

Required minimums:

```text
normal text: 4.5:1
large text: 3:1
meaningful UI components and graphical objects: 3:1
focus indicators: 3:1 against adjacent colors
```

Never convey status by color alone. Pair color with text, icon, shape, or label. The `.app-score` gauge always prints its number and band word for this reason.

Check color pairs in both themes; Lighthouse only tests light mode. **A link's words meet 7:1**: `--app-link` (and `--app-link-hover`), which every plain link already has. **Every tinted state meets WCAG 2.2 AAA (7:1).** A tinted state (a current nav link or step, a focused or hovered menu item, a pressed button or chip, the current topic, the Beta badge) has `--app-tint` behind it (`--app-tint-soft` on hover) and `--app-accent-on-tint` for its text: 7.59:1 and 8.24:1 in light mode, 7.69:1 and 8.88:1 in dark mode. Never mix an accent tint of your own or use the raw `--app-accent` on a tint (about 3.8:1 in light mode); `scripts/check-contrast.js` fails a rule that mixes its own. The Alpha and Live badges darken (light) or lighten (dark) their text to reach 7:1 on their own tints.

```css
.app-nav a[aria-current="page"] {
  background: var(--app-tint);
  color: var(--app-accent-on-tint);
}
```

Bad:

```html
<span class="app-status app-status--red"></span>
```

Good:

```html
<span class="app-status" data-status="error">Error</span>
```

## Forms

Every form control must have:

```text
visible label
programmatic label
help text where needed
clear error message
error association with aria-describedby
required state indicated in text and code
```

Example:

```html
<label for="case-number">
  Case number <span class="app-required" aria-hidden="true">*</span>
</label>
<input
  id="case-number"
  name="caseNumber"
  required
  aria-describedby="case-number-help case-number-error"
>
<p id="case-number-help" class="app-help-text">Use the assigned case number.</p>
<p id="case-number-error" class="app-error" hidden>Enter a case number.</p>
```

Do not use placeholder text as the only label.

`aria-label` / `aria-labelledby` are only valid on elements whose role allows a name. A plain `<div>` can't carry one: give the container a role that does (`role="list"` with `role="listitem"` rows, or `role="group"`), or use a native element.

## Tables

For data tables:

```text
use caption when helpful
use th scope="col"
use th scope="row" where applicable
avoid nested interactive controls where possible
provide accessible names for row actions
support horizontal scrolling on small screens
```

Example:

```html
<div class="app-table-wrap">
  <table>
    <caption>Open review items</caption>
    <thead>
      <tr>
        <th scope="col">Item</th>
        <th scope="col">Status</th>
        <th scope="col">Assigned to</th>
        <th scope="col">Action</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row">Broken link review</th>
        <td><span class="app-status" data-status="open">Open</span></td>
        <td>Unassigned</td>
        <td><button type="button">Review broken link item</button></td>
      </tr>
    </tbody>
  </table>
</div>
```

## Dialogs and modals

Use the native `<dialog>` element where possible.

Requirements:

```text
provide accessible title
move focus into dialog when opened
trap focus only while modal is open
close on Escape
return focus to opener
do not obscure focused controls
```

## Motion and animation

Respect reduced motion.

```css
@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    animation-duration: 0.001ms !important;
    animation-iteration-count: 1 !important;
    scroll-behavior: auto !important;
    transition-duration: 0.001ms !important;
  }
}
```

Do not use flashing content.

## Language and readability

Set document language:

```html
<html lang="en">
```

Use plain, task-focused text.

Heading case and card/page description rules are canonical in [marin-digital-standards/content-design/interface-writing.md](https://github.com/marincountygov/marin-digital-standards/blob/main/content-design/interface-writing.md) — AP-style sentence case at every heading level, one plain-language description sentence per card/page. This content moved out of marin-ui since it's a content-design rule, not a frontend implementation detail; apply it the same way regardless of what's rendering the heading.

Button text must describe the action:

Bad:

```text
Submit
Click here
OK
```

Better:

```text
Save review
Export CSV
Delete draft
Apply filters
```

## Images and icons

All meaningful images need useful `alt` text.

Decorative images must use:

```html
alt=""
```

Icon-only buttons must have accessible names:

```html
<button type="button" aria-label="Delete record">
  <svg aria-hidden="true" focusable="false">...</svg>
</button>
```

## Status messages

Dynamic messages must be announced to assistive technology.

Use:

```html
<div id="app-status-message" role="status" aria-live="polite"></div>
```

For errors requiring immediate attention:

```html
<div role="alert"></div>
```

Do not overuse `role="alert"`.

## WAVE browser-extension testing

Prefer testing a locally served HTTP URL such as `http://localhost:8000/` instead of opening the page with `file://`. If a local file must be tested, enable local-page access for the WAVE extension in Firefox's extension settings. A page that stays gray after WAVE is selected usually indicates that the extension cannot evaluate the local page, not that the site intentionally added an overlay.

Lighthouse accessibility scores for every MarinOS app run weekly through the PageSpeed Insights API and are shown in each app's Accessibility section (from `marin-os`'s `data/lighthouse.json`). Lighthouse tests the live site in light mode only, so check dark mode separately. A score is automated testing and not a conformance claim.

Do not claim that a page "passes WAVE." Record automated findings and complete keyboard, zoom/reflow, contrast, and assistive-technology checks separately.
