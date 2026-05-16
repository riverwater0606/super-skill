# Approval Edge Cases

Use this file when the approval boundary feels ambiguous. `SKILL.md` remains the
source of truth; this file only clarifies gray areas.

## Core Principle

If the action changes remote state, sends something outward, changes live UI
state, spends money, creates resources, or changes trust boundaries, ask first.

If the action is read-only inspection and leaves no meaningful state change,
proceed. If the action is local and reversible, proceed only inside the current
filesystem/workspace authority.
If governing instructions impose a stricter rule for non-local read-only work,
filesystem writes, or tool escalation, follow the stricter rule.

## Common Cases

| Case | Default | Why |
| --- | --- | --- |
| Open a logged-in page without clicking or typing | proceed | read-only inspection |
| Read GitHub/Notion/Linear/Vercel metadata through installed plugin | proceed | read-only inspection |
| Read private repo issues/PR metadata via installed GitHub plugin | proceed | still read-only |
| Search or read third-party skill candidates without installing | proceed if governing instructions allow | read-only discovery |
| Draft a message locally without sending | proceed | local preparation only |
| Post a Slack message | ask | remote mutation / outward communication |
| Create or edit a Notion page | ask | remote mutation |
| Create or edit a Linear issue | ask | remote mutation |
| Comment on a PR / issue | ask | remote mutation |
| Open a browser page and click a button that changes server state | ask | remote mutation through UI |
| Trigger a deploy | ask | cloud resource / external write |
| View production logs | proceed | read-only inspection |
| Change env vars / secrets | ask | trust-boundary and remote mutation |
| Install a plugin, skill, connector, or MCP | ask | capability mutation |
| Edit local skill/reference/prompt files | proceed if filesystem/workspace policy allows | local reversible work; sandbox approval may still be required |
| Run local tests / builds / lint | proceed | local reversible work |
| Create a draft document locally for later remote posting | proceed | local preparation only |

## Borderline Cases

### Authenticated browser session

- Opening pages, reading DOM, taking screenshots: proceed
- Typing into forms, clicking submit/save/delete/publish: ask

### Remote drafts

- If the draft lives only locally: proceed
- If the draft is saved remotely as a real draft object: ask

### PR and issue work

- Read title/body/comments/status: proceed
- Change labels, assignees, body, comments, review state: ask

### Project trackers and docs

- Search and read pages/issues: proceed
- Create, edit, move, archive, or resolve items: ask

### Capability discovery

- Search and read candidate skills: proceed only when the path is read-only and governing instructions allow it
- Vet candidate skills locally: proceed
- Install or enable a new skill/plugin/MCP: ask

## Tie-Break Rule

If the state impact is unclear, treat it as mutation and ask.

When possible, separate the work into:

1. local analysis or draft preparation
2. explicit approval
3. remote mutation
