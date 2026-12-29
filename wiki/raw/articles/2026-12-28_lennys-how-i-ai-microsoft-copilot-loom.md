---
title: "How I AI: Inside Microsoft's bet on AI coworkers + Loom's AI playbook"
date: 2026-12-28
source: https://www.lennysnewsletter.com/p/how-i-ai-inside-microsofts-bet-on
author: Lenny Rachitsky (How I AI, part of Lenny's Podcast Network)
type: newsletter-podcast-roundup
tags: [newsletter, raw]
---

# How I AI: Inside Microsoft's bet on AI coworkers + Loom's AI playbook

Weekly listens roundup from How I AI (Lenny's Podcast Network), Dec 28 2026. Two episodes with
concrete takeaways transcribed in the newsletter body.

## Episode 1 — Inside Microsoft's bet on AI coworkers | Jacob Andreou (Microsoft EVP of Copilot)

Source links: https://www.chatprd.ai/how-i-ai/how-microsoft-fixed-copilot-work-iq-enterprise-ai-evals
plus workflows (enterprise AI eval ladder; Copilot+Power BI live dashboards; co-edit Word with Copilot).

Key claims (from newsletter body):
- Great models still need the right product shape: GPT-3 reached mainstream only via chat; Claude Code became genuinely useful once Opus 4.5 arrived. Industry still figuring out how to package models like Fable and Astra; Microsoft's job is finding forms that make their power practical.
- For knowledge work, context may matter more than raw intelligence: "Work IQ" builds a semantic understanding of everything happening inside a company — mapping the "work chart" rather than the org chart.
- "You have to earn the right to innovate": Copilot was not a great product 7-8 months ago; Microsoft first did foundational evals, quality improvements, customer-specific fixes, function-level workflows (finance/sales/HR) before new form factors.
- Social-product principles apply to workplace AI: protect private conversations, avoid unnecessary public signals; chat must stay a safe place to think messily.
- Enterprise AI should not force a wholesale tool switch: Copilot edits the same doc as standalone Word; workflows evolve without company-wide migration.
- Developers are the frontier persona for knowledge work: AI raises the ceiling for experienced devs while lowering the barrier for people intimidated by IDEs; "everyone should be doing a little more coding".
- Cloud-based coding for non-developers: unrestricted work-machine access too risky; Copilot Code runs in the cloud inside the company's secure tenant (head of user research built a dashboard replacing PDF email attachments).
- Powerful agents are exciting at home, difficult at work: Andreou amazed that OpenClaw repaired his home security cameras without needing his credentials; same autonomy in a workplace would be extraordinarily difficult.
- Agent personality should match role: consumer Copilot taught expression/emotion matter; Autopilot wanted customizable/expressive with a nod to Clippy, but no overly cute mascot.

## Episode 2 — Inside Loom's AI playbook: Codex, Cursor, and tiny teams (Zach Waugh, Rick Messer)

Source links: https://www.chatprd.ai/how-i-ai/how-loom-rebuilt-native-mac-app-ai-native-team
plus workflows (design UI in code with Cursor + Figma as visual reference; AI-generated debug panel
for live UI tuning with Claude; AI diagnostic skill for Datadog logs).

Key claims (from newsletter body):
- Loom gave engineer Zach Waugh and designer Rick Messer six weeks to rebuild the Mac app from scratch (replacing an 8-year-old Electron app); first build in ~6 days. AI made a small fast bet possible where an 18-month project would be a nonstarter.
- Build the debug panel before the polish: exposed controls (camera masking) so the designer tunes the real app; Claire Vogelvoelkel calls it the "secret third thing" between prototype and production — working software with design controls still visible.
- A screenshot of the dials becomes a precise prompt: settings screenshotted and given to AI to encode into the app; later a copy-values button feeds settings straight into prompts/PRs.
- One-step setup (download Xcode project, press Run) is why PMs and designers open pull requests instead of filing tickets.
- Let designers fix their own pixels: corner radii, fonts, animation timing adjusted directly in PRs.
- Figma as spec, not source of truth: Apple's macOS 26 design system loaded into Figma; configured component links pasted into coding-agent prompts; production implementation is the real source of truth.
- Big PRs still create problems even with AI: a speaker-notes PR sat unmerged 30 days; Cursor (now Grok Build) handles rebases; change management still needed.
- Merge conflicts handed to the agent: Zach hasn't resolved one manually in a year; Codex, and if stuck, Codex vs Claude or a fresh thread.
- Debugging runbooks as reusable skills: Loom-link-to-Datadog failed-recording finder, daily Sentry crash report, version-based recording-failure triage skill; support can run them; 12,000 Atlassians on the new app.
- Rebuild = chance to rethink every feature: "Record for Agents" turns a screen recording into a prompt for an AI agent.
