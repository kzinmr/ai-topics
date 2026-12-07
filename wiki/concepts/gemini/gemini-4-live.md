---
title: "Gemini 4 Live / Gemini 4 Live Translate"
created: 2026-12-07
updated: 2026-12-07
type: concept
tags:
  - google
  - google-deepmind
  - speech
  - voice-ai
  - realtime
  - translation
  - multimodal
  - model-release
sources:
  - raw/articles/2026-12-07_google_gemini-4-live-gemini-4-live-translate.md
  - https://news.ycombinator.com/item?id=50732125
confidence: medium
---

# Gemini 4 Live / Gemini 4 Live Translate

**Gemini 4 Live** and **Gemini 4 Live Translate** are Google's December 2, 2026 real-time audio model generation, building on Gemini 3.8 Live and Gemini 3.5 Live Translate. They target the classic voice-agent tradeoff — fast models can't do complex work, capable models make callers wait — by cutting latency sharply while adding an adjustable thinking level. Announced by the Gemini Audio Team; rolling out in the Gemini app, Search Live, Google Translate, Google Meet, Antigravity, Google AI Studio / Gemini Live API, and Google's intelligent eyewear launching December 10, 2026.

## Gemini 4 Live — headline numbers (Google-reported)

- **Time-to-first-audio cut >3x** vs Gemini 3.8 Live: **0.39 s** initial latency (down from >1 s).
- **Adjustable thinking levels**: at *high thinking*, Google claims the Pareto frontier of speed vs reasoning quality — **79.6% on Tau Voice v2**, up from 65.1% on Gemini 3.8 Live (see [[concepts/ai-benchmarks/tau-voice]]).
- Acknowledges the user immediately while multi-step tool calls run in the background ("keeps the conversation moving while completing the work in parallel").
- **Proactive video** (AI Studio toggle, Live API preview): analyzes a live camera/screen feed and speaks up when the scene changes without being asked. Google reports industry-leading scores on **OmniInteract** and **ProactiveVideoQA** among streaming-capable systems (competitor scores as-reported from papers/blogs — a benchmark-integrity caveat).
- **Custom voice replication** for Tier 3 Gemini API projects, gated by verbal consent verification; **2,000+ preset voices** in AI Studio/Live API; new regional-accent voices in the Gemini app (US, UK, India, Indonesia, South Korea, Brazil).
- **Native voice mode in Antigravity** (desktop + CLI): hands-free brainstorming, multi-file task kickoff, live progress updates, verbal approval of routine steps; high-impact actions still require a click.
- **Search Live**: real-time visual responses rendered alongside audio (comparisons, local results, step-by-step instructions).

## Gemini 4 Live Translate

- Live-translation start time **cut nearly in half**: from >3 s to **<2 s** across **70+ languages**.
- Automatic echo reduction for speaker/wearable playback (important for the eyewear form factor).
- Benchmarked on **1,500 speech segments, 12 language pairs** from FLORAS, ACL 60/60, MCIF. Metrics: S2S AutoMQM (accuracy/fluency), UTMOSv2 (naturalness), WavLM Similarity/Consistency (voice match/drift), Start Offset + S2S YAAL (latency). Google claims fastest start with near-top quality — again self-reported.

## Analysis

- The 3x latency cut plus thinking-level control directly attacks the **speed-vs-reasoning Pareto problem** that has defined voice agents; the Tau Voice v2 jump (65.1→79.6) is the strongest quantitative claim, and it lands on a [[entities/sierra|Sierra]]-family benchmark, which gives it more independent standing than pure house metrics.
- All headline claims are first-party blog numbers (vendor-number confidence cap applies); no arXiv paper at capture time.
- Proactive video connects this release to the broader agentic-multimodal direction (always-on perception, speak-up policy) rather than turn-taking assistants.

## Related Pages

- [[concepts/ai-benchmarks/tau-voice]] — the voice-agent benchmark used for the headline score
- [[concepts/voice-agent-evaluation]] — evaluation landscape for voice agents
- [[concepts/gemini/gemini-4-neon]] — the Gemini 4 flagship text model used in the mid-conversation API examples
- [[concepts/openai/realtime-voice-models]] — OpenAI's competing realtime line
- [[concepts/multimodal-vision-audio-cross-modal]] — cross-modal architecture context
- [[entities/google]] / [[entities/deepmind]] — publisher
