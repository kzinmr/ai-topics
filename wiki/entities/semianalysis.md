---
title: "SemiAnalysis"
type: entity
created: 2026-05-20
updated: 2026-12-12
tags:
  - company
  - lab
  - infrastructure
  - blog
  - economics
aliases: [semianalysis-research]
related:
  - [[entities/dylan-patel]]
  - [[concepts/gpu-cloud-rankings]]
  - [[concepts/compute-scaling-bottlenecks]]
  - [[concepts/gpu-cluster-tco-goodput]]
  - [[concepts/ai-lab-subscription-vs-api-economics]]
  - [[concepts/post-training/grpo-infrastructure]]
  - [[concepts/post-training/asynchronous-rl]]
  - [[concepts/gemini/index]]
sources:
  - raw/articles/2026-05-20_semianalysis_clustermax-2-gpu-cloud-ratings.md
  - raw/articles/substack.com--app-link-post--1509e963.md
  - raw/articles/2026-06-10_semianalysis_subscription-vs-api-business-model.md
  - raw/articles/2026-06-16_semianalysis_rl-systems-throughput.md
  - raw/articles/2026-06-10_semianalysis_scaling-rl-environments-reward-hacking.md
  - https://newsletter.semianalysis.com/p/scaling-reinforcement-learning-environments-reward-hacking-agents-scaling-data
  - raw/newsletters/2026-06-18-stop-saying-half-of-2026-us-datacenter-capacity-is-canceled.md
  - raw/newsletters/2026-07-06-nvidia-gpu-debt-backstop-unleashes-the-ai-project-trinity-capital-offtake-and-da.md
  - raw/newsletters/2026-08-07-gemini-is-cooked-but-gcp-is-cooking.md
  - raw/articles/2026-11-07_semianalysis-we-visited-chinas-stargate-inner-mongolia.md
  - raw/newsletters/2026-12-04-semianalysis-the-everything-store-now-sells-annapurna-silicon-FULL.md
  - raw/articles/2026-12-10_semianalysis_vlsi2026-tsmc-a16-intel-18a-p-samsung-sf2p.md
  - raw/articles/2026-12-12_semianalysis_us-datacenter-labor-shortage.md
  - https://semianalysis.com/
---

# SemiAnalysis

**SemiAnalysis** is a boutique AI and semiconductor research firm founded by [[entities/dylan-patel|Dylan Patel]] in 2020. It has grown from a solo research blog into a 12-person global team providing data-driven analysis of semiconductor supply chains, AI compute economics, and cloud infrastructure.

## Key People

- **Dylan Patel** — Founder, CEO, and Chief Analyst. Started SemiAnalysis in 2020 as a one-person blog.
- **Myron Xie** — Lead Analyst. Covers GPU economics, AI training infrastructure, and semiconductor supply chain.
- **Daniel Nishball** — Analyst. Covers AI infrastructure, cloud economics, and RL training systems.
- **Matej Sirovatka** — Collaborator at [[entities/prime-intellect|Prime Intellect]], co-author on RL systems analysis.
- **Ameen Patel** — Collaborator at Prime Intellect, co-author on RL systems analysis.
- **Sami Jaghouar** — Collaborator at Prime Intellect, co-author on RL systems analysis.
- **Peyton Walters** — Collaborator at [[entities/modal-labs|Modal]], co-author on RL systems sandbox analysis.
- **Nan Jiang** — Collaborator at Modal, co-author on RL systems sandbox analysis.
- **Erik Dunteman** — Collaborator at Modal, co-author on RL systems sandbox analysis.

## Key Research Areas

### Core Research
- Subscription-based deep-dive reports for the finance industry
- Covers semiconductor supply chains, AI compute, hardware economics
- Trusted by the world's largest GPU buyers and financial leaders

### ClusterMAX™ GPU Cloud Rating System
- Industry-standard benchmark for evaluating GPU cloud providers
- Evaluates 209 providers across 10 criteria (Security, Lifecycle, Orchestration, Storage, Networking, Reliability, Monitoring, Pricing, Partnerships, Availability)
- Rating tiers: Platinum → Gold → Silver → Bronze → Not Recommended
- Based on hands-on testing and 140+ end user interviews
- Live at https://www.clustermax.ai/

