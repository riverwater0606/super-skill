# Platform Routes

Use this file for platform-specific or plugin-specific route mappings. Keep the
main `route-map.md` focused on higher-level routing decisions.

## Design and UI Systems

| User intent | Primary route | Verification |
| --- | --- | --- |
| "Figma" | `figma-use` -> specific Figma skill | returned Figma IDs/screenshot |
| "logged-in website / current tab / protected page" | installed `Browser` or `chrome` plugin first, then local/browser skills as needed | screenshot/DOM/session-aware evidence |
| "Notion/spec/research/wiki" | `notion-spec-to-implementation` or `notion-knowledge-capture`; prefer installed Notion plugin for read/search and request approval before remote edits | page link or local captured artifact |

## Delivery and Platform Operations

| User intent | Primary route | Verification |
| --- | --- | --- |
| "deploy" | provider deploy skill after approval for remote deploy | deploy URL/smoke test |
| "Vercel/deploy/logs/env" | installed Vercel plugin first, then `vercel-deploy` if deploy is needed | deploy/log/env evidence |
| "Cloudflare/Workers/Agents" | installed Cloudflare plugin/skills first | deploy/config evidence |
| "Expo/mobile app" | installed Expo plugin/skills first | build/run evidence |

## Team and Project Systems

| User intent | Primary route | Verification |
| --- | --- | --- |
| "Linear/project tracking" | `linear` for read/search; request approval before issue changes | issue/project links or local draft |
| "Slack/update team" | prepare local draft first; use installed Slack plugin only after approval to send | ready-to-send draft or sent-message evidence |
| "GitHub/PR/issues" | installed GitHub plugin first, then local GitHub skills if needed | PR/issue/review evidence |

## Specialized App Stacks

| User intent | Primary route | Verification |
| --- | --- | --- |
| "ASP.NET Core" | `aspnet-core` | build/test |
| "Windows app" | `winui-app` | build/runtime check |
| "高德地图/AMap" | `amap-jsapi-skill` | syntax/runtime check; no key leakage |

## Rule

If a route depends mostly on a named platform, SaaS, plugin, or ecosystem
surface, prefer documenting it here rather than in the core route map.

## Plugin Fallback Rules

Use these when the preferred installed plugin is unavailable, unauthorized, or
too narrow for the task:

| Situation | Fallback | Verification |
| --- | --- | --- |
| Plugin not installed | use local files, CLI metadata, or read-only web/docs inspection; mention the missing plugin only if it changes confidence | local evidence or documented limitation |
| Plugin read fails | retry once with a narrower read; then switch to local/browser evidence if available | failed read plus alternate evidence |
| Plugin can read but not mutate | finish local diagnosis or draft; request approval before any remote write path | local draft or explicit approval boundary |
| Named provider unclear | inspect repo config before choosing Vercel, Netlify, Cloudflare, Render, or GitHub route | config file or dependency evidence |
| Auth/session required | prefer Browser/Chrome for read-only inspection; ask before clicks, typing, submits, or saves | screenshot/DOM evidence or approval request |

Do not install a plugin just because it would be convenient. Installation is a
capability mutation and follows the approval model in `SKILL.md`.
