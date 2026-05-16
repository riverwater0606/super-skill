# Super Skill Route Map

## Quick Commands the User Can Say

- `$super-skill` (intake-only; ask for the objective)
- `$super-skill 幫我搞掂這件事`
- `$super-skill 無腦完成這個專案`
- `$super-skill 自動判斷要用什麼 skill`
- `$super-skill 全面檢查、修復、驗證`
- `$super-skill 做到可以交付`
- `$super-skill 打造成 GitHub 高星 skill` (public-quality, not guaranteed popularity)
- `$super-skill 多 agent 多維度以1小時全面檢查並優化我的 Codex，順便腦暴新東西`
- `$super-skill 多 agent 多維度以3小時全面檢查並優化這個專案，最後要腦暴新東西`

## Selection Order

Choose routes in this order:

1. Explicit user constraint: named skill, plugin, platform, repo system, or timebox
2. Execution mode: `direct`, `plan`, or `goal` using `mode-selector.md`
3. Side-effect gate: classify the next action as `local-only`, `read-only`, or `needs-approval`
4. Installed plugin for read-only access when it clearly improves fidelity
5. Trusted local/curated skill chain
6. Direct local execution when routing overhead is unnecessary
7. Local prompt/runbook/template/reference upgrade when the gap is workflow shape rather than raw capability
8. New-skill discovery only when existing capability is genuinely missing

## Goal Handoff Rule

Use `super-skill` to decide the lane. Use `goal` to run sustained execution.

Escalate to `goal` when:

- the task has real completion criteria,
- the task will likely require multiple concrete steps,
- continuation pressure matters,
- or progress/evidence needs to be tracked across subtasks.

Stay inside `super-skill` when:

- the route choice is the main problem,
- the task is broad but shallow,
- or the best next step is still immediate and small.

## Do Not Escalate to Super Skill

Stay direct instead when the ask is:

- a simple command/result lookup,
- a narrow code explanation,
- a single obvious file edit,
- a small bug fix with no routing ambiguity,
- or anything where the route is already fully determined.

Blank invocation rule:

- If the user only names `super-skill`, use `direct` intake. Ask for the desired
  outcome and do not inspect files, spawn agents, or infer a hidden objective.

## Decision Table

### Core Routes

| User intent | Primary route | Verification |
| --- | --- | --- |
| "做完整個任務 / 做到沒風險" | `goal` -> execution -> risk audit | completion criteria evidence + residual-risk statement |
| "30分鐘多 agent" | `goal` -> 1-2 subagents | tight gates + evidence |
| "1小時全面優化" | `goal` -> 2-4 subagents -> innovation slice | audit/fix + one new local artifact |
| "2小時深度開發" | `goal` -> 3-5 subagents | staged gates + final integration |
| "3小時全面多維度" | `goal` -> 4-6 subagents -> innovation sprint | audit/fix/readiness + new value evidence |
| "改善 Codex" | `super-codex` -> config/skills | `codex features list`, `omx doctor` |
| "升級 super-skill 本身" | `goal` -> `maintainer-bar` -> semantic patch -> consistency verification | route/example/golden-prompt alignment + residual-risk closure |
| "打造 GitHub 高星 skill / public-quality skill" | `goal` -> public docs -> self-test harness -> maintainer review | README clarity + self-test + no-overpromise risk closure |
| "做 UI/app/site" | `open-design` -> `frontend-skill` | browser/screenshot |
| "高質感前端/UI" | `frontend-design` -> `impeccable` or `ui-ux-pro-max` | visual/browser evidence |
| "debug/fix" | inspect -> fix -> tests | failing case passes |
| "review" | `code-review` or `security-review` | findings or no-issue statement |
| "security/privacy/auth/secrets" | `security-threat-model` -> `security-best-practices` -> `security-review` | concrete vulnerable patterns or no-issue evidence |
| "visual/UI QA" | `open-design` -> `playwright`/`agent-browser` -> `visual-verdict` | screenshot/DOM/console evidence |
| "need implementation plan before coding" | `plan` first, then direct or `goal` | concrete plan artifact |
| "文件/PDF/Notebook" | `doc`/`pdf`/`nano-pdf`/`jupyter-notebook` | rendered/parsed output |
| "audio/video transcription" | `transcribe` unless user asks local/no API, then `openai-whisper` | transcript file or blocker |
| "ask another model" | `ask-gemini` for brainstorming/design, `ask-claude` for code/review/critique, only if local CLI exists | saved `.omx/artifacts/*` artifact |
| "找新能力" | `find-skills` -> `skill-vetter` -> approval if install is needed -> `skill-installer` | installed skill + validation, or documented no-install decision |
| "create plugin" | `plugin-creator` | scaffolded/validated plugin files |
| "publish/ship local changes" | `yeet` only when user explicitly asks | git/deploy evidence |

