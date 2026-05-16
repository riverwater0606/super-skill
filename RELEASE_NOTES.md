# Super Skill v1.0.0-rc.1

## Summary

This release candidate packages Super Skill as a public-ready Codex skill with
calibration fixtures, regression checks, model-output scoring, CI, contribution
rules, security expectations, and showcase media.

## Highlights

- Front-door operator contract in `SKILL.md`.
- Progressive-disclosure routing references under `references/`.
- Golden and negative prompt fixtures under `tests/`.
- Dependency-free regression harness in `scripts/self-test.py`.
- Model-in-loop scoring harness in `scripts/score-live-eval.py`.
- GitHub Actions workflow for release checks.
- Showcase poster, GIF teaser, and MP4 demo under `assets/showcase/`.

## Verification

Passed locally:

```bash
python3 -m py_compile scripts/self-test.py scripts/render-golden.py scripts/score-live-eval.py
python3 scripts/render-golden.py --check
python3 scripts/score-live-eval.py --check-fixtures
python3 scripts/self-test.py
```

The latest model-in-loop route scoring run before packaging scored `24/24`.
That result is evidence of current calibration quality, not a guarantee for all
future model versions or prompts.

## Known Residual Risks

- A public repository still needs the maintainer's preferred release target
  created. The package is prepared with an MIT license.
- Live model behavior can drift; keep fixture checks and live-eval scoring in
  the release process.
- The showcase video is bundled locally; if the target platform has file-size
  limits, use the GIF teaser or host the MP4 as a release asset.
