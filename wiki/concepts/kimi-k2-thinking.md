---
title: "Kimi K2 Thinking"
type: concept
aliases:
  - kimi-k2-thinking
  - K2 Thinking
  - Kimi-K2-Thinking
created: 2026-04-25
updated: 2026-12-04
tags:
  - model
  - kimi
  - moonshot
  - reasoning
  - reasoning-model
  - mixture-of-experts
  - open-weight
  - tool-calling
  - test-time-compute
  - long-horizon
  - quantization
  - china
sources:
  - raw/articles/2025-11-06_moonshotai_kimi-k2-thinking.md
  - https://moonshotai.github.io/Kimi-K2/thinking.html
  - raw/articles/2026-05-10_fireworks-ai_best-open-source-llms.md
related:
  - "[[entities/kimi]]"
  - "[[concepts/kimi-k2-5]]"
---

# Kimi K2 Thinking

**Kimi K2 Thinking** is Moonshot AI's first native *thinking agent* — an open-weight reasoning model that reasons step by step **while** invoking tools, released **November 6, 2025**. It was Moonshot's flagship demonstration of **test-time scaling along two axes at once**: thinking tokens *and* tool-calling steps.

## Overview

Where most reasoning models "think first, then act," K2 Thinking interleaves reasoning and tool use — a *think → search → browser → think → code* loop — allowing it to execute **200–300 sequential tool calls** without human intervention while staying coherent on the original goal. At release it set open-weights records on agentic benchmarks (HLE with tools, BrowseComp) and was widely reported as the first open-weight model to match Claude 4.5 Sonnet in complex agentic workflows.

## Architecture

| Specification | Value |
|---------------|-------|
| Organization | [[entities/kimi\|Moonshot AI]] |
| Total Parameters | ~1T (MoE) |
| Active Parameters | 32B per token |
| Experts | 384 (8 routed per token) |
| Layers | 61 |
| Attention | MLA (Multi-head Latent Attention) |
| Activation | SwiGLU |
| Context Window | 256K tokens |
| Quantization | Native INT4 (QAT on MoE components) |
| License | Modified MIT |
| Repo | github.com/MoonshotAI/Kimi-K2 (~10.4k stars) |

Inherits the full Kimi K2 base architecture — including **QK-Clip**, Moonshot's training-time fix for MLA logit explosion under Muon-family optimizers (see [[concepts/attention-mechanism-variants]]).

## Key Innovations

### 1. Interleaved Thinking + Tool Calling
The defining capability. K2 Thinking plans, reasons, executes, and adapts across hundreds of steps in a single trajectory. Moonshot's showcase: solving a **PhD-level hyperbolic-geometry problem** via 23 interleaved reasoning/tool-call cycles (search → derive → Python verification → refine). This anticipated the "long-horizon agent" framing that became standard across labs in 2026.

### 2. Native INT4 via Quantization-Aware Training
Thinking models decode very long chains, where post-hoc quantization typically degrades quality badly. Moonshot applied **INT4 weight-only QAT to the MoE components during post-training**, giving ~2x generation speed with minimal loss — and reported **all benchmarks under INT4 precision**, an unusual degree of deployment-condition honesty.

### 3. Heavy Mode (parallel test-time scaling)
Rolls out **eight trajectories simultaneously**, then reflectively aggregates into the final answer — a parallel + reflection strategy compared against GPT-5 Pro in Moonshot's own evaluation.

### 4. Rigorous Eval Hygiene
Moonshot disclosed that HLE scores **51.3 with Hugging Face web access** vs the reported **44.9 with HF blocked** (data-leakage control) — a rare candid split that fed the ongoing benchmark-integrity discussion (see [[concepts/ai-benchmarks/benchmaxxing]]). Full methodology: temperature 1.0, 96k/128k thinking-token budgets, avg@8/16/32, o3-mini judge, in-house SWE-agent-derived coding harness.

## Benchmarks (INT4, tools as noted)

| Benchmark | Score | Notes |
|-----------|-------|-------|
| HLE (text-only) w/ tools | **44.9%** | SOTA at release; 51.3% unblocked-HF |
| BrowseComp | **60.2%** | vs human baseline 29.2% |
| SWE-Bench Verified | **71.3%** | |
| SWE-Multilingual | 61.1% | |
| Terminal-Bench | 47.1% | Terminus-2 harness |
| GSM8K | 93.9% | |
| MMLU | 83.2% | |
| GPQA-Diamond | 85.7% | |
| Chatbot Arena ELO | ~1438 | frontier-tier |
| Advent of Code (community) | 92/100 | beat Gemini 3 Pro's 90 |

## Practical Characteristics

- **Long tool chains**: 200–300 calls without drift; community later pushed K2-lineage models to 4,000+ calls.
- **Verbosity tax**: generates up to ~2.5x more tokens than competitors due to extended thinking — an early, concrete instance of [[concepts/token-economics]] in agentic settings.
- **Temperature must be 1.0** for optimal performance (counterintuitive for many users).
- **Local deployment** needs ~240GB combined RAM/VRAM even quantized.
- Occasional loops when chains exceed context limits in some IDEs.

## Position in the Kimi Lineage

| Model | Date | Significance |
|-------|------|--------------|
| Kimi K2 | Jul 2025 | 1T MoE open-weight launch |
| **K2 Thinking** | **Nov 2025** | Interleaved thinking + tool agent; test-time scaling |
| [[concepts/kimi-k2-5]] | Jan 2026 | Multimodal (MoonViT), agent swarm v1 |
| [[concepts/kimi-k2-6]] | Apr 2026 | 12-hour runs, 300-agent swarms |
| [[concepts/kimi-k2-7-code]] | Jun 2026 | Coding-tuned, ~30% fewer reasoning tokens |
| [[concepts/kimi-k3]] | Jul 2026 | 2.8T MoE, frontier pricing |

K2 Thinking's two-axis test-time scaling thesis directly foreshadowed K2.6's long-horizon autonomy and K2.7-Code's token-efficiency counter-programming (fewer thinking tokens, same or better scores).

## Related Concepts

- [[entities/kimi]] — Moonshot AI / Kimi entity page (full model timeline)
- [[concepts/kimi-k2-5]] — successor; fixed K2 Thinking's hallucination rate, added multimodality
- [[concepts/kimi-k2-6]] / [[concepts/kimi-k2-7-code]] / [[concepts/kimi-k3]] — later lineage
- [[concepts/test-time-compute]] — the scaling regime K2 Thinking operationalized for agents
- [[concepts/token-economics]] — verbosity cost of extended thinking in agentic loops
- [[concepts/ai-benchmarks/benchmaxxing]] — benchmark-integrity context for the HF-blocked HLE disclosure

## Sources

- [Introducing Kimi K2 Thinking — Moonshot AI](https://moonshotai.github.io/Kimi-K2/thinking.html) — official announcement, scraped 2026-12-04 → `raw/articles/2025-11-06_moonshotai_kimi-k2-thinking.md`
- [Fireworks AI: Best Open Source LLMs](https://fireworks.ai/blog/best-open-source-llms) — specs, pros/cons, community reception → `raw/articles/2026-05-10_fireworks-ai_best-open-source-llms.md`
- Simon Willison (via newsletter feed): "Kimi K2 landed in July as a 1 trillion parameter open weight LLM. It was joined by Kimi K2 Thinking in November which added reasoning capabilities."
