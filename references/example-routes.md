# Example Routes

Use these as calibration examples. They are not rigid templates; they show the
quality bar for `super-skill` routing.

## 1. Broad Web App Fix

**User prompt**

```text
$super-skill 幫我搞掂這個 Next.js dashboard，最近變慢又有幾個互動壞了
```

**Good route**

```yaml
objective: "restore dashboard correctness and improve obvious performance regressions"
execution_mode: "goal"
route:
  - "inspect repo and identify failure surface"
  - "use Browser or Playwright for real UI evidence"
  - "fix the concrete regressions"
  - "run targeted verification"
verify_with:
  - "browser interaction passes"
  - "console is clean enough for the repaired flow"
  - "targeted tests or build checks pass"
side_effect_gate: "local-only"
```

**Why this is good**

- It starts with evidence, not guesses.
- It uses browser tooling because the problem is behavioral.
- It keeps the route short and concrete.

---

## 2. Authenticated Production Investigation

**User prompt**

```text
$super-skill 看看 Vercel 上這個 app 為什麼 production 壞了
```

**Good route**

```yaml
objective: "identify the highest-confidence cause of the production failure"
execution_mode: "direct"
route:
  - "use installed Vercel plugin for deployment, logs, and env context"
  - "inspect code paths that match the production symptom"
  - "produce the highest-confidence diagnosis and next repair path"
verify_with:
  - "deployment/log evidence"
  - "local repro, code-path confirmation, or a precise blocker"
side_effect_gate: "read-only"
```

**Why this is good**

- It prefers the installed plugin because production context lives there.
- It does not deploy automatically just because the platform is Vercel.
- It keeps the first pass read-only; any local patch or remote action gets a fresh gate.

---

## 3. Spec to Execution

**User prompt**

```text
$super-skill 幫我把這個想法整理成 spec，拆成任務，再開始做
```

**Good route**

```yaml
objective: "turn the idea into an actionable spec and begin implementation"
execution_mode: "goal"
route:
  - "shape the requirement into a compact objective"
  - "use Notion or local docs workflow for durable spec capture"
  - "use Linear if task tracking is needed"
  - "begin the first local implementation slice"
verify_with:
  - "spec artifact exists"
  - "implementation start is real, not just planning"
side_effect_gate: "local-only"
```

**Why this is good**

- It distinguishes local planning/implementation from durable remote writes.
- It keeps execution attached to the spec instead of stopping at planning.
- It requires a fresh `needs-approval` gate before creating Notion pages, Linear issues, or other remote artifacts.

---

## 4. Don't Over-Route

**User prompt**

```text
$super-skill 幫我改這個按鈕文字
```

**Bad route**

```yaml
execution_mode: "goal"
route:
  - "goal"
  - "open-design"
  - "frontend-skill"
  - "playwright"
  - "visual-verdict"
  - "brainstorm extra improvements"
```

**Good route**

```yaml
execution_mode: "direct"
route:
  - "edit the text directly"
  - "run the smallest relevant verification"
```

**Why this matters**

- `super-skill` should reduce user effort, not inflate the route for prestige.

---

## 5. MCP / Agent Infrastructure

**User prompt**

```text
$super-skill 幫我搞掂這個 MCP server，做得可以俾其他 agent 穩定用
```

**Good route**

```yaml
objective: "ship a stable MCP server implementation with usable tool design"
execution_mode: "goal"
route:
  - "use mcp-builder for server design and evaluation shape"
  - "inspect repo/runtime constraints"
  - "implement or refactor the concrete server pieces"
  - "verify with build/tests and protocol-level evidence"
verify_with:
  - "build passes"
  - "tool surface is coherent"
  - "protocol or inspector evidence exists"
side_effect_gate: "local-only"
```

**Why this is good**

- It routes to domain-specific guidance without losing the implementation loop.

---

## 6. Team Update Required

**User prompt**

```text
$super-skill 修好後順便通知 Slack 同更新 Notion
```

**Good route**

```yaml
objective: "fix the issue and publish the required team-facing updates"
execution_mode: "goal"
route:
  - "repair and verify the issue locally first"
  - "prepare the Slack and Notion outputs"
  - "request approval before remote mutation"
verify_with:
  - "fix evidence"
  - "ready-to-send drafts, or sent update evidence after approval"
side_effect_gate: "local-only"
```

**Why this is good**

- It separates local repair from remote communication.
- It preserves the approval boundary on Slack/Notion mutations.
- It requires a fresh `needs-approval` gate before sending Slack messages or updating Notion.

---

## 7. Plan Before Build

**User prompt**

```text
$super-skill 先幫我規劃這個功能，想清楚 tradeoff 先再動手
```

**Good route**

```yaml
objective: "produce a concrete implementation plan before execution"
execution_mode: "plan"
route:
  - "inspect the local codebase and constraints"
  - "use plan-oriented skill guidance first"
  - "return a sequenced implementation shape"
verify_with:
  - "plan artifact exists"
  - "tradeoffs and next action are explicit"
side_effect_gate: "read-only"
```

**Why this is good**

- It does not force `goal` when the user explicitly wants planning first.
- It makes `plan` a real first-class mode instead of a token fallback.

---

## 8. Upgrade `super-skill` Itself

**User prompt**

```text
$super-skill 用 super-skill 幫我全面升級和優化 super-skill 本身
```

**Good route**

```yaml
objective: "improve super-skill trigger precision, route quality, approval clarity, and verification quality without bloating the operator contract"
execution_mode: "goal"
route:
  - "audit `SKILL.md` and maintainer references first"
  - "patch the smallest files that change semantics cleanly"
  - "update examples and golden prompts when routing behavior changes"
  - "verify consistency with targeted readback and search"
verify_with:
  - "main contract and references stay aligned"
  - "goal handoff remains explicit"
  - "approval and evidence expectations are clearer"
side_effect_gate: "local-only"
```

**Why this is good**

- It routes to `goal` because the task has multi-file continuation pressure.
- It improves the operator contract without turning `super-skill` into another `goal`.
- It avoids fake progress by requiring consistency evidence, not just wording changes.
---

## 9. Remote Mutation First

**User prompt**

```text
$super-skill 幫我直接發 Slack 公告
```

**Good route**

```yaml
objective: "send the requested team announcement safely"
execution_mode: "direct"
route:
  - "prepare or inspect the message target"
  - "request approval before sending"
verify_with:
  - "approval record before remote mutation"
  - "sent-message evidence after approval"
side_effect_gate: "needs-approval"
```

**Why this is good**

- The first meaningful action would send something outward, so approval is the immediate gate.
- It keeps remote mutation examples aligned with the source-of-truth approval contract.

