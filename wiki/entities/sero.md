---
title: "Sero (0xSero)"
tags: [person]
sources:
  - https://github.com/0xsero/local-ai-registry
  - https://plugins.omarchy.org/plugin.html?id=sero.local-ai
created: 2026-04-24
updated: 2026-12-13
type: entity
---


# Sero (@0xsero)

## Overview

Sero (known online as **0xSero**) is an open-source developer, AI infrastructure builder, and founder of **Sybil Solutions**. He operates at the intersection of AI agents, blockchain infrastructure, and developer tooling. He is a major contributor to **ElizaOS** (17k+ GitHub stars) and has built numerous open-source tools focused on local AI, privacy-first data extraction, and multi-agent orchestration.

He runs an **8x RTX 3090 homelab** (192GB VRAM, 512GB RAM) for local model inference and is a vocal advocate for **"Freedom Tech"** — systems that give individuals control over their data and AI workflows rather than creating corporate dependency. His philosophy centers on "boring reliability," data ownership, and the conviction that competitive AI inference is now achievable on consumer hardware.

## Background

- **Founder**, Sybil Solutions — AI infrastructure and developer tools
- **Current**: Building **Thrive Protocol** — AI systems that automate treasury allocations from crypto ecosystems to builders ($150M+ committed capital, 1,800+ funded builders)
- **Previous**: Ethereum Foundation, ZKSync governance infrastructure, MakerDAO, Gnosis, Superfluid, Lens Protocol
- **Contributor**, ElizaOS — agentic framework (17k+ stars)
- **Co-author**, "Single-agent AI coding is a nightmare for engineers" (with @MilksandMatcha, April 2026) — Back of House multi-agent patterns, kitchen metaphor (Head Chef/Line Cook), 5 workflow patterns
- **Podcast Host**, Ethers Club — 57 episodes with builders on technology, business, and spirituality
- **Location**: United States

His trajectory: Content protection (DMCA takedowns, creator rights) → Web3/DAOs (governance infra) → AI Infrastructure (agents, local models, developer tools). He describes becoming a father as a turning point that shifted his focus toward building systems that give individuals more control.

> "This age is coming to a close, models are using 6x the tokens, we have hit the token price floor... What this means for us is 30-100$ a day in usage if you use this." — @seroxdesigns

## Weekly Hardware-Tier Model Recommendations

Starting April 2026, Sero publishes a weekly curated list of the best local models organized by available VRAM/RAM. The series covers 8 tiers: **8 GB → 512 GB**, with specific model recommendations for autocomplete, tool calling, multimodal, coding, agentic, and general use cases.

**Methodology:** Each tier features the best available model for that memory budget, with direct HuggingFace links to GGUF/requantized variants. The series reflects his hands-on experience running an 8x RTX 3090 homelab and testing dozens of open-weight models in real workflows.

