#!/usr/bin/env python3
"""Render prompt calibration markdown tables from JSON fixtures.

Usage:
    python3 scripts/render-golden.py --check
    python3 scripts/render-golden.py --write
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests" / "golden-routes.json"
NEGATIVE_FIXTURES = ROOT / "tests" / "negative-routes.json"
GOLDEN = ROOT / "references" / "golden-prompts.md"
NEGATIVE = ROOT / "references" / "negative-prompts.md"
HEADER = "| Prompt | Mode | Plugin leverage | Escalate to `goal`? | Side-effect gate | Why |"
NEGATIVE_HEADER = "| Prompt | Should trigger `super-skill`? | Preferred route | Side-effect gate | Why |"
SEPARATOR = "| --- | --- | --- | --- | --- | --- |"
NEGATIVE_SEPARATOR = "| --- | --- | --- | --- | --- |"
START_MARKER = "## Corpus"
END_MARKER = "## What Good Looks Like"


def load_routes(path: Path) -> list[dict[str, object]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    routes = data.get("routes")
    if not isinstance(routes, list):
        raise ValueError(f"{path.relative_to(ROOT)} must contain a routes list")
    return routes


def escape_cell(value: object) -> str:
    text = str(value)
    if "|" in text:
        raise ValueError("golden route fields must not contain pipe characters")
    return text.replace("\n", " ")


def render_golden_table(routes: list[dict[str, object]]) -> str:
    lines = [HEADER, SEPARATOR]
    for route in routes:
        prompt = escape_cell(route["prompt"])
        mode = escape_cell(route["mode"])
        plugin = escape_cell(route["plugin_leverage"])
        escalates = "yes" if route["escalate_to_goal"] else "no"
        gate = escape_cell(route["side_effect_gate"])
        why = escape_cell(route["why"])
        lines.append(f"| `{prompt}` | `{mode}` | {plugin} | {escalates} | `{gate}` | {why} |")
    return "\n".join(lines)


def render_negative_table(routes: list[dict[str, object]]) -> str:
    lines = [NEGATIVE_HEADER, NEGATIVE_SEPARATOR]
    for route in routes:
        prompt = escape_cell(route["prompt"])
        should_trigger = "yes" if route["should_trigger_super_skill"] else "no"
        preferred_route = escape_cell(route["preferred_route"])
        gate = escape_cell(route["side_effect_gate"])
        why = escape_cell(route["why"])
        lines.append(f"| `{prompt}` | {should_trigger} | `{preferred_route}` | `{gate}` | {why} |")
    return "\n".join(lines)


def render_document(existing: str, table: str) -> str:
    start = existing.index(START_MARKER)
    end = existing.index(END_MARKER)
    before = existing[:start]
    after = existing[end:]
    corpus = f"{START_MARKER}\n\n{table}\n\n"
    return before + corpus + after


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true", help="fail if golden-prompts.md is out of sync")
    mode.add_argument("--write", action="store_true", help="rewrite the corpus table in golden-prompts.md")
    args = parser.parse_args()

    try:
        routes = load_routes(FIXTURES)
        negative_routes = load_routes(NEGATIVE_FIXTURES)
        current = GOLDEN.read_text(encoding="utf-8")
        current_negative = NEGATIVE.read_text(encoding="utf-8")
        expected = render_document(current, render_golden_table(routes))
        expected_negative = render_document(current_negative, render_negative_table(negative_routes))
    except Exception as exc:  # noqa: BLE001 - CLI should print concise failure
        print(f"FAIL render-golden: {exc}", file=sys.stderr)
        return 1

    if args.check:
        mismatches = []
        if current != expected:
            mismatches.append("references/golden-prompts.md is out of sync with tests/golden-routes.json")
        if current_negative != expected_negative:
            mismatches.append("references/negative-prompts.md is out of sync with tests/negative-routes.json")
        if mismatches:
            print("FAIL render-golden:")
            for mismatch in mismatches:
                print(f"- {mismatch}")
            print("Run: python3 scripts/render-golden.py --write")
            return 1
        print("PASS render-golden --check")
        return 0

    GOLDEN.write_text(expected, encoding="utf-8")
    NEGATIVE.write_text(expected_negative, encoding="utf-8")
    print("wrote prompt calibration markdown from tests fixtures")
    return 0


if __name__ == "__main__":
    sys.exit(main())