### Platform-Specific Routes

For plugin-specific and platform-specific mappings, read `platform-routes.md`.

## Route Quality Bar

Good `super-skill` routing should:

- shrink user decision load,
- choose the lightest path that preserves quality,
- avoid stacking multiple overlapping skills/plugins without leverage,
- keep verification proportional to the task,
- and leave behind evidence, not just activity.

Bad `super-skill` routing usually:

- duplicates what `goal` already does better,
- turns a tiny fix into an orchestration ceremony,
- or stacks tools and skills for status rather than leverage.

For concrete calibrations, read `example-routes.md`.

## Broad Project Coverage

When the user asks for full-spectrum coverage, consider these lanes:

- Architecture and code structure
- Bugs and edge cases
- Tests and CI readiness
- Security and privacy
- Performance and scalability
- UI/UX and accessibility
- Core functionality and product fit
- Deployment and release readiness
- Official docs/reference alignment
- Marketing and positioning
- Art direction and visual identity
- Story, worldbuilding, lore, onboarding, or user delight

For timeboxes of 1 hour or more, reserve time for a brainstorm/new-value phase. Produce at least one concrete artifact: feature proposal, prototype patch, design brief, campaign copy, story/world concept, art direction, checklist, prompt, runbook, goal template, local memory note, or implementation plan.

## Codex Self-Expansion Artifacts

When optimizing Codex itself, do not limit improvements to skills. Consider:

- `~/.codex/prompts/*.md` for reusable specialist prompts.
- `~/.codex/memories/*.md` for stable operator preferences and recurring lessons.
- Workspace `.omx/runbooks/*.md` for repeatable project workflows.
- Workspace `.omx/templates/*.md` for goal kickoff, handoff, readiness, and verification templates.
- `~/.codex/AGENTS.md` overlays for concise global behavior that should apply across sessions.
- Skill routing maps only when a workflow should become discoverable automatically.

## Tie-Break Rules

- Prefer explicit user-named skills over automatic routing.
- Prefer explicit user-named plugins over generic local tooling.
- If a relevant plugin is already installed and provides deeper system context than a local skill alone, prefer the plugin-backed path when governing instructions permit that read path.
- Auto-select installed plugins for read-only discovery or inspection when they are the clearest fit and governing instructions permit that read path.
- Do not force plugin usage when the task is fully local and the plugin adds no real leverage.
- For duplicate root/system skills, prefer the explicitly named skill path; otherwise prefer system skills for OpenAI-maintained core behaviors and local custom skills for user-created workflows.
- For audio: `transcribe` is the default because it supports API transcription and diarization; use `openai-whisper` when the user asks for local/offline/no API-key transcription.
- For second opinions: use `ask-gemini` for divergent brainstorming and product/design ideation; use `ask-claude` for code critique, review, and careful writing; verify the local CLI exists first.
- For deployment: choose the provider named by the repo or user; if unclear, inspect project config before picking Vercel, Netlify, Cloudflare, or Render.
- For media generation: choose one of `imagegen`, `nano-banana-pro`, or `sora` based on the requested output instead of invoking all of them.

## Trust and Permission Gate

Use trusted skills automatically only when they are official curated/bundled or local custom skills listed in `OMX_TRUSTED_LOCAL_SKILLS`. Ask before using untrusted skills. Even for trusted third-party candidates, discovery may be read-only but installation still follows `SKILL.md` approval semantics.

Follow the approval model in `SKILL.md` as the source of truth.

Plugin-aware rule:

- Installed plugins may be auto-selected for read-only discovery and inspection when they are the clearest fit and governing instructions permit that read path.
- Any plugin action that mutates remote state still requires approval unless the governing system instructions explicitly allow it.
- Local reversible edits may proceed only within the current filesystem/workspace authority; sandbox escalation is a permission gate, not a routing bypass.

## Final Answer Shape

Use this shape for most tasks:

```markdown
搞掂了：<one sentence outcome>

改了：<files or systems>
驗證：<evidence>
注意：<remaining risk or restart requirement>
```

Skip sections that add no value.
