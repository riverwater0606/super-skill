# Trigger Cases

Use this file to calibrate when `super-skill` should and should not fire.

## Positive Triggers

These should usually trigger `super-skill`:

- `$super-skill` (intake-only; ask for the objective and do not invent work)
- `$super-skill 幫我搞掂這個 repo`
- `無腦幫我做晒`
- `幫我全面檢查再修復`
- `多 agent 多維度搞掂佢`
- `1 小時內盡量幫我做埋改善`
- `$super-skill 幫我全面升級呢個 super-skill 本身`
- `$super-skill 優化到沒風險，完美SKILL` (risk-closure hardening, not a literal zero-risk promise)
- `$super-skill 打造成 GitHub 高星 SUPERSKILL` (public-quality hardening, not guaranteed popularity)
- `handle this end to end`
- `I want you to choose the workflow and just do it`

Why:

- the user is delegating routing responsibility
- the task is broad, timeboxed, or cross-functional
- execution quality depends on choosing the right lane
- the user is asking for risk closure or perfection-level hardening
- the user is asking for public-quality productization, contributor readiness, or shareability

## Negative Triggers

These should usually stay out of `super-skill` unless the user explicitly names
it:

- `把這句文案改短一點`
- `幫我睇下這段 code 做咩`
- `這個 test error 點解出現`
- `打開 localhost:3000 睇下`
- `幫我寫一個 SQL query`
- `只係幫我 plan 一下，不要開始做`
- `用 Figma 幫我取這個 node`

Why:

- the next best step is already obvious
- the route is already predetermined
- the routing overhead would exceed the task

Machine-readable negative calibration lives in `tests/negative-routes.json` and
renders to `references/negative-prompts.md`. Keep it updated when a new
non-trigger pattern appears in real use.

## Borderline Cases

These depend on how the user phrases the ask:

### Borderline: small task, heavy delegation language

```text
無腦幫我改呢個按鈕字
```

Recommended behavior:

- allow `super-skill` to trigger because the user explicitly invoked the mode
- still choose `direct` as execution mode

### Borderline: broad task, but explicit tool chosen

```text
用 Figma 幫我比較這個設計同 code 差幾遠
```

Recommended behavior:

- do not treat `super-skill` as necessary
- honor the explicit tool/skill route

### Borderline: planning-only ask

```text
幫我諗清楚 migration 方案先，未好改 code
```

Recommended behavior:

- `super-skill` may trigger only if the user wants hands-off routing
- execution mode should be `plan`

## Tie-Break Rule

If both are true:

- the user uses strong delegation language
- but the task itself is tiny

then allow `super-skill` to trigger, but force the lightest execution mode.

This preserves the user's intent without inflating the workflow.
