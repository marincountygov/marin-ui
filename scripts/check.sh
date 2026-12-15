#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
SHELL_DIR="$ROOT_DIR/../marin-app-shell"
RUN_BROWSER=0
case "${1:-}" in
  '') ;;
  --browser) RUN_BROWSER=1 ;;
  -h|--help)
    printf 'Usage: bash scripts/check.sh [--browser]\n'
    exit 0
    ;;
  *) printf 'Unknown option: %s\n' "$1" >&2; exit 2 ;;
esac
command -v python3 >/dev/null 2>&1 || { printf 'ERROR: Python 3 is required.\n' >&2; exit 1; }

bash -n "$ROOT_DIR/scripts/check.sh"
if [[ -f "$SHELL_DIR/scripts/install.py" ]]; then
  python3 "$SHELL_DIR/scripts/install.py" --check "$ROOT_DIR"
else
  printf 'SKIP: marin-app-shell is not next to this repo; shell integrity was not checked.\n' >&2
fi
# The button audit ships with the shell release; use the installed copy so it matches the installed shell.
python3 "$ROOT_DIR/vendor/marinos/audit-buttons.py" "$ROOT_DIR" --fail
# Lists copy, download, file reading and upload code that does not use the shell's helpers; it must list nothing.
python3 "$ROOT_DIR/vendor/marinos/audit-shared-helpers.py" "$ROOT_DIR" --fail
# Heading levels, form field names and the main landmark (App Shell 2.11.0); it must list no problems.
python3 "$ROOT_DIR/vendor/marinos/audit-a11y.py" "$ROOT_DIR" --fail
# Outside code must be on the approved list (marin-digital-standards/security/dependencies.md). GitHub runs this on every pull request too.
if [[ -f "$ROOT_DIR/../marin-app-shell/scripts/audit-dependencies.py" && -f "$ROOT_DIR/../marin-digital-standards/security/approved-dependencies.json" ]]; then
  python3 "$ROOT_DIR/../marin-app-shell/scripts/audit-dependencies.py" "$ROOT_DIR" --fail
else
  printf 'SKIP: marin-app-shell and marin-digital-standards are not next to this repo; outside code was not checked.\n' >&2
fi
# Every page that loads the shell draws the shared footer (App Shell 2.15.0); it must list no problems.
python3 "$ROOT_DIR/vendor/marinos/audit-footer.py" "$ROOT_DIR" --fail
# And the shared header (App Shell 2.16.0).
python3 "$ROOT_DIR/vendor/marinos/audit-header.py" "$ROOT_DIR" --fail
python3 "$ROOT_DIR/vendor/marinos/audit-links.py" "$ROOT_DIR" --fail
# Every action and sort button comes from <marin-actions>, <marin-sort> and marinSortTable (App Shell 2.23.0); it must list nothing.
python3 "$ROOT_DIR/vendor/marinos/audit-actions.py" "$ROOT_DIR" --fail
python3 "$ROOT_DIR/vendor/marinos/audit-descriptions.py" "$ROOT_DIR" --fail
# No chart library: the shell draws every chart. The installed copy once the shell ships it, the shell next to this repo until then.
if [[ -f "$ROOT_DIR/vendor/marinos/audit-charts.py" ]]; then
  python3 "$ROOT_DIR/vendor/marinos/audit-charts.py" "$ROOT_DIR" --fail
elif [[ -f "$ROOT_DIR/../marin-app-shell/scripts/audit-charts.py" ]]; then
  python3 "$ROOT_DIR/../marin-app-shell/scripts/audit-charts.py" "$ROOT_DIR" --fail
else
  printf 'SKIP: marin-app-shell is not next to this repo; chart libraries were not checked.\n' >&2
fi
python3 "$ROOT_DIR/scripts/check-filters.py"
python3 "$ROOT_DIR/scripts/check-home.py"
python3 "$ROOT_DIR/scripts/check-cards.py"
python3 "$ROOT_DIR/scripts/check-search.py"
python3 "$ROOT_DIR/scripts/check-link-icons.py"
if command -v node >/dev/null 2>&1; then
  node "$ROOT_DIR/scripts/check-contrast.js"
  node --test "$ROOT_DIR/tests/card.test.js" > /dev/null
  node --test "$ROOT_DIR/tests/marincharts.test.js" > /dev/null
fi
bash "$ROOT_DIR/scripts/check-consumer.sh" "$ROOT_DIR"

if [[ "$RUN_BROWSER" == 1 ]]; then
  python3 "$ROOT_DIR/tests/browser_filter_panel.py"
  python3 "$ROOT_DIR/tests/browser_record_list.py"
  python3 "$ROOT_DIR/tests/browser_steps.py"
  python3 "$ROOT_DIR/tests/browser_link_context.py"
  python3 "$ROOT_DIR/tests/browser_menu.py"
  python3 "$ROOT_DIR/tests/browser_tabs.py"
  python3 "$ROOT_DIR/tests/browser_home.py"
  python3 "$ROOT_DIR/tests/browser_cards.py"
  python3 "$ROOT_DIR/tests/browser_charts.py"
else
  printf 'SKIP: Browser tests not requested; run with --browser to include them.\n'
fi
printf 'Requested checks completed successfully.\n'
