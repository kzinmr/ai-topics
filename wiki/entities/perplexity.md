---
title: "Perplexity"
created: 2026-05-06
updated: 2026-12-30
type: entity
tags:
  - entity
  - company
  - search
  - ai-agents
  - product
  - ai-adoption
aliases:
  - "Perplexity AI"
  - "perplexity.ai"
related:
  - "concepts/service-as-software]]"
  - "entities/openai]]"
  - "entities/anthropic]]"
sources:
  - raw/newsletters/2026-05-06-ainews-silicon-valley-gets-serious-about-services.md
  - https://open.substack.com/pub/swyx/p/ainews-silicon-valley-gets-serious
  - raw/newsletters/2026-05-22-ainews-openai-gpt-next-disproves.md
  - raw/newsletters/2026-05-26-is-saas-dead.md
---


# Perplexity

**Perplexity** is an AI-powered search and research platform that has expanded from general web search into **vertical-specific professional products**. In May 2026, it launched "Perplexity Computer for Professional Finance" and premium medical journal access, representing a shift toward domain-specialized AI research workstations.

## Overview

| Detail | Value |
|--------|-------|
| **Product** | AI-powered search and research platform |
| **Key Products** | Perplexity Pro, Perplexity Computer for Professional Finance |
| **Differentiator** | Licensed data + domain-specific workflows |
| **Vertical Expansion** | Finance (May 2026), Healthcare (NEJM/BMJ, May 2026) |

## Perplexity Computer for Professional Finance (May 2026)

A dedicated AI workstation for financial professionals:

- **35 dedicated analyst workflows** (valuation, due diligence, market research, etc.)
- **Licensed financial data** integration (FactSet, S&P Global, and similar)
- **Positioning**: An AI-powered Bloomberg Terminal competitor

This mirrors **Anthropic's finance agent templates** (pitch generation, valuation review, KYC integration with FactSet and S&P Global) — both companies are targeting the same high-value vertical simultaneously.

## Healthcare Expansion

Perplexity added **premium access to NEJM (New England Journal of Medicine) and BMJ (British Medical Journal)** for clinical-grade medical research. This positions Perplexity as a research tool for physicians, researchers, and medical professionals requiring access to the highest-tier medical literature.

## Enterprise Verticalization Trend

Perplexity's finance and healthcare moves are part of a broader 2026 trend where generic AI chatbots are being replaced by **workflow-specific "Professional" versions**:

| Company | Vertical | Product |
|---------|----------|---------|
| **Perplexity** | Finance | Professional Finance Computer |
| **Perplexity** | Healthcare | NEJM/BMJ premium access |
| **Anthropic** | Finance | Agent templates + FactSet/S&P integration |
| **OpenAI** | Healthcare | ChatGPT for Clinicians (free for verified US physicians) |

## Strategic Implications

Perplexity's verticalization strategy leverages:
1. **Licensed data moats** — agreements with premium data providers create barriers to entry
2. **Workflow specialization** — 35 analyst workflows represent domain expertise, not just search
3. **Platform economics** — each vertical adds to the same underlying AI research platform


## Perplexity Bumblebee (Open-Source Safety Scanner, May 2026)

Perplexity open-sourced **Bumblebee**, a security scanner for developer machines. Key features:

- **Scope**: Inspects risky packages, browser/editor extensions, and AI agent configurations
- **Safety-first**: Scans without executing code — analyzes package metadata, permissions, and dependency chains
- **Supply chain focus**: Detects supply-chain risks in AI tooling (agent configs, model registries, plugin ecosystems)
- **Open source**: Released publicly for community auditing and extension

This positions Perplexity in the growing AI supply-chain security space, alongside tools for MCP server vetting, agent sandboxing, and dependency auditing.

## Open-Weight Retrievers: pplx-embed (2026)

Perplexity publishes open-weights embedding/retrieval models on Hugging Face under `perplexity-ai/` — see [[entities/perplexity-pplx-embed]] for the model family, ViDoRe v3 numbers, and the 18B-ColBERT-teacher distillation recipe.

- **pplx-embed-v1** (596M dense) — top-tier sub-1B BEIR dense retriever; the largest model still ahead of LightOn's 149M [[entities/denseon-lateon|LateOn]] after BEIR decontamination.
- **pplx-embed-v2-late-0.6b / -9b** (MIT) — Qwen3.5-based **multimodal late-interaction (ColBERT/MaxSim)** retrievers for text, images and visual documents; the two sizes share an embedding space (0.6B queries can hit a 9B-built index). Recommended by [[entities/late-interaction|@lateinteraction]] on 2026-12-26 as a strong recent open retriever.

## Related Concepts

- [[entities/perplexity-pplx-embed]] — Perplexity's open-weight embedding/retriever family (pplx-embed-v1, v2-late)
- [[concepts/service-as-software]] — The broader shift from tools to outcomes
- [[entities/anthropic]] — Competitor in finance vertical with agent templates
- [[entities/openai]] — ChatGPT for Clinicians (healthcare competitor)
- [[entities/perplexity-computer]] — Perplexity's autonomous digital worker (execution layer)
- [[entities/perplexity-comet]] — Perplexity's AI-native browser (interface layer)
- [[concepts/ai-search-visibility]] — Citation audit finding ~53.5% of Perplexity's citations resolve to manufactured sources (Sep 2026)

## Sources

- [AINews: Silicon Valley gets Serious about Services](https://open.substack.com/pub/swyx/p/ainews-silicon-valley-gets-serious) — May 6, 2026

### Context Compression System (May 2026)

Perplexity announced a query-aware, citation-preserving context compression system:

- Reduces context tokens by up to **70%**
- **50x compression** on SimpleQA with frontier-quality results
- Preserves citations in compressed output
- Compression is query-aware: knows what matters for current question
