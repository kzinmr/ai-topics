---
title: "Moonshot AI / Kimi"
aliases:
  - moonshot-ai
  - moonshotai
  - kimi-k2
tags:
  - company
  - model
  - china
  - open-source
created: 2026-04-30
updated: 2026-12-22
type: entity
sources: ["raw/articles/2026-05-04_nathanbenaich-state-of-ai-may-2026.md", "[[raw/articles/2026-06-03_solo-ai-agency-kimi-2-6]]", "[[raw/articles/2026-06-13_fireworks-ai_kimi-k2p7-code]]", "raw/articles/simonwillison.net--2026-jul-16-kimi-k3--ac21263e.md", "raw/articles/2026-05-10_fireworks-ai_kimi-qkclip.md", "raw/articles/simonwillison.net--2026-oct-23-kimi-k31-pro--a41c8d02.md"]
sources:
  - raw/newsletters/2026-11-14-open-source-ai-without-jensen-body.md
---

# Moonshot AI / Kimi

> **Moonshot AI** (*Yuè Zhī Ànmiàn* — "Dark Side of the Moon") is a Beijing-based Chinese AI company and one of China's "AI Tigers." Founded in March 2023 by Tsinghua University alumni, the company is best known for its **Kimi** series of large language models and the eponymous chatbot, which pioneered ultra-long context windows. Moonshot has established a reputation for open-weight releases and competitive performance against frontier Western models.

---

## Company Background

### Founding & Name

Moonshot AI was founded in March 2023 by **Yang Zhilin** (CEO), **Zhou Xinyu**, and **Wu Yuxin** — all alumni of Tsinghua University. The company launched on the 50th anniversary of Pink Floyd's *The Dark Side of the Moon*, Yang's favorite album, which inspired the Chinese name. The English name "Moonshot" reflects the ambitious nature of the mission — described by Yang as "like landing on the moon."

### Mission & Vision

Yang Zhilin has stated three milestones toward the company's goal of achieving AGI:

1. **Long context length** — processing large volumes of information in a single pass
2. **Multimodal world model** — understanding text, images, and video natively
3. **Scalable general architecture** — capable of continuous self-improvement without human input

### Funding & Valuation

Moonshot has raised aggressively from Chinese tech giants, reaching an **~$18 billion valuation** by early 2026:

| Date | Amount | Valuation | Lead Investors |
|------|--------|-----------|----------------|
| 2023 | $60M | $300M | — |
| Feb 2024 | $1B | $2.5B | Alibaba (36% stake) |
| Aug 2024 | $300M | $3.3B | Tencent, Gaorong Capital |
| Dec 2025 | $500M | $4.3B | IDG, Alibaba, Tencent |
| Jan 2026 | $700M+ | $10B | Alibaba, Tencent, 5Y Capital |
| Mar 2026 | ~$1B | ~$18B | Existing backers (expanded round) |

The company is reportedly considering an IPO on the Hong Kong Stock Exchange.

### Products & Platforms

- **Kimi Chatbot** — consumer-facing AI assistant (web, iOS, Android)
- **Kimi App** — desktop/mobile application
- **Kimi API** — platform.moonshot.ai (OpenAI-compatible)
- **Kimi Code** — terminal & IDE agent for developers
- **Kimi Researcher** — autonomous research agent
- **Kimi Audio & Kimina Prover** — specialized capabilities
- **OK Computer** — agentic feature for multi-page website/slide creation
- **Mooncake** — serving platform processing 100B tokens daily (awarded Erik Riedel Best Paper at USENIX FAST)

### Controversies

In February 2026, **Anthropic** accused Moonshot of using thousands of fraudulent accounts to harvest data from Claude for training.

---

## Kimi Model Family Overview

Moonshot has maintained a rapid **2–3 month major-update cadence** since mid-2025. The model family evolution:

