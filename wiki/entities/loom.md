---
title: "Loom — AI-native Mac app rebuild (2026)"
created: 2026-12-29
updated: 2026-12-29
type: entity
tags: [company, coding-agents, codex, cursor, ai-product, developer-tools, screen-recording, atlassian]
sources:
  - raw/articles/2026-12-28_lennys-how-i-ai-microsoft-copilot-loom.md
  - https://www.lennysnewsletter.com/p/how-i-ai-inside-microsofts-bet-on
confidence: medium
---

# Loom

Screen-recording company ("Loom for async communication"). In late 2026 Loom became a notable case study for **AI-native team practices**: a 3-person team (engineer **Zach Waugh**, designer **Rick Messer**, plus PM) rebuilt the 8-year-old Electron-based Mac app from scratch with coding agents in six weeks. Detailed on **How I AI** (Lenny's Podcast Network, Dec 28 2026).

## The rebuild (Codex + Cursor, 6 weeks)

- **Deadline as strategy.** Six weeks to prove a native rebuild could replace the Electron app; first build in ~6 days. AI made a small, fast bet possible where an 18-month project would have been a nonstarter.
- **Debug panel before polish.** Zach exposed controls (e.g. camera masking) so Rick could tune the *real app* instead of commenting on mockups — described as the "secret third thing" between prototype and production: working software with design controls still visible.
- **Screenshot-of-the-dials prompting.** Settings Rick liked were screenshotted and handed to the model to encode into the app; later a copy-values button fed settings straight into prompts/PRs.
- **One-step contribution path.** Download the Xcode project, press Run — this low setup cost is why PMs and designers now open PRs instead of filing tickets; designers adjust corner radii, fonts, and animation timing directly in PRs.
- **Figma as spec, not source of truth.** Apple's macOS 26 design system loaded into Figma; configured component links pasted into coding-agent prompts. Production implementation remains the real source of truth.
- **Big PRs still hurt.** A speaker-notes PR sat unmerged for 30 days before being broken apart; rebases delegated to Cursor (now Grok Build).
- **Merge conflicts to the agent.** Zach hasn't resolved a merge conflict manually in a year — Codex handles it; if stuck, Codex vs Claude or a fresh thread.
- **Debugging runbooks as reusable skills.** Loom-link→Datadog failed-recording finder, daily Sentry crash report, version-based recording-failure triage skill; support staff can run them (~12,000 Atlassians on the new app).
- **Rebuild = rethink every feature.** Not a port: asked "what would we build from scratch today?" — one answer was **Record for Agents**, which turns a screen recording into a prompt for an AI agent.

## Significance

Concrete counterpoint in the [[concepts/agentic-engineering]] literature: small teams + coding agents compress a multi-year rewrite to weeks, but change management (PR size, merges, review discipline) remains human work.

## Related

- [[entities/jacob-andreou]] — same How I AI episode pair
- [[concepts/github-copilot-agent-platform]] — adjacent coding-agent platform
- [[entities/openclaw]] — agent autonomy contrast in the same episode set

## Sources

- raw/articles/2026-12-28_lennys-how-i-ai-microsoft-copilot-loom.md (newsletter body, full extraction)
- [How I AI episode page](https://www.lennysnewsletter.com/p/how-i-ai-inside-microsofts-bet-on)
- [ChatPRD workflow: rebuild native Mac app with AI-native team](https://www.chatprd.ai/how-i-ai/how-loom-rebuilt-native-mac-app-ai-native-team)
