# Mode Selector

Use this file when `super-skill` needs to decide between `direct`, `plan`, and
`goal`.

## Core Rule

Choose the lightest execution mode that still preserves quality.

- `direct` when the next best step is obvious and execution can begin now
- `plan` when the user wants thinking before action, or when tradeoffs/branching
  matter more than immediate execution
- `goal` when the task is a real multi-step execution objective with completion
  pressure

## Decision Matrix

| Signal | direct | plan | goal |
| --- | --- | --- | --- |
| Next step is obvious | yes | maybe | maybe |
| User explicitly wants planning first | no | yes | maybe |
| Real completion criteria exist | maybe | maybe | yes |
| Likely more than 2 concrete steps | maybe | maybe | yes |
| Tradeoffs dominate immediate action | no | yes | maybe |
| Progress/evidence must be tracked across subtasks | no | maybe | yes |
| Routing overhead would be wasteful | yes | maybe | no |

## Tie-Break Rule

If two modes seem plausible, prefer the lighter one:

- prefer `direct` over `plan`
- prefer `plan` over `goal`

Only choose the heavier mode when it clearly improves execution quality.

## Good Examples

### Choose `direct`

- rename a label
- fix one obvious local bug
- inspect a production issue when the first evidence-gathering step is clear

### Choose `plan`

- "plan this before coding"
- architecture/tradeoff review
- migration choices where the user wants options before edits

### Choose `goal`

- "handle this end to end"
- broad implementation with verification
- upgrade a skill, prompt, or routing system itself across multiple files
- multi-step repair or delivery work where continuation matters

## Failure Modes

Bad mode selection usually looks like this:

- choosing `goal` for prestige on a tiny task
- choosing `direct` when the task actually needs tracked continuation
- choosing `plan` as procrastination when execution can already start