| Model | Release | Key Features |
|-------|---------|-------------|
| **Kimi v1** | Oct 2023 | First public chatbot; 128K token context |
| **Kimi (2M chars)** | Mar 2024 | Expanded to 2M Chinese character context |
| **Kimi K1.5** | Jan 2025 | Reasoning model matching OpenAI o1 in math/coding |
| **Kimi-VL** | Apr 2025 | Open-source 16B MoE (3B active) vision-language model |
| **Kimi-Dev** | Jun 2025 | 72B coding model; SOTA on SWE-bench Verified |
| **Kimi K2** | Jul 2025 | **1T parameter MoE** (32B active); open-weight under Modified MIT License |
| **K2-Thinking** | Nov 2025 | Chain-of-thought reasoning variant; outperformed GPT-5 and Claude 4.5 on key benchmarks |
| **Kimi K2.5** | Jan 2026 | Multimodal MoE + **MoonViT** vision encoder (400M params); native video/image + Agent Swarm v1 |
| **Kimi K2.6** | Apr 2026 | **Current flagship** — 12-hour execution, 300-agent swarms, long-horizon coding |
| **Kimi K2.7 Code** | Jun 2026 | Coding-optimized reasoning variant (~30% fewer tokens than K2.6); Fireworks Day-0 |
| **Kimi K3** | Jul 2026 | **2.8T parameter MoE**; first open 3T-class model; beats Opus 4.8/GPT-5.5 high; $3/$15 pricing; open weights released Jul 27 (1.56TB on HF); new MaaS license |
| **Kimi K3.1 Pro** | Oct 2026 | **First (soon-to-be) open-weight model to score this close to the frontier**; Artificial Analysis 55 (behind only Opus 5.5 at 58); $2/$10 pricing; weights promised Nov 4 |

### Open-Weight Licensing

K2, K2.5, and K2.6 are released under a **Modified MIT License** requiring attribution for products exceeding 100M monthly users or $20M monthly revenue.

K3 (Jul 2026) introduced a **new license** — no longer "modified MIT." It requires a separate agreement with Moonshot for any "Model as a Service" business exceeding $20M aggregate revenue over any consecutive 12 months. Moonshot consistently uses "open weight" (not "open source") in their materials.

---

## Kimi K2.6 — Flagship Model

### Architecture

