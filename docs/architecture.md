# Architecture

Super Skill is organized as a small operator system rather than one giant prompt.

## Layers

1. `SKILL.md` — the operator contract and approval source of truth.
2. `references/` — focused guidance for triggers, routing, platforms, evidence, recovery, examples, and execution modes.
3. `tests/golden-routes.json` — canonical calibration fixtures for public prompt behavior.
4. `tests/negative-routes.json` — canonical non-trigger fixtures for prompt boundaries.
5. `tests/live-eval-scenarios.json` — model-in-loop scenario expectations for route contract scoring.
6. `references/golden-prompts.md` and `references/negative-prompts.md` — human-readable renderings of fixture corpora.
7. `scripts/render-golden.py` — generates/checks the markdown calibration tables from fixtures.
8. `scripts/score-live-eval.py` — scores captured model route outputs against live-eval scenarios.
9. `scripts/self-test.py` — dependency-free regression checks for contract drift, fixture drift, public docs, examples, and unsafe claims.
10. Public project files — `README.md`, `CONTRIBUTING.md`, `CHANGELOG.md`, and CI workflow.

## Source-of-truth Rules

- Approval behavior belongs in `SKILL.md`.
- Trigger calibration belongs in `references/trigger-cases.md` plus golden fixtures.
- Non-trigger calibration belongs in `tests/negative-routes.json`.
- Prompt calibration belongs first in `tests/golden-routes.json`, then is rendered into `references/golden-prompts.md`.
- Public positioning belongs in `README.md`, but must not widen the contract.

## Change Flow

1. Edit fixtures or the relevant reference.
2. If golden or negative fixtures changed, run `python3 scripts/render-golden.py --write`.
3. Run `python3 scripts/render-golden.py --check`.
4. Run `python3 scripts/score-live-eval.py --check-fixtures`.
5. Run `python3 scripts/self-test.py`.
6. Read changed docs for tone, overpromise, and contributor clarity.
