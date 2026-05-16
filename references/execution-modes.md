# Execution Modes

Use this file when the task is broad enough that route selection alone is not
enough and `super-skill` needs to choose the right execution shape.

## Core Principle

`super-skill` should choose the execution mode, not impersonate every mode.

- If the task is small, stay direct.
- If the task is a real multi-step objective, hand off to `goal`.
- If the task is broad and timeboxed, use `goal` with bounded subagents.

## 30-Minute Mode

Use 1-2 subagents maximum.

- Keep the main agent on integration and verification.
- Good lanes: quick repo mapping, bug hypothesis, test strategy, security
  spot-check, UI critique.
- Do not hand off the critical path if the next local action depends on that
  result.

## 1-Hour Expansion Mode

Use 2-4 subagents when the user asks for broad but time-limited improvement.

- Keep the main agent responsible for integration, edits, and final
  verification.
- Cover at least three practical lanes when relevant:
  - configuration/routing
  - skills/prompts/runbooks
  - safety/reliability
  - verification/readiness
  - creative/product expansion
- Reserve a small innovation slice after the first audit pass.
- Good artifacts:
  - prompt
  - runbook
  - checklist
  - goal template
  - routing-map patch
  - local memory note
  - reusable command recipe
  - small automation proposal

## 2-Hour Mode

Use 3-5 subagents when the task spans multiple dimensions.

Typical lanes:

- `explore` for repo mapping
- `executor` for one implementation slice
- `test-engineer` or `verifier` for evidence
- `code-reviewer` or `security-reviewer` for risk
- `designer` for UI/UX

Give each agent:

- a clear owner scope
- an expected output
- completion criteria

Avoid two agents editing or judging the same unresolved slice.

## 3-Hour Full-Spectrum Mode

Use 4-6 subagents only when the user explicitly asks for broad coverage.

Cover these dimensions when relevant:

- architecture
- bugs
- tests
- security
- performance
- UI/UX
- functionality
- deployment/readiness
- official docs/references
- marketing
- art direction
- story/worldbuilding
- release readiness

Split into two phases:

- Phase A: audit/fix/readiness
- Phase B: brainstorm/new value

Keep at least one lane creative when the request permits it.

## Gates

- Scope Gate:
  - objective, done criteria, route, and agent count are reasonable
- Change Gate:
  - implementation passes build/typecheck/lint/targeted tests or equivalent
    checks
- Behavior Gate:
  - UI/browser/API/security behavior is checked when relevant
- Innovation Gate:
  - for 1-hour, 2-hour, or 3-hour broad tasks, include at least one
    brainstormed improvement, prototype, creative direction, local operator
    artifact, or implementation-ready proposal unless the user forbids new
    scope
- Evidence Gate:
  - final answer includes what changed, proof, remaining risk, and what new
    value was created or proposed

## Stop Rules

Stop instead of expanding when:

- the requested objective is done,
- the timebox is exhausted,
- missing authority blocks progress,
- new work is unrelated,
- or two repair loops fail inside the same scope.

For broad timeboxed requests, "audit complete" is not enough if the user asked
for full-spectrum improvement and there is still safe room for a new-value pass.
