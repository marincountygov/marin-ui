# Plan: retire the standalone hand-built shell in Marin UI

Status: step 2 (delete `templates/`) is done. Steps 1 and 3 to 6 are not. Delete this file when the work is done.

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
