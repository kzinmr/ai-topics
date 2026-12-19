---
title: "Gemini Helium"
created: 2026-12-19
updated: 2026-12-19
type: concept
tags:
  - gemini
  - google
  - model-release
  - coding-agents
  - subagents
  - moe
  - price-performance
  - hn-popular
sources:
  - raw/articles/2026-12-19_google-gemini-helium.md
---

# Gemini Helium

Gemini Helium is Google's mid-size "fast model for high-volume workloads," launched December 18, 2026 as the second entry in the new elemental naming scheme (Hydrogen → Helium, alongside Neon and others). It is positioned as a subagent/workhorse model: cheap, fast, disciplined edits, run in swarms under a larger planner model.

## Key specs (vendor-reported)

- **Price**: $1.50 / $7.50 per M input/output tokens; 1M-token context window.
- **Artificial Analysis Intelligence Index v5.1**: 55 at xhigh thinking (Hydrogen: 50) — leads its class, behind only larger frontier models.
- **Code Arena: WebDev**: 1,755 (+56 over Hydrogen), fastest model in the top 10.
- **SWE-sweep**: 9.1% vs Hydrogen's 5.3% (mini-SWE harness, xhigh); 18.9% vs 13.5% with Antigravity CLI + parallel subagents.
- **TrustyWebBench v1.8** (secure-code-from-start): 7.5% vs Hydrogen 1.5%.
- **Discipline claims** (internal evals): unrequested actions cut by >50%, fabricated claims nearly halved, repeat file reads -54%, developer cancels/reverts -40%.

All benchmark and discipline numbers are Google-reported; treat capability claims as vendor confidence (low) until third-party runs land.

## Positioning: the subagent swarm pattern

Google's flagship demo: Gemini Neon (planner) dispatches **25 parallel Helium testers** across a live 3D WebGL2 game to hunt bugs; Neon triages reports, fixes four real bugs, and replays browser checks to verify. This is the "large model plans, swarm of fast models executes" architecture becoming a first-party product story, paralleling Anthropic's scaling-agents framing framing.

## HN reaction (725 pts, 589 comments)

The thread is dominated not by benchmarks but by the **naming scheme**: "Small element weight = small model, noble gas = medium, heavy material = big" (simonsarris' reconstruction); complaints that dropping generation numbers destroys the ability to discuss model families over time (randfur); defenses that element names are no worse than Sonnet-vs-Haiku (okdood64) and that "names don't matter if the model is good enough" post Nano-Banana (skybrian). See raw file for the full thread.

## Related

- [[concepts/gpt-live]] — same-day OpenAI realtime-model release
- [[entities/google]] — publisher
- [[concepts/model-routing]] — planner/subagent model selection
- [[entities/mistral-ai]] — the other December open-weight release wave

## Sources

- raw/articles/2026-12-19_google-gemini-helium.md (blog.google, Dec 18 2026)
- HN discussion: https://news.ycombinator.com/item?id=50953587
