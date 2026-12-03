---
title: "Moonshot Kimi K2.5"
type: concept
aliases:
  - kimi-k2-5
  - Kimi K2.5
  - K2.5
created: 2026-04-25
updated: 2026-12-04
tags:
  - model
  - kimi
  - moonshot
  - multimodal
  - vlm
  - mixture-of-experts
  - open-weight
  - agent-swarms
  - code-model
  - china
sources:
  - raw/articles/2026-05-10_fireworks-ai_kimi-k2p5.md
  - raw/articles/2026-05-10_fireworks-ai_quality-first-with-kimi-k2p5.md
  - raw/articles/2026-05-10_fireworks-ai_best-open-source-llms.md
  - raw/articles/substack.com--redirect-8b76ad88-36bc-404b-b585-a35c1d052daa--e67c8708.md
related:
  - "[[entities/kimi]]"
  - "[[concepts/kimi-k2-thinking]]"
---

# Moonshot Kimi K2.5

**Kimi K2.5** is Moonshot AI's flagship agentic model, released **late January 2026** (Fireworks Day-0 launch Jan 26, 2026). It unifies **vision and text, thinking and non-thinking modes, and multi-agent execution into one model** — the K2-lineage jump from a text-only thinking agent ([[concepts/kimi-k2-thinking]]) to a native multimodal agent.

## Overview

K2.5 builds on Kimi K2 with continued pretraining over **~15T mixed visual and text tokens**. Moonshot positioned it as a new SOTA open model — evidence for the "open source surpassing closed source" narrative in the agentic tier — with headline wins on agentic benchmarks (HLE Full, BrowseComp, DeepSearchQA) and vision (OmniDocBench 1.5).

## Architecture

| Specification | Value |
|---------------|-------|
| Organization | [[entities/kimi\|Moonshot AI]] |
| Type | Native multimodal MoE (text + image + video) |
| Total / Active Params | ~1T / 32B (K2 family) |
| Vision Encoder | **MoonViT** (400M params) — native video/image, no cascaded vision module |
| Context Window | 256K tokens |
| Pretraining | Continued pretraining over ~15T mixed visual+text tokens on K2 base |
| Modes | Thinking + non-thinking in one model |
| License | Modified MIT (attribution clause >100M MAU / >$20M monthly revenue) |

## Agent Swarm Paradigm

K2.5's signature feature is a **self-directed agent swarm**: for complex tasks it can spawn **up to 100 sub-agents**, executing parallel workflows across **up to 1,500 tool calls**, reducing execution time **up to 4.5x** vs a single-agent setup. Crucially, the swarm is created and orchestrated **by the model itself** — no predefined sub-agents or workflow. This was the first mainstream implementation of swarm behavior as a trained capability rather than an orchestration-layer feature (see [[concepts/multi-agents/agent-swarms]]), later doubled by K2.6 to 300 sub-agents.

Simon Willison exercised the claim by prompting K2.5 to decompose a Datasette-plugin build into ten parallel-agent tasks — it produced realistic tasks with dependency reasoning, unlike text-only baselines.

## Benchmarks

| Benchmark | Score | Notes |
|-----------|-------|-------|
| GSM8K | 94.1% | |
| SWE-Bench Verified | 76.8% | vs K2 Thinking's 71.3% |
| GPQA-Diamond | 87.6% | |
| HLE (Full) / BrowseComp / DeepSearchQA | SOTA-class (open) | agentic suite |
| OmniDocBench 1.5 | SOTA-class (open) | document/vision |
| Hallucination rate (Artificial Analysis) | 64% | improved vs K2 Thinking |
| LMArena Text Arena | #1 open model | snapshot at release |

## Serving & Fine-tuning

- **Fireworks AI**: fastest K2-series endpoints; **full-parameter RL tuning** in private preview (Tinker-API-compatible: `forward`, `forward_backward`, `optimizer_step`, `save_weight` primitives; cross-region trainer/sampler deployment).
- Available across major inference providers on day-0; Kimi.com web/app; platform.moonshot.ai API.

## K2.5 vs K2 Thinking (when to use which)

- **K2.5**: multimodal (image/video input), visual-to-code generation, frontend prototyping from mockups, agent swarms.
- **K2 Thinking**: text-only deep reasoning chains; superseded by K2.5 for most agentic workloads.
- vs **Qwen3 VL 235B**: Qwen wins OCR (32 langs) and document/GUI agents; K2.5 wins visual-to-code and UI-from-mockup.

## Position in the Kimi Lineage

Follows [[concepts/kimi-k2-thinking]] (Nov 2025) and precedes [[concepts/kimi-k2-6]] (Apr 2026). K2.5 consolidated Moonshot's position as the leading Chinese open-model lab through 2026, ahead of the [[concepts/kimi-k3]] frontier-scale release (Jul 2026).

## Related Concepts

- [[entities/kimi]] — Moonshot AI entity page
- [[concepts/kimi-k2-thinking]] — text-only predecessor
- [[concepts/kimi-k2-6]] — successor (12-hour runs, 300-agent swarms)
- [[concepts/multi-agents/agent-swarms]] — the swarm paradigm K2.5 trained natively
- [[concepts/token-economics]] — cost framing for agentic workloads

## Sources

- [Fireworks AI: Kimi K2.5 Is Live — Vibe Coding, Agents, Full-Parameter RFT](https://fireworks.ai/blog/kimi-k2p5) → `raw/articles/2026-05-10_fireworks-ai_kimi-k2p5.md`
- [Fireworks AI: Best Open Source LLMs](https://fireworks.ai/blog/best-open-source-llms) → `raw/articles/2026-05-10_fireworks-ai_best-open-source-llms.md`
- Simon Willison on K2.5 agent swarm (newsletter feed) → `raw/articles/substack.com--redirect-8b76ad88-36bc-404b-b585-a35c1d052daa--e67c8708.md`