**Notable picks from April 2026:**
- **8 GB**: Zeta-2 (autocomplete), NVIDIA Nemotron-3 Nano 4B (tool calling)
- **24 GB**: Qwen3.5-27B ("the best model you can get"), Nemotron-Cascade-2-30B-A3B (agentic)
- **96 GB**: Hermes-70B jailbroken, Nemotron-120B-Super (OpenClaw deployment)
- **256 GB**: MiniMax-M2.5 6-bit MLX (#1), Qwen3.5-262B-REAP (#2)
- **512 GB**: MiniMax-M2.* FP16 (#1), Qwen3.5-397B 8-bit (#2)

Source: [X thread](https://x.com/0xsero/status/2037837722094641610)

## Key Open-Source Projects

### Factory AI — Free Droid (April 2026)
Factory AI announced \"Free Droid for all\" — making their autonomous coding agents available to all developers. This freemium shift follows their $150M Series C at $1.5B valuation (Khosla Ventures, Sequoia, Insight Partners, Blackstone). Droids execute entire workflows: feature development, testing, code review, documentation, and deployment—different from IDE assistants like Copilot/Cursor. Sero's own [**factory-cursor-bridge**](https://github.com/0xSero/factory-cursor-bridge) enables using Factory's model configs within Cursor IDE.

Source: [X thread](https://x.com/0xsero/status/2040012153885761973) — \"Free Droid for all\" (April 3, 2026)

### AI Data Extraction Toolkit (594+ stars)
- Python toolkit to extract complete conversation history, code context, and metadata from AI coding assistants (Claude Code, Cursor, Codex, Windsurf, Trae)
- Outputs structured JSONL files ready for ML training
- Built to solve the problem of developers not having access to their own AI interaction data
- **Evolution**: Spawned **pi-brain** (151 stars, Mar 2026) — privacy-first dataset extraction with local-only static privacy engine, structured review, and Hugging Face export

### TurboQuant (976 stars)
- Near-optimal KV cache quantization for LLM inference (3-bit keys, 2-bit values) with Triton kernels + vLLM integration
- Implements ICLR 2026 paper (arXiv:2504.19874) methodology
- **Key finding**: 30.9% KV cache reduction on Qwen3.5-27B-AWQ (dense, 4-bit weights) on single RTX 5090; ~2x context window on dense models with 4x RTX 3090
- Honest about limitations: "5.1x compression" claim is misleading — doesn't count Pi/S matrices or ring buffer overhead; honest figure ~4.6x at 4k tokens

### Parchi (543 stars)
- AI-powered browser copilot as a Chrome extension
- Chat-driven browser automation: navigate, read, click, extract — all through natural language
- Supports any OpenAI-compatible endpoint, with hosted proxy option
- Includes a Relay daemon/CLI for exposing Parchi as a local automation endpoint
- Maintenance mode since April 2026 (last release v0.6.5) — see [[entities/parchi]]

### vLLM Studio (366+ stars)
- Unified local AI workstation for model lifecycle management
- Supports vLLM, SGLang, llama.cpp, ExLlamaV3
- Features: orchestration, observability, remote access, OpenAI-compatible proxy
- Built because "LM Studio for vLLM/SGLang" didn't exist

### Open Orchestra (269 stars)
- Hub-and-spoke multi-agent orchestration plugin for OpenCode
- 6 built-in worker profiles: Vision, Docs, Coder, Architect, Explorer, Memory
- Neo4j-backed persistent memory system
- 5-tool async task API: start/await/peek/list/cancel tasks
- Inspired by AutoGen and LangGraph patterns

### Azul (165+ stars)
- Terminal web browser written in Rust
- Features AI chat integration, tool-calling, multi-engine search
- Part of his broader "Freedom Tech" philosophy

### Local AI Registry (September 2026)
- **Hardware-aware registry of local model artifacts, launch recipes, measured speed sweeps, and public quality leaderboards** — "one validated recipe per machine, with the evidence attached."
- Data-first design: clients read from disk, serve as static JSON, or resolve over any static HTTP host. Progressive-disclosure rule (index → choice → exact record) via discovery shards in `registry/index/`.
- **Trust boundary**: `validated` = revision+runtime pinned with launch-contract acceptance evidence; `candidate` = useful compat/speed evidence but not yet reproducible-launch guaranteed (LocalMaxxing, local.ai Postgres, mlx.fast imports are always candidate).
- Collections: hardware / model / model-instance / recipe (artifact × hardware × engine) / speed-sweep / benchmark / price / asset. Contract defined in both JSON Schema and TypeScript.
- Hardware coverage spans Apple M1–M5 (Pro/Max/Ultra memory tiers), RTX 30/40/50, NVIDIA workstation, four AMD local-AI targets, Intel Arc, audited server classes.
- Next.js site reads `registry/` directly at runtime; read-only `/api/v1` JSON API (no write path).
- Also published as an **Omarchy community plugin** `sero.local-ai` (Sep 13, 2026 — "Omarchy will be a beautiful home. Local AI").
  - As of late Sep 2026 the plugin detail page (`plugins.omarchy.org/plugin.html?id=sero.local-ai`) renders "Plugin not found" client-side — Sero still actively recommends it on X ("if you have any Nvidia GPU try this", Sep 27, 2026), so the catalog entry appears to be in flux/unpublished rather than abandoned. [X post](https://x.com/0xsero/status/2104326465995067583)
- Directly extends his local.ai benchmark work and "Open Source Must Win" mission.

Source: [[raw/articles/2026-09-13_github_0xsero_local-ai-registry]] · [X post](https://x.com/0xsero/status/2099182703694266727)

### factory-cursor-bridge (62 stars)
- Unified BYOK proxy that wires ~/.factory/config.json models into Cursor IDE
- Supports multiple providers, protocol translation (OpenAI ↔ Anthropic), automatic model prefixing
- Uses cloudflared tunnel to bypass Cursor's localhost SSRF protection

### Mem-Layer (78+ stars)
- Graph-based memory management system for AI models
- Scoped persistence, temporal awareness, cross-model sharing
- Built as an MCP-compatible memory layer

## Homelab & Local AI Philosophy

Sero documented his journey from spending **~$10,000/mo in value** (across Cursor Pro, Claude API, and other tools) for **~$2,012 actual cost** to achieving self-sufficiency with local models:

### Hardware Build (Total: ~$12,360)
| Component | Specification | Cost |
|-----------|---------------|------|
| **GPUs** | 8x RTX 3090 (24GB each = **192GB VRAM**) | $7,118.64 |
| **Memory** | 512GB DDR4 ECC | $2,224.61 |
| **Motherboard** | ASRock Romed8-2T | $902.63 |
| **CPU** | EPYC 7443P | $739.01 |
| **Storage** | 2TB + 4TB Samsung NVMe | $552.54 |
| **Power** | 2x 1,600W Corsair + 1x 1,000W Corsair | $723.00 |
| **Case** | Custom zip-tied rack | ~$100 |

### Performance Benchmarks
| Metric | Value | Configuration |
|--------|-------|---------------|
| **Prefill Throughput** | 3,000–9,000 TPS | 4–8x 3090 + vLLM |
| **Generation Throughput** | 30–50 TPS | 4x 3090 + vLLM optimized |
| **Context Window** | 180k–500k+ tokens | 6–8x 3090 |
| **Peak VRAM Usage** | 192GB | 8x 3090 full load |

**Cerebras REAP Benchmark (GLM-4.5-Air-Reap-82b, 8-bit)**: Prompt processing peak `1,012 T/s`, avg `920–980 T/s`; Generation `43–44 T/s` consistent across full context.

### Model Preferences & Rankings
| Tier | Model | Primary Use Case | Quantization |
|------|-------|------------------|--------------|
| **S-Tier** | GLM-4.5-Air | Daily driver, vision tasks | AWQ-4bit |
| | GLM-4.5V | Screenshot analysis, UI understanding | AWQ-4bit |
| | MiniMax-M2.1 | Agentic workflows, complex reasoning | AWQ-4bit |
| **A-Tier** | Hermes-70B | Unrestricted queries | Q5_K_M |
| | Qwen-72B | General purpose | Q5_K_M |
| | GPT-OSS-120B | STEM work | Q4_K_M |

> "MiniMax is way better at doing things until they're done, it's smarter, doesn't get stuck in loops, and tool calls almost never fail." — @seroxdesigns

### LOCAL.AI Benchmark Results (July 2026)

Sero's Step-3.7-Flash-148B (REAP) scored **#1** on the [local.ai](https://local.ai/) benchmark for **DGX Spark** and **Mac M5 Max** hardware tiers. The benchmark combines quality and measured serving performance for local hardware. This demonstrates the competitiveness of consumer-grade local AI inference against cloud-based alternatives.

### Private Home RAG
His most valuable use case: a fully private RAG system indexing financial records, legal documents, scanned contracts, photos, and messages. Stack: PostgreSQL + pgvector, BGE-M3 embeddings (dense + sparse + multi-vector). Index: HNSW for fast retrieval. Storage: 1.2TB indexed documents.

> "1 week of my local llms working 24/7 nearly fully autonomously (Needs help every 8 hours or so.) 10% of this is output. 9.6M output tokens with claude sonnet = ~$150. 85M input tokens with sonnet = ~$240." — @seroxdesigns

## Core Ideas

### Freedom Tech
> "The best tools give you control, not dependency."

Sero advocates for technology that empowers individuals rather than creating corporate lock-in. This spans from local AI inference to blockchain governance systems.

### Build in Public
200+ public repositories, most open source. He believes in transparent development and community-driven improvement. His projects consistently attract contributors and forking activity.

### Boring Reliability
> "The best infrastructure is invisible."

He focuses on the "boring plumbing" that makes AI agents work in production — orchestration layers, memory systems, data pipelines — rather than flashy frontends.

### AI Data Ownership
His AI Data Extraction toolkit was born from realizing that developers don't own their conversation data with AI coding assistants. He advocates for local-first data storage and the right to use your own interaction history for training personalized models.

### Anti-Inference Resale
> "I really think selling inference is not the right choice for any wrapper, ADE, etc.. You won't be able to keep up with the model provider's subsidies. I would pay $1,000/month for good apps to plug my models into."

He argues that wrapper/ADE businesses should focus on building polished applications rather than competing on inference pricing against subsidized model providers.

### Mission Statement: "Open Source Must Win" (March 2026)

On March 20, 2026, Sero published [**"Open Source must win."**](https://x.com/0xsero/status/2035022588439581076) — a comprehensive X Article manifesto and public commitment for the next decade of his life. The article lays out his worldview on AI's trajectory, its societal risks, and his personal mission to democratize AI access.

**Core beliefs stated in the manifesto:**
1. LLMs are not conscious and won't ever be — they are inaccurate statistical machines
2. Open Source AI is good but **must get better**
3. No hatred or malice for closed-source labs; respects peers at OpenAI, Anthropic, xAI

**Analysis of the current AI landscape:**

- **57% of internet content is AI-generated** (likely an understatement) — drowning in synthetic content, even when published by humans
- **People can no longer distinguish reality from fiction** — AI-generated political propaganda, fake death videos, non-consensual pornography
- **25% of Americans depend on driving jobs** — self-driving cars now entering global markets (Czech Republic already)
- **Governments conducting hostile takeovers of AI companies** — forcing mass surveillance and autonomous weapons; Claude model blamed for bombing 150+ children
- **Global chip crisis + compute centralization** — Nvidia Rubin x Groq chips reduce inference cost 10x, but cost $6M/rack and are sold out 2 years in advance. China's open-weight AI business model crushed by export controls.

**The asymmetry problem**: Sero argues that centralized AI labs now hold overwhelming power — models embedded in governments, militaries, and enterprises — while open-source alternatives are being economically choked through compute scarcity. The "gun vs. knife" dynamic means open-source may lose by default if not deliberately defended.

**10-year mission commitment** — making AI education, data procurement, training, distribution, self-hosting, and inference available to everyone at any budget tier:

1. **MoE model compression techniques** — REAP Expert Swap (shrunk GLM-4.7 to ~15% size while maintaining coding ability, 20% CPU offloading speedup). Repo: [reap-expert-swap](https://github.com/0xSero/reap-expert-swap)
2. **Decentralized LLM training & data procurement** — like Covenant-72B, a system where anyone can contribute data or compute to training frontier models
3. **AI education** — making his podcast and YouTube content on hardware, models, and compression accessible to the masses

**Funding ask**: Open call for donations at [donate.sybilsolutions.ai](https://donate.sybilsolutions.ai) — all funds go to compute for local AI research. Everything stays open source, no exceptions. Also seeking research collaborators and signal boosters.

This manifesto crystallizes his "Freedom Tech" philosophy into a concrete decade-long roadmap.

### Bible Reader (Sybil Solutions, December 2026)

Sero shipped [**bible.sybilsolutions.ai**](https://bible.sybilsolutions.ai) — a "quiet," ad-free, local-first Bible reader PWA. This is his "Freedom Tech" / personal-software ethos applied outside AI: a non-engagement-optimized reading app where what you read, mark, and write stays on your device.

- **22 translations in 13 languages**, including the wider canon (deuterocanonical books), plus a daily-verse mode.
- **Local by default** — no account needed; highlights and notes stay on-device. Optional **private sync** for cross-device use, plus **friends & reading clubs** ("fellowship") for group reading.
- Built as an installable vanilla-JS PWA (`boot/main/core/sync/fellowship/data/pages/sheets/pwa` modules), phone-first, self-hosted Literata + Inter (SIL OFL) typography, following the sybilsolutions.ai house style.
- Consistent with his stated "Rules for Sanity" (avoid short-form content, read physical books) — a deliberate counter to engagement-optimized apps.

Announced via X reply on Dec 13, 2026. Source: [[raw/articles/bible.sybilsolutions.ai--bible--3843b172]]

### Digital Wellness
> "YouTube shorts and short in general are a cancer... @YouTube add a feature to disable this, it's genuine garbage that destroys the mind and soul."

**Rules for Sanity:**
1. Do not use AI to write blogs, posts, or emails
2. Do not form relationships with LLMs
3. Avoid short-form content entirely
4. Touch grass & read physical books
5. Never insult or humiliate people online
6. Respect yourself

> "if there is one thing that you must not do is surrender don't surrender your dreams, your passion, your curiosity or your freedom never"

### Local AI Is Now Viable
> "We are at a point where intelligence can fit on 36GB of RAM."

His homelab experiments demonstrate that competitive AI inference is achievable on consumer hardware, making centralized AI subscriptions increasingly unnecessary for individual developers.

## AI/LLM Stance & Model Comparisons

- **Anthropic & AI Anthropomorphism**: Strongly opposes attributing emotions to AI. Views LLMs strictly as mathematical functions, though acknowledges their capability.
  > "My goat says it how it is. Anthropic is misleading you. Clankers do not have emotions, Clankers feel nothing. They are a math function, doesn't mean they're not absolutely awesome."
- **OpenAI Codex vs. GPT-5.4**: 
  > "GPT-5.3-Codex is still the best coding agent, no doubt about it. GPT-5.4 is better at computer use, but doesn't match the sheer autistic power Codex holds."
- **Pi & Caching**: Praises Pi's token caching implementation as a benchmark for all AI harnesses to reduce costs. Calls Pi the *"neovim of coding agents."*
- **Anthropic Subscription Rules**: Criticizes Anthropic for unclear, inconsistent terms regarding agent usage, CI pipelines, and distributed sandboxes.

### Omarchy local-ai plugin (Oct 2026)

Sero moved his desktop to **Omarchy** (the Linux distro from DHH's team) and published a community plugin `sero.local-ai` (`plugins.omarchy.org/plugin.html?id=sero.local-ai`) integrating his local-AI stack into the Omarchy environment — an extension of his local-first homelab philosophy into distro-level tooling.

## Blockchain & Governance Work

Before AI, Sero built significant infrastructure in the Web3 space:
- **Thrive Protocol**: AI systems that automate treasury allocations from crypto ecosystems to builders. **Proof of Value** consensus mechanism ensures capital moves only when real, measurable outcomes are proven. $150M+ committed capital, 1,800+ builders funded.
- **ZKSync event monitor**: Processing 80k–160k daily RPC calls into structured RSS feeds
- **Ethereum Foundation IVCNotes**: Zero-knowledge proofs + IVC for private digital notes
- **GitCoin Grants**: Cross-chain donation bridge evaluation
- **MakerDAO, Gnosis, Superfluid, Lens Protocol**: Various governance and DeFi contributions

## Related

- [[concepts/elizaos]] — Major contributor to the agentic framework
- [[concepts/local-llm/local-ai]] — Advocate for running models on consumer hardware
- [[concepts/multi-agents/multi-agent]] — Open Orchestra, agent coordination
- [[concepts/developer-tools]] — Azul, Parchi, vLLM Studio, pi-brain
- [[concepts/vllm]] — Local inference infrastructure
- [[concepts/model-context-protocol-mcp]] — Mem-Layer and tool integration
- [[entities/teknium]] — Core philosophy- [[entities/teknium]] — Fellow ElizaOS contributor and AI agent builder
## Key Links

- **Website**: [sybilsolutions.ai](https://www.sybilsolutions.ai/)
- **GitHub**: [github.com/0xSero](https://github.com/0xSero)
- **X/Twitter**: [@0xsero](https://x.com/0xsero)
- **Farcaster**: [@0xsero](https://warpcast.com/0xsero)
- **Blog**: [sybilsolutions.ai/blog](https://www.sybilsolutions.ai/blog/)
- **Thrive Protocol**: [thriveprotocol.com](https://blog.thriveprotocol.com/about)
- **REAP Expert Swap**: [github.com/0xSero/reap-expert-swap](https://github.com/0xSero/reap-expert-swap)
- **Donate**: [donate.sybilsolutions.ai](https://donate.sybilsolutions.ai)
- **YouTube**: [youtube.com/@0xSero](https://www.youtube.com/@0xSero)
