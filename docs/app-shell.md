# App shell

Every MarinOS page below is drawn by the MarinOS App Shell (`marin-app-shell`), not written by hand: the skip link, the MarinOS banner, the app header, the footer and the feedback link are tags. Start from `marin-app-template`, which has them, and see the shell's `docs/components.md` for every attribute. Marin UI supplies the styles those tags use.

Every page of an app includes:

```text
skip link
MarinOS banner linking to the directory
app header (the app name, a link home)
main landmark
shared footer, with the one feedback link above its border
visible focus styles
color mode that follows the user's operating-system preference through `prefers-color-scheme`
```

The shell:

```html
<head>
  ...
  <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 48 48'%3E%3Crect width='48' height='48' rx='10' fill='%23000'/%3E%3Cg fill='none' stroke='%23e5b53b' stroke-width='3.2' stroke-linecap='round' stroke-linejoin='round' transform='translate(9,9) scale(1.25)'%3E%3Crect width='7' height='7' x='3' y='3' rx='1'/%3E%3Crect width='7' height='7' x='14' y='3' rx='1'/%3E%3Crect width='7' height='7' x='14' y='14' rx='1'/%3E%3Crect width='7' height='7' x='3' y='14' rx='1'/%3E%3C/g%3E%3C/svg%3E">
</head>
<body data-app-id="APP_ID" data-app-root="./">
  <a class="skip-link" href="#main">Skip to main content</a>
  <marin-os-banner></marin-os-banner>
  <marin-app-header app-name="App Name" app-description="Short description of what this app does.">
    <template data-icon><svg viewBox="0 0 24 24"><!-- simple product icon --></svg></template>
  </marin-app-header>

  <main id="main" class="container app-main" tabindex="-1">
    <div id="app-status-message" class="visually-hidden" role="status" aria-live="polite"></div>
    <!-- app content -->
  </main>

  <marin-app-footer app-name="App Name"></marin-app-footer>
  <script src="./vendor/marinos/marinos.js" defer></script>
</body>
```

- **Icon:** a simple, meaningful inline SVG in `<template data-icon>`. It is decorative (the app name next to it is the accessible name). Do not use an app logotype block.
- **App name link:** the shell draws the app name as a link to the app's root, which makes the icon and name double as "home", so `#app-nav` never needs a Home tab. It links to `./` on the home page and to `body[data-app-root]` on a page below it (`../` one folder down, `../../` two). A page below the home page sets `data-app-root`.
- **Favicon:** the same mark as the favicon, through the inline SVG data URI above. Do not add a separate `.ico` or PNG file.
- **Banner:** `marin-os-banner` draws the MarinOS mark, the word "MarinOS" with the Alpha marker, and a click-to-open menu of every current MarinOS app with a "Browse all in MarinOS" link (the `.menu` component, see `components.md`). The list comes from the MarinOS catalog; do not copy it.
- **Footer and feedback:** `marin-app-footer` draws the MarinOS group, the app's group and one feedback link. A page below the home page that has no `marin-app-info` sets `app-url="../"` (or `../../`) so the footer's About and Security links open the home page's sections; an app with its own approved form sets `feedback-url` (a full `https://` address). A script that generates pages writes the same tags, never hand-built markup. `audit-footer.py` and `audit-header.py` (shipped in `vendor/marinos/`) list a page or a generator that does not.
- **Not sticky:** no header, banner or footer is `position: sticky` or fixed; page-level navigation stays in the page flow. The "On this page" sidebar (`.toc`, `.docs-toc`) is the one sticky exception: a side reference list that scrolls beside the reader is a different, accepted pattern.

## Pages that hold a document

A document or reference page (a guide, a regulation, a procedure) has the same shell as every page, with the header saying `title-heading="false"` so the page's own title is its one `h1` and the app name is plain text that still links home. There is no breadcrumb: the app name links home, and links to a page's parents are part of its content. The content sits in `main.page`:

```html
<main id="main" class="page" tabindex="-1">
  <div class="docs-layout">
    <article class="content">
      <h1 class="doc-title">Document title</h1>
      <p class="doc-description">One-sentence, plain-language description.</p>
      <p class="doc-updated">Updated August 13, 2026</p>
      <div class="doc-actions">
        <div class="menu">
          <button type="button" class="doc-action menu-toggle" aria-expanded="false" aria-controls="share-menu-panel">Share<svg class="menu-toggle__caret" aria-hidden="true" viewBox="0 0 24 24"><path d="m6 9 6 6 6-6"/></svg></button>
          <div id="share-menu-panel" class="menu-panel" hidden><button type="button" data-action="share">Copy link</button></div>
        </div>
        <span class="doc-action-status" role="status" aria-live="polite"></span>
      </div>
      <section class="section" id="overview"><h2>Overview</h2><p>...</p></section>
    </article>
    <aside class="toc" aria-label="On this page"><h2>On this page</h2><ul><li><a href="#overview">Overview</a></li></ul></aside>
  </div>
</main>
```

`app-shell.js` wires the Share button (`[data-action="share"]`, copies the current URL, reports through the nearest `.doc-actions .doc-action-status`), the "On this page" active-section tracking (`.toc`, same behavior as `.docs-toc`), and heading anchors (`.content`, same as `.docs-content`) generically, with no per-page JavaScript.

Keep the "Updated" date accurate to real edit history, not a value typed once: see Marin Docs' `scripts/stamp-updated-dates.js` for the mechanism. Marin UI does not own that script because it depends on each app's own content process.
