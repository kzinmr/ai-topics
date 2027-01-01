---
title: "Datasette video advent calendar retrospective"
source: "https://simonw.substack.com/p/datasette-video-advent-calendar-retrospective"
publication: "Simon Willison's newsletter (Substack)"
author: "Simon Willison"
date: 2026-12-29
collected: 2026-12-30
tags: [newsletter, raw]
paywalled: false
retrieval_note: "Body fetched via curl + <article>/<p> extraction (264KB HTTP 200, 124 paragraphs)."
---

# Datasette video advent calendar retrospective

Simon Willison, Dec 29, 2026.

From December 1st to 25th Simon published a short daily video illustrating one of the features added to the Datasette ecosystem over 2026. He recorded 22 of the videos; **Alex Garcia made the other 3**. Two goals: (1) fill a documentation gap — much of 2026's shipped work was documented only as README/release notes; video demos were an ignored platform; (2) personal reps — Simon "drags his heels" at releasing video and wanted friction down. Outcome: a flow producing 5 minutes of edited content in as little as half an hour.

**The meta-lesson (OpenAI parallel):** In Dec 2024 OpenAI ran "12 days of OpenAI", mixing major launches (o1, Sora, o3 preview, ChatGPT Pro) with minor updates, drowning the big launches. "I made the exact same mistake with my 2026 advent calendar!" — Simon launched **ten major new features** as advent videos, all completed in December using the calendar as artificial deadlines:

1. datasette-llama-server (day 9) — llama.cpp LLM server as Datasette-managed subprocess + model install UI
2. sqlite-utils migrations --record (day 10)
3. datasette-graphql + Datasette Agent integration (day 11)
4. datasette-auth-atproto (day 12) — sign in with Bluesky/AT Protocol
5. Datasette extract columns (day 14) — 1NF column extraction UI, shipped in 1.0a49
6. datasette-agent-sandbox-sprites (day 15) — Fly.io Sprites v2 sandboxed code execution for Datasette Agent
7. datasette-enrichments redesigned + Agent integration (day 16)
8. datasette-import-from-url + datasette-open-data-search (day 18)
9. <datasette-lite> web component (day 20) — embed full WebAssembly+Pyodide Datasette on any page
10. Datasette Edit (day 23) — launch of edit.datasette.io, browser data import/clean/export built on Datasette Lite

**Alex Garcia's 3 videos:** Datasette Paper with embedded Datasette tables (day 17); OpenTelemetry traces in Datasette to fix slow SQL (day 22, integration landed in 1.0a41 in September); dbshare.town SQLite sharing on AT Protocol PDS + Datasette Lite ("Decentralized Datasette!", day 24).

**Production workflow:** Descript for screen+webcam recording with transcript-driven editing; animation/zoom support found fiddly. Key recording technique: single take through the rough plan, silent gap + redo on mispronunciations; 15-20 min footage edited down by deleting repeated sections. Blue Yeti mic + Descript "Studio Sound".

**LLM video editing (the AI angle):** "Then GPT-6.3 Astra and later Claude Opus 5.6 came out, both claiming improved skills at video editing. My last few videos were edited entirely by those models, and since I'm not at all experienced at video editing they did a comparable (if not slightly better) job than my own hand-editing." Workflow: export unedited (audio-improved) MP4 from Descript, generate subtitles with MacWhisper, have Claude Code/Codex edit the video given MP4 + SRT; also have Claude Code/Codex read subtitles, sanity-check and fix spellings (e.g. "Datasette"); upload MP4 to private YouTube with edited SRT as custom English subtitles. **GPT-6.3 Astra** supports audio input + a special video-understanding skill (frame feeding). **Claude Opus 5.6** doesn't accept audio but edits well anyway: generates waveform images as vision input and runs code snippets to analyze audio.
