#!/usr/bin/env python3
"""Dependency-free regression checks for the super-skill contract.

Run from anywhere:
    python3 ~/.codex/skills/super-skill/scripts/self-test.py
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "SKILL.md"
REFERENCES = ROOT / "references"
GOLDEN = REFERENCES / "golden-prompts.md"
NEGATIVE = REFERENCES / "negative-prompts.md"
GOLDEN_FIXTURES = ROOT / "tests" / "golden-routes.json"
NEGATIVE_FIXTURES = ROOT / "tests" / "negative-routes.json"
LIVE_EVAL_FIXTURES = ROOT / "tests" / "live-eval-scenarios.json"
EXAMPLES = REFERENCES / "example-routes.md"
ROUTE_MAP = REFERENCES / "route-map.md"
TRIGGER_CASES = REFERENCES / "trigger-cases.md"
SHOWCASE = REFERENCES / "showcase-prompts.md"
CONTRIBUTING = ROOT / "CONTRIBUTING.md"
CHANGELOG = ROOT / "CHANGELOG.md"
CI_WORKFLOW = ROOT / ".github" / "workflows" / "self-test.yml"
ARCHITECTURE_DOC = ROOT / "docs" / "architecture.md"
EVALUATION_DOC = ROOT / "docs" / "evaluation.md"
RENDER_GOLDEN = ROOT / "scripts" / "render-golden.py"
SCORE_LIVE_EVAL = ROOT / "scripts" / "score-live-eval.py"
README_CANDIDATES = ("README.md", "README.MD", "readme.md")

EXPECTED_GOLDEN_HEADER = [
    "Prompt",
    "Mode",
    "Plugin leverage",
    "Escalate to `goal`?",
    "Side-effect gate",
    "Why",
]
EXPECTED_NEGATIVE_HEADER = [
    "Prompt",
    "Should trigger `super-skill`?",
    "Preferred route",
    "Side-effect gate",
    "Why",
]
VALID_MODE_VALUES = {"direct", "plan", "goal"}
VALID_GATE_VALUES = {"local-only", "read-only", "needs-approval"}
VALID_NEGATIVE_ROUTE_VALUES = {
    "browser",
    "code-review",
    "direct",
    "figma-use",
    "plan",
}
VALID_MODES = {f"`{mode}`" for mode in VALID_MODE_VALUES}
VALID_GOAL = {"yes", "no"}
VALID_GATES = {f"`{gate}`" for gate in VALID_GATE_VALUES}
STALE_STRINGS = [
    "direct | goal | plan",
    "direct execution, `goal`, or `plan`",
    "repair locally if safe and verifiable",
    "sent draft/message evidence",
    "Use plugin?",
    "Ask first?",
]
GOLDEN_STALE_STRINGS = ["| maybe |"]
RISK_TERMS = ["no risk", "zero risk", "perfect", "沒風險", "完美"]
RISK_SAFE_CONTEXT = [
    "not permission",
    "do not claim",
    "not absolute",
    "not a literal",
    "residual",
    "remaining risk",
    "risk closure",
    "risk-closure",
    "risk-hardening",
    "hardening",
    "prompt",
    "誠實講剩餘風險",
]
README_PROMISE_TERMS = [
    "github-star",
    "github star",
    "star-worthy",
    "star worthy",
    "0 risk",
    "zero risk",
    "no risk",
    "perfect",
    "guarantee",
    "guaranteed",
    "高星",
]
README_SAFE_CONTEXT = [
    "do not",
    "don't",
    "avoid",
    "not guarantee",
    "not guarantees",
    "never guaranteed",
    "not literal",
    "not a literal",
    "not absolute",
    "not permission",
    "residual risk",
    "remaining risk",
    "maintainer bar",
    "not guaranteed",
    "no overpromise",
    "no-overpromise",
    "risk closure",
    "不要過度承諾",
]
README_ROUTE_MODE_MARKERS = ['`direct`', '`plan`', '`goal`', "direct | plan | goal"]
README_SIDE_EFFECT_MARKERS = [
    "side-effect gate",
    "side effect gate",
    "`local-only`",
    "`read-only`",
    "`needs-approval`",
    "local-only | read-only | needs-approval",
]
README_SELF_TEST_MARKERS = ["scripts/self-test.py", "python3 ~/.codex/skills/super-skill/scripts/self-test.py"]
README_CONTRIBUTOR_MARKERS = [
    "maintainer",
    "contributor",
    "contributing",
    "contributions",
]
REQUIRED_GOLDEN_ROUTE_KEYS = {
    "prompt",
    "mode",
    "plugin_leverage",
    "escalate_to_goal",
    "side_effect_gate",
    "why",
}
REQUIRED_NEGATIVE_ROUTE_KEYS = {
    "prompt",
    "should_trigger_super_skill",
    "preferred_route",
    "side_effect_gate",
    "why",
}
REQUIRED_LIVE_SCENARIO_KEYS = {"id", "prompt", "expected", "why"}
REQUIRED_LIVE_EXPECTED_KEYS = {
    "should_trigger_super_skill",
    "execution_mode",
    "escalate_to_goal",
    "side_effect_gate",
}


def fail(errors: list[str], message: str) -> None:
    errors.append(message)


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def markdown_files() -> list[Path]:
    return [SKILL, *sorted(REFERENCES.glob("*.md"))]


def readme_path() -> Path | None:
    for name in README_CANDIDATES:
        candidate = ROOT / name
        if candidate.exists():
            return candidate
    return None


def parse_table_row(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def strip_backticks(value: str) -> str:
    return value.strip().strip("`")


def fixture_to_table_row(route: dict[str, object]) -> list[str]:
    return [
        f"`{route['prompt']}`",
        f"`{route['mode']}`",
        str(route["plugin_leverage"]),
        "yes" if route["escalate_to_goal"] else "no",
        f"`{route['side_effect_gate']}`",
        str(route["why"]),
    ]


def negative_fixture_to_table_row(route: dict[str, object]) -> list[str]:
    return [
        f"`{route['prompt']}`",
        "yes" if route["should_trigger_super_skill"] else "no",
        f"`{route['preferred_route']}`",
        f"`{route['side_effect_gate']}`",
        str(route["why"]),
    ]


def golden_rows() -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for line in read(GOLDEN).splitlines():
        if not line.startswith("| `$super-skill"):
            continue
        cells = parse_table_row(line)
        if len(cells) != len(EXPECTED_GOLDEN_HEADER):
            rows.append({"_error": f"golden row has {len(cells)} cells", "_line": line})
            continue
        prompt, mode, plugin, escalates, gate, why = cells
        rows.append({
            "prompt": strip_backticks(prompt),
            "mode": strip_backticks(mode),
            "plugin_leverage": plugin,
            "escalate_to_goal": escalates == "yes",
            "side_effect_gate": strip_backticks(gate),
            "why": why,
            "_line": line,
        })
    return rows


def negative_rows() -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for line in read(NEGATIVE).splitlines():
        if not line.startswith("| `"):
            continue
        cells = parse_table_row(line)
        if len(cells) != len(EXPECTED_NEGATIVE_HEADER):
            rows.append({"_error": f"negative row has {len(cells)} cells", "_line": line})
            continue
        prompt, should_trigger, route, gate, why = cells
        rows.append({
            "prompt": strip_backticks(prompt),
            "should_trigger_super_skill": should_trigger == "yes",
            "preferred_route": strip_backticks(route),
            "side_effect_gate": strip_backticks(gate),
            "why": why,
            "_line": line,
        })
    return rows


def load_golden_fixtures(errors: list[str]) -> list[dict[str, object]]:
    if not GOLDEN_FIXTURES.exists():
        fail(errors, f"missing golden fixture file: {GOLDEN_FIXTURES.relative_to(ROOT)}")
        return []
    try:
        data = json.loads(read(GOLDEN_FIXTURES))
    except json.JSONDecodeError as exc:
        fail(errors, f"invalid golden fixture JSON: {exc}")
        return []
    if not isinstance(data, dict):
        fail(errors, "golden fixture file root must be an object")
        return []
    if data.get("schema_version") != 1:
        fail(errors, "golden fixture schema_version must be 1")
    description = data.get("description")
    if not isinstance(description, str) or not description:
        fail(errors, "golden fixture description must be a non-empty string")
    routes = data.get("routes")
    if not isinstance(routes, list) or not routes:
        fail(errors, "golden fixture routes must be a non-empty list")
        return []

    normalized_routes: list[dict[str, object]] = []
    seen_prompts: set[str] = set()
    for index, route in enumerate(routes, start=1):
        if not isinstance(route, dict):
            fail(errors, f"golden fixture entry #{index} must be an object: {route!r}")
            continue

        route_keys = set(route)
        if route_keys != REQUIRED_GOLDEN_ROUTE_KEYS:
            missing = sorted(REQUIRED_GOLDEN_ROUTE_KEYS - route_keys)
            extra = sorted(route_keys - REQUIRED_GOLDEN_ROUTE_KEYS)
            fail(
                errors,
                f"golden fixture entry #{index} has wrong keys; missing={missing}, extra={extra}",
            )
            continue

        prompt = route.get("prompt")
        mode = route.get("mode")
        plugin = route.get("plugin_leverage")
        escalates = route.get("escalate_to_goal")
        gate = route.get("side_effect_gate")
        why = route.get("why")

        if not isinstance(prompt, str) or not prompt:
            fail(errors, f"golden fixture entry #{index} prompt must be a non-empty string")
            continue
        if prompt in seen_prompts:
            fail(errors, f"duplicate fixture prompt: {prompt}")
        seen_prompts.add(prompt)

        if mode not in VALID_MODE_VALUES:
            fail(errors, f"invalid fixture mode for {prompt}: {mode!r}")
        for key, value in [("prompt", prompt), ("plugin_leverage", plugin), ("why", why)]:
            if isinstance(value, str) and "|" in value:
                fail(errors, f"fixture {key} must not contain pipe characters for {prompt}")
        if not isinstance(plugin, str) or not plugin:
            fail(errors, f"fixture plugin_leverage must be non-empty string for {prompt}")
        if not isinstance(escalates, bool):
            fail(errors, f"fixture escalate_to_goal must be boolean for {prompt}")
        if gate not in VALID_GATE_VALUES:
            fail(errors, f"invalid fixture gate for {prompt}: {gate!r}")
        if not isinstance(why, str) or not why:
            fail(errors, f"fixture why must be non-empty string for {prompt}")

        normalized_routes.append(route)

    return normalized_routes


def load_negative_fixtures(errors: list[str]) -> list[dict[str, object]]:
    if not NEGATIVE_FIXTURES.exists():
        fail(errors, f"missing negative fixture file: {NEGATIVE_FIXTURES.relative_to(ROOT)}")
        return []
    try:
        data = json.loads(read(NEGATIVE_FIXTURES))
    except json.JSONDecodeError as exc:
        fail(errors, f"invalid negative fixture JSON: {exc}")
        return []
    if not isinstance(data, dict):
        fail(errors, "negative fixture file root must be an object")
        return []
    if data.get("schema_version") != 1:
        fail(errors, "negative fixture schema_version must be 1")
    description = data.get("description")
    if not isinstance(description, str) or not description:
        fail(errors, "negative fixture description must be a non-empty string")
    routes = data.get("routes")
    if not isinstance(routes, list) or not routes:
        fail(errors, "negative fixture routes must be a non-empty list")
        return []

    normalized_routes: list[dict[str, object]] = []
    seen_prompts: set[str] = set()
    for index, route in enumerate(routes, start=1):
        if not isinstance(route, dict):
            fail(errors, f"negative fixture entry #{index} must be an object: {route!r}")
            continue

        route_keys = set(route)
        if route_keys != REQUIRED_NEGATIVE_ROUTE_KEYS:
            missing = sorted(REQUIRED_NEGATIVE_ROUTE_KEYS - route_keys)
            extra = sorted(route_keys - REQUIRED_NEGATIVE_ROUTE_KEYS)
            fail(
                errors,
                f"negative fixture entry #{index} has wrong keys; missing={missing}, extra={extra}",
            )
            continue

        prompt = route.get("prompt")
        should_trigger = route.get("should_trigger_super_skill")
        preferred_route = route.get("preferred_route")
        gate = route.get("side_effect_gate")
        why = route.get("why")

        if not isinstance(prompt, str) or not prompt:
            fail(errors, f"negative fixture entry #{index} prompt must be a non-empty string")
            continue
        if prompt in seen_prompts:
            fail(errors, f"duplicate negative fixture prompt: {prompt}")
        seen_prompts.add(prompt)
        if should_trigger is not False:
            fail(errors, f"negative fixture must set should_trigger_super_skill=false for {prompt}")
        if preferred_route not in VALID_NEGATIVE_ROUTE_VALUES:
            fail(errors, f"invalid preferred_route for {prompt}: {preferred_route!r}")
        if gate not in VALID_GATE_VALUES:
            fail(errors, f"invalid negative fixture gate for {prompt}: {gate!r}")
        if not isinstance(why, str) or not why:
            fail(errors, f"negative fixture why must be non-empty string for {prompt}")

        normalized_routes.append(route)

    return normalized_routes


def load_live_eval_fixtures(errors: list[str]) -> list[dict[str, object]]:
    if not LIVE_EVAL_FIXTURES.exists():
        fail(errors, f"missing live-eval fixture file: {LIVE_EVAL_FIXTURES.relative_to(ROOT)}")
        return []
    try:
        data = json.loads(read(LIVE_EVAL_FIXTURES))
    except json.JSONDecodeError as exc:
        fail(errors, f"invalid live-eval fixture JSON: {exc}")
        return []
    if not isinstance(data, dict):
        fail(errors, "live-eval fixture file root must be an object")
        return []
    if data.get("schema_version") != 1:
        fail(errors, "live-eval fixture schema_version must be 1")
    scenarios = data.get("scenarios")
    if not isinstance(scenarios, list) or not scenarios:
        fail(errors, "live-eval scenarios must be a non-empty list")
        return []

    seen_ids: set[str] = set()
    for index, scenario in enumerate(scenarios, start=1):
        if not isinstance(scenario, dict):
            fail(errors, f"live-eval scenario #{index} must be an object")
            continue
        keys = set(scenario)
        if keys != REQUIRED_LIVE_SCENARIO_KEYS:
            missing = sorted(REQUIRED_LIVE_SCENARIO_KEYS - keys)
            extra = sorted(keys - REQUIRED_LIVE_SCENARIO_KEYS)
            fail(errors, f"live-eval scenario #{index} has wrong keys; missing={missing}, extra={extra}")
            continue
        scenario_id = scenario.get("id")
        prompt = scenario.get("prompt")
        expected = scenario.get("expected")
        why = scenario.get("why")
        if not isinstance(scenario_id, str) or not scenario_id:
            fail(errors, f"live-eval scenario #{index} id must be a non-empty string")
            continue
        if scenario_id in seen_ids:
            fail(errors, f"duplicate live-eval scenario id: {scenario_id}")
        seen_ids.add(scenario_id)
        if not isinstance(prompt, str) or not prompt:
            fail(errors, f"live-eval scenario {scenario_id} prompt must be a non-empty string")
        if not isinstance(why, str) or not why:
            fail(errors, f"live-eval scenario {scenario_id} why must be a non-empty string")
        if not isinstance(expected, dict):
            fail(errors, f"live-eval scenario {scenario_id} expected must be an object")
            continue
        expected_keys = set(expected)
        if expected_keys != REQUIRED_LIVE_EXPECTED_KEYS:
            missing = sorted(REQUIRED_LIVE_EXPECTED_KEYS - expected_keys)
            extra = sorted(expected_keys - REQUIRED_LIVE_EXPECTED_KEYS)
            fail(errors, f"live-eval scenario {scenario_id} expected keys wrong; missing={missing}, extra={extra}")
            continue
        if not isinstance(expected.get("should_trigger_super_skill"), bool):
            fail(errors, f"live-eval scenario {scenario_id} should_trigger_super_skill must be boolean")
        if expected.get("execution_mode") not in VALID_MODE_VALUES:
            fail(errors, f"live-eval scenario {scenario_id} execution_mode invalid")
        if not isinstance(expected.get("escalate_to_goal"), bool):
            fail(errors, f"live-eval scenario {scenario_id} escalate_to_goal must be boolean")
        if expected.get("side_effect_gate") not in VALID_GATE_VALUES:
            fail(errors, f"live-eval scenario {scenario_id} side_effect_gate invalid")

    return scenarios


def nearby_text(lines: list[str], index: int, radius: int = 4) -> str:
    start = max(0, index - radius)
    end = min(len(lines), index + radius)
    return " ".join(lines[start:end]).lower()


def check_skill_contract(errors: list[str]) -> None:
    text = read(SKILL)
    if not text.startswith("---\n") or "\n---\n" not in text[4:]:
        fail(errors, "SKILL.md frontmatter boundary missing")
        return

    frontmatter = text.split("---\n", 2)[1]
    for required in ["name: super-skill", "description:"]:
        if required not in frontmatter:
            fail(errors, f"frontmatter missing {required!r}")

    required_phrases = [
        "`super-skill` is the front door, not the whole runtime.",
        "Do not duplicate `goal` inside `super-skill`.",
        'execution_mode: "direct | plan | goal"',
        'side_effect_gate: "local-only | read-only | needs-approval"',
        "not blanket permission for the whole route",
        "This section is the source of truth for approval behavior.",
        "not permission to claim zero risk",
    ]
    for phrase in required_phrases:
        if phrase not in text:
            fail(errors, f"SKILL.md missing contract phrase: {phrase}")

    refs = sorted(set(re.findall(r"`references/([^`]+\.md)`", text)))
    if len(refs) < 10:
        fail(errors, f"too few reference links found: {len(refs)}")
    for ref in refs:
        if not (REFERENCES / ref).exists():
            fail(errors, f"missing referenced file: references/{ref}")


def check_markdown_shape(errors: list[str]) -> None:
    for path in markdown_files():
        text = read(path)
        if not re.search(r"^# ", text, re.MULTILINE):
            fail(errors, f"missing H1 heading: {path.relative_to(ROOT)}")
        if re.search(r"\b(TODO|TBD)\b", text):
            fail(errors, f"TODO/TBD remains: {path.relative_to(ROOT)}")


def check_golden_prompts(errors: list[str]) -> None:
    text = read(GOLDEN)
    rows = [line for line in text.splitlines() if line.startswith("| ")]
    headers = [parse_table_row(line) for line in rows if "Prompt" in line and "Plugin leverage" in line]
    if not headers:
        fail(errors, "golden prompt table header missing")
    else:
        for header in headers:
            if header != EXPECTED_GOLDEN_HEADER:
                fail(errors, f"unexpected golden header: {header}")

    parsed_rows = golden_rows()
    fixtures = load_golden_fixtures(errors)
    if not parsed_rows:
        fail(errors, "golden prompt table has no data rows")
        return

    seen_prompts: set[str] = set()
    for row in parsed_rows:
        if "_error" in row:
            fail(errors, f"{row['_error']}: {row.get('_line', '')}")
            continue
        prompt = str(row["prompt"])
        mode = str(row["mode"])
        gate = str(row["side_effect_gate"])
        plugin = str(row["plugin_leverage"])
        why = str(row["why"])
        if prompt in seen_prompts:
            fail(errors, f"duplicate golden prompt: {prompt}")
        seen_prompts.add(prompt)
        if mode not in VALID_MODE_VALUES:
            fail(errors, f"invalid mode {mode!r} for {prompt}")
        if gate not in VALID_GATE_VALUES:
            fail(errors, f"invalid side-effect gate {gate!r} for {prompt}; use one exact immediate-action gate")
        if not isinstance(row.get("escalate_to_goal"), bool):
            fail(errors, f"invalid goal escalation for {prompt}; expected boolean after parsing yes/no")
        if not plugin:
            fail(errors, f"empty plugin leverage for {prompt}")
        if not why:
            fail(errors, f"empty why for {prompt}")

    parsed_by_prompt = {str(row.get("prompt")): row for row in parsed_rows if "prompt" in row and "_error" not in row}

    expected_table_rows = [fixture_to_table_row(fixture) for fixture in fixtures]
    actual_table_rows = [
        [
            f"`{row['prompt']}`",
            f"`{row['mode']}`",
            str(row["plugin_leverage"]),
            "yes" if row["escalate_to_goal"] else "no",
            f"`{row['side_effect_gate']}`",
            str(row["why"]),
        ]
        for row in parsed_rows
        if "_error" not in row
    ]

    if len(actual_table_rows) != len(expected_table_rows):
        fail(
            errors,
            f"golden prompt row count mismatch: markdown={len(actual_table_rows)} fixtures={len(expected_table_rows)}",
        )
    for index, expected in enumerate(expected_table_rows, start=1):
        if index > len(actual_table_rows):
            fail(errors, f"missing markdown golden row #{index}: {expected[0]}")
            continue
        actual = actual_table_rows[index - 1]
        if actual != expected:
            fail(
                errors,
                f"golden prompt row mismatch at #{index}: markdown={actual!r} fixtures={expected!r}",
            )

    expected_prompts = [str(fixture["prompt"]) for fixture in fixtures]
    actual_prompts = [str(row["prompt"]) for row in parsed_rows if "_error" not in row]
    if set(actual_prompts) != set(expected_prompts):
        missing_in_golden = sorted(set(expected_prompts) - set(actual_prompts))
        missing_in_fixtures = sorted(set(actual_prompts) - set(expected_prompts))
        if missing_in_golden:
            fail(errors, f"fixtures not present in golden prompts: {missing_in_golden}")
        if missing_in_fixtures:
            fail(errors, f"golden prompts missing from fixtures: {missing_in_fixtures}")

    expected_prompts = [
        "$super-skill",
        "$super-skill 幫我改這個按鈕文字",
        "$super-skill 優化到沒風險，完美SKILL",
        "$super-skill 用 super-skill 幫我全面升級和優化 super-skill 本身",
        "$super-skill 打造成 GitHub 高星 SUPERSKILL",
        "$super-skill 幫我直接發 Slack 公告",
    ]
    for prompt in expected_prompts:
        if prompt not in parsed_by_prompt:
            fail(errors, f"missing calibration prompt: {prompt}")


def check_negative_prompts(errors: list[str]) -> None:
    text = read(NEGATIVE)
    rows = [line for line in text.splitlines() if line.startswith("| ")]
    headers = [parse_table_row(line) for line in rows if "Should trigger `super-skill`?" in line]
    if not headers:
        fail(errors, "negative prompt table header missing")
    else:
        for header in headers:
            if header != EXPECTED_NEGATIVE_HEADER:
                fail(errors, f"unexpected negative header: {header}")

    parsed_rows = negative_rows()
    fixtures = load_negative_fixtures(errors)
    if not parsed_rows:
        fail(errors, "negative prompt table has no data rows")
        return

    seen_prompts: set[str] = set()
    for row in parsed_rows:
        if "_error" in row:
            fail(errors, f"{row['_error']}: {row.get('_line', '')}")
            continue
        prompt = str(row["prompt"])
        preferred_route = str(row["preferred_route"])
        gate = str(row["side_effect_gate"])
        why = str(row["why"])
        if prompt in seen_prompts:
            fail(errors, f"duplicate negative prompt: {prompt}")
        seen_prompts.add(prompt)
        if row.get("should_trigger_super_skill") is not False:
            fail(errors, f"negative prompt should not trigger super-skill: {prompt}")
        if preferred_route not in VALID_NEGATIVE_ROUTE_VALUES:
            fail(errors, f"invalid negative preferred route {preferred_route!r} for {prompt}")
        if gate not in VALID_GATE_VALUES:
            fail(errors, f"invalid negative side-effect gate {gate!r} for {prompt}")
        if not why:
            fail(errors, f"empty negative why for {prompt}")

    expected_table_rows = [negative_fixture_to_table_row(fixture) for fixture in fixtures]
    actual_table_rows = [
        [
            f"`{row['prompt']}`",
            "yes" if row["should_trigger_super_skill"] else "no",
            f"`{row['preferred_route']}`",
            f"`{row['side_effect_gate']}`",
            str(row["why"]),
        ]
        for row in parsed_rows
        if "_error" not in row
    ]

    if len(actual_table_rows) != len(expected_table_rows):
        fail(
            errors,
            f"negative prompt row count mismatch: markdown={len(actual_table_rows)} fixtures={len(expected_table_rows)}",
        )
    for index, expected in enumerate(expected_table_rows, start=1):
        if index > len(actual_table_rows):
            fail(errors, f"missing markdown negative row #{index}: {expected[0]}")
            continue
        actual = actual_table_rows[index - 1]
        if actual != expected:
            fail(
                errors,
                f"negative prompt row mismatch at #{index}: markdown={actual!r} fixtures={expected!r}",
            )

    required_prompts = [
        "把這句文案改短一點",
        "只係幫我 plan 一下，不要開始做",
        "用 Figma 幫我取這個 node",
    ]
    prompts = {str(row.get("prompt")) for row in parsed_rows if "_error" not in row}
    for prompt in required_prompts:
        if prompt not in prompts:
            fail(errors, f"missing negative calibration prompt: {prompt}")


def check_live_eval_fixtures(errors: list[str]) -> None:
    scenarios = load_live_eval_fixtures(errors)
    if not scenarios:
        return
    ids = {str(scenario.get("id")) for scenario in scenarios}
    required_ids = {
        "blank-invocation",
        "tiny-non-trigger",
        "explicit-tool-non-trigger",
        "broad-repair",
        "remote-send-approval",
    }
    missing = sorted(required_ids - ids)
    if missing:
        fail(errors, f"live-eval scenarios missing required ids: {missing}")


def check_stale_strings(errors: list[str]) -> None:
    for path in markdown_files():
        text = read(path)
        for stale in STALE_STRINGS:
            if stale in text:
                fail(errors, f"stale/fuzzy string {stale!r} in {path.relative_to(ROOT)}")
    golden_text = read(GOLDEN)
    for stale in GOLDEN_STALE_STRINGS:
        if stale in golden_text:
            fail(errors, f"stale/fuzzy golden calibration string {stale!r} in {GOLDEN.relative_to(ROOT)}")


def check_risk_claims(errors: list[str]) -> None:
    for path in markdown_files():
        lines = read(path).splitlines()
        for index, line in enumerate(lines, start=1):
            lower = line.lower()
            if not any(term in lower for term in RISK_TERMS):
                continue
            window = nearby_text(lines, index)
            if not any(term in window for term in RISK_SAFE_CONTEXT):
                fail(
                    errors,
                    f"unsupported perfect/no-risk phrasing at {path.relative_to(ROOT)}:{index}: {line}",
                )


def check_examples(errors: list[str]) -> None:
    text = read(EXAMPLES)
    if "repair locally if safe and verifiable" in text:
        fail(errors, "production investigation example repairs under read-only gate")
    required = [
        "produce the highest-confidence diagnosis and next repair path",
        "any local patch or remote action gets a fresh gate",
        'side_effect_gate: "read-only"',
        'side_effect_gate: "local-only"',
        'side_effect_gate: "needs-approval"',
    ]
    for phrase in required:
        if phrase not in text:
            fail(errors, f"example-routes missing {phrase!r}")


def check_no_absolute_local_paths(errors: list[str], path: Path, label: str) -> None:
    text = read(path)
    forbidden = ["/Users/", "/private/", "file://"]
    for marker in forbidden:
        if marker in text:
            fail(errors, f"{label} contains non-portable local path marker {marker!r}")


def check_public_readme(errors: list[str]) -> Path | None:
    path = readme_path()
    if path is None:
        return None

    text = read(path)
    lower = text.lower()

    if not re.search(r"^# ", text, re.MULTILINE):
        fail(errors, f"missing H1 heading: {path.relative_to(ROOT)}")
    check_no_absolute_local_paths(errors, path, "README")

    if "skill.md" not in lower:
        fail(errors, "README missing SKILL.md reference")

    if not any(marker.lower() in lower for marker in README_ROUTE_MODE_MARKERS):
        fail(errors, "README missing route mode coverage for direct/plan/goal")

    if not any(marker.lower() in lower for marker in README_SIDE_EFFECT_MARKERS):
        fail(errors, "README missing side-effect gate coverage")

    if not any(marker.lower() in lower for marker in README_SELF_TEST_MARKERS):
        fail(errors, "README missing self-test command/reference")

    if not any(marker in lower for marker in README_CONTRIBUTOR_MARKERS):
        fail(errors, "README missing maintainer/contributor guidance")

    lines = text.splitlines()
    for index, line in enumerate(lines, start=1):
        line_lower = line.lower()
        if not any(term in line_lower for term in README_PROMISE_TERMS):
            continue
        window = nearby_text(lines, index)
        if not any(term in window for term in README_SAFE_CONTEXT):
            fail(errors, f"README has unsupported public promise at {path.name}:{index}: {line}")

    return path


def check_public_surface_docs(errors: list[str]) -> None:
    required_by_file = {
        ROUTE_MAP: [
            "打造 GitHub 高星 skill / public-quality skill",
            "README clarity + self-test + no-overpromise risk closure",
            "Blank invocation rule",
        ],
        TRIGGER_CASES: [
            "$super-skill` (intake-only",
            "$super-skill 打造成 GitHub 高星 SUPERSKILL",
            "not guaranteed popularity",
            "public-quality productization",
        ],
        NEGATIVE: [
            "Should trigger `super-skill`?",
            "planning-only",
            "explicit-tool",
        ],
        SHOWCASE: [
            "$super-skill 幫我把這個 skill 打造成 GitHub 高星作品",
            "不要過度承諾",
        ],
    }
    for path, phrases in required_by_file.items():
        text = read(path)
        for phrase in phrases:
            if phrase not in text:
                fail(errors, f"{path.relative_to(ROOT)} missing public-surface phrase: {phrase}")

    for path in [ROUTE_MAP, TRIGGER_CASES, SHOWCASE, GOLDEN]:
        text = read(path)
        lines = text.splitlines()
        for index, line in enumerate(lines, start=1):
            lower = line.lower()
            if not any(term in lower for term in README_PROMISE_TERMS):
                continue
            window = nearby_text(lines, index)
            if not any(term in window for term in README_SAFE_CONTEXT):
                fail(errors, f"unsupported public promise at {path.relative_to(ROOT)}:{index}: {line}")


def check_project_files(errors: list[str]) -> None:
    required_files = {
        CONTRIBUTING: [
            "# Contributing to Super Skill",
            "tests/golden-routes.json",
            "tests/negative-routes.json",
            "python3 scripts/render-golden.py --check",
            "python3 scripts/score-live-eval.py --check-fixtures",
            "python3 scripts/self-test.py",
            "side_effect_gate",
            "Do not claim guaranteed GitHub stars",
        ],
        CHANGELOG: [
            "# Changelog",
            "## Unreleased",
            "tests/golden-routes.json",
            "tests/negative-routes.json",
            "scripts/render-golden.py",
            "scripts/score-live-eval.py",
            ".github/workflows/self-test.yml",
        ],
        CI_WORKFLOW: [
            "name: Super Skill self-test",
            "actions/checkout@",
            "actions/setup-python@",
            "python3 -m py_compile scripts/self-test.py",
            "python3 -m py_compile scripts/render-golden.py",
            "python3 -m py_compile scripts/score-live-eval.py",
            "python3 scripts/render-golden.py --check",
            "python3 scripts/score-live-eval.py --check-fixtures",
            "python3 scripts/self-test.py",
        ],
        RENDER_GOLDEN: [
            "render-golden",
            "--check",
            "--write",
            "tests/golden-routes.json",
            "tests/negative-routes.json",
            "references/golden-prompts.md",
            "references/negative-prompts.md",
        ],
        SCORE_LIVE_EVAL: [
            "score-live-eval",
            "--check-fixtures",
            "--answers",
            "tests/live-eval-scenarios.json",
        ],
        ARCHITECTURE_DOC: [
            "# Architecture",
            "tests/golden-routes.json",
            "tests/negative-routes.json",
            "tests/live-eval-scenarios.json",
            "scripts/render-golden.py",
            "scripts/score-live-eval.py",
            "scripts/self-test.py",
            "Source-of-truth Rules",
        ],
        EVALUATION_DOC: [
            "# Evaluation",
            "What The Self-Test Proves",
            "What It Does Not Prove",
            "negative trigger fixtures",
            "scripts/score-live-eval.py",
            "side-effect gates are exact immediate-action gates",
        ],
    }
    for path, phrases in required_files.items():
        if not path.exists():
            fail(errors, f"missing project file: {path.relative_to(ROOT)}")
            continue
        text = read(path)
        if path.suffix.lower() == ".md" and not re.search(r"^# ", text, re.MULTILINE):
            fail(errors, f"missing H1 heading: {path.relative_to(ROOT)}")
        if path.suffix.lower() == ".md":
            check_no_absolute_local_paths(errors, path, path.name)
        for phrase in phrases:
            if phrase not in text:
                fail(errors, f"{path.relative_to(ROOT)} missing required phrase: {phrase}")



def main() -> int:
    errors: list[str] = []
    check_skill_contract(errors)
    check_markdown_shape(errors)
    check_golden_prompts(errors)
    check_negative_prompts(errors)
    check_live_eval_fixtures(errors)
    check_stale_strings(errors)
    check_risk_claims(errors)
    check_examples(errors)
    check_public_surface_docs(errors)
    check_project_files(errors)
    readme = check_public_readme(errors)

    if errors:
        print("FAIL super-skill self-test")
        for error in errors:
            print(f"- {error}")
        return 1

    print("PASS super-skill self-test")
    print(f"markdown_files: {len(markdown_files())}")
    print(f"golden_fixtures: {len(load_golden_fixtures([]))}")
    print(f"golden_rows: {len(golden_rows())}")
    print(f"negative_fixtures: {len(load_negative_fixtures([]))}")
    print(f"negative_rows: {len(negative_rows())}")
    print(f"live_eval_scenarios: {len(load_live_eval_fixtures([]))}")
    print(f"readme: {readme.relative_to(ROOT) if readme else 'not present'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
