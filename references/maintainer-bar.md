# Maintainer Bar

Use this file when editing `super-skill`. Its job is to protect the operator
feel that makes the skill valuable.

## What Must Stay True

- `super-skill` remains the front door, not a replacement for `goal`.
- The main `SKILL.md` stays as the operator contract, not a full encyclopedia.
- Approval behavior has one source of truth: `SKILL.md`.
- Approval gray areas are clarified in `approval-edge-cases.md`.
- Trigger calibration lives in `trigger-cases.md`.
- Public philosophy lives in `operator-principles.md`.
- Mode selection semantics live in `mode-selector.md`.
- Route comparison heuristics live in `route-scoring.md`.
- Routing detail lives in `route-map.md`.
- Platform/plugin-specific mappings live in `platform-routes.md`.
- Timebox and lane detail lives in `execution-modes.md`.
- Calibration examples live in `example-routes.md`.
- Public evaluation prompts live in `golden-prompts.md`.
- Negative trigger fixtures live in `negative-prompts.md` and `tests/negative-routes.json`.
- Public showcase prompts live in `showcase-prompts.md`.
- Evidence quality guidance lives in `evidence-patterns.md`.
- Recovery behavior lives in `failure-recovery.md`.

## Anti-Bloat Rules

Do not add a new rule unless it improves at least one of these:

- trigger precision
- route quality
- safety / approval clarity
- verification quality
- maintainability

If a new paragraph only adds coverage but not leverage, it probably belongs in a
reference file or should be deleted.

## When Adding New Behavior

If the new behavior changes:

- **trigger semantics**:
  - update frontmatter `description`
  - update `Trigger Shape`
  - update `trigger-cases.md` when new positive/negative trigger patterns appear
- **approval semantics**:
  - update `SKILL.md`
  - update `approval-edge-cases.md` when gray areas change
  - keep references aligned, but do not let them become independent sources
- **routing semantics**:
  - update `route-scoring.md` when route-choice heuristics change
  - update `route-map.md`
  - update `platform-routes.md` when the change is mostly platform/plugin-specific
  - add or adjust an example in `example-routes.md` if the behavior is novel
- **calibration/eval semantics**:
  - update `golden-prompts.md` when the expected mode/plugin/approval choice changes
  - update `negative-prompts.md` and `tests/negative-routes.json` when auto-trigger boundaries change
  - update `tests/live-eval-scenarios.json` when live-model route expectations change
- **mode selection semantics**:
  - update `mode-selector.md`
  - keep `SKILL.md` summary aligned but shorter than the reference
- **execution shape**:
  - update `execution-modes.md`
- **verification semantics**:
  - update `evidence-patterns.md` when the evidence bar changes
- **recovery semantics**:
  - update `failure-recovery.md` when fallback/recovery behavior changes

## Smell List

Treat these as warning signs:

- `super-skill` starts duplicating `goal`
- every new use case becomes a new top-level bullet in `SKILL.md`
- plugin usage is favored for prestige instead of leverage
- examples stop matching the route contract
- a tiny task starts routing through too many layers

## High-Quality Edit Test

After any non-trivial edit, ask:

1. Is trigger precision better, not broader?
2. Is the main file clearer, not heavier?
3. Is there still one source of truth for approval?
4. Did route quality improve for a real task?
5. Would this change make the skill feel more calm and competent in use?
6. Did `scripts/self-test.py` pass when the edit changed routing, approval, evidence, examples, or golden prompts?
