---
title: Qwen Model Family
created: 2026-04-25
updated: 2026-12-15
type: concept
tags:
  - model
  - open-source
  - alibaba
  - coding-agents
  - multimodal
  - local-llm
sources:
  - raw/articles/2026-04-15_qwen-3.6-35b-a3b.md
  - raw/newsletters/2026-05-22-nvidia-s-ai-factory-boom-hits-81-6b.md
  - raw/newsletters/2026-05-23-ainews-all-model-labs-are-now-agent-labs.md
  - raw/articles/2026-12-14_interconnects_latest-open-artifacts-26--deepseek-v4.1-flash-1214.md
---

# Qwen Model Family

Open-source large language model family from [[entities/alibaba|Alibaba]]'s Qwen Team. Known for efficient architectures, strong multilingual performance, and permissive licensing (Apache 2.0 for most releases).

## API Pricing (June 2026)

Prices via Alibaba Cloud DashScope. Converted at ~7.2 CNY/USD.

| Model | In $/1M | Out $/1M | Ctx | Tier | Notes |
|-------|---------|----------|-----|------|-------|
| **Qwen 3.7 Max** | ~$1.30 | ~$7.80 | 128K | Frontier | AA Intelligence Index 56.6 |
| **Qwen 3.6 Plus** | ~$0.50 | ~$2.00 | 128K | Mid | API-only, proprietary |
| **Qwen 3 Plus** | ~$0.50 | ~$2.00 | 128K | Mid | |
| **Qwen 3 Turbo** | ~$0.15 | ~$0.60 | 128K | Budget | |

> Cache/batch pricing: Not published by Alibaba Cloud.

## Model Generations

### Qwen 3.6 (April 2026)

| Model | Total Params | Active Params | Type | License |
|-------|-------------|---------------|------|---------|
| Qwen3.6-Plus | — | — | Dense, API-only | Proprietary |
| **[[concepts/qwen-3-6-35b|Qwen3.6-35B-A3B]]** | 35B | 3B | Sparse MoE | Apache 2.0 |

Qwen3.6-35B-A3B is the first open-weight Qwen3.6 model, achieving 73.4% on SWE-bench Verified with only 3B active parameters. Introduces **thinking preservation** — retaining reasoning context across conversation turns for stable iterative development workflows.

### Qwen 3.5 (2025)

- Qwen3.5-35B-A3B: Predecessor to 3.6-35B-A3B
- Qwen3.5-27B: 27B dense model
- Strong performance on coding and reasoning benchmarks


### Qwen 3.7 Max (May 2026)

| Attribute | Value |
|-----------|-------|
| AA Intelligence Index | **56.6** (+4.8pt over preview) |
| Key Gains | Scientific reasoning, coding, agentic capability, reduced hallucination |
| Caveat | Improvement partly from abstention (not answering uncertain questions) and higher token usage — not pure intelligence gain |

Qwen3.7 Max represents Alibaba's frontier push. The 56.6 AA Intelligence Index score places it competitively against GPT-5.5 and Claude Opus 4.5 on scientific reasoning and coding benchmarks.

**Caveat**: The 4.8-point jump is partially attributable to increased abstention rates (the model declines to answer when uncertain rather than guessing) and higher token usage per prompt. This means the apparent gain may not translate linearly to real-world agentic performance where answering is required.

### Qwen 4 open weights: Qwen4-35B-A3B (December 14, 2026)

The first **open-weight** release of the Qwen 4 generation (after the closed [[concepts/qwen-4-max]] flagship): **35B-total / 3B-active MoE adopting the Qwen3.8-Flash-Next architecture — big (20B) n-gram embeddings**, making it fast in VRAM-constrained environments. Its **GGUF variant is the fastest-growing model of all time** (per danielhanchen/Unsloth download tracking) — the strongest quantitative evidence yet of the local-small-model demand trend. Details: [[concepts/qwen-4-35b-a3b]].

## Key Characteristics

- **Efficiency focus**: MoE variants achieve frontier-adjacent performance with dramatically fewer active parameters
- **Single-GPU deployability**: Models like Qwen3.6-35B-A3B run on consumer hardware (RTX 4090 with quantization)
- **Apache 2.0 licensing**: Commercial-friendly, no usage restrictions
- **Multimodal support**: Vision encoder in recent releases
- **Long context**: Up to 1M tokens (extended) in recent variants

## Ecosystem

- **Hugging Face**: Primary distribution channel, 3.3M+ downloads for Qwen3.6-35B-A3B
- **Inference engines**: vLLM, SGLang, KTransformers, Transformers
- **API**: Qwen Studio, Alibaba Cloud Model Studio

## Related Pages
- [[entities/qwen]] — Qwen (entity page: org/team facts)
- [[concepts/qwen-3-6-35b]] — Qwen 3.6-35B-A3B deep dive
- [[entities/alibaba]] — Alibaba (parent company)
- [[concepts/mixture-of-experts]] — MoE architecture
- [[concepts/local-llm/local-ai]] — Local model inference
- [[concepts/coding-agents/coding-agents]] — AI coding agents
- [[entities/xiaomi-mimo]] — MiMo-V2.5-Pro
- [[concepts/glm-5-1]] — GLM-5.1
- [[entities/dqwen3-5]] — dQwen3.5 (diffusion LMs adapted from Qwen3.5 hybrid backbones, UT Austin, Sep 2026)
