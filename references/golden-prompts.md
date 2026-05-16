# Golden Prompts

Use this file as a calibration corpus for `super-skill`. Each prompt should map
to a stable execution shape.

Prompts that should not auto-trigger this skill are tracked separately in
`negative-prompts.md`.

## Format

| Prompt | Mode | Plugin leverage | Escalate to `goal`? | Side-effect gate | Why |
| --- | --- | --- | --- | --- | --- |

## Corpus

| Prompt | Mode | Plugin leverage | Escalate to `goal`? | Side-effect gate | Why |
| --- | --- | --- | --- | --- | --- |
| `$super-skill` | `direct` | none | no | `read-only` | blank invocation; intake only, ask for the objective |
| `$super-skill 幫我改這個按鈕文字` | `direct` | none | no | `local-only` | tiny local change |
| `$super-skill 幫我睇下 production 點解壞咗` | `direct` | use if it provides production evidence | no | `read-only` | first step is evidence-gathering |
| `$super-skill 幫我搞掂這個 Next.js dashboard，慢又壞` | `goal` | use browser/plugin only if it improves behavioral evidence | yes | `local-only` | multi-step repair with verification |
| `$super-skill 先幫我規劃這個功能再決定點做` | `plan` | none unless repo/platform context matters | no | `read-only` | user explicitly wants planning first |
| `$super-skill 幫我整理成 spec、拆任務，再開始做` | `goal` | local docs first; remote docs/task plugins need approval before write | yes | `local-only` | planning plus execution; reassess as `needs-approval` before remote writes |
| `$super-skill 看這個 Vercel project 的 logs 同 env 問題` | `direct` | yes, installed Vercel plugin | no | `read-only` | read-heavy remote inspection |
| `$super-skill 修好後幫我發 Slack 同更新 Notion` | `goal` | yes, after local repair and approval to send/update | yes | `local-only` | local repair first; reassess as `needs-approval` before remote mutation |
| `$super-skill 幫我直接發 Slack 公告` | `direct` | yes, installed Slack plugin after approval | no | `needs-approval` | outward communication is the immediate next meaningful action |
| `$super-skill 幫我全面檢查這個 repo，一小時內盡量做埋改善` | `goal` | use only if it adds project evidence | yes | `local-only` | broad timeboxed pass |
| `$super-skill 幫我設計呢個 landing page，同時實作` | `goal` | use design/browser plugins if they improve evidence | yes | `local-only` | design plus implementation |
| `$super-skill 幫我睇這個 Figma 同 code 差幾遠` | `direct` | yes, installed Figma plugin | no | `read-only` | comparison/investigation first |
| `$super-skill 幫我起一個 MCP server，做得穩陣可重用` | `goal` | none unless a platform plugin supplies required context | yes | `local-only` | multi-step infra work |
| `$super-skill 幫我比兩個 migration 方案，未好郁 code` | `plan` | none unless platform state matters | no | `read-only` | tradeoff-first task |
| `$super-skill 用 super-skill 幫我全面升級和優化 super-skill 本身` | `goal` | none | yes | `local-only` | meta-skill optimization with multi-file routing and consistency pressure |
| `$super-skill 優化到沒風險，完美SKILL` | `goal` | none | yes | `local-only` | risk-hardening pass with explicit residual-risk closure; do not claim literal zero risk |
| `$super-skill 打造成 GitHub 高星 SUPERSKILL` | `goal` | none unless publishing/platform context is requested | yes | `local-only` | public-quality skill productization with docs, self-test, examples, and no overpromise |

## What Good Looks Like

- The chosen mode is unsurprising.
- The plugin choice reflects leverage, not prestige.
- `goal` is reserved for real continuation pressure.
- The side-effect gate names the immediate boundary and changes when the route moves from inspection to local edits or remote mutation.
- "Perfect/no-risk" requests produce evidence-backed risk closure, not absolute safety claims.
- New-skill discovery is reserved for real capability gaps, not convenience.

## Drift Check

Revisit this corpus when:

- frontmatter trigger changes
- approval semantics change
- mode-selection semantics change
- route quality regresses in real use
