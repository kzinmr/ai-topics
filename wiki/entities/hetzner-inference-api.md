---
title: "Hetzner Inference API"
type: entity
created: 2026-12-03
updated: 2026-12-03
tags:
  - company
  - llm-inference
  - self-hosted-inference
  - inference-api
  - open-weight
  - sovereign-ai
  - europe
  - privacy
  - zero-data-retention
  - prompt-caching
sources:
  - raw/articles/2026-12-03_hetzner-inference-api-launch.md
related:
  - "[[entities/hetzner-ai|Hetzner AI]]"
  - "[[entities/openrouter|OpenRouter]]"
  - "[[entities/replicate|Replicate]]"
  - "[[concepts/prompt-caching|Prompt Caching]]"
  - "[[concepts/self-hosting-ai-development|Self-Hosting AI Development]]"
---

# Hetzner Inference API

**Hetzner Inference API** is Hetzner's managed, EU-hosted LLM serving product, launched as a front-page Hacker News story on 2026-12-01 (~563 points). It exposes **open-weight** models through an **OpenAI- and Anthropic-compatible** API, priced per million tokens with **zero data retention**. It is a concrete entry of a European infrastructure provider into the managed-inference market that US hyperscalers and specialists ([[entities/replicate|Replicate]], Together AI, Fireworks, Groq) have dominated — see [[entities/hetzner-ai|Hetzner AI]] for the company context and the earlier 2026-07 GPU-endpoint announcement.

> Vendor-reported pricing and model specifications below come from Hetzner's own product page and have **not** been independently benchmarked. `confidence: medium`.

## Value proposition

- **Open-weight only** — "Openly available, no lock-in." No proprietary frontier-model resale; the catalog is open-weight checkpoints Hetzner serves itself.
- **Hosted in Europe** — "Without exception, the models run in our own data centers: GDPR-compliant and ISO 27001-certified." This is the sovereignty pitch that distinguishes it from US-domiciled providers, aligned with the broader European sovereign-AI push ([[concepts/self-hosting-ai-development|Self-Hosting AI Development]]).
- **Zero data retention** — chat histories and generated output are not stored and not used for training.
- **Cost control** — usage is visible at any time and operators can set their own upper limit via usage limits.
- **Prompt caching** — recurring prompts are billed at a much lower cached-input rate (see [[concepts/prompt-caching|Prompt Caching]]).
- **API compatibility** — drop-in compatible with both the OpenAI and Anthropic API formats, so existing client code needs no rewrite.
- **Sustainability** — 100% renewable grid electricity, waterless cooling.

## Model catalog & pricing (excl. VAT, per million tokens)

As listed on the launch page (model data as of 11-2026):

| Model | Task | Developer | Params | Context | Input | Cached in | Output |
|---|---|---|---|---|---|---|---|
| **GLM 5.3 Flash** | Chat, code, vision | zai-org | 320B | 1,048,576 | €0.1000 | €0.0250 | €0.4000 |
| **GLM 5.3** | Chat, code | zai-org | — | — | €0.6300 | €0.1580 | €2.5200 |
| **Kolibri 1** | Chat, code | — | — | — | €0.0700 | €0.0180 | €0.2800 |
| **BGE M3** | Embedding | — | — | — | €0.0100 | free | free |

The flagship served model is **GLM 5.3 Flash** (zai-org / Zhipu's GLM family), a 320B-parameter multimodal model with a 1M-token context window served at sub-€0.10/M input. The catalog is deliberately thin at launch — a few open-weight chat/code models plus one embedding model — rather than a broad marketplace like [[entities/openrouter|OpenRouter]].

## Why it matters

Hetzner has built its brand on bare-metal and cloud prices far below the US hyperscalers. Applying that cost structure plus a hard EU-data-sovereignty guarantee (data never leaves their own GDPR/ISO 27001 data centers) to managed inference targets a specific buyer: European enterprises and public-sector organizations subject to EU data regulations that want open-weight models without either managing GPUs themselves or sending prompts to US clouds. The zero-data-retention + no-training stance is the trust argument against US providers whose ToS historically permit telemetry/retention.

## See also

- [[entities/hetzner-ai|Hetzner AI]] — company page, GPU-Line, earlier managed-inference entry
- [[entities/openrouter|OpenRouter]] — model-agnostic routing marketplace (contrast: many models, often US-hosted)
- [[entities/replicate|Replicate]] — on-demand open-weight model serving
- [[concepts/prompt-caching|Prompt Caching]] — the billing mechanism behind cached-input discounts
- [[concepts/self-hosting-ai-development|Self-Hosting AI Development]] — the sovereignty trend Hetzner sells into

## Sources

- Hetzner official product page: https://www.hetzner.com/ai/inference-api/ (raw: `raw/articles/2026-12-03_hetzner-inference-api-launch.md`)
- HN discussion: https://news.ycombinator.com/item?id=50728000 (approx; front page 2026-12-01, ~563 points)
