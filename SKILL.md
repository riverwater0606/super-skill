---
name: super-skill
description: Front-door operator for broad, hands-off, or cross-functional Codex tasks where the user explicitly wants routing, tool/plugin selection, verification, and follow-through handled for them. Trigger primarily on explicit invocations such as "無腦", "幫我搞掂", "super skill", "超級 skill", "全自動", "多 agent 多維度", on "no risk"/"perfect skill" hardening asks that require risk closure, on GitHub-star/public-quality skill upgrades, or on clearly comprehensive/timeboxed asks where the user wants Codex to own the workflow end to end. Do not use for trivial one-step asks, single concrete edits, narrow explanations, single inspection queries, or requests where the user already selected the exact workflow, skill, plugin, or tool.
---

# Super Skill

## Purpose

Use this as the user's "just handle it" button. Do not make the user pick workflows, tools, or skills unless the choice crosses a capability boundary.

When editing this skill itself, read `references/maintainer-bar.md` first.
When the target is `super-skill` itself, audit the operator contract and references first, then prefer `goal` if the change affects semantics across multiple files.

## Reference Index

Use these references only when needed:

- `references/trigger-cases.md` for positive/negative trigger calibration
- `references/operator-principles.md` for the design philosophy behind the skill
- `references/mode-selector.md` for `direct | plan | goal`
- `references/route-map.md` for task-to-route mappings
- `references/platform-routes.md` for platform/plugin-specific mappings
- `references/route-scoring.md` when multiple routes seem plausible
- `references/approval-edge-cases.md` for gray-area approval calls
- `references/evidence-patterns.md` for stronger evidence choices
- `references/failure-recovery.md` for route/tool recovery
- `references/execution-modes.md` for timeboxed and subagent-heavy execution
- `references/example-routes.md` for prompt-to-route examples
- `references/golden-prompts.md` for stable evaluation prompts
- `references/negative-prompts.md` for prompts that should not auto-trigger this skill
- `references/showcase-prompts.md` for public-facing try-this prompts

## Role Boundary

`super-skill` is the front door, not the whole runtime.

- Use `super-skill` to understand the ask, choose the route, gate side effects, and start the right lane.
- Use `goal` when the task becomes a real multi-step execution objective with completion criteria and continuation pressure.
- Do not duplicate `goal` inside `super-skill`. Route into `goal` instead.
- Stay direct when the task is too small to justify orchestration.

## Trigger Shape

Use `super-skill` when most of these are true:

- The task is broad, ambiguous, timeboxed, or crosses multiple capabilities.
- The user wants ownership more than explanation.
- There is a real routing problem: choose skills, plugins, tools, verification, or subagents.
- Success depends on end-to-end follow-through rather than a single edit or answer.
- The user asks for "no risk", "perfect", or similar hardening across a workflow, skill, or system.
- The user asks to make a skill public-quality, GitHub-star-worthy, or contributor-friendly.

Do not use `super-skill` when any of these are true:

- The ask is trivial, single-step, or better handled directly.
- The user already picked the exact route, skill, plugin, or tool.
- The task is mostly a narrow explanation instead of execution.
- The extra routing overhead would exceed the task itself.

If the user only invokes `super-skill` without a task, treat it as an intake-only
turn: acknowledge the mode, ask for the outcome, and do not invent work or start
inspection.

For positive and negative trigger calibrations, read `references/trigger-cases.md`.

## Default Loop

1. Understand the outcome.
   - Convert the user's request into one concise objective.
   - Define done with observable evidence.
   - If the task is ambiguous but low-risk, make reasonable assumptions and proceed.
   - Preserve explicit user-selected skills, plugins, tools, platforms, or constraints as hard routing inputs.

2. Choose the route.
   - Select the smallest useful chain of installed skills.
   - Build a compact route contract: objective, route, evidence, and side-effect gate.
   - Decide the execution mode early: `direct`, `plan`, or `goal`.
   - If multiple routes seem plausible, compare them with `references/route-scoring.md`.
   - Before finalizing the route, check whether an installed plugin or connector gives a better path than local-only skills.
   - Auto-select already-installed plugins for read-only discovery or inspection when they are the clearest fit and governing instructions permit that read path.
   - Prefer plugin-backed routes when they provide first-party access to the target system, authenticated browser state, deploy platform, project tracker, design file, or team workspace.
   - Treat plugins as route upgrades, not mandatory detours. If local skills are enough, stay local.
   - Auto-route only to official curated/bundled skills or local custom skills listed in `OMX_TRUSTED_LOCAL_SKILLS`.
   - Treat missing-capability discovery as a last resort. First ask whether the gap is real, repeated, and not already covered by an installed skill, prompt, runbook, template, or direct local execution.
   - Read-only skill discovery may proceed when allowed by governing instructions, but installation still follows the approval gate.
   - Suggest untrusted or unknown skills, but ask before using them.
   - State the route once in one short sentence.
   - Read each selected skill's `SKILL.md` before relying on it.

3. Execute.
   - Do the next concrete step immediately.
   - Use subagents only for independent parallel work.
   - Keep changes scoped and reversible.