| Specification | Value |
|--------------|-------|
| Organization | Moonshot AI |
| Model Type | Mixture of Experts (MoE) |
| Total Parameters | ~1 Trillion |
| Active Parameters | 32B |
| Number of Experts | 384 (8 routed + 1 shared per token) |
| Attention | MLA (Multi-head Latent Attention) — same variant as DeepSeek V3 |
| Context Window | 256K tokens |
| Quantization | Native INT4 |
| Multimodality | Native (text, images, video without separate vision modules) |
| Optimizer | MuonClip (Moonshot's custom optimizer for trillion-param MoE stability) |
| Activation | SwiGLU |

**QK-Clip**: Kimi K2 introduced **QK-Clip** to fix MLA training/inference normalization asymmetry (documented in Fireworks AI's July 2025 deep-dive). Moonshot's Muon-family optimizers (no weight decay) cause "MaxLogit explosions" — huge pre-Softmax values; instead of runtime normalization (which breaks during MLA decoding because keys are not fully materialized), QK-Clip clips Wq/Wk weights at training time when max logits exceed a threshold. MuonClip in the table above is the lineage continuation of this approach. See [[concepts/attention-mechanism-variants]].

### Four Variants

| Variant | Purpose |
|---------|---------|
| **Instant** | Low-latency chat for speed-critical use |
| **Thinking** | Deep chain-of-thought reasoning |
| **Agent** | Autonomous research and document tasks |
| **Agent Swarm** | Large-scale parallel work (up to 300 concurrent sub-agents) |

### Key Features

#### 1. Long-Horizon Coding

K2.6 demonstrated exceptional autonomous execution capability:

- **Qwen3.5-0.8B Local Deployment:** Deployed a model on Mac via Zig implementation — 4,000+ tool calls, 12+ hours continuous execution, 14 iterations, throughput from ~15 to ~193 tokens/sec (~20% faster than LM Studio)
- **Exchange-Core Financial Engine Overhaul:** Autonomously overhauled an 8-year-old open-source matching engine — 13-hour execution, 12 optimization strategies, 1,000+ tool calls, 4,000+ lines modified, **185% medium throughput leap** (0.43→1.24 MT/s), **133% peak throughput gain** (1.23→2.86 MT/s)
- Supports **4,000+ sequential tool calls** per run
- Multi-language capability: Rust, Go, Python, Zig

#### 2. Agent Swarm Architecture

K2.6 is the first LLM to integrate agent swarm capabilities natively into the training objective (rather than bolted on at the API layer):

- **Up to 300 concurrent sub-agents** in parallel
- **4,000 steps per run**
- Deployed in production autonomous scenarios including OpenClaw and Hermes Agent
- Swarm behavior is a **first-class capability**, not an orchestration layer

#### 3. Long Context & Attention Optimization

- **256K token context window** with MLA (Multi-head Latent Attention)
- **FlashKDA** — high-performance Kimi Delta Attention kernels with ~1.7–2.2× speedup over chunked KDA
- Context caching for repeated long-document queries
- Designed for document-level reasoning and multi-file codebase understanding

### Benchmarks

| Benchmark | K2.6 Score | Notes |
|-----------|-----------|-------|
| **BrowseComp** | 83.2 | Strong web-browsing comprehension |
| **SWE-Bench Verified** | 80.2 | Software engineering benchmark |
| **SWE-Bench Pro** | SOTA-class | Professional-grade engineering tasks |
| **SWE-Multilingual** | SOTA-class | Multi-language code repair |
| **Terminal-Bench 2.0 (Terminus-2)** | 66.7 | Terminal-based coding agent benchmark |
| **Humanity's Last Exam (Full) w/ tools** | SOTA-class | Hardest general knowledge + tool use |
| **DeepSearchQA (f1-score)** | SOTA-class | Deep search and retrieval |
| **Toolathlon** | SOTA-class | Multi-tool orchestration |
| **OSWorld-Verified** | SOTA-class | OS-level agent tasks |
| **MathVision w/ python** | SOTA-class | Visual math reasoning |
| **V\* w/ python** | SOTA-class | Visual question answering |

### Deployment Options

- **Kimi.com** — web interface (chat + agent modes)
- **Kimi App** — desktop & mobile
- **API** — platform.moonshot.ai
- **Kimi Code** — terminal & IDE agent
- **Cloudflare Workers AI** — Day-0 support via `@cf/moonshotai/kimi-k2.6`
- **Hugging Face** — open weights: `moonshotai/Kimi-K2.6`
- **Local GGUF** — community quantizations (Q4_X variants, ~8GB VRAM)

---

## Kimi K2.7 Code — Coding Agent Optimization

Kimi K2.7 Code, released June 12, 2026, is a **coding-optimized reasoning variant** of the K2.6 architecture. Same 1T/32B MoE with 256K context, but tuned specifically for long-horizon agentic coding with reduced reasoning token overhead.

### Key Differentiator: Token Efficiency

The defining feature of K2.7 Code is **~30% fewer reasoning tokens than K2.6** while achieving higher benchmark scores:

| Feature | K2.7 Code vs K2.6 |
|---------|-------------------|
| **Kimi Code Bench v2** | +21.8% |
| **Program Bench** | +11.0% |
| **MLS Bench Lite** | +31.5% |
| **Reasoning tokens** | ~30% fewer |

The significance: for agentic tasks where each call carries the full conversation history, 30% fewer reasoning tokens compounds across the entire trajectory — shorter generations at each turn, smaller context windows on subsequent turns, faster loops, and fewer retries. Per-token pricing ($0.95/M input, $4.00/M output) mirrors K2.6, but **cost per completed task is meaningfully lower**.

### Serving Options (Fireworks)

| Tier | Description | Multiplier |
|------|-------------|------------|
| **Standard** | Elastic pay-per-token default | 1× |
| **Priority** | Stronger admission control during congestion | ~1.5× |
| **Fast** | Dedicated high-throughput path (100+ tok/s) | ~2× (coming soon) |

### Availability

- **[Fireworks AI](https://fireworks.ai/blog/kimi-k2p7-code)** — Day-0 serverless (Standard and Priority)
- **[Hugging Face](https://huggingface.co/moonshotai/Kimi-K2.7-Code)** — Open weights
- Model path: `accounts/fireworks/models/kimi-k2p7-code`

Sources: [[raw/articles/2026-06-13_fireworks-ai_kimi-k2p7-code]], AINews June 13

---

## Kimi K3 — Frontier Scale Model

**Kimi K3**, announced July 16, 2026, is Moonshot AI's most capable model to date and their first model at true frontier pricing. With 2.8 trillion total parameters (marketed as "3T-class"), it is more than twice the size of K2.6 and represents a significant step up in scale and ambition. Full details: [[concepts/kimi-k3]].

### Architecture

| Specification | Value |
|---------------|-------|
| Total Parameters | **2.8 Trillion** (MoE) |
| Active Parameters | TBD |
| Context Window | TBD |
| Pricing | **$3.00/M input, $15.00/M output** |
| Reasoning Efforts | Only "max" (expensive; no lighter option) |

### Benchmarks

- **Beats** Claude Opus 4.8 max and GPT-5.5 high on most benchmarks
- **Loses to** Claude Fable 5 and GPT-5.6 Sol
- **Artificial Analysis Elo**: 1547 on long-horizon knowledge work (+732 from K2.6; behind only Claude Fable 5)
- **Arena.ai Frontend Code**: #1 model, surpassing Claude Fable 5
- **Cost per task**: $0.94 (similar to GPT-5.6 Sol at $1.04)
- **Token efficiency**: 21% fewer output tokens than K2.6

### Pelican Benchmark
- Input: 95 tokens, Output: 16,658 tokens (13,241 reasoning), **Cost: $0.25**
- Vision works well; good alt text generation
- ~85 token hidden system prompt suspected

### Open Weight Status

- Open weights **promised by July 27, 2026**
- Would be the largest open-weight model, surpassing DeepSeek V4 Pro (1.6T)
- Expected under Modified MIT License (same as K2/K2.5/K2.6)

### Availability

- [kimi.com](https://kimi.com) — web interface
- [Kimi API](https://platform.moonshot.ai) — API access
- [Simon Willison's review](https://simonwillison.net/2026/Jul/16/kimi-k3/) — pelican benchmark + analysis

---

## Kimi K3.1 Pro — Open-Weight Closes on the Frontier (Oct 2026)

**Kimi K3.1 Pro** landed on the Kimi API on **23 October 2026**. Simon Willison called it "a big
deal — first time an open weights (well, soon-to-be open weights) model has competed this credibly
with the current frontier."
Source: [simonwillison.net/2026/Oct/23/kimi-k31-pro](https://simonwillison.net/2026/Oct/23/kimi-k31-pro/)
(raw: `raw/articles/simonwillison.net--2026-oct-23-kimi-k31-pro--a41c8d02.md`).

### Open Weight Status

- **Not yet open weights** at launch (API-only), but Moonshot **promises full model weights by Nov 4, 2026**.
- If delivered, this would be the first near-frontier open-weight release — see significance below.

### Pricing & Variants

| Spec | Value |
|------|-------|
| Input | **$2.00 / M tokens** (same as GPT-6.1 Sol; half of Claude Opus 5.5) |
| Output | **$10.00 / M tokens** |
| "Highspeed" variant | 2–3× faster, **2× the price** (input cache-hits priced the same) |
| Reasoning levels | **low / medium / max** (three tiers) |

### Benchmarks

- **Artificial Analysis score: 55** — ahead of Claude Fable 5.1, GPT-6 Astra, and Gemini 4 Argon (all 53); behind only **Claude Opus 5.5 (58)**.
- Moonshot's own benchmarks: approximately **level with Opus 5.5 and GPT-6 Astra** — beating them on a few, close on others.
- **Significance**: first time a (soon-to-be) open-weight model has scored this highly against the frontier, continuing Moonshot's pattern of open-weight releases that trail the closed frontier only marginally.

### Testing

Simon ran it via `llm openai endpoint` (added to LLM 0.32, Aug 2026) against `https://api.moonshot.ai/v1`
with model `kimi-k3.1-pro`, `--responses`, and `reasoning_effort` low/medium/max, using the
pelican-riding-a-bicycle SVG benchmark. Compared against fresh Kimi K3 runs on the same three levels.

### Availability

- [Kimi API](https://platform.moonshot.ai) — API access (model id `kimi-k3.1-pro`)
- [kimi.com](https://kimi.com) — web interface

### Post-Jensen Benchmark of Record (November 2026)

Two months after release, K3.1 Pro became the **yardstick** in the US open-model debate rather than a headline score. In "Open-source AI without Jensen" (Nov 14, 2026, [[events/nvidia-ceo-transition-2026]]), Nathan Lambert calls Thinking Machines' Inkling 2 Small "the best Western open-weight model in a while" and immediately qualifies it: "**Still, it's far behind Kimi K3.1 Pro** and expectations are high for Zhipu's next GLM update."

Dylan Patel's ChinaTalk/SemiAnalysis emergency-podcast remark, quoted approvingly in the same piece, is the sharper version of the same judgment — **Moonshot is "skill-wise probably just as good as the US labs. They just have a big deficit in compute and deployment"** — while DeepMind, Grok and Meta "have regularly fallen behind the frontier of Chinese labs, and they're spending more." The claim matters as an institutional concession from a US-aligned research shop: the deficit is reframed from capability to **compute access and deployment surface**, and money alone ("a few billion dollars") cannot close it because the talent sits elsewhere. Full quote: [[entities/dylan-patel]]; Western-side counter-evaluation: [[entities/thinking-machines-lab]].

## Production Economics — Solo Agency Case Study (June 2026)

A documented real-world case of Kimi 2.6 as a production workhorse: a solo AI automation agency operator running 14 clients ($40k MRR) with a delivery engine built almost entirely on Kimi 2.6.

### Economics

| Metric | Value |
|--------|-------|
| **Monthly revenue** | $40,000 (14 clients across 3 tiers) |
| **Kimi 2.6 inference cost** | ~$240/month (bulk of all delivery work) |
| **Premium model cost** (10% high-stakes) | ~$110/month |
| **Total AI inference** | ~$350/month |
| **Total monthly opex** | ~$750/month (including infra, SaaS) |
| **Effective margin** | >90% |
| **Replaced headcount** | 3-5 junior/mid-level people ($25-30k/month saved) |

The cost-per-quality story: shipped output from Kimi 2.6 is **indistinguishable** from models costing 6× more. The agency's automations pass the same tests, ship to the same clients, and hold up in production exactly like output from Sonnet-class models.

### Model Stack (3-Tier Routing)

```
default: kimi-2.6 (90% of all work — building, coding, content, automations, debugging)
high_stakes: claude-opus-4-6 (10% — architecture, security, novel problems)
cleanup: local-qwen (formatting, boilerplate, stubs)
```

### Agent Swarm in Production

The operator leverages K2.6's Agent Swarm for parallel delivery:
- **Content batch**: 15-20 sub-agents draft in parallel → QA batch → final packaging
- **Integration builds**: Auth layer, webhook wiring, tests, docs all run simultaneously
- **Monitoring**: Sub-agents watch support queues, error logs, data pipelines concurrently

Cost advantage: 300-agent Swarm runs that would cost triple-digit dollars on a frontier model come in **under $5** on K2.6 economics. Swarm runs have been documented going for 5 straight days handling incident response autonomously.

### Key Insight

> "Kimi 2.6 is my production team. Five people's worth of output for about $240 a month. That one line is the whole article."

The operator's core thesis: when the production layer of a service business can run on a model for a couple hundred dollars a month instead of a team costing thirty thousand, headcount stops being leverage and becomes a liability.

Source: [[raw/articles/2026-06-03_solo-ai-agency-kimi-2-6]]

## Technical Innovations

### Muon / MuonClip Optimizer

Moonshot developed the **Muon optimizer** (later MuonClip) to stabilize training at trillion-parameter scale. MoE models are prone to attention explosions and loss spikes at that size; MuonClip achieves ~**2× computational efficiency** compared to AdamW for large models.

### Mooncake Serving Platform

The Mooncake inference serving platform processes **100 billion tokens daily** and was awarded the **Erik Riedel Best Paper Award** at USENIX FAST, a top-tier systems conference.

### Kimi Delta Attention (KDA)

A proprietary attention method — implemented as **FlashKDA** — that improves generation speed and reduces memory overhead during long-context processing with ~1.7–2.2× speedup over prior chunked approaches.

### MoonViT Vision Encoder

A 400M-parameter vision encoder introduced with K2.5, enabling native video and image understanding without cascaded vision modules.

---

## Competitive Position

Moonshot has maintained the leading position among **Chinese open-source model labs** since DeepSeek v3.2 in late 2025. K2.6 competes directly with:

| Competitor | Comparison |
|-----------|-----------|
| **Claude Opus 4.6/4.7** | Comparable on agentic and coding benchmarks |
| **GPT-5.4** | Competes on agentic benchmarks like BrowseComp |
| **DeepSeek V4** | Rival Chinese open-source model |
| **Qwen3.6 35B MoE** | Competing open-source MoE (different scale class) |

---

## Kimi for Science (Nov 2026)

Moonshot opened **Kimi for Science** (applications due Dec 8, 2026 for the first cohort; more cohorts to
follow). Selected researchers across the natural sciences, engineering and interdisciplinary fields
receive **up to $20,000 in Kimi API credits (~7B tokens)** — credits, not cash — plus technical support
from the Kimi team, early access to new models, curated research/community resources, and the
possibility of longer-term partnership. Applicants describe their background, task, data sources and
current workflow, and how they will evaluate results; token estimates and milestones are optional;
repeat submissions are allowed (only the most recent is reviewed).

**HN reception (186 pts, item 50665920)** was structurally sympathetic and quantitatively sceptical:
"$20K doesn't get you far. The recent discoveries from US labs have probably cost tens of millions in
tokens" (throwa356262); "Is that one time seven billion tokens? [...] using subagents, I've had days when
I was blowing through 2 billion tokens. Especially in research, exploring unknown avenues" (sheepscreek);
the realistic comparison is "20K in API-priced tokens is probably what you get with one or two $200
Anthropic or OpenAI subscriptions" (vincent_s). The strategic reading the thread supplied is the
reciprocity one: "It didn't dawn on me at the time but it would make a lot of sense why Anthropic's and
OpenAI's models are a lot more developed in these areas if we assume the researchers' inputs are trained
on. That knowledge is worth more than the free tokens they're giving out" (0xc0c0c0) — pointing at
Anthropic's AI for Science program and OpenAI's researcher-access form.

The open-vs-closed asymmetry was the thread's sharpest point: "Why not? Science is open. Kimi's models
are open. I am happy to contribute to open models training — they will be useful for me later.
Anthropic's and OpenAI's models are not open, so it doesn't make sense to contribute to their programs"
(atemerev). Counter-pressure noted on adoption: "it would take at least a meaningful % of global
scientists to protest AI so their domain doesn't get automated, so there's a super hard collective
action problem there" (ianm218).

## Kimi K3.2 Flash — first Flash-tier model (Dec 22, 2026)

Moonshot released **Kimi K3.2 Flash** (HN 668 pts, item 51000756), its first small/fast/cost-efficient tier: **1M context, native image+video input**, day-one availability in Kimi Work / Kimi Code / Kimi.ai / app, **API access and open weights deferred "in the coming weeks"** — the first break from Moonshot's same-day-openweights record, which HN read as incentive-driven. Vendor-optimized for **Huawei Ascend 950DT and T-Head Zhenwu M890** accelerators. Parameter count undisclosed; community size guesses span 92B-class to ~500B. Moonshot itself states a remaining gap to frontier models and keeps K3.1 Pro as the demanding-task tier. Thread memes tie the launch to Anthropic's 5.6 refusal wave ("miles ahead on the 'build me a basic tokenizer' benchmark") and harness-over-model economics. Full page: [[concepts/kimi/kimi-k3-2-flash]].

## Related Pages

- [[concepts/kimi-k2-5]] — Previous generation (January 2026) — native multimodal + agent swarm v1
- [[concepts/kimi-k2-6]] — Technical deep dive on K2.6 architecture
- [[concepts/kimi-k2-thinking]] — November 2025 reasoning variant (interleaved thinking + 200-300 tool calls, INT4 QAT)
- [[concepts/deepseek-v3]] — Competitor from DeepSeek
- [[entities/qwen3-6-plus|Qwen3.6 35B MoE]] — Competing open MoE model
- [[concepts/open-model-consortium]]
- [[concepts/china-agentic-coding-sprint]] — China's agentic coding convergence (Apr 2026)
- [[concepts/gpt/gpt-5-6]] — GPT-5.6 family (Sol/Terra/Luna); Luna's open-weight release on Sep 3 2026 beat K3's announced Sep 5 open-weight date

---

## References

- [Moonshot AI Official Site](https://www.moonshot.ai)
- [Kimi Chatbot](https://www.kimi.com)
- [API Platform](https://platform.moonshot.ai)
- [Kimi K2.6 on Hugging Face](https://huggingface.co/moonshotai/Kimi-K2.6)
- [Kimi K2.6 Blog Post](https://www.kimi.com/blog/kimi-k2-6)
- [Kimi K2.6 on Cloudflare Workers AI](https://developers.cloudflare.com/workers-ai/models/kimi-k2.6/)
- [Kimi K2.7 Code on Fireworks](https://fireworks.ai/blog/kimi-k2p7-code)
- [Kimi K2.7 Code on Hugging Face](https://huggingface.co/moonshotai/Kimi-K2.7-Code)
- [Wikipedia: Moonshot AI](https://en.wikipedia.org/wiki/Moonshot_AI)
- [Wikipedia: Kimi (chatbot)](https://en.wikipedia.org/wiki/Kimi_(chatbot))
