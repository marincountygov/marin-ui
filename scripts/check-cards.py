#!/usr/bin/env python3
"""Check schemas/card.schema.json against the example files.

Every tests/fixtures/card/valid-*.json must pass and every invalid-*.json must fail.
"""
import json
import sys
from pathlib import Path

try:
    from jsonschema import Draft202012Validator
except ImportError:
    sys.exit("ERROR: the jsonschema package is required (pip install jsonschema).")

ROOT = Path(__file__).resolve().parent.parent
schema = json.loads((ROOT / "schemas/card.schema.json").read_text(encoding="utf-8"))
Draft202012Validator.check_schema(schema)
validator = Draft202012Validator(schema)
wrong = [path.name for path in sorted((ROOT / "tests/fixtures/card").glob("*.json"))
         if validator.is_valid(json.loads(path.read_text(encoding="utf-8"))) != path.name.startswith("valid-")]
if wrong:
    sys.exit(f"ERROR: the card schema is wrong about: {', '.join(wrong)}")
print("Card schema: the examples pass and fail as they should.")