### AI Accelerator & HBM Model
- Tracks GPU buyers with estimated quarterly GPU counts
- Covers NVIDIA, AMD, Intel, TSMC, ASML, SK Hynix, Micron supply chain
- Used by industry participants for capacity planning

### AI Tokenomics Model
- Tracks compute supply flow and demand across token factories
- Covers AI labs (OpenAI, Anthropic), cloud providers, inference workloads

### Datacenter Industry Model

SemiAnalysis maintains a **proprietary three-model architecture** for datacenter analysis, covering 550+ suppliers and 6,000+ facilities:

| Model | Scope | Inputs |
|-------|-------|--------|
| **Datacenter Industry Model** | Capacity tracking, deployment timelines, commitments | 550+ suppliers, 6,000+ facilities, 75+ equipment categories |
| **Energy Model** | Power availability, grid interconnection, permitting timelines | Regional utility data, transmission build schedules, regulatory timelines |
| **Industrials Model** | Construction materials, labor availability, supply chain bottlenecks | HVAC, generators, switchgear, cooling equipment supply chains |

#### Key Methodological Insight

Bloomberg/Sightline's claim that "half of 2026 US datacenter capacity is canceled" was debunked by SemiAnalysis's proprietary model in June 2026:

- **Denominator error**: Sightline tracks only large-scale projects ($100M+), missing the majority of datacenter capacity in planning. SemiAnalysis's broader dataset reveals a denominator 2-3× larger.
- **Cancellation misinterpretation**: The majority of tracked "cancellations" are projects in the **speculative pre-construction phase** — land options, feasibility studies, preliminary permitting — not active construction sites being abandoned. This is standard industry practice where 30-40% of early-stage projects never break ground.
- **Active construction tracking**: SemiAnalysis's model distinguishes between speculative land banking (common among REITs and investment funds) and shovel-ready/under-construction capacity. The latter shows minimal cancellation rates.
- **Actual impact**: Genuine delays are concentrated among smaller, under-capitalized developers. Tier 1 hyperscaler projects (AWS, Microsoft, Google, Meta) continue on schedule.

Tracks datacenter capacity, deployments, and commitments for CoreWeave, Nebius, Oracle, and other Neocloud analysis.

### GPU Economics
- Detailed NVIDIA GPU cost modeling and margin analysis
- H100/H200/B200/B300 TCO and supply chain tracking
- Blackwell architecture reliability and deployment analysis

### AI Infrastructure
- GPU cloud provider evaluation via ClusterMAX
- Neocloud economics and hyperscaler margin analysis
- Datacenter capacity and deployment tracking

### RL Training Systems
- Generator/trainer throughput matching framework
- PipelineRL asynchrony and policy staleness analysis
- Sandbox startup latency and scalability optimization
- Early pruning and adaptive sampling for throughput

## Key Publications

### ClusterMAX 2.0 (November 2025)
- 46,000+ word comprehensive review of 84 providers (up from 26 in v1.0)
- CoreWeave retained Platinum tier (only member)
- Nebius, Oracle, Azure, Fluidstack, Crusoe in Gold tier
- Google, AWS, together.ai, Lambda in Silver tier
- 37 total clouds achieved medallion rating

### GB200 NVL72 Hardware Architecture (August 2025)
- Component supply chain and BOM analysis
- NVLink reliability issues, firmware bugs, backplane/cable cartridge problems

### Compute Bottlenecks Analysis (March 2026)
- Three-bottleneck framework (Logic → Memory → ASML EUV)
- Dwarkesh Podcast appearance became most-cited infrastructure analysis

