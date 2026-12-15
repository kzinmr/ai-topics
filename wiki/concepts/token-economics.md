---
title: "Token Economics — LLM Inference Cost & Optimization"
type: concept
created: 2026-04-18
updated: 2026-12-15
tags:
  - inference
  - optimization
  - economics
  - methodology
  - ai-economics
  - token-economics
aliases: ["cost-per-token", "inference-unit-economics"]
sources: [raw/newsletters/2026-05-28-altman-walks-back-job-apocalypse.md, raw/newsletters/2026-06-30-tokenbudgeting-our-conversations-with-enterprises-on-token-spend.md, raw/articles/2026-05-27_jayagup10_token-budget-wars.md, "[[raw/articles/2026-06-03_solo-ai-agency-kimi-2-6]]", "[[raw/articles/2026-06-03_glean_token-yield-architecture]]", raw/articles/idiallo.com--blog-how-many-tokens-did-you-burn-today--8732644d.md, raw/articles/2026-06-10_semianalysis_subscription-vs-api-business-model.md, raw/articles/epoch.ai--publications-the-plunging-price-of-thought--e7c1a0f3.md, raw/articles/simonwillison.net--2026-oct-29-api-credits--2686ec1e.md, raw/articles/martinalderson.com--posts-making-agents-fast--5a2940ba.md, raw/articles/2026-12-12_github_splunk-token-meter.md]
---

# Token Economics

LLM inference cost analysis, optimization layers, and the economics of running language models at scale. A prerequisite concept for [[concepts/context-engineering|Context Engineering]].

## The Great Inversion

Training was the primary cost center (2021–2023). **Inference now consumes 55–80% of enterprise AI GPU spend.** Training is a fixed compute job; inference costs accumulate indefinitely post-launch.

## The Economy of Tokens — A New Economic Paradigm

A trending framework by Vipul Ved Prakash (@vipulved, Co-founder & CEO of [[entities/together-ai|Together AI]]), published as "The Economy of Tokens" (June 2026, 1000+ bookmarks on X), reframes LLM inference through the lens of macroeconomics: tokens are not merely a technical unit of model I/O — they are an **economic unit analogous to currency**.

### Tokens as Currency

The core analogy: tokens function like money in a digital economy. They have:

- **Supply**: Determined by global GPU inference capacity, model architectures, and serving infrastructure. Supply can expand (new hardware, better kernels, quantization) but faces real physical and energy constraints.
- **Demand**: Driven by agentic workloads, multi-turn conversations, long-context reasoning, and the compounding effect of AI-native applications. Unlike traditional API calls, agent sessions consume 100–1000× the tokens of single-turn interactions.
- **Velocity**: Tokens circulate rapidly through multi-step agent workflows — each step generates and consumes tokens, creating a multiplier effect on base demand.
- **Price discovery**: Token pricing is not set by a single provider but emerges from competitive dynamics between frontier labs, open-source providers, and infrastructure platforms. The spread between the cheapest and most expensive provider for an identical model can exceed 10×.

### Supply/Demand Dynamics

The framework identifies structural forces shaping the token economy:

| Force | Effect |
|-------|--------|
| **Hardware scaling** | B200, GB200, and next-gen GPUs increase token supply per dollar |
| **Kernel optimization** | FlashAttention, ThunderKittens, and speculative decoding improve token throughput without new hardware |
| **Agentic demand explosion** | Multi-turn, tool-using agents consume orders of magnitude more tokens than single-call Q&A — creating a compounding demand curve |
| **Context inflation** | Long-context reasoning (128K–1M token windows) multiplies per-request token consumption |
| **Model proliferation** | More models in production means more total inference volume across the ecosystem |

The central tension: supply improvements (better hardware, better kernels) are linear or sub-linear, while agent-driven demand growth is potentially exponential. This creates the conditions for an **inference capacity gap** — a structural shortage that pricing alone may not resolve quickly.

### Pricing Optimization and Market Structure

Prakash argues that token pricing is entering a phase of **differentiated market structure** rather than pure commoditization:

- **Frontier premium**: The most capable models command significant price premiums (3–10× over mid-tier) because they enable tasks that cheaper models cannot complete reliably
- **Mid-tier commoditization**: Models in the "good enough" tier (Sonnet-class, DeepSeek-class) face intense price competition and margin compression
- **The routing opportunity**: Intelligent model routing — sending each task to the cheapest model that can complete it — becomes the primary value capture mechanism. The platform that routes best captures the spread

