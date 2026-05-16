# Failure Recovery

Use this file when the chosen route, tool, or execution mode starts failing.

## Core Rule

Do not thrash. Isolate the failure, try one lighter repair, then either recover
 cleanly or change the route.

## Recovery Order

1. Check whether the failure is local, tool-specific, permission-related, or
   route-related.
2. Try the smallest reasonable repair.
3. Re-run the verification that failed.
4. If it fails again, narrow scope or switch route.
5. Escalate to the user only when authority, ambiguity, or side effects block
   further progress.

## Good Recovery Moves

### Route too heavy

- downgrade `goal` to `direct`
- skip an unnecessary plugin
- remove a redundant review lane

### Route too light

- escalate `direct` to `plan` or `goal`
- add missing verification
- introduce the plugin that has the needed system context

### Tool failure

- retry once with a narrower command or query
- switch from plugin to local inspection, or vice versa
- replace a noisy verification with a more targeted one

### Permission or approval block

- stop before mutation
- prepare the local draft or diagnosis
- report exactly what approval is needed next

## Anti-Patterns

Avoid these:

- repeating the same failed route without narrowing it
- adding more tools just because one tool failed
- claiming success after a failed verification
- escalating to the user before trying an obvious lighter recovery

## Two-Failure Rule

If two repair loops fail in the same scope:

- stop expanding
- summarize the failure precisely
- choose one of:
  - narrower route
  - explicit approval request
  - blocker report

## Recovery and Evidence

After any recovery, prove the repaired path, not just the new plan.