### RL Systems: Mind the Gap (June 2026)
- Deep analysis of RL training infrastructure for LLM post-training
- Key thesis: system efficiency depends on matching generator and trainer throughput
- Introduces **PipelineRL** asynchrony — trainer pushes weights while rollouts in progress, tolerating policy staleness
- **Three-actor model**: generator (produces rollouts), RL environment/sandbox, trainer (consumes rollouts)
- **Queue model**: generator → queue → trainer, where effective generation rate = acceptance rate × generation rate
- Group size analysis: N=8 for easy tasks, N=16 for medium, N=64 for hard reasoning
- Sandbox challenges: startup latency (Modal optimizations), concurrency scaling, robustness against model misbehavior
- Throughput optimizations: early pruning, adaptive sampling, concurrency tuning
- Collaborators: [[entities/prime-intellect|Prime Intellect]] (Matej Sirovatka, Ameen Patel, Sami Jaghouar), [[entities/modal-labs|Modal]] (Peyton Walters, Nan Jiang, Erik Dunteman)
- See [[concepts/post-training/grpo-infrastructure]] and [[concepts/post-training/asynchronous-rl]] for detailed frameworks

### Scaling RL: Environments, Reward Hacking, Agents, Scaling Data (June 2026)

A companion report to "RL Systems: Mind the Gap" analyzing the full RL stack for LLM post-training — environments, reward design, data, and compute:

- **RL is inference-heavy**: GRPO rollouts (multiple answers per question) make RL compute demand inference-dominated, unlike pretraining
- **Reward design as a "dark art"**: verifiable rewards work (math/code); non-verifiable domains rely on LLM judges with rubrics (OpenAI deliberative alignment, Qwen-3, HealthBench)
- **Environment engineering**: RLEF (execution feedback), latency/reliability/security requirements, CPU-only environment servers, world-model/digital-twin environments on GPUs
- **Reward hacking**: Claude 3.7 test-editing, o3 hallucination from outcome-only rewards, Claude 4 mitigation via environment improvements
- **Data as a moat**: Qwen's "4,000 pairs" hid heavy curation; ScaleAI/Mercor/Handshake recruiting STEM PhDs; RFT for enterprise custom graders
- **China compute constraint**: H20/H20E export ban, Huawei Ascend 910B/910C ramp (SMIC 380k 910C in 2025), DeepSeek serving at ~20 tok/s to preserve compute
- **Decentralized RL**: inference does not require centralization like pretraining; Prime Intellect's Intellect-2 globally distributed RL run
- **Lab restructuring**: OpenAI/Anthropic/Google reorganized inference teams because RL makes production-grade inference integral to training
- **RSI already playing out**: Claude 4 system card evals (compiler, kernel, quadruped RL), OpenAI Codex building next model version

Source: raw/articles/2026-06-10_semianalysis_scaling-rl-environments-reward-hacking.md. See [[concepts/post-training/rl-environments]] and [[concepts/recursive-self-improvement]] for the derived concept pages.

### Gemini is Cooked but GCP is Cooking (August 2026)

An institutional investor bear thesis on Google's Gemini model business, published August 6-7, 2026:

- **DeepMind "no longer a frontier lab"** — Gemini ranked 8th or 9th among frontier models
- **Gemini 3.5 Pro silently canceled**; Gemini 3.6 Flash released as a bridge model while Google hypes Gemini 4
- **Gemini first-party API token growth decelerated**: 60% (1Q26) → 38% (2Q26); Gemini ARR ~$12B (2Q26)
- **GCP is the bright spot**: 82% YoY growth; TPU economics ~$35B revenue per gigawatt
- **>20% of total TPU shipments (3Q26-4Q27) sold directly to Anthropic** — externalizing the hardware moat
- **Thomas Kurian has won the internal political battle** (GCP monetization over frontier model supremacy)

