#!/usr/bin/env python3
"""Check schemas/home.schema.json against the example files.

Every tests/fixtures/home/valid-*.json must pass and every invalid-*.json must fail.
An app can check its own home.json with: python3 check-home.py path/to/home.json
"""
import json
import sys
from pathlib import Path

try:
    from jsonschema import Draft202012Validator
except ImportError:
    sys.exit("ERROR: the jsonschema package is required (pip install jsonschema).")

ROOT = Path(__file__).resolve().parent.parent
schema = json.loads((ROOT / "schemas" / "home.schema.json").read_text(encoding="utf-8"))
Draft202012Validator.check_schema(schema)
validator = Draft202012Validator(schema)


def extra_problems(data):
    """What a schema cannot say: an id or an address used by two cards."""
    found = []
    cards = [c for c in data.get("cards", []) if isinstance(c, dict)]
    for label, key in (("id", "id"), ("address", "href")):
        values = [c.get(key) for c in cards]
        for value in sorted({v for v in values if v and values.count(v) > 1}):
            found.append(f"the {label} \"{value}\" is used by more than one card")
    return found


def errors(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    found = [f"{'/'.join(str(p) for p in e.path) or '(top)'}: {e.message}" for e in sorted(validator.iter_errors(data), key=lambda e: list(e.path))]
    return found + extra_problems(data)


if len(sys.argv) > 1:
    failed = False
    for arg in sys.argv[1:]:
        for error in errors(arg):
            failed = True
            print(f"{arg}: {error}")
    sys.exit(1 if failed else 0)

problems = []
for path in sorted((ROOT / "tests" / "fixtures" / "home").glob("*.json")):
    found = errors(path)
    if path.name.startswith("valid-") and found:
        problems.append(f"{path.name} should pass but fails: {found[0]}")
    if path.name.startswith("invalid-") and not found:
        problems.append(f"{path.name} should fail but passes")
if problems:
    sys.exit("\n".join(problems))
print("Home cards schema: all examples behave as expected.")
