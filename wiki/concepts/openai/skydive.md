---
title: OpenAI Skydive
created: 2026-12-15
updated: 2026-12-18
type: concept
tags:
  - openai
  - computer-use
  - ai-agents
  - ai-product
  - voice-ai
sources:
  - raw/articles/2026-12-15_openai_skydive.md
related:
  - "[[concepts/computer-use]]"
  - "[[concepts/openai]]"
  - "[[concepts/openai/gpt-6-3-astra]]"
  - "[[concepts/decision-model-playbook]]"
---

# OpenAI Skydive

**Skydive** is OpenAI's real-time computer-use interface, announced 2026-12-14. It turns spoken or typed instructions into on-screen actions ("Use your computer at the speed of thought"), operating directly on the desktop — seeing the screen, clicking, typing, navigating apps — and is claimed to run **over 10× faster** than ChatGPT's prior computer-use capability. [[https://openai.com/index/meet-skydive/]]

## Overview

- **Form factor**: accessed through the **ChatGPT desktop app for macOS** (a new icon bottom-left, plus a dock icon and keyboard shortcut). Rolled out to all Pro users *outside* the EEA / UK / Switzerland, and all Business Premium users globally; Windows and the EEA/UK/Switzerland promised "soon."
- **Interaction**: works from voice or text (switchable mid-session), streams continuously rather than in discrete request/response chunks, and can begin the first step of a task while the user is still describing it. Users can watch, interrupt, correct, and redirect live.
- **Screen overlay**: draws annotations and simple graphics on top of apps to narrate what it is doing while collaborating.
- **Underlying model**: built on "recent advancements in computer use speed, accuracy, and alignment from the **GPT-6 model family**" (see [[concepts/openai/gpt-6-3-astra]]). OpenAI describes a "faster safety stack, built for Skydive."

## Why it matters

Skydive is the clearest signal yet that OpenAI is betting on **agent-driven desktop automation as a consumer product surface**, not just a developer API. The 10× speed claim pushes computer-use from a sluggish demo toward an interactive co-pilot that works "at the pace of your ideas." It is the direct OpenAI counterpart to [[concepts/gemini/gemini-agent]] (Google) and sits in the same "always-on personal agent" wave.

## HN discussion (item 50895017, ~1470 pts)

The thread splits between awe at the speed and skepticism about the demo's artificiality:

- **Mechanism**: commenters note the GPT-6 model family plus *continuous-stream* processing (rather than discrete chunks) as the source of the speed. One reads it as "just super fast inference," not a decision-model architecture; the decision-model framing is debated (cf. [[concepts/decision-model-playbook]]). A Codex/GPT-6.3-Astra user reports 3D modeling felt "unexplainably fast … like seeing a magic trick."
- **Demo backlash**: heavy mockery of the staged demo — "gigantic clerestory windows," a neon-sphere Python animation framed as "work," "not sure if I'm looking at a commercial or a live-action Disney remake."
- **Strategic read**: several see Skydive as a way to automate *existing* (non-AI-native) enterprise software stacks without migration — "integrating this with their existing software would be much easier." A counter-view calls it "accelerating the wrong abstraction / accelerating into a crazy wall of tech debt," rebutted by the "build robots shaped like humans because the world is built for humans" analogy.

## Limitations & availability

OpenAI flags limitations and geo-restrictions; at launch it is macOS-only for eligible Pro/Business Premium tiers. The EEA/UK/Switzerland exclusion mirrors prior OpenAI rollout patterns (OpenAI Dot took months to arrive in the EU).

## Open-source alternatives (Dec 2026)

Two independent OSS clones of Skydive surfaced within 48 hours, both framed around lightweight/BYOK privacy:
- **OpenSky** (github.com/saadkamal/opensky) — HN 50920909, 599 pts (Dec 16).
- **divemakeup** (github.com/web-casa/divemakeup) — ~30 MB Go binary for macOS 14+/Windows/Linux; real-time voice, click-through screen annotation, read-only by default, BYOK (Qwen, Gemini Live, OpenAI, Ollama) and MCP. HN 50947359 (143 pts, Dec 18). Raw: `raw/articles/2026-12-18_github.com_web-casa_divemakeup--2a26ba02.md`.
The pattern: Skydive's screen-annotation + voice agent UX is being commoditized almost immediately, with local-model routing as the differentiator.

## Related

- [[concepts/computer-use]] — the broader computer-use agent category
- [[concepts/openai]] — OpenAI org page
- [[concepts/openai/gpt-6-3-astra]] — the GPT-6 family model underlying Skydive
- [[concepts/decision-model-playbook]] — decision-model framing debated in the thread

## Sources

- OpenAI announcement: https://openai.com/index/meet-skydive/
- HN discussion: https://news.ycombinator.com/item?id=50895017
