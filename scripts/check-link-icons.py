#!/usr/bin/env python3
"""The link context icons inside shared/app-shell.js must be the vendored Lucide files, exactly."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    script = (ROOT / "shared/app-shell.js").read_text(encoding="utf-8")
    block = re.search(r"const LINK_ICONS = Object\.freeze\(\{\n(.*?)\n  \}\);", script, re.S)
    if not block:
        print("ERROR: LINK_ICONS is missing from shared/app-shell.js", file=sys.stderr)
        return 1
    icons = json.loads("{" + block.group(1).rstrip().rstrip(",") + "}")
    problems = []
    for name, inner in sorted(icons.items()):
        path = ROOT / "vendor/icons/lucide" / f"{name}.svg"
        if not path.is_file():
            problems.append(f"{name}: no vendor/icons/lucide/{name}.svg")
            continue
        source = re.fullmatch(r"<svg\b[^>]*>(.*)</svg>", path.read_text(encoding="utf-8").strip(), re.S)
        if not source or source.group(1) != inner:
            problems.append(f"{name}: differs from vendor/icons/lucide/{name}.svg")
    kinds = re.search(r"const LINK_KINDS = .*?\}\);", script, re.S).group(0)
    files = re.search(r"const LINK_FILE_TYPES = .*?\}\);", script, re.S).group(0)
    used = set(re.findall(r'^\s+\w+: \["([a-z-]+)"', kinds, re.M))
    used |= set(re.findall(r'^\s+\w+: \["[^"]+", "([a-z-]+)"', files, re.M)) | {"external-link"}
    problems += [f"{name}: used but not in LINK_ICONS" for name in sorted(used - set(icons))]
    problems += [f"{name}: in LINK_ICONS but not used" for name in sorted(set(icons) - used)]
    for problem in problems:
        print(f"ERROR: {problem}", file=sys.stderr)
    if not problems:
        print(f"Link context icons match the vendored Lucide files ({len(icons)}).")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