### Implications for the LLM Industry

- Inference is not just a cost center — it is an **economic substrate** that powers a new class of digital goods and services
- The winners will be platforms that control the full stack: kernels → serving → routing → pricing (Together AI's vertically integrated thesis)
- Token economics becomes a core competency for every AI-native business, not just infrastructure providers. Understanding unit economics of tokens is as fundamental to AI businesses as understanding server costs was to SaaS
- The analogy extends to monetary policy: just as central banks manage currency supply, AI platforms will need to manage token supply (capacity allocation, QoS tiers, pricing levers) to maintain healthy market dynamics

### Connection to Token Economics

This paradigm directly connects to the core concerns of [[concepts/token-economics|token economics]]: the optimization layers (model, runtime, infrastructure, FinOps), the breakeven calculus, and the token-to-outcome attribution problem all operate within the broader framework of tokens as an economic resource with supply, demand, and price dynamics.

Source: @vipulved, "The Economy of Tokens," X/Twitter, June 2026 (~1004 bookmarks)

## Core Metric: Cost Per Million Tokens (CPM)

```
CPM = (GPU $/hr) / (tokens_per_sec × 3600 / 1,000,000)
```

### GPU Comparison (Llama 3.1 70B, FP16, Batch 256)

| GPU | $/hr (On-Demand) | Throughput | CPM |
|---|---|---|---|
| A100 80G SXM4 (8x) | $8.40 | ~1,400 tok/s | ~$1.67 |
| H100 SXM5 (8x) | $19.20 | ~2,800 tok/s | ~$1.90 |
| H100 FP8 quant (8x) | $19.20 | ~5,200 tok/s | ~$0.95-1.10 |
| B200 SXM6 (8x) | $59.44 | ~5,200 tok/s | ~$3.18 |

**Key insight:** A100 has the lowest FP16 CPM, but **H100 wins with FP8 quantization** (~$0.95-1.10 CPM) by doubling throughput without changing $/hr.

## API Pricing Landscape (Dec 2025)

LLM inference costs declined **10x annually** — faster than PC compute or dotcom bandwidth. GPT-4 equivalent performance now costs $0.40/million tokens vs $20 in late 2022.

| Tier | Model | Input ($/M) | Output ($/M) |
|------|-------|-------------|-------------|
| Budget | Gemini Flash-Lite | $0.075 | $0.30 |
| Mid-Tier | Claude Sonnet 4 | $3.00 | $15.00 |
| Frontier | Claude Opus 4.5 | $5.00 | $25.00 |
| Disruptor | DeepSeek R1 | $0.55 | $2.19 |

Provider variation: identical models vary **10x** across providers ($0.90 → $9.50/M tokens).

## Subscription-Granted API Credits (Oct 2026)

In October 2026 both frontier labs converged on the same benefit, one after the other: **consumer/prosumer subscription tiers now hand back API credits at face value**.

| Lab | Plans | Grant |
|---|---|---|
| **Anthropic** (announced early Oct 2026) | Max / Team at **$100, $200, $500**/mo | The **equivalent dollar quantity** of (expiring) monthly credits usable against the Anthropic API |
| **OpenAI** (launched Oct 29, 2026) | **$100, $200, $500** ChatGPT plans | The **same quantity** of credits, applied to one of your API organizations |

Why this matters beyond a consumer perk:

- **It reprices agent experimentation.** Credits already paid for convert marginal API spend to zero, which is precisely the binding constraint on always-on agents, autonomous loops, and public demos. Willison's own reaction — "I may even ship some public-facing demos now that the credits are already covered" — is representative of the indie-builder segment this targets.
- **Subscription revenue is now partly a subsidy for API consumption.** Combined with the [[concepts/codex-resets]] pattern (heavy users reporting ~$10k/month of API credits against a $100–200 Codex Pro plan), the labs are deliberately running a **two-price system** where subscription-adjacent compute is far cheaper than list API pricing. Expect the same distortion to keep migrating demand off metered API.
- **Expiry is the mechanism.** The credits expire, so they buy engagement and habit formation rather than being a fungible discount — closer to an airline mile than a voucher.
- **Follow-on risk for the credit-resale market.** The grey market described above (startups reselling unused allocation at 40–50% off list) becomes easier to supply as personal subscriptions carry larger credit balances — worth watching as a ToS-enforcement flashpoint.

Sources: [[raw/articles/simonwillison.net--2026-oct-29-api-credits--2686ec1e.md]] (OpenAI launch + Anthropic precedent); see also [[entities/claude-code]] on the subscription-included programmatic-usage credit.

## Four Optimization Layers (Apply in Order)

### 1. Model Layer (30–75% Cost Reduction)
- **FP8 Quantization (H100):** 1.3–2x throughput gain, <2% quality loss
- **FP4 Quantization (B200):** +1.5–2x gain over FP8
- **INT4 (GPTQ/AWQ):** Fits 70B model on single H100, cuts 8-GPU pod to 2–3 GPUs
- **Distillation:** 70B → 14B cuts GPU needs 4–8x
- **Right-Sizing:** 14B at FP8 often matches 70B at INT4 on standard NLP tasks

### 2. Runtime Layer (40–80% Throughput Gain)
- **Continuous Batching (vLLM/PagedAttention):** Utilization from 15–30% → 60–80% (3–4x effective throughput)
- **Speculative Decoding:** Small draft model generates candidates, large target verifies in parallel. 2–4x gain for output-heavy workloads
- **KV Cache Optimization:** INT8/FP8 quantization cuts VRAM 30–50% for 32k+ contexts

### 3. Infrastructure Layer (40–65% Unit Cost Reduction)
- **Spot vs On-Demand:** On-demand for sync APIs (sub-2s P99); spot for batch/async
- **Auto-Scaling Trigger:** Scale by pending request queue depth (>50 req/GPU), not CPU/memory
- **GPU Right-Sizing:** 14B FP8 on 1x H100 PCIe ($2.01/hr) can outperform 4x A100 SXM4 ($4.20/hr)

### 4. FinOps Layer (Prevents Waste Accumulation)
- Tag at submission: `model_name`, `use_case_id`, `team/product`
- Emit token metrics: compute CPM weekly
- Budget alerts at 80% (not 100%)
- Review cadence: weekly for inference, monthly for training

## Breakeven Analysis

| Model | Utilization to Beat API | Minimum Scale |
|-------|------------------------|---------------|
| 7B | ~50% | — |
| 13B | ~10% | — |
| Any self-hosted | — | >8,000 conv/day |

**Compounding effect:** Quantization (4x) + Continuous Batching (2x) + Speculative Decoding (2x) ≈ **16x effective cost reduction**.

## Real-World Case Study: $39K → $16K/Month

Llama 3.1 70B, 500 DAU, peak 9am-6pm weekdays:

| Metric | Before | After |
|--------|--------|-------|
| Monthly GPU Cost | ~$29,200 | ~$14,951 |
| GPU Utilization | 22% | 68% |
| Total Monthly Spend | ~$39,100 | ~$16,151 |

Applied: FP8 quantization, continuous batching, spot instances for batch jobs, provider switch to eliminate egress fees. **Net savings: 59%.**

## API vs Self-Host Decision

**Choose API when:** sporadic/unpredictable traffic, <8,000 conv/day, limited engineering capacity
**Choose Self-Host when:** consistent high-volume traffic, >50% sustainable GPU utilization, data sovereignty requirements
**Hybrid (optimal for most):** Route baseline to self-hosted; overflow to APIs during spikes


## The Inference Capacity Gap (Epoch AI, May 2026)

Epoch AI has warned of a growing gap between global inference capacity and token demand:

> "The next bottleneck is not whether models can answer questions—it's whether the world can serve enough fast, high-quality inference."

Key concerns:
- **Agentic workloads** (long-context, multi-turn) consume orders of magnitude more inference compute than simple Q&A
- **Token demand** for agentic applications is growing faster than inference infrastructure can scale
- The shift from single-turn to multi-turn interactions creates a **compounding demand effect** — each agent session may consume 100-1000× the tokens of a single API call
- Inference capacity is geographically concentrated, creating **latency and sovereignty bottlenecks** for global agent deployment

The Epoch AI analysis reframes the inference capacity discussion from "how cheap can inference get?" to "can infrastructure scale faster than agent-driven demand?"

## Token-to-Outcome Attribution (Marginal Token Utility)

Beyond raw token pricing and optimization, enterprises face a deeper challenge: connecting inference spend to business outcomes. See [[concepts/token-to-outcome-attribution]] for the full framework. Key concepts:

- **Marginal token utility**: The business value created by each additional dollar of inference. Most companies cannot see this number.
- **Token budget wars** (Jaya Gupta, May 2026): Enterprises are shifting from "is AI useful?" to "where is AI actually creating leverage?" — the fight for ownership of token allocation.
- **Retry tails**: Workflow completion rate drops from 90% to 70% → effective cost rises ~28% due to compounding failures.
- **Context inflation**: Doubling context length roughly quadruples reasoning cost (O(n²) attention). Systems routinely over-supply.
- **Routing waste**: Easy classification tasks running on frontier models — across millions of calls, the cost difference is often the difference between manageable and board-level problem.

The fundamental insight: two enterprises with identical token bills can be running completely different operations — one converting inference into outcomes, the other paying for thrash that looks identical on the line item.

## AI Spend vs Labor: BPO as Benchmark (Jaya Gupta, May 2026)

The enterprise conversation is shifting from "cost per token" to **"cost per completed outcome"**:
- BPO contracts are already priced in completed units (per ticket, claim, invoice, review) — making them the easiest AI comparison baseline
- Internal labor is harder to benchmark: productivity gains show up as avoided hiring or diffuse capacity, not eliminated headcount
- A claim requiring three retries, human correction, and a frontier model may be more expensive than the outsourced labor it was supposed to replace

## Solo AI Agency Economics (June 2026)

A real-world case study of token economics enabling a new business model — a solo operator running a $40k MRR AI automation agency with zero employees. The entire delivery engine runs on AI inference at ~$350/month.

| Metric | Value | Notes |
|--------|-------|-------|
| **Monthly revenue** | $40,000 | 14 clients across 3 retainers |
| **Kimi 2.6 inference** | ~$240/month | 90% of all production work |
| **Premium model (Opus)** | ~$110/month | 10% high-stakes work |
| **Total AI inference** | ~$350/month | Replaces 3-5 person team |
| **Infrastructure + SaaS** | ~$400/month | Hosting, platform, CRM |
| **Effective margin** | >90% | ~$39k take-home on $40k revenue |

**Key insight:** The cost of delivering the work fell through the floor while the value clients pay stayed exactly the same. The same production load on a frontier model would cost $1,500-$5,000+/month and hit rate limits — collapsing the business model. The margin exists because the delivery runs on an economics-appropriate model (Kimi 2.6 at $0.50/$2 per million), not because of clever pricing.

**Implications:** This validates the token economics thesis at the extreme — when inference is cheap enough, headcount stops being leverage and becomes a liability. The agency with 20 employees isn't more powerful than the solo operator with a sharp system; it's slower, heavier, and running on a fraction of the margin.

Source: [[raw/articles/2026-06-03_solo-ai-agency-kimi-2-6]]

## Token Yield — An Architecture Problem (Glean, June 2026)

A reframing of token economics from Glean: enterprises need a better metric than raw token usage. The right question is not how many tokens a system consumes, but what useful outcome the system produces per token consumed — **token yield**.

### Problem Scope

Enterprise AI token spend is scaling quickly (Deloitte: average 36% of digital initiative budgets to AI; Ramp: 4x YoY increase; Uber burned through its entire 2026 AI coding budget in 4 months), but business value is not rising at the same rate. Token yield is fundamentally an **architecture** question, not just a model question — because token usage is shaped by the full system around the model: how context is retrieved, how tools are exposed, how work is decomposed, how models are routed, and how prior execution is reused.

### Four Architectural Levers

| # | Lever | Problem | Solution |
|---|-------|---------|----------|
| 1 | **Context quality** | Noisy retrieval forces reasoning over irrelevant data → token bloat | Retrieve better, not more. Centralized indexes cut tokens ~50% vs off-the-shelf MCP tools (83k vs 43k tokens for same task) |
| 2 | **Model routing** | Frontier model default for every step → paying premium for routine work | Right-size model per step. Operational work (search, planning, validation) doesn't need frontier reasoning |
| 3 | **Continual learning** | Solving the same class of problem from scratch every time → repeated exploratory cost | Accumulate execution traces. Skip failed paths. Each completed task should improve the economics of the next related one |
| 4 | **Harness design** | Naive harness keeps expanding context window → cost grows with workflow | Scope tools to current step. Distribute across specialized agents. Externalize intermediate state. Give each model only the working set it needs |

### Glean vs Off-the-Shelf MCP Benchmark

In a Claude Cowork-style task evaluation, Glean's centralized enterprise index was:
- Preferred **2.5x** as often as off-the-shelf MCP tools
- Off-the-shelf MCP tools consumed ~30% more tokens
- When MCP tools won on correctness, they needed **83k tokens vs 43k** for Glean

Poor context architecture forces the system to compensate with more tool calls, more reasoning loops, and more over-fetching — a hidden tax that compounds across every task.

### Key Insight

> "The real AI moat is execution efficiency." The agencies/enterprises that win won't be those with the best models — they'll be those that extract the most useful work per token through superior architecture.

Source: [[raw/articles/2026-06-03_glean_token-yield-architecture]]

## Token Burn as Productivity Metric — Anti-Pattern (June 2026)

Ibrahim Diallo critiqued the emerging practice of tracking AI token consumption as a developer productivity metric, drawing parallels to the discredited 'lines of code' metric:

- Enterprise productivity dashboards now track per-developer AI token usage and display leaderboards
- A $50K/year tool tracks developer AI code generation with pie charts showing individual contributions
- Token counts are easily gamed: accidentally selecting 'planning mode' burned tokens without writing code
- AI companies promote token usage as productivity because they directly benefit from consumption
- Best engineers write less code, not more — measuring output volume mistakes 'exhaust for the engine'

Source: raw/articles/idiallo.com--blog-how-many-tokens-did-you-burn-today--8732644d.md

## Hidden Self-Hosting Costs

ML engineering (quantization, sharding, containers), infrastructure management, observability, continuous tuning. Requires specialized expertise beyond raw hardware costs.

## Enterprise TokenBudgeting (SemiAnalysis, June 2026)

In mid-2026, SemiAnalysis published findings from 50+ enterprise interviews revealing a decisive shift in how large organizations manage AI inference spend: the era of unrestricted token consumption is giving way to structured **token budgeting**.

### Budgets Are the New Norm

Enterprise AI budgets now range from **$250/month** (small teams or experimental deployments) to **$10,000+/month** for heavy-use departments. The core insight: budget caps are becoming a universal requirement, not a niche concern. These budgets cover the cost of API access to frontier and mid-tier models, with coding spend dominating as the single largest category.

### Model Downgrade Strategies

Companies are actively downgrading default models to control burn:

- **Opus → Sonnet** as the default for most internal tools
- Premium-tier models (Opus, GPT-5) gated behind explicit approval workflows
- Some organizations have turned off premium tiers entirely for all but a handful of power users

The rationale: routine coding and Q&A tasks do not require frontier reasoning, and the cost difference between Sonnet and Opus is 3-5x per token.

### The Tokenmaxxing → TokenBudgeting Shift

Early 2026 headlines about **tokenmaxxing** (Uber burning through its AI coding budget in 4 months, Meta's aggressive inference consumption) created alarm, but SemiAnalysis's enterprise interviews reveal these were **incentive design problems unique to those organizations** — not a general industry crisis. The real story is continued aggressive growth in inference spend, just far more disciplined and structured than the tokenmaxxing headlines suggested.

### Coding Spend Dominates

Coding is the primary inference cost driver:

- Anthropic's own documentation shows average Claude Code usage is **below $10/day/developer** — despite viral headlines about individual power users burning thousands
- A global travel-tech company with 800 engineers spends just under **$10M/year** on AI, with the vast majority allocated to coding tools
- Coding tools (Claude Code, Cursor, Copilot, Cody) are the gateway drug for enterprise AI adoption and consistently the hardest-to-cap category

### M365 Copilot Gaming

Employees are gaming M365 Copilot subscriptions to stretch their token allowances — routing non-coding tasks through their Copilot token pool to avoid burning through their primary AI budget. This "budget arbitrage" reveals the underlying reality: when employees hit a cap, they find creative ways around it.

### Most Employees Don't Come Close to Caps

Despite the headlines, SemiAnalysis found that **most employees do not come close to reaching their monthly token caps**. The skew comes from a small number of power users — often a handful consuming 4-5 figures of inference spend per day — who dramatically inflate the averages. Enterprises are responding by:

- Offering power users individual upgraded plans rather than raising team-wide caps
- Implementing per-user budgets alongside team-level budgets
- Building dashboards to identify the 1-5% of users driving the majority of spend

### Industry Variation

- **Financial services** remains the slowest adopter, with compliance and data residency concerns limiting even budget-constrained deployment
- **Technology companies** are the most advanced, with dedicated AI FinOps teams and sophisticated model routing
- The most disciplined enterprises allocate inference internally via chargeback — treating model calls as an internal service with an associated cost center

Source: raw/newsletters/2026-06-30-tokenbudgeting-our-conversations-with-enterprises-on-token-spend.md

### The MTR Rail+Property Business Model Analogy (July 2026)

Michael Li's winning essay in the Dwarkesh Blog Prize (July 2026) introduces a novel analogy: **AI labs should follow Hong Kong's Mass Transit Railway (MTR) business model** — the API is the rail (it will never be profitable enough on its own), and the money is in what appreciates around it.

**MTR's core structure** — structurally identical to AI labs:
- MTR's rail service has never funded its own expansion (3 years of peak rail earnings covers 8% of capital expenditure)
- Fares are kept affordable through government mechanisms — same as AI API pricing constrained by distillation and open-source deflation (~10×/year)
- The standard solution (subsidy) is the default for both
- MTR's innovation: **own the land adjacent to the rail** → capture the value appreciation that infrastructure creates (13 shopping malls, 47 developments, majority of profit from property)

**The AI parallel — four categories of "land above the station":**

| Category | Defensibility | Description |
|----------|--------------|-------------|
| **Government-granted deployment rights** | High | Exclusive access to national health records, tax systems, defense logistics. MTR's own mechanism — development rights granted by the state, justified by natural monopoly properties. |
| **Accumulated RL reward data** | High | Billions of interaction signals that train the next model generation. Non-replicable, compounding — "a land bank." |
| **Forward-deployed integration** | Medium | Own the service delivery end-to-end (like Palantir). The lab becomes the outcome provider, not token vendor — switching costs compound with institutional knowledge. MTR's shopping mall. |
| **Data trusteeship** | Medium | Exclusive access to national datasets (patient records, tax filings). Requires careful governance — public-private data monopoly. |

**The reframe**: Labs that survive won't be the ones that make the API profitable — they'll be the ones that identify their "property above the station" and build toward it now. The API is the rail.

**Relevance**: This complements Vipul Prakash's "Economy of Tokens" framework (which focuses on inference unit economics) with an institutional **_business-model_ perspective** — how labs can capture the surplus their infrastructure creates. The MTR analogy suggests that AI policy should focus on designing institutional mechanisms (deployment rights frameworks, data trusteeship structures) rather than direct subsidies for training runs.

## The Plunging Price of Thought (Epoch AI, Sep 2026)

Epoch AI's September 2026 report [[entities/epoch-ai|"The plunging price of thought"]] (Luke Emberson & David Roodman, amplified by [[entities/ethan-mollick|Ethan Mollick]]) is to date the sharpest macro statement of this page's thesis: the **cost of achieving a given level of AI performance** has fallen **~47% per quarter (13×/year) since 2023** — 4× faster than DNA sequencing, 6× faster than compute, 18× faster than lithium batteries, 54× faster than electricity. Headline example: OpenAI o3 needed ~$0.30/question for 75% on GPQA Diamond (Jan 2025); under 18 months later GPT-5.6 Luna matched it for **$0.0004/question — a 725-fold drop**, "like a $50,000 car falling to $69."

**Methodological shift — the "reference token."** Because reasoning models make raw $/MTok comparisons meaningless across models and eras, Epoch instead measures the *actual cost to reach a target benchmark score* (tokens needed to pass a benchmark at a chosen score). This is the unit that makes the price-of-thought curve comparable across time, and it reframes token economics from a per-token cost question into a **cost-of-outcome** question — the same marginal-token-utility framing as the "Token-to-Outcome Attribution" section above.

**Two halves of the field this makes concrete:**

1. **Macro (price-of-thought curves).** Frontier-level reasoning cost collapsing toward zero shifts the binding constraint from *paying for intelligence* to *directing it*. Declines are steepest at freshly-debuted SOTA (66%/quarter, 75×/year) and roughly halve after ~2 years (32%/quarter, 4.7×/year); domain variation runs 50–52%/quarter on math vs 39–43% on game puzzles.
2. **Micro (session-level budgeting).** Anthropic's Claude Code `/compact` incident (Sep 22, 2026) — a 1-of-1000 rollout bug that wiped prompt-cache state mid-session, multiplying bills and destroying context — turned "context is your scarcest resource" from a vibe into an operational incident class. Every harness mechanism that invalidates the prompt cache (mid-conversation cache busts, naive compaction, tool-output churn) is a direct cost multiplier. See [[concepts/context-engineering]] and [[concepts/prompt-caching]].

Author-stated caveats: benchmaxxing, frontier-switching user assumption, and noisy 3-year data mean the numbers "should not be read as exact." The report supersedes/extends Epoch's March 2025 estimate (9–900×/year, per-token) and sits alongside Gundlach et al. (Mar 2026). It is the anchor event for the Sep 2026 frontier price war ([[events/claude-opus-5-5-gpt-6-release-sep-2026]]).

**Instrumenting the micro side: splunk/token-meter (Dec 2026).** If the macro curve makes tokens cheap, the remaining question is which of your own habits mint them. Splunk's open-source, local-first `token-meter` reads coding-agent session logs on the laptop (no API keys, stdlib only, loopback only) across Claude Code, Codex, Cursor, OpenCode, Kiro, Pi, Antigravity, Grok and Freehand, and its headline findings are exactly the mechanism-level attribution that per-vendor billing omits: **6% of tokens accounted for 55% of dollars**; on Claude Opus 5.5 **cache writes cost 25× cache reads**; **83,907 tokens of tool definitions were loaded and never called**; scoped-down **subagent runs fell $6.04 → $0.96** each in a month; cutting xhigh reasoning from 70% to 22% of spend helped lift **output per dollar 73% in three months**. All figures are **author-claimed from a single engineer's laptop at list prices** — the README says so explicitly. Methodologically the notable part is its honesty rule: *"Estimates are labelled; missing evidence stays unavailable, never zero."* See [[concepts/token-meter]].

**Open questions:** whether falling token prices expand the frontier of viable agent workloads (Jevons) or whether context-window growth simply re-spends the savings; whether a GAAP-equivalent for per-session agent spend ever standardizes; and how much of the ~50×/yr decline is algorithmic progress vs. hardware subsidy.

## Related
- [[concepts/context-engineering|Context Engineering]] — Token economics is a prerequisite for understanding context window optimization trade-offs
- [[entities/epoch-ai]] — Measured the "plunging price of thought" cost-of-performance curves (Sep 2026)
- [[concepts/prompt-caching]] — Cache busts as the hidden per-session cost multiplier
- [[concepts/model-routing]] — Cheap-model cascades as the primary micro cost lever
- [[events/claude-opus-5-5-gpt-6-release-sep-2026]] — The Sep 2026 frontier price war the curve precipitated
- [[concepts/local-llm/_index]] — Self-hosting economics and optimization techniques
- [[concepts/local-llm/model-quantization]] — Quantization methods (GPTQ, AWQ, EXL2, FP8)
- [[concepts/inference/vllm]] — Continuous batching and PagedAttention
- [[concepts/ai-lab-subscription-vs-api-economics]] — How token economics shapes the subscription vs API business model debate
- [[concepts/kimi-k2-thinking]] — early "verbosity tax" datapoint: extended thinking generated ~2.5x more tokens than competitors
- [[concepts/llm-cost-crisis]] — The growing tension between inference demand and infrastructure capacity
- [[concepts/token-meter]] — Local-first session-level instrument for the micro side (Dec 2026)

## Sources

- raw/articles/epoch.ai--publications-the-plunging-price-of-thought--e7c1a0f3.md — "The plunging price of thought" (Epoch AI, Sep 22 2026) — ~47%/quarter cost-of-performance decline
- raw/articles/dwarkesh.com--p-blog-prize-winners--a4b5d70b.md — Michael Li MTR analogy (July 2026)
