# Plan: retire the standalone hand-built shell in Marin UI

Status: done in Marin UI 1.50.0 (templates, docs rewrite, unused header CSS, header audit). Left: the shell takes 1.50.0 and drops its compatibility styles for the removed classes, and the breadcrumb example in `marin-skills/web-design-standards` goes. Delete this file when both are merged. Delete this file when the work is done.

## Why

Every MarinOS app now loads the App Shell, which draws the banner, header and footer from tags (`marin-os-banner`, `marin-app-header`, `marin-app-footer`). Marin UI still ships a second, older way to do the same thing by hand:

- `templates/app/index.html` and `templates/docs/index.html` write the banner, header, footer and feedback link as plain markup.
- `docs/app-shell.md` shows that markup as "the shell", plus a "Docs shell" with `.site-header`, `.header-inner`, `.docs-brand-icon` and a breadcrumb.
- `shared/app-brand.css` styles it (`.site-header`, `.header-inner`, `.breadcrumb-nav`, `.docs-breadcrumb`, parts of `.marinos-banner`).

Nothing reads those templates: the real starting point is `marin-app-template`. The footer rule (`audit-footer.py`) already calls a hand-built footer a defect, so these files teach what the audit rejects, and a reader who copies them brings it back.

## Recommendation

Remove the standalone shell from Marin UI and make the docs describe the App Shell tags only.

1. **Inventory first.** Grep every repo (pages, generators, tests, CSS) for each class before deleting it: `site-header`, `header-inner`, `docs-brand-icon`, `breadcrumb-nav`, `docs-breadcrumb`, `app-header`, `app-identity`, `marinos-banner*`. The shell draws some of these itself (`marinos-banner`, `app-header`), so those stay in the stylesheet; only a class no page or shell output uses goes.
2. **Delete `templates/`.** Point the README and docs at `marin-app-template`.
3. **Rewrite `docs/app-shell.md`** around the tags and attributes (`marin-app-header`, `marin-app-footer`, `app-url`, `feedback-url`), linking to the shell's `docs/components.md` rather than copying its markup. Drop the Docs shell breadcrumb section: apps use no breadcrumbs.
4. **Remove the unused CSS** found in step 1 and the matching entries in `docs/components.md`'s class list.
5. **Check no drift.** Run `scripts/check.sh`, the shell's `scripts/sync_ui.py ../marin-ui` and the shell's checks, and grep again for the old names in the skills, standards, template and shell docs.
6. **Release** as a Marin UI minor version with a changelog entry, then a shell release that takes it (it needs a clean committed Marin UI checkout), then no app change unless step 1 finds an app using a removed class.

## Decisions for the owner

- Delete the templates (recommended) or rewrite them around the App Shell tags. A rewrite would duplicate `marin-app-template`.
- Is the standalone brand bundle (CSS without the shell) still a supported way to build a page? If yes, keep one minimal example and say it is not for apps; if no, remove the standalone markup everywhere.

## Risks

- A removed class may still be used by a generated page or a test. Step 1 exists to find that before deleting.
- Marin UI's own demo page and `scripts/check.sh` may rely on the templates; run the check after step 2.

## Inventory result (2026-12-02)

Searched every repo's pages, generators, scripts, styles, tests and docs (not vendored copies, `dist/`, the demo or changelogs).

**Still drawn by a generator, so the CSS stays until they move:**
- `site-header`, `header-inner`, `docs-brand-icon`, `breadcrumb-nav`: Marin Pulse writes them on 334 generated pages (`scripts/build-organization.js`, the old header with a breadcrumb) and Marin Brand writes them on 5 brand pages (`scripts/build-brand.js`). Both use the shared footer already but still draw the old header by hand. This is the same kind of leftover the footer work removed. Moving them to `marin-app-header` is its own piece of work, with a check like `audit-footer.py` for the header.
- `docs-brand-icon` is also named in the shell's icon-stroke rules and tests, and `breadcrumb-nav` in the shell's compatibility styles; both go when the two generators move.
- `marin-skills/web-design-standards/SKILL.md` shows a `breadcrumb-nav` example, and Marin Docs' browser test and Marin Budget's generated-page test assert the old header is absent (keep those).

**Drawn by the shell or used by apps, so they stay:** `app-header`, `app-header__inner`, `app-identity`, `app-title-row`, `app-title-copy`, `marinos-banner`, `marinos-banner__inner`, `marinos-banner__status`. `docs-layout` is used by Marin Docs and Marin Brand; `docs-toc` by Marin Docs, the skills, the standards and the shell.

**Named only inside Marin UI (CSS and docs), so they can go now:** `docs-breadcrumb`, `docs-description`, `app-logo`. `docs-content` has one CSS rule and a selector in the heading-anchor code (`shared/app-shell.js`, shell `marinos.js`); it matches `.content` as well, so remove it only with that code.

**Revised steps:** do step 3 (rewrite `docs/app-shell.md`) and remove `docs-breadcrumb`, `docs-description` and `app-logo` from the CSS and class list now. Keep `.site-header`, `.header-inner`, `.docs-brand-icon` and `.breadcrumb-nav` until Marin Pulse and Marin Brand draw `marin-app-header`.

## Decision for the owner

Move Marin Pulse's and Marin Brand's generators to `marin-app-header` first (recommended, as with the footer), or leave the old header in place and document it as supported.
