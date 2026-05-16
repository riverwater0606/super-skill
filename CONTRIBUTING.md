# Contributing to Super Skill

Super Skill is an operator contract, not a giant all-purpose prompt. Contributions should make routing clearer, safer, easier to verify, or easier to maintain.

## Before You Edit

Read these first:

1. `SKILL.md` — source of truth for the operator contract and approval behavior.
2. `references/maintainer-bar.md` — anti-bloat rules and ownership map.
3. `references/golden-prompts.md` — public calibration corpus.
4. `references/negative-prompts.md` — non-trigger calibration corpus.
5. `tests/golden-routes.json` and `tests/negative-routes.json` — machine-readable fixture copies.
6. `tests/live-eval-scenarios.json` — model-in-loop route scoring scenarios.

## What Belongs Where

- Put concise operator rules in `SKILL.md`.
- Put routing detail in `references/route-map.md`.
- Put platform-specific routing in `references/platform-routes.md`.
- Put approval edge cases in `references/approval-edge-cases.md`.
- Put examples and evaluation prompts in `references/example-routes.md`, `references/golden-prompts.md`, `references/negative-prompts.md`, and the matching fixture files under `tests/`.
- Keep public positioning in `README.md` honest and compact.

## Quality Bar

A good contribution should improve at least one of:

- trigger precision
- route quality
- approval/safety clarity
- verification quality
- public usability
- maintainability

Do not add ceremony just because it looks impressive.

## Required Checks

Run before handing off changes:

```bash
python3 -m py_compile scripts/self-test.py
python3 -m py_compile scripts/render-golden.py
python3 -m py_compile scripts/score-live-eval.py
python3 scripts/render-golden.py --check
python3 scripts/score-live-eval.py --check-fixtures
python3 scripts/self-test.py
```

If you change golden or negative prompt rows, update the JSON fixture first, then
run `python3 scripts/render-golden.py --write`. The self-test fails when the
markdown table and JSON fixtures drift.

## Safety Rules

- Do not claim guaranteed GitHub stars, zero risk, or absolute safety.
- `side_effect_gate` means the immediate next action only.
- Remote writes, messages, deploys, installs, payments, destructive commands, or trust-boundary changes require approval.
- Keep `SKILL.md` as the approval source of truth; references and README may clarify but must not widen it.
