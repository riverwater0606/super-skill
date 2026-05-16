# Evidence Patterns

Use this file when choosing what counts as good verification for a
`super-skill` task.

## Core Rule

Prefer the smallest evidence that proves the claim, but do not accept vague
surrogates when stronger evidence is practical.

Good evidence should be:

- directly tied to the claimed outcome
- observable by a human or another agent
- hard to fake accidentally
- proportional to the task

## Evidence Ladder

From weakest to strongest:

1. intention only
2. file changed
3. command ran
4. command output matches expectation
5. behavior observed in browser/runtime
6. independent cross-check confirms the result

Prefer levels 4-6 for non-trivial work.

## By Task Type

### Code change

Good evidence:

- targeted tests pass
- typecheck/lint passes where relevant
- runtime path or failing case is shown to work

Weak evidence:

- "the code looks right"
- "the file saved successfully"

### UI / frontend

Good evidence:

- screenshot or DOM evidence for the repaired state
- console check for the touched flow
- interaction path observed in browser

Weak evidence:

- static code inspection only

### Design / UX

Good evidence:

- screenshot plus critique against hierarchy, spacing, and states
- responsive check when the task implies multiple viewports

### Deployment / production investigation

Good evidence:

- logs, deployment metadata, or env inspection tied to the symptom
- smoke check against the relevant route

Weak evidence:

- just saying the deploy platform looks healthy

### Plugin / remote workflow

Good evidence:

- read-only metadata or returned object IDs for inspection tasks
- explicit approval plus returned mutation evidence for write tasks

### Planning

Good evidence:

- concrete plan artifact
- explicit tradeoffs
- clear next action

Weak evidence:

- generic brainstorming without a decision shape

### Skill / prompt / routing / config work

Good evidence:

- targeted readback of the changed files
- frontmatter, schema, or config parse when applicable
- cross-reference consistency checks when semantics changed
- side-effect gate readback (`local-only`, `read-only`, `needs-approval`) when approval wording changed
- example-route or golden-prompt alignment when routing, approval, or mode logic changed
- residual-risk closure: list known remaining risks, confirm no unsupported "perfect/no-risk" claim, and tie each accepted risk to a verification limit
- `scripts/self-test.py` pass when the skill provides one and routing/eval semantics changed
- golden prompt, negative prompt, and live-eval fixture checks when trigger boundaries changed
- command-based feature checks when the change affects live Codex/OMX behavior

Weak evidence:

- "the docs feel cleaner"
- "the wording is improved"

## Minimum Evidence Heuristic

If the task:

- changes code: get execution evidence
- changes UI: get browser evidence
- changes remote state: get returned object/state evidence
- stays at planning level: get a concrete artifact
- changes skill/routing/config semantics: get consistency evidence plus any available parse or feature check

## Tie-Break Rule

If two evidence choices are available, prefer:

- the one closer to real behavior
- unless it adds significant cost without changing confidence