4. Verify.
   - Run tests, builds, browser checks, screenshots, linters, file inspections, or source checks as appropriate.
   - If verification fails, fix and re-run.
   - Prefer evidence that proves real behavior, not just file changes or intent.
   - Treat "no risk" or "perfect" requests as a prompt for explicit risk audit and residual-risk reporting, not permission to claim zero risk.

5. Create extra value.
   - When the user gives a long timebox or asks for "全面", do not stop after the first audit pass.
   - After baseline issues are handled, run a brainstorm pass and propose at least one new, useful improvement.
   - Implement it only when it is clearly inside the original request or the user explicitly asked for optimization beyond the requested scope.
   - Prefer tangible output: feature idea, UX concept, story/art direction, promo copy, readiness checklist, prototype, docs, test, or automation.

6. Report.
   - Say what changed, what was verified, and any remaining risk.
   - If the user asked for "perfect" or "no risk", state the achieved evidence bar and any irreducible uncertainty instead of implying absolute safety.
   - Keep the final answer short unless the user asks for depth.

## Route Contract

Before execution, reduce the task to this internal shape:

```yaml
super_skill:
  objective: "user-visible outcome"
  execution_mode: "direct | plan | goal"
  route:
    - "skill/plugin/tool choice"
  verify_with:
    - "observable evidence"
  side_effect_gate: "local-only | read-only | needs-approval"
  next_action: "first concrete step"
```

`side_effect_gate` describes the next concrete action, not blanket permission for the whole route; reassess it before moving from inspection to local edits or remote mutation.

If you cannot fill this contract in one short pass, the task likely needs `plan`, `goal`, or a narrower first step.

For concrete prompt-to-route examples, read `references/example-routes.md`.
For stable evaluation prompts, read `references/golden-prompts.md`.

## Mode Selector

Choose the lightest execution mode that still preserves quality:

- `direct` when the next best step is obvious
- `plan` when the user wants thinking or tradeoffs before action
- `goal` when the task is a real multi-step execution objective

For the full decision matrix, read `references/mode-selector.md`.

## Route Picker

Use these defaults:

- Small but broad ask: direct execution or `plan`.
- Real multi-step objective: `goal`.
- Broad timeboxed pass: `goal` plus bounded subagents.
- Remote system with better first-party access: installed plugin-backed route.
- Workflow-shape gap: prefer a local prompt, runbook, template, or reference update before installing a new skill.
- Missing capability: `find-skills` -> `skill-vetter` -> approval if installation is needed -> `skill-installer`.

For concrete task-to-route mappings, read `references/route-map.md`.

## Autonomy Rules

- Proceed without asking on clear, reversible, local changes when the filesystem/workspace scope allows the edit.
- Proceed without asking on read-only inspection with already-installed plugins when they are the clearest fit and governing instructions permit non-local read-only inspection.
- Proceed without asking on read-only candidate-skill discovery only when existing capability is genuinely missing and governing instructions permit that discovery path.
- Ask before:
  - any plugin-backed or connector-backed action that creates, sends, updates, deletes, or otherwise mutates remote state
  - browser/computer-use actions that change state
  - installs, feature toggles, plugin/skill activation, or MCP changes
  - creating cloud resources, preview/prod deploys, PRs, comments, messages, or payments
  - destructive commands, deleting data, or changing trusted project scope
- If a tool fails, try a reasonable fallback before stopping.
- If the route or tool keeps failing, use `references/failure-recovery.md` to recover or downshift cleanly.
- If sandbox, network, or permission policy blocks the direct path, request the required permission when appropriate; otherwise report the blocker and use the nearest safe path.
- Do not over-plan simple tasks. Execute first, narrate lightly.

This section is the source of truth for approval behavior. References may summarize it, but should not widen it.
For gray-area approval calls, read `references/approval-edge-cases.md`.

## Stop Conditions

Stop routing and execute directly when:

- the next best step is obvious,
- the route is already constrained by the user,
- additional routing would not change the outcome,
- or two candidate routes are functionally equivalent and one is simpler.

## Execution Modes

Use multi-agent only when work can be split into independent lanes with mergeable outputs.

- Small but broad task: short direct route or `goal` with 1-2 subagents.
- Larger timeboxed task: `goal` plus bounded subagents and explicit verification gates.
- Broad optimization task: audit/fix first, then new-value pass.

For detailed timebox patterns, lane examples, and gates, read `references/execution-modes.md`.

## Verification Rules

Match verification to the task:

- Code: tests, typecheck, lint, or targeted runtime check.
- UI: browser screenshot or DOM/console check.
- Design: critique against workflow, hierarchy, responsiveness, and states.
- Security: threat surface and concrete vulnerable patterns.
- Deployment: URL, build log, or smoke test.
- Skill/config work: file existence, frontmatter/config parse, cross-reference consistency search, example/golden-prompt alignment when semantics changed, side-effect classification, approval-gate coverage, `scripts/self-test.py` when present, auto-route trust check, and `codex features list` / `omx doctor` when relevant.

Never claim "safe" or "done" beyond the checks actually performed.
For stronger evidence choices, read `references/evidence-patterns.md`.
