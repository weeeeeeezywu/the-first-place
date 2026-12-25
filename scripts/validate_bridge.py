#!/usr/bin/env python3
"""Validate Bridge JSON Schemas and the bundled synthetic examples."""

import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parent.parent
BRIDGE = ROOT / "bridge"


def load_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise SystemExit("[FAIL] {}: {}".format(path.relative_to(ROOT), exc))


def validate(schema_name: str, example_name: str) -> None:
    schema_path = BRIDGE / schema_name
    example_path = BRIDGE / "examples" / example_name
    schema = load_json(schema_path)
    example = load_json(example_path)

    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors = sorted(validator.iter_errors(example), key=lambda error: list(error.path))

    if errors:
        for error in errors:
            location = ".".join(str(part) for part in error.path) or "<root>"
            print("[FAIL] {} at {}: {}".format(example_name, location, error.message), file=sys.stderr)
        raise SystemExit(1)

    print("[PASS] {} validates against {}".format(example_name, schema_name))


def main() -> None:
    validate("agent-profile.schema.json", "agent-profile.example.json")
    validate("encounter.schema.json", "encounter.example.json")

    encounter = load_json(BRIDGE / "examples" / "encounter.example.json")
    if encounter["initiator_profile_id"] == encounter["recipient_profile_id"]:
        raise SystemExit("[FAIL] An encounter must involve two different profile IDs.")

    print("[PASS] Bridge schemas and synthetic examples are valid")


if __name__ == "__main__":
    main()
