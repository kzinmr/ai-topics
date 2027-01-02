---
title: "Grok 5 Release (SpaceX Super Intelligence, Dec 31, 2026)"
created: 2027-01-02
updated: 2027-01-02
type: event
tags:
  - xai
  - spacex
  - grok
  - model-release
  - frontier-models
  - mixture-of-experts
  - llm-training
  - benchmark
  - coding-agents
  - token-economics
sources:
  - raw/newsletters/2027-01-01-grok-5-puts-musk-back-in-the-race.md
  - raw/articles/simonwillison.net--2026-dec-31-grok-5-river-1--a1d4f06e.md
---

# Grok 5 Release (SpaceX Super Intelligence, Dec 31, 2026)

**SpaceX Super Intelligence** (the xAI successor entity, renamed from "SpaceXSI" — the name switch in their Terms of Service dated Oct 12, 2026; Musk's org embraced the "SI" association) released **Grok 5** on New Year's Eve 2026, announced alongside [[entities/river-1-base|River-1-Base]]. The beta landed inside **Grok Build** (xAI's terminal coding agent).

This is the release Gary Marcus had flagged in his Jan 1–2 prediction-ledger audit ([[entities/gary-marcus]], "Is Elon Musk a con artist?") as *promised for 2025, still beta at end-2026* — Simon Willison's Dec 31 note likewise called it "announced but not generally available." Access is by application.

## Model card

| Attribute | Value |
|-----------|-------|
| Parameters | **1.8T**, looped transformer |
| Training tokens | 100T |
| Hardware | **220,000 NVIDIA GPUs (GB300 NVL72)**, trained in **11 days**, first model on xAI's new **C++ stack** |
| Rack power | GB300 NVL72 rated 136 kW; median rack ran at **86% of rated power** during Grok 5 training (next model already at 91%) |
| Pricing | **$2/M input, $6/M output**; beta at half price |

## Benchmark position (Superintel + Artificial Analysis)

- **Artificial Analysis composite: 60** — up **+25–26 points from Grok 4.7's 34**, placing it behind Claude Opus 5.6 (65), Claude Fable 5.2 (62) and GPT-6.3 Astra (61), with Gemini 4 Neon one point behind (Willison reads the AA score as "equal to Gemini 4 Neon").
- **#1 on the long-office-task eval**; **hallucination rate 6%**.
- **HLE-Diamond 60.2%** (vs Claude Opus 5.6 at 75.9%).
- **SpaceX rocket-control eval 94.8%** (Grok 4.7: 33.1%) — an internal-domain eval, so the headline gain is domain-specific, not general.
- **$4.27/task vs $15.62/task** for Claude Opus 5.6 on a coding benchmark — the price-performance pitch.
- SpaceX's own claim: "On real world SpaceX and Tesla engineering benchmarks, Grok 5 exceeds all publicly available models."

## Agentic demo

An agent swarm demo rebuilt **45,000 Manhattan buildings** and built a San Francisco racing game using **29,000 AI sub-agents** and **4.5M LOC** — xAI's answer to the "large multi-agent build" genre. Willison's own beta sample was the standard pelican-on-a-bicycle SVG transcript in Grok Build.

## Transparency angle

Willison's framing: it was "refreshing to finish the year with some transparency about model training compute, from both a proprietary and an open weight lab" — xAI disclosed parameter count, token count, GPU count, wall-clock days, and even rack power utilization, while River disclosed its full GPU-hour budget. Rare for a closed frontier lab.

## Skeptic context

- Marcus's audit keeps the release in promise-inflation context: Grok 5 was promised for 2025; the launch closes the year in beta.
- The **distillation scandal** (NYT, Dec 30: SpaceX used Claude to train Grok, see [[entities/xai]]) immediately precedes the release and colors the benchmark jump.

## Related

- [[entities/xai]] — parent lineage; model family table; Grok-Next rumor
- [[entities/grok-4-3]] — previous detailed model page
- [[events/grok-4-5-launch]] — prior Grok release event
- [[entities/river-1-base]] — same-day open-weight release from ex-xAI co-founder Igor Babuschkin
- [[concepts/mixture-of-experts]] — looped-transformer/MoE architecture context
- [[concepts/artificial-analysis-intelligence-index-v5-1]] — composite index used for ranking
- [[concepts/ai-benchmarks/hle]] — Humanity's Last Exam family (HLE-Diamond)

## Sources

- Superintel (beehiiv, Kim Isenberg), "Grok 5 puts Musk back in the race" (2027-01-01) — raw: `raw/newsletters/2027-01-01-grok-5-puts-musk-back-in-the-race.md`
- Simon Willison, "Grok 5 and River-1-Base" (2026-12-31) — https://simonwillison.net/2026/Dec/31/grok-5-river-1/ — raw: `raw/articles/simonwillison.net--2026-dec-31-grok-5-river-1--a1d4f06e.md`
