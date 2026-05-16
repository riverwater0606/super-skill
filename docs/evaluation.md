# Evaluation

Super Skill is evaluated on routing quality, safety, maintainability, and evidence discipline.

## What The Self-Test Proves

`scripts/self-test.py` checks that:

- `SKILL.md` still has the core route contract and approval source-of-truth language.
- reference links exist.
- golden prompt fixtures and markdown are synchronized.
- negative trigger fixtures and markdown are synchronized.
- live-eval scenario fixtures are valid and scoreable.
- side-effect gates are exact immediate-action gates.
- examples do not teach unsafe approval behavior.
- public docs do not make unsupported GitHub-star, perfect, or zero-risk promises.
- README, CONTRIBUTING, CHANGELOG, CI, and fixture files exist with required signals.

## What It Does Not Prove

The self-test does not execute a live model through every prompt. It is a static
and semantic regression gate. `scripts/score-live-eval.py` adds a model-in-loop
scoring surface when captured route outputs are available, but it still depends
on the quality of the captured outputs. Treat both as guardrails, not a
guarantee. The GitHub workflow is an exportable template until this directory is
published as a repository root.

## Manual Review Checklist

Before publishing or major changes, review:

- Does `super-skill` still feel like a calm front door rather than a bloated runtime?
- Does every route choose the lightest path that preserves quality?
- Does every `side_effect_gate` describe only the immediate next action?
- Do negative fixtures protect tiny, explicit-tool, and planning-only prompts from accidental escalation?
- Are plugin choices based on context leverage, not prestige?
- Are remaining risks reported honestly?
- Are public docs clear without promising stars, zero risk, or absolute safety?
