# Changelog

All notable changes to Super Skill are documented here.

## Unreleased

No changes yet.

## v1.0.0-rc.1 - 2026-05-16

### Added

- Public-facing `README.md` for the operator contract, route model, safety boundaries, examples, and self-test usage.
- Dependency-free `scripts/self-test.py` regression harness.
- `tests/golden-routes.json` fixture data for golden prompt calibration.
- `tests/negative-routes.json` fixture data for non-trigger calibration.
- `tests/live-eval-scenarios.json` and `scripts/score-live-eval.py` for model-in-loop route scoring.
- `scripts/render-golden.py` to render/check `references/golden-prompts.md` from fixtures.
- Architecture and evaluation notes under `docs/`.
- exportable GitHub Actions workflow template at `.github/workflows/self-test.yml`.
- `CONTRIBUTING.md` with maintainer guidance and required checks.

### Changed

- Golden prompt calibration now uses exact immediate-action side-effect gates.
- Blank `super-skill` invocation now has an explicit intake-only behavior.
- Public-quality / GitHub-star prompts are framed as quality hardening, not popularity guarantees.
- Perfect/no-risk prompts are framed as residual-risk closure, not literal zero-risk promises.

### Verification

- `python3 -m py_compile scripts/self-test.py`
- `python3 -m py_compile scripts/render-golden.py`
- `python3 -m py_compile scripts/score-live-eval.py`
- `python3 scripts/render-golden.py --check`
- `python3 scripts/score-live-eval.py --check-fixtures`
- `python3 scripts/self-test.py`
