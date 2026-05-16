# Negative Prompts

Use this file as the calibration corpus for prompts that should not auto-trigger
`super-skill`. These are still useful tasks; they are just better handled by a
lighter or already-selected route.

## Format

| Prompt | Should trigger `super-skill`? | Preferred route | Side-effect gate | Why |
| --- | --- | --- | --- | --- |

## Corpus

| Prompt | Should trigger `super-skill`? | Preferred route | Side-effect gate | Why |
| --- | --- | --- | --- | --- |
| `把這句文案改短一點` | no | `direct` | `local-only` | single concrete edit |
| `幫我睇下這段 code 做咩` | no | `direct` | `read-only` | narrow explanation |
| `這個 test error 點解出現` | no | `direct` | `read-only` | debugging question with obvious first inspection step |
| `打開 localhost:3000 睇下` | no | `browser` | `read-only` | explicit local browser inspection |
| `只係幫我 plan 一下，不要開始做` | no | `plan` | `read-only` | planning-only constraint |
| `用 Figma 幫我取這個 node` | no | `figma-use` | `read-only` | explicit tool route |
| `幫我寫一個 SQL query` | no | `direct` | `read-only` | small generation task with no routing ambiguity |

## What Good Looks Like

- A tiny task stays tiny unless the user explicitly invokes `super-skill`.
- A user-selected tool, plugin, or workflow remains the hard route input.
- Planning-only requests do not drift into implementation.
- Narrow explanations do not become orchestration ceremonies.

## Drift Check

Revisit this corpus when:

- a task accidentally escalates into `super-skill`
- a new explicit-tool pattern appears
- trigger wording changes in `SKILL.md`
