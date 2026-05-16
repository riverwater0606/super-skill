# Route Scoring

Use this file when more than one route looks plausible and `super-skill` needs
to choose consistently rather than by vibe.

## Core Rule

Choose the lightest route that still preserves outcome quality, evidence
strength, and side-effect safety.

## Scoring Dimensions

Score each plausible route from 0-2 on each dimension:

| Dimension | 0 | 1 | 2 |
| --- | --- | --- | --- |
| User fit | weak match | usable | strong match |
| Evidence quality | weak or indirect | acceptable | strong and direct |
| Side-effect cost | high | medium | low |
| Routing overhead | heavy | moderate | light |
| Context leverage | little gain | some gain | clear advantage |
| Momentum | slows execution | neutral | keeps momentum |

Total the score. Higher is better.

## Tie-Break Rule

If two routes are close, prefer:

1. the lighter route
2. the route with stronger evidence
3. the route with lower side-effect cost

## Fast Heuristic

If scoring feels too heavy, ask:

1. Which route best matches what the user actually wants?
2. Which route gets the strongest proof fastest?
3. Which route adds the least avoidable complexity?

If one route wins 2 of 3, pick it.

## Typical Comparisons

### direct vs goal

- choose `direct` if the next best step is obvious and evidence is still strong
- choose `goal` if continuation pressure and multi-step follow-through matter

### plan vs goal

- choose `plan` if tradeoffs matter more than immediate execution
- choose `goal` if execution can already begin and progress needs tracking

### existing route vs new-skill discovery

- stay with existing trusted skills, prompts, runbooks, or direct execution if they can cover the task with acceptable evidence
- choose new-skill discovery only when the gap is real, repeated, and not better solved by a local artifact update
- even when discovery wins, installation still follows the approval gate

### plugin vs local

- choose plugin when it gives real first-party context or authenticated access
- stay local when the plugin adds ceremony without improving fidelity

## Anti-Patterns

Avoid these:

- choosing the heaviest route because it looks more impressive
- using a plugin for prestige when local inspection is enough
- choosing a route with weaker evidence just because it is familiar
- keeping a bad route after new evidence says it is wrong
- reaching for skill discovery when a prompt, runbook, template, or small local patch would solve the workflow gap
