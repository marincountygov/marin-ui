#!/usr/bin/env python3
"""Check schemas/text.schema.json, tabs.schema.json and form.schema.json against the example files.

Every tests/fixtures/{text,tabs,form}/valid-*.json must pass and every invalid-*.json must fail.
An app can check its own files with: python3 check-text.py text.json tabs.json
(the schema is picked by the file name: text*.json, tabs.json, form.json).
"""
import json
import sys
from pathlib import Path

try:
    from jsonschema import Draft202012Validator
except ImportError:
    sys.exit("ERROR: the jsonschema package is required (pip install jsonschema).")

ROOT = Path(__file__).resolve().parent.parent
KINDS = ("text", "tabs", "form")
validators = {}
for kind in KINDS:
    schema = json.loads((ROOT / "schemas" / f"{kind}.schema.json").read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    validators[kind] = Draft202012Validator(schema)


def extra_problems(kind, data):
    """What a schema cannot say: a tab id used twice in a list, or two tabs selected."""
    found = []
    if kind == "tabs":
        for one in data.get("lists", []) if isinstance(data.get("lists"), list) else []:
            tabs = [t for t in one.get("tabs", []) if isinstance(t, dict)]
            ids = [t.get("id") for t in tabs]
            for value in sorted({v for v in ids if v and ids.count(v) > 1}):
                found.append(f"{one.get('id')}: the tab id \"{value}\" is used more than once")
            if sum(1 for t in tabs if t.get("selected")) > 1:
                found.append(f"{one.get('id')}: more than one tab is selected")
    return found


def errors(path, kind):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    found = [f"{'/'.join(str(p) for p in e.path) or '(top)'}: {e.message}" for e in sorted(validators[kind].iter_errors(data), key=lambda e: list(e.path))]
    return found + extra_problems(kind, data)


def kind_of(path):
    name = Path(path).name
    return "text" if name.startswith("text") else "tabs" if name.startswith("tabs") else "form"


if len(sys.argv) > 1:
    failed = False
    for arg in sys.argv[1:]:
        for error in errors(arg, kind_of(arg)):
            failed = True
            print(f"{arg}: {error}")
    sys.exit(1 if failed else 0)

problems = []
for kind in KINDS:
    for path in sorted((ROOT / "tests" / "fixtures" / kind).glob("*.json")):
        found = errors(path, kind)
        if path.name.startswith("valid-") and found:
            problems.append(f"{kind}/{path.name} should pass but fails: {found[0]}")
        if path.name.startswith("invalid-") and not found:
            problems.append(f"{kind}/{path.name} should fail but passes")
if problems:
    sys.exit("\n".join(problems))
print("Text, tabs and form schemas: all examples behave as expected.")
