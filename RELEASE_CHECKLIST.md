# Release Checklist

Use this checklist before publishing Super Skill to a public repository,
marketplace, or shared skill registry.

## Package Hygiene

- [ ] `.omx/`, local logs, private state, and machine-specific files are absent.
- [ ] No absolute local paths appear in public docs or scripts.
- [ ] No credentials, API keys, tokens, cookies, or private prompts are present.
- [ ] Showcase media is intentional and sized for the target platform.
- [ ] License is MIT unless the maintainer intentionally changes it before publication.

## Verification

Run:

```bash
python3 -m py_compile scripts/self-test.py
python3 -m py_compile scripts/render-golden.py
python3 -m py_compile scripts/score-live-eval.py
python3 scripts/render-golden.py --check
python3 scripts/score-live-eval.py --check-fixtures
python3 scripts/self-test.py
```

Optional live-eval check:

```bash
python3 scripts/score-live-eval.py --answers route-outputs.jsonl
```

## Public Positioning

- [ ] README explains `direct`, `plan`, and `goal`.
- [ ] README explains `local-only`, `read-only`, and `needs-approval`.
- [ ] Public text avoids guaranteed GitHub stars, perfect outcomes, or zero-risk claims.
- [ ] Security expectations match `SECURITY.md`.
- [ ] Maintainer/contributor rules point back to `SKILL.md` as the approval source of truth.

## Release Notes

- [ ] `CHANGELOG.md` has a dated release section.
- [ ] Known residual risks are listed honestly.
- [ ] The published tag matches the package version.