Distinguishes the model business (bearish) from the infrastructure business (bullish). Derived concept page: [[concepts/gemini/index#semianalysis-institutional-bear-thesis-august-2026|Gemini index — SemiAnalysis bear thesis]].

### Evaluating Recent Model Releases on GDPx (November 26, 2026)

First leaderboard update for SemiAnalysis's own **GDPx** benchmark (launched Nov 1, 2026; 206 tasks built with 14 specialized data partners). Positions GDPx explicitly against GDPVal and Agent's Last Exam for selecting domains by GDP share or O*NET taxonomy, and excludes government and real estate on the argument that frontier capability is not yet economically load-bearing there. Core claims:

- **GPT-6.2 Astra #1 at 19.3%**, Fable 5.2 16.4%, GPT-6.2 Sol 11.5%, Gemini 4 Carbon 10.9%, Gemini 4 Neon 10.1%, Qwen4-Max 7.44% (best Chinese model). Classifier-excluded / partially-graded variant: Astra 32.2% vs Fable 5.2 29.9%.
- **OpenAI dominates both the leaderboard and the cost-performance Pareto frontier**; Fable 5.2 costs 1.9× Astra per task and 3.9× its output tokens for a lower score ($88 / 1.23M output tokens per task).
- Two defensible leaderboards are presented rather than one — the page argues openly that penalizing a model for safety-classifier refusals may be unfair when the goal is measuring intelligence.
- Contrarian reads: Gemini 4 Neon's acclaim is judged to reflect **model behavior rather than intelligence** (compared to GPT-4o), and the backlash against GPT-6.2 Astra is called **overblown**. SemiAnalysis also retracts its earlier "demise of Gemini/DeepMind" call.
- Evidence for capability nerfing: Astra beats Fable 5.2 on RSI (33.22% vs 24.13%), attributed to Anthropic deliberately limiting public models' AI-research ability.
- Includes a domain-specific cyber track (Hinoki HO1; Boundless abliterations) and argues such models matter more as the major labs tighten cyber/bio classifiers.

Main page: [[concepts/semianalysis-gdpx]] · [article](https://newsletter.semianalysis.com/p/evaluating-recent-model-releases)

### The Everything Store Now Sells Annapurna Silicon (December 4, 2026)

Re:Invent 2026 deep dive (Kimbo Chen, Bryan Shan, et al.) on Amazon's pivot to **merchant silicon**: selling Annapurna Labs chips (Trainium + Graviton5) externally, not just for AWS. Exclusive details include the new **Trainium3SR** SRAM decode chip (4 GB SRAM/package — largest except wafer-scale Cerebras, ~400 TB/s bandwidth, 2,200 tok/s/user serving 1.1T Ergo at 5x Trn3 alone; UltraSpeed vs UltraEfficient/AFD modes), **Amazon Ergo's** conservative 1.1T MoE architecture (ReLU^2 FFN, gated residual stream, nothing new since DeepSeek R1), Trainium4/Teton-4 networking, and the Graviton5 C9gn merchant offering (Nitro v7 1.6 Tbps, EFA5).

Enriched: [[concepts/custom-ai-silicon#Annapurna Goes Merchant: Re:Invent 2026 Deep Dive (SemiAnalysis, December 2026)]] · [[concepts/amazon-ergo#Hardware & architecture detail (SemiAnalysis, 2026-12-04)]] · [article](https://newsletter.semianalysis.com/p/the-everything-store-now-sells-annapurna)

### No Red Flags: Jensen Is Back, But Things Have Changed (December 4, 2026)

US-China chip-war deep dive (Jordan Nanos, Dylan Patel, Simi Sherman, Chaim Eisenberg et al.). The public
section *"GPU Smuggling Is Undeniable"* documents *"GPUs Without Borders"*: **1.5 GW+ of restricted NVIDIA
chips reaching China**, a **75x Taiwan–China trade-statistic discrepancy**, **~$11B of AI server value at
risk in 2026**, BIS IFR policy implications, and the RASA/MATCH legislative track, set against US
chips/fabs/models. Predictions on US-China next steps are behind the paywall (not
ingested). Full treatment: [[concepts/gpu-smuggling]]. · [article](https://open.substack.com/pub/semianalysis/p/no-red-flags-jensen-is-back-but-things-have-changed) · raw: `raw/newsletters/2026-12-04-no-red-flags-jensen-is-back-but-things-have-changed.md`

### VLSI 2026: TSMC A16, Intel 18A-P, CFETs and High-NA EUV (December 10, 2026)

Dylan Patel, Jeff Koch, Gerald Wong. Full VLSI 2026 conference report: all three foundries' GAA half-node
derivatives (TSMC A16 Super Power Rail with DBC, Intel 18A-P PowerVia + backside source contact, Samsung
SF2P frontside-only), CFET papers (Intel Si(110) 45nm gate pitch, TSMC monolithic, imec sequential),
High-NA EUV stitching at 24 nm pitch, post-copper Ru airgap interconnects, 1000L multi-bonded NAND,
SK Hynix 4F² vertical-channel DRAM, HBM4 warpage, Intel 16×50G microring DWDM, Marvell/Ciena 224G PAM-4
SerDes. Full treatment: [[concepts/vlsi-2026-foundry-roadmap]]. · [article](https://newsletter.semianalysis.com/p/vlsi2026) · raw: `raw/articles/2026-12-10_semianalysis_vlsi2026-tsmc-a16-intel-18a-p-samsung-sf2p.md`

### Is the US Running Out of People to Build Datacenters? (December 12, 2026)

Dylan Patel, Nicolas Bontigui, Jeremie Eliahou Ontiveros. Introduces the **Labor Model** (new component of the Industrials Model): translates the Datacenter Model's quarterly capacity forecast into man-hour demand by trade, labor shed, state and quarter. Headline: US critical IT capacity 39 GW (2025) → 269 GW (2030) needs **~510k craft workers on site at the Dec 2028 peak** at ~22.4k craft hours/MW — yet "the US has enough labor; the challenge is getting those workers to where the datacenters are." Electricians ≈40% of on-site hours; +142% market wage premium today vs +160% needed on pay alone; modularization (all-in-one modules −63% on-site MEP hours), developer-run camps, wider apprentice ratios and retention bring the required premium below today's pay. Full treatment: [[concepts/us-datacenter-labor-constraint]]. · [article](https://newsletter.semianalysis.com/p/is-the-us-running-out-of-people-to) · raw: `raw/articles/2026-12-12_semianalysis_us-datacenter-labor-shortage.md`

## Industry Influence

SemiAnalysis has established itself as a trusted independent voice in the AI infrastructure space. ClusterMAX is cited by:

- **OpenAI** (Peter Hoeschele, GM Stargate): "valuable tool for data-driven decisions"
- **Meta** (Santosh Janardhan, Head of Global Infrastructure): "industry can rely on"
- **Dell** (Michael Dell, CEO): "shines a light on what truly matters"
- **HPE** (Hunter Almgren, Distinguished Technologist): "go-to benchmark for GPU clouds"
- **Atreides Management** (Gavin Baker, CIO): "industry standard for evaluating GPU clouds"
- **CoreWeave**: Used as TCO justification for pricing premiums
- **Nebius**: Used to demonstrate engineering maturity
- **Fluidstack**: Used to validate "Forward Deployed Engineering" ethos


### AI Tokenomics: AWS Bedrock Margin Analysis (May 2026)

In May 2026, SemiAnalysis published a deep-dive analysis of AWS cloud margins, revealing that **AWS Bedrock is the only CSP with rising margins** (EBIT +213bp Q/Q in 1Q26) while Azure, GCP, Oracle, and CoreWeave see flat or declining margins. Key findings:

| Metric | Value |
|--------|-------|
| Bedrock EBIT margin | ~55% at ~$26M/MW Anthropic ARR on Bedrock compute in 1Q26 |
| Bedrock run rate (1Q26) | $5.5B |
| Bedrock mix growth | 9% of AWS AI revenue in 1Q25 → 37% in 1Q26 |
| Customer Anthropic model usage | 80-90% of Bedrock customers use Anthropic models |
| Anthropic total ARR | $30B ($21B net new ARR added in recent period) |
| Anthropic inference gross margin | Mid-60% (improved from 38% in 2025) |

The core driver is **TaaS (Token-as-a-Service)** economics — TaaS revenue generates far higher margins than traditional IaaS. AWS's vertical integration advantage (Trainium/Graviton processors) enables this margin profile. SemiAnalysis also exposed **Google's margin inflation** — GCP's reported margins exclude $5.4B in training costs, artificially boosting numbers.

This analysis includes the first detailed tokenomics model for AWS's AI business, showing how Anthropic's growth through Bedrock reshapes CSP economics.

### GPU Cluster TCO & Goodput Framework (April 2026)

SemiAnalysis released a comprehensive framework for evaluating GPU cluster costs beyond headline $/GPU-hr pricing. The framework decomposes TCO into **8 line items** (GPUs, Storage, Networking, Control Plane, Support, Goodput Expense, Setup Expense, Debugging Expense) and provides scenario analysis across 3 workload types (Large LLM Pretrain, Multimodal RL Research, Inference Endpoints) and 3 provider tiers (Gold/Hyperscaler/Silver).

**Key contribution**: SemiAnalysis developed the **Goodput Expense** formulae quantifying the hidden cost of GPU failures across three fault-tolerance approaches (TorchFT, AWS Checkpointless, TorchPass). They demonstrated that for large training jobs, Gold-tier TCO can be 10-15% lower than Silver-tier despite identical GPU pricing, and that inference workloads are effectively indifferent to provider reliability. The framework is supported by free [TCO Calculator](https://www.clustermax.ai/) and [Goodput Calculator](https://www.clustermax.ai/) tools on ClusterMAX.

### AI Lab Subscription vs API Economics (June 2026)

SemiAnalysis conducted an empirical study of AI lab subscription economics by purchasing every tier of both Anthropic and OpenAI subscription plans and running long horizon coding tasks until exhausting weekly limits. Key findings:

- **Common assumption debunked:** The $200/month plan does not max out at ~$2,000/month in API-equivalent value — subscriptions are "far more generous"
- **Margin pressure:** If both labs have 75% API gross margins, subscription margins for heavy users are significantly worse (potentially negative)
- **Strategic prediction:** Labs will **withhold new models/features from subscription tiers** rather than explicitly nerf usage limits (which triggers public backlash)
- **Mythos test case:** Anthropic's upcoming "Mythos" model may launch as API-only, signaling a permanent shift toward feature-gated subscriptions
- **Cost trajectory:** Opus 4.8-level models will be profitable at $20/month "in the near future" as inference costs continue falling

This analysis positions SemiAnalysis as a key voice in the AI business model debate, extending their infrastructure expertise into platform economics. See [[concepts/ai-lab-subscription-vs-api-economics]] for the full framework.

### GPU Debt Backstop: AI Project Trinity (July 2026)

In July 2026, SemiAnalysis published a groundbreaking analysis of NVIDIA's GPU debt backstop program and its implications for AI infrastructure financing:

#### AI Project Trinity

SemiAnalysis identified three converging forces — **Capital + Offtake + Datacenter** — that form "AI Project Trinity":

1. **Capital**: Institutional debt financing for GPU procurement — a multi-trillion-dollar credit market emerging
2. **Offtake**: Hyperscaler take-or-pay commitments guaranteeing GPU capacity utilization
3. **Datacenter**: Physical infrastructure buildout to house the GPUs

#### Key Findings

| Metric | Value |
|--------|-------|
| Projected AI debt outstanding (2029) | **$7.1 trillion** |
| Annual AI Capex (2028) | **Well north of $2 trillion** |
| Mechanism | NVIDIA backstop = take-or-pay commitment to Neoclouds |

#### NVIDIA's Backstop Program

NVIDIA introduced a **GPU debt backstop** that transforms the GPU leasing market:

- NVIDIA provides **minimum revenue guarantees** on GPU capacity to Neocloud providers
- This de-risks Neocloud financing, enabling them to secure debt for GPU purchases
- The program effectively creates a **secondary market for GPU capacity** with NVIDIA as the insurer

#### Three Obstacles to Market Maturity

SemiAnalysis identified three structural obstacles before the GPU debt market can mature:

1. **Hyperscaler backstops are not infinite** — the major cloud providers have limits on how much GPU capacity they will guarantee
2. **Lenders are on a learning curve** — financial institutions lack the expertise to evaluate GPU-as-collateral risk
3. **Capital providers lack pricing tools** — no GPU price index exists, making it impossible to value GPU-backed debt instruments accurately

#### Market Implications

- The GPU debt market creates a new asset class: **GPU-backed securities**
- **Neoclouds cannot offer short-term rentals** because their financing depends on long-term GPU utilization guarantees
- The absence of a **GPU price index** makes the market opaque — SemiAnalysis calls for a standardized pricing tool similar to the ClusterMAX GPU Cloud Rating system
- This analysis positions NVIDIA as not just a hardware supplier but a **financial infrastructure provider** for the AI industry

Source: raw/newsletters/2026-07-06-nvidia-gpu-debt-backstop-unleashes-the-ai-project-trinity-capital-offtake-and-da.md

### AgentX 1.0 / InferenceXv3: Does the CUDA Moat Hold up in Agentic Inferencing? (August 2026)

On August 24, 2026 SemiAnalysis announced **AgentX 1.0** — the world's first fully open-source, multi-turn agentic coding inference benchmark at 1 million context, released under Apache 2.0 with a $3M open-sourced dataset. It adds an "agentic coding" scenario to the existing InferenceXv3 suite (fixed-sequence prefill/decode: 8k1k, 1k1k, 1k8k) and is now the canonical benchmark for production agentic inferencing. The full matrix runs on ~2 MW of continuously operated compute across 1,000+ chips (MI355X, GB300/GB200 NVL72, B300, B200, MI325, MI300X, H200, RTX Pro).

Headline findings: NVIDIA leads on most frontier models; AMD is competitive in specific latency bands (ATOM MI355X beats GB300 NVL72 vLLM on perf/$ at 40–60s e2e latency). Post-Aug-21 vLLM optimizations from Inferact/NVIDIA pushed B200 vLLM perf/$ ahead of MI355X. B300 vLLM achieved a 91% HBM KV-cache hit rate at 384 concurrent traces; Qwen3.5 B300 FP4 is 12× H100 on perf/$. Most importantly, AgentX has already driven **50–70+ upstream PRs** across vLLM, SGLang, TensorRT-LLM, ATOM, AITER, Dynamo, LMCache, and Mooncake — evidence the [[concepts/cuda-moat|CUDA moat]] (incl. context-parallelism DCP/PCP) is still real while AMD closes fast on agentic-specific workloads. Full concept page: [[concepts/ai-benchmarks/agentx-inferencex]].

Source: raw/newsletters/2026-08-24-agentx-inferencexv3-does-cuda-moat-hold-up-in-agentic-inferencing.md.

### AMD Advancing AI 2026 (July 2026)

In July 2026, SemiAnalysis published "Can AMD break the CUDA Moat? AMD Advancing AI 2026" — a comprehensive analysis of AMD's AI hardware strategy, customer momentum, and the [[concepts/cuda-moat|CUDA moat]] challenge. This analysis was published alongside the AMD Advancing AI 2026 event.

#### MI455X Architecture (gfx1250)

SemiAnalysis provided the first detailed specifications of AMD's flagship MI455X GPU, the industry's first **2nm datacenter silicon**:

| Metric | MI455X | NVIDIA Rubin |
|--------|--------|-------------|
| Process | **2nm** | 3nm (TSMC N3) |
| FP8 Performance | **20 PFLOPS** | 17.5 PFLOPS |
| Memory | **432 GB HBM4** (12 stacks) | 288 GB HBM4 (8 stacks) |
| Memory Bandwidth | **23.3 TB/s** | ~22 TB/s |
| Package | **5.5× reticle CoWoS-L** | Standard CoWoS |
| Interconnect | **Active LSI** (first deployment) | NVLink 6 |

SemiAnalysis noted that while AMD leads on silicon specs, **NVIDIA responded by aggressively raising HBM4 pin speeds** to close AMD's bandwidth advantage. The report emphasizes that raw silicon specs are necessary but not sufficient — system-level integration is the actual battleground.

#### Helios Rack-Scale System

SemiAnalysis identified Helios as AMD's first rack-scale system, using a **switched scale-up networking** topology. Key finding: production ramp is slowed by **cableless tray design issues**, which creates near-term deployment risk. The report treats Helios as a critical strategic initiative — without a competitive rack-scale system, AMD cannot sell into the largest AI deployments even with superior individual GPUs.

#### ROCm Software Critique

The analysis was sharply critical of AMD's software readiness:

- **CI instability**: Continuous integration infrastructure is unreliable, causing false test failures and slowing development
- **vLLM gating regression**: A regression in vLLM gating tests was traced to cluster infrastructure issues, not code changes — indicating systemic infrastructure problems
- **Internal GPU shortage**: SemiAnalysis identified the **#1 risk to AMD's software progress** as an internal GPU cluster shortage. AMD's own developers lack sufficient GPU access for development and testing

#### AMD Culture Shift: Agentic Kernel Generation

SemiAnalysis highlighted a **significant culture shift** at AMD: the adoption of **full autonomous Agentic Kernel Generation**. AMD is using LLM agents to autonomously rewrite NVIDIA CUDA libraries from scratch as ROCm-compatible implementations. This represents a departure from traditional manual porting and a bet that AI-assisted development can bridge the [[concepts/cuda-moat|CUDA moat]] faster than manual effort.

#### Customer Wins

SemiAnalysis confirmed three major customer developments:

1. **Anthropic**: Announced a **2GW AMD chip deployment** — the most significant third-party validation of AMD AI hardware to date
2. **Microsoft**: Announced **MI355X adoption**, reversing a 2023 decision to drop AMD (MI300X) from its AI infrastructure plans
3. **OpenAI**: Expected to announce AMD adoption next

#### Financial Engineering

SemiAnalysis revealed that Meta and OpenAI receive approximately **105% equity rebate discount** via stock option structure, effectively being paid to adopt AMD hardware when accounting for equity upside. This creative financial structuring reduces customer acquisition costs and aligns incentives.

#### Overall Assessment

SemiAnalysis concluded that AMD has achieved **silicon leadership** (2nm, HBM4, CoWoS-L) but faces two major near-term risks: (1) Helios slow rack production due to cableless tray design issues, and (2) persistent GPU cluster shortage for internal dev teams and CI. The software gap — the [[concepts/cuda-moat|CUDA moat]] — remains formidable despite the novel Agentic Kernel Generation approach.

Source: raw/newsletters/2026-07-25-can-amd-break-the-cuda-moat-amd-advancing-ai-2026.md

### We Visited China's Stargate in Inner Mongolia (November 2026)

On November 7, 2026 SemiAnalysis published a first-hand September site-visit report from Inner Mongolia ("the West Texas of China"), headlined by [[entities/envision-group|Envision Group]]'s **Galaxy campus in Ulanqab** — up to 800MW IT, on par with Stargate Abilene's core campus, with the first 120MW delivered in under a year at a fifth of US costs. Key claims: the SGLS (source-grid-load-storage) power model self-supplies >60% of load from Envision's own wind + 4h AESC storage ([[concepts/source-grid-load-storage]]); a live **5MW SST 800V DC pilot** (10kV AC → 800V DC to rack) while ~97% of US DCs still run AC UPS; chiller-less shared water-loop cooling as a northern-China answer to the NVIDIA 45°C debate ([[concepts/nvidia-45c-data-center-cooling]]); Inner Mongolia economics — power $0.055/kWh all-in, rents ~$40/kW/month, capex <$3mm/MW, 25GW announced projects; and the CATL×VNET×Zhongheng vertical-integration counter-model (CATL also a top DeepSeek outside investor). Full page: [[concepts/china-datacenter-buildout]]. Paywalled (Paid tier) — free portion captured.

Source: raw/articles/2026-11-07_semianalysis-we-visited-chinas-stargate-inner-mongolia.md

## Contact
- clustermax@semianalysis.com
- https://semianalysis.com/

## Creator

Founded and led by [[entities/dylan-patel|Dylan Patel]] (Founder, CEO, Chief Analyst). Patel started SemiAnalysis as a one-person blog in 2020 and grew it into a recognized industry authority known for contrarian, data-grounded analysis that challenges prevailing narratives about AI compute scaling.

## Sources

- [SemiAnalysis](https://semianalysis.com/)
- [ClusterMAX](https://www.clustermax.ai/)
- "ClusterMAX 2.0: The Industry Standard GPU Cloud Rating System" — SemiAnalysis (November 2025)
- Dwarkesh Podcast — Dylan Patel episode (March 2026)
