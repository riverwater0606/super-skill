# Super Skill

Super Skill is a front-door operator skill for Codex. It helps route broad,
hands-off work into the right execution path, preserve approval boundaries, and
finish with evidence instead of stopping at a suggestion.

It is intentionally not a giant all-purpose prompt. The skill decides when to
stay direct, when to plan, when to escalate to `goal`, which trusted
skills/plugins should be used, and what proof is strong enough for the task.

[![Showcase poster](assets/showcase/poster.png)](assets/showcase/super-skill-showcase.mp4)

Watch the showcase: [MP4](assets/showcase/super-skill-showcase.mp4) or
[GIF teaser](assets/showcase/super-skill-teaser.gif).

## What It Does

- Converts broad requests into a compact route contract.
- Chooses the lightest useful mode: `direct`, `plan`, or `goal`.
- Keeps side effects explicit with `local-only`, `read-only`, or
  `needs-approval`.
- Uses installed skills/plugins when they improve access, evidence, or safety.
- Pushes completion-sensitive work toward verification, not vibes.
- Protects against overclaiming: GitHub stars, perfect outcomes, and zero risk
  are never guaranteed.

## When To Use It

Good fit:

```text
$super-skill handle this dashboard end to end
$super-skill turn this rough idea into a spec, tasks, implementation, and proof
$super-skill harden this skill for public release
```

Poor fit:

```text
Rename this button
Explain this one error
Use this exact tool and only inspect one file
```

If the task is tiny or the user already selected the exact workflow, Super Skill
should step aside and keep the response direct.

## Install

Clone or copy this repository into your Codex skills directory:

```bash
mkdir -p ~/.codex/skills
cp -R super-skill-public ~/.codex/skills/super-skill
```

The installed folder should contain `SKILL.md`, `references/`, `scripts/`,
`tests/`, and `agents/openai.yaml`.

Reload Codex after installation so the skill metadata is discovered.

## Verify

Run the release checks from the repository root:

```bash
python3 -m py_compile scripts/self-test.py
python3 -m py_compile scripts/render-golden.py
python3 -m py_compile scripts/score-live-eval.py
python3 scripts/render-golden.py --check
python3 scripts/score-live-eval.py --check-fixtures
python3 scripts/self-test.py
```

For captured model outputs, score JSONL answers with:

```bash
python3 scripts/score-live-eval.py --answers route-outputs.jsonl
```

## Project Layout

```text
SKILL.md                      Operator contract and trigger rules
agents/openai.yaml            UI metadata
references/                   Progressive-disclosure routing guidance
tests/golden-routes.json      Golden calibration fixtures
tests/negative-routes.json    Non-trigger calibration fixtures
tests/live-eval-scenarios.json
scripts/render-golden.py      Fixture-to-markdown renderer/checker
scripts/score-live-eval.py    Model-output scoring harness
scripts/self-test.py          Dependency-free release regression test
docs/                         Architecture and evaluation notes
assets/showcase/              Public demo media
```

## Maintainer Bar

Contributions should make routing clearer, safer, easier to verify, or easier to
maintain. Read `CONTRIBUTING.md` and `references/maintainer-bar.md` before
changing semantics.

Approval behavior belongs in `SKILL.md`; references and README text may clarify
it, but must not widen it. In particular, remote writes, messages, deploys,
installs, payments, destructive commands, and trust-scope changes remain
`needs-approval`.

## Release Status

Current local package: `v1.0.0-rc.1`.

The release has a static self-test harness and a model-in-loop scoring surface,
but those checks are guardrails, not guarantees. Report residual risk honestly.
