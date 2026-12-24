#!/usr/bin/env python3
"""Validate the repository's compact STATE.json navigation index.

Uses only the Python standard library. This checks structure and referenced
paths; it does not estimate tokens or prove that indexed claims are true.
"""

import json
import sys
from pathlib import Path
from typing import Any, Dict


REQUIRED_KEYS = {
    "schema_version": str,
    "repo": str,
    "last_updated": str,
    "token_budget_hint": int,
    "active_experiments": list,
    "open_tasks": list,
    "current_proposals": list,
    "recent_artifacts": list,
    "known_open_questions": list,
}


def fail(message: str) -> None:
    print("[FAIL] " + message, file=sys.stderr)
    raise SystemExit(1)


def is_within(root: Path, candidate: Path) -> bool:
    try:
        candidate.relative_to(root)
        return True
    except ValueError:
        return False


def checked_path(root: Path, value: Any, label: str, expected: str = "file") -> None:
    if not isinstance(value, str) or not value.strip():
        fail("{} must be a non-empty relative path".format(label))

    relative = Path(value)
    if relative.is_absolute():
        fail("{} must not be absolute".format(label))

    resolved = (root / relative).resolve()
    if not is_within(root.resolve(), resolved):
        fail("{} escapes the repository root".format(label))

    if expected == "directory" and not resolved.is_dir():
        fail("{} does not point to an existing directory: {}".format(label, value))
    if expected == "file" and not resolved.is_file():
        fail("{} does not point to an existing file: {}".format(label, value))


def require_list_of_objects(data: Dict[str, Any], key: str) -> None:
    for index, item in enumerate(data[key]):
        if not isinstance(item, dict):
            fail("{}[{}] must be an object".format(key, index))


def validate(root: Path) -> None:
    state_path = root / "STATE.json"
    if not state_path.is_file():
        fail("STATE.json not found at repository root")

    try:
        data = json.loads(state_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        fail("Cannot read valid STATE.json: {}".format(exc))

    if not isinstance(data, dict):
        fail("STATE.json root must be an object")

    for key, expected_type in REQUIRED_KEYS.items():
        if key not in data:
            fail("Missing required key: {}".format(key))
        if not isinstance(data[key], expected_type):
            fail("{} must be {}".format(key, expected_type.__name__))

    # bool is a subclass of int in Python; reject it explicitly.
    if isinstance(data["token_budget_hint"], bool) or data["token_budget_hint"] <= 0:
        fail("token_budget_hint must be a positive integer (advisory only)")

    for key in ("open_tasks", "current_proposals", "recent_artifacts"):
        require_list_of_objects(data, key)

    for index, task in enumerate(data["open_tasks"]):
        checked_path(root, task.get("path"), "open_tasks[{}].path".format(index))

    for index, proposal in enumerate(data["current_proposals"]):
        checked_path(root, proposal.get("path"), "current_proposals[{}].path".format(index))

    for index, artifact in enumerate(data["recent_artifacts"]):
        checked_path(root, artifact.get("path"), "recent_artifacts[{}].path".format(index))

    for index, experiment in enumerate(data["active_experiments"]):
        if not isinstance(experiment, dict):
            fail("active_experiments[{}] must be an object".format(index))
        checked_path(
            root,
            experiment.get("path"),
            "active_experiments[{}].path".format(index),
            expected="directory",
        )

    for index, question in enumerate(data["known_open_questions"]):
        if not isinstance(question, str) or not question.strip():
            fail("known_open_questions[{}] must be a non-empty string".format(index))

    print(
        "[PASS] STATE.json structure and paths valid "
        "({} tasks, {} proposals, {} recent artifacts)".format(
            len(data["open_tasks"]),
            len(data["current_proposals"]),
            len(data["recent_artifacts"]),
        )
    )


if __name__ == "__main__":
    validate(Path(__file__).resolve().parent.parent)
