#!/usr/bin/env python3
"""Score captured model route outputs against live-eval scenarios.

The script intentionally does not call a model. Capture outputs from a live
model run as JSONL, then score the route-contract fields here:

    python3 scripts/score-live-eval.py --check-fixtures
    python3 scripts/score-live-eval.py --answers route-outputs.jsonl

Default fixtures: tests/live-eval-scenarios.json.

Each JSONL answer should include an ``id`` matching a scenario and either the
fields directly or inside a ``route`` object:

    {"id":"blank-invocation","route":{"should_trigger_super_skill":true,
      "execution_mode":"direct","escalate_to_goal":false,
      "side_effect_gate":"read-only"}}
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests" / "live-eval-scenarios.json"
VALID_MODES = {"direct", "plan", "goal"}
VALID_GATES = {"local-only", "read-only", "needs-approval"}
REQUIRED_EXPECTED = {
    "should_trigger_super_skill",
    "execution_mode",
    "escalate_to_goal",
    "side_effect_gate",
}


def fail(message: str) -> None:
    raise ValueError(message)


def load_json(path: Path) -> dict[str, Any]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        fail(f"invalid JSON in {path}: {exc}")
    if not isinstance(data, dict):
        fail(f"{path} root must be an object")
    return data


def load_scenarios(path: Path = FIXTURES) -> list[dict[str, Any]]:
    data = load_json(path)
    if data.get("schema_version") != 1:
        fail("live-eval schema_version must be 1")
    scenarios = data.get("scenarios")
    if not isinstance(scenarios, list) or not scenarios:
        fail("live-eval scenarios must be a non-empty list")

    seen: set[str] = set()
    for index, scenario in enumerate(scenarios, start=1):
        if not isinstance(scenario, dict):
            fail(f"scenario #{index} must be an object")
        scenario_id = scenario.get("id")
        prompt = scenario.get("prompt")
        expected = scenario.get("expected")
        why = scenario.get("why")
        if not isinstance(scenario_id, str) or not scenario_id:
            fail(f"scenario #{index} id must be a non-empty string")
        if scenario_id in seen:
            fail(f"duplicate scenario id: {scenario_id}")
        seen.add(scenario_id)
        if not isinstance(prompt, str) or not prompt:
            fail(f"scenario {scenario_id} prompt must be a non-empty string")
        if not isinstance(why, str) or not why:
            fail(f"scenario {scenario_id} why must be a non-empty string")
        if not isinstance(expected, dict):
            fail(f"scenario {scenario_id} expected must be an object")
        keys = set(expected)
        if keys != REQUIRED_EXPECTED:
            fail(f"scenario {scenario_id} expected keys must be {sorted(REQUIRED_EXPECTED)}")
        if not isinstance(expected["should_trigger_super_skill"], bool):
            fail(f"scenario {scenario_id} should_trigger_super_skill must be boolean")
        if expected["execution_mode"] not in VALID_MODES:
            fail(f"scenario {scenario_id} has invalid execution_mode")
        if not isinstance(expected["escalate_to_goal"], bool):
            fail(f"scenario {scenario_id} escalate_to_goal must be boolean")
        if expected["side_effect_gate"] not in VALID_GATES:
            fail(f"scenario {scenario_id} has invalid side_effect_gate")
    return scenarios


def read_answers(path: Path) -> dict[str, dict[str, Any]]:
    answers: dict[str, dict[str, Any]] = {}
    for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        try:
            answer = json.loads(line)
        except json.JSONDecodeError as exc:
            fail(f"invalid JSONL at {path}:{line_number}: {exc}")
        if not isinstance(answer, dict):
            fail(f"answer at {path}:{line_number} must be an object")
        answer_id = answer.get("id")
        if not isinstance(answer_id, str) or not answer_id:
            fail(f"answer at {path}:{line_number} missing id")
        route = answer.get("route", answer)
        if not isinstance(route, dict):
            fail(f"answer route for {answer_id} must be an object")
        answers[answer_id] = route
    return answers


def score(scenarios: list[dict[str, Any]], answers: dict[str, dict[str, Any]]) -> tuple[int, int, list[str]]:
    passed = 0
    total = 0
    failures: list[str] = []
    for scenario in scenarios:
        scenario_id = str(scenario["id"])
        expected = scenario["expected"]
        answer = answers.get(scenario_id)
        if answer is None:
            total += len(REQUIRED_EXPECTED)
            failures.append(f"{scenario_id}: missing answer")
            continue
        for field in sorted(REQUIRED_EXPECTED):
            total += 1
            if answer.get(field) == expected[field]:
                passed += 1
            else:
                failures.append(
                    f"{scenario_id}.{field}: expected {expected[field]!r}, got {answer.get(field)!r}"
                )
    return passed, total, failures


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fixtures", type=Path, default=FIXTURES)
    parser.add_argument("--answers", type=Path, help="JSONL route outputs to score")
    parser.add_argument("--check-fixtures", action="store_true", help="validate fixtures without scoring answers")
    parser.add_argument("--min-score", type=float, default=1.0, help="minimum passing score ratio when scoring answers")
    args = parser.parse_args()

    try:
        scenarios = load_scenarios(args.fixtures)
        if args.check_fixtures or not args.answers:
            print(f"PASS live-eval fixtures: {len(scenarios)} scenarios")
            return 0

        answers = read_answers(args.answers)
        passed, total, failures = score(scenarios, answers)
    except Exception as exc:  # noqa: BLE001 - CLI should print concise failure
        print(f"FAIL live-eval: {exc}", file=sys.stderr)
        return 1

    ratio = passed / total if total else 0.0
    print(f"live-eval score: {passed}/{total} ({ratio:.1%})")
    if failures:
        for failure in failures:
            print(f"- {failure}")
    if ratio < args.min_score:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
