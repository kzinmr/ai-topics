---
title: "Qwen4-35B-A3B (first Qwen 4 open-weight release)"
created: 2026-12-15
updated: 2026-12-15
type: concept
tags: [model, qwen, mixture-of-experts, open-source, local-llm, alibaba]
confidence: high
related:
  - "[[concepts/qwen]]"
  - "[[concepts/qwen-4-max]]"
  - "[[entities/qwen]]"
  - "[[entities/daniel-han]]"
  - "[[concepts/price-performance-frontier]]"
sources:
  - raw/articles/2026-12-14_interconnects_latest-open-artifacts-26--deepseek-v4.1-flash-1214.md
  - https://huggingface.co/Qwen/Qwen4-35B-A3B
---

# Qwen4-35B-A3B

**Qwen4-35B-A3B** (Alibaba Qwen team, December 14, 2026) is the **long-awaited first open-weight release of the Qwen 4 generation** — the open counterpart to the closed [[concepts/qwen-4-max]] flagship (Nov 16, 2026, which had promised "smaller open-weights to follow").

## Architecture

- **35B-total / 3B-active MoE** adopting the architecture of **Qwen3.8-Flash-Next**: a Mixture-of-Experts with **big (20B) n-gram embeddings** ([HF model card](https://huggingface.co/Qwen/Qwen4-35B-A3B)).
- The n-gram embedding design makes it **relatively fast for VRAM-constrained environments** — the model targets the consumer/local segment rather than the frontier band.

## Adoption signal: fastest-growing GGUF of all time

Per Daniel Han / Unsloth's ([[entities/daniel-han]]) download tracking, **the GGUF quantization of Qwen4-35B-A3B is the fastest-growing model of all time**. Interconnects reads this as quantitative evidence of the sustained **local-small-model demand trend** ("people love to run small models locally, a trend we are clearly seeing in our data") — see [[concepts/price-performance-frontier]] and the local-LLM cluster.

## Position in the Qwen 4 generation

| Model | Date | Type | Notes |
|---|---|---|---|
| Qwen 4 Max | Nov 16, 2026 | Closed | 2.4T MoE / 71B active, 1M ctx, frontier |
| **Qwen4-35B-A3B** | **Dec 14, 2026** | **Open weights** | 35B-A3B, Qwen3.8-Flash-Next arch, local-first |

## Related

- [[concepts/qwen]] — model family hub (release table)
- [[concepts/qwen-4-max]] — closed flagship of the same generation
- [[concepts/qwen-3-6-35b]] — prior-gen same-size local favorite

## Sources

- `raw/articles/2026-12-14_interconnects_latest-open-artifacts-26--deepseek-v4.1-flash-1214.md` — Nathan Lambert & Florian Brand, *Latest open artifacts (#26)*, Interconnects, Dec 14 2026
- https://huggingface.co/Qwen/Qwen4-35B-A3B
