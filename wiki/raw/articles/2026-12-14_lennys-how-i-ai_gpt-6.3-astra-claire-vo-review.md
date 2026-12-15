---
title: "How I AI: GPT-6.3 Astra review — I Hated GPT-6.2. GPT-6.3 Astra Changed My Mind (Claire Vo, ChatPRD)"
author: "Lenny Rachitsky (How I AI), guest Claire Vo"
url: "https://www.lennysnewsletter.com/p/how-i-ai-gpt-63-astra-review-how"
date: 2026-12-14
source_label: "uid=1000 (newsletter ingest)"
fetched: 2026-12-15
type: raw-article
tags: [raw, newsletter]
---

# How I AI: GPT-6.3 Astra review + How Metaview hit 90% AI adoption company-wide

YouTube: https://youtu.be/L5Hz5RimWWY · Spotify: episode 4A48dn46wKMY3nKKCaFYzv
Workflows:
- Automate Front-End QA Testing for a Preview Deployment Using an AI Agent — https://www.chatprd.ai/how-i-ai/workflows/automate-front-end-qa-testing-for-a-preview-deployment-using-an-ai-agent
- Create Interactive, Painterly Animations Using AI and Blender — https://www.chatprd.ai/how-i-ai/workflows/create-interactive-painterly-animations-using-ai-and-blender

In this solo episode, Claire puts GPT-6.3 Astra and Codex Persistent Mode through 72 hours of real work, from an overnight code cleanup involving 70 subagents to front-end QA, accounting, stock research, and animated 3D scenes. She shares where Astra opens up new creative possibilities, where it loses the plot, and why she's back on Codex.

**Codex Persistent Mode fixes one of GPT-6.2's most frustrating limitations.** Claire's biggest complaint with GPT-6.2 was that it gave up too early. Persistent Mode gives Codex a multi-hour or overnight time horizon and, paired with GPT-6.3 Astra's improved token efficiency, lets her hand off much larger problems before bed.

**AI can now clean up the technical debt created by fast prototyping.** Across ChatPRD, cxo.dev, and JibJob, Claire removed nearly 250,000 lines of code, including tests, documentation, libraries, and old UI components. In one overnight run, 70 subagents removed 117,000 lines, added 64,000, centralized duplicated logic, and kept 8,000 tests passing.

**GPT-6.3 Astra is an exceptional engineer and a poor product strategist.** Claire found that its efficiency sometimes came at the expense of complete thinking, especially during long autonomous runs. She trusts Astra to execute a well-defined specification, but not to decide what product should be built.

**Persistent Mode needs to be turned off for simple tasks, and side chats matter when it stays on.** Useful for reproducing bugs, code review, and frame-by-frame video inspection, but it can wildly overwork a basic request. In long threads, side chats let Claire ask questions or create skills without losing context to compaction.

**Persistent Mode combined with computer use creates a powerful QA loop.** While reviewing a large ChatPRD cleanup, Claire asked Codex to test the preview environment. It spent nearly two hours working through the app, checking the front end, finding bugs, and verifying that the first pull request was safe to merge.

**Painterly 3D scenes and animated shorts can now be built largely in code.** Claire used Blender Grease Pencil and a custom C++ CPU renderer to push Astra beyond the usual space shooters and race cars. The model still struggles with human anatomy, but once a visual style is encoded into a skill, it can be reused across new ideas.

**The biggest creative bottleneck is often vocabulary, not intelligence.** A few unfamiliar words about a custom CPU renderer produced a dramatically different result from Claire's usual Blender prompts. Repeated use also exposes Astra's creative defaults, including "Every..." openings, unexpected octopuses and lighthouses, and oversize capital letters.

**GPT-6.3 Astra is Claire's "fun" model and a genuine creative unlock.** She still uses Claude Code for certain animations and Gemini with Antigravity for short-form video edits, but Astra helps bridge the gap between the games, films, and software people imagine and what they can actually build.

## Second segment (same email): How Metaview hit 90% AI adoption company-wide
- YouTube: https://youtu.be/keqwPfcIDgU
- Workflows: Query your company's AI adoption data using a custom Claude connector; Use a Slack agent for automated meeting preparation (chatprd.ai/how-i-ai/workflows/...)
