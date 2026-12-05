---
title: NVIDIA
created: 2026-04-26
updated: 2026-12-05
type: entity
tags: [company, platform]
sources:
  - raw/articles/2026-05-20_nvidia-nemotron-labs-diffusion.md
  - raw/articles/2026-01-05_nvidia_vera-rubin-platform.md
  - https://www.tomshardware.com/tech-industry/artificial-intelligence/jensen-says-nvidia-now-has-zero-percent-market-share-in-china
  - raw/articles/2026-05-20_nvidia-nemotron-labs-diffusion.md
  - raw/articles/substack.com--redirect-fc937db9-1f9f-4d17-8d14-568f58e27526--f7737c4f.md
  - raw/articles/steveblank.com--2026-11-15-whats-next-for-nvidia--a8d1ffab.md
  - https://github.com/nvidia/skillspector
  - raw/newsletters/2026-07-28-opus-5-fable-5.md
  - raw/newsletters/2026-08-05-ainews-megakernels-are-so-dead-and-so-back.md
  - raw/articles/2026-08-17_jensenhuang_securing-infrastructure-intelligence.md
  - raw/articles/nvidianews.nvidia.com--news-nvidia-announces-ceo-transition--d22abd9c.md
---

# NVIDIA Corporation

NVIDIA is a semiconductor and AI infrastructure company. In the context of this wiki, NVIDIA is significant for:

### Nemotron-Labs-Diffusion: Tri-Mode Language Model (May 2026)

NVIDIA released Nemotron-Labs-Diffusion, a language model family (3B, 8B, 14B) that unifies **autoregressive (AR) decoding, diffusion-based parallel decoding, and self-speculation decoding** in a single set of weights. The same model switches modes at inference time by changing the attention pattern.

- **Training**: Joint AR-diffusion objective on top of pretrained Ministral3 models, 256 H100 GPUs. Stage 1 (1T tokens pure AR) → Stage 2 (300B tokens joint objective)
- **Three decoding modes**:
  1. **AR Decoding**: Standard causal left-to-right, best for high-concurrency cloud serving
  2. **Diffusion Decoding**: Parallel denoising within fixed-length blocks (32 tokens), bidirectional attention inside block
  3. **Self-Speculation**: Diffusion pathway drafts k candidates → AR verifies longest contiguous prefix. 5.99× TPF (8B linear) and 6.38× TPF (quadratic)
- **Performance**: NLD-8B Self-Spec achieves 62.81% avg accuracy at 5.99× tokens/forward vs Qwen3-8B's 62.75% at 1× TPF
- **License**: NVIDIA Nemotron Open Model License
- **Availability**: Hugging Face `nvidia/Nemotron-Labs-Diffusion-{size}` (3B, 8B, 14B Base/Instruct/Vision-Language variants)

This complements [[concepts/nvidia-vera-rubin]] by demonstrating NVIDIA's focus on novel inference-time architectures alongside system-level integration.

### Alpamayo 2 Super: AV Reasoning Model (Aug 2026)

> *Source: [[raw/newsletters/2026-08-05-ainews-megakernels-are-so-dead-and-so-back.md|AINews — Aug 5 2026]]*

**Jensen Huang introduced Alpamayo 2 Super**, a **frontier open reasoning model for autonomous-vehicle (AV) reasoning**, released for **commercial use under OpenMDW-1.1**. Notable signal: a major vendor explicitly framing open models as a **safety/security enabler** for robotics and AV deployment (the `entities/anyscale.md` page references Alpamayo-1.5; 2 Super is the Aug 2026 follow-up). Triage-rated reference enrichment.

## Key Products & Initiatives

### Vera Rubin Platform (2026)
- Rack-scale AI supercomputer: **6 new chips** (GPU, CPU, switch, NIC, DPU, fabric) in one unified system
- **Extreme co-design**: GPUs, CPUs, networking, security, software, power, cooling architected as one system
- Core thesis: the **data center is the unit of compute** — bottlenecks have shifted from FLOPS to bandwidth, interconnect, and system integration
- **Vera CPU**: 88 custom Olympus cores, 1.2 TB/s memory bandwidth, Spatial Multithreading
- **Rubin GPU**: 336B transistors, 288GB HBM4, 22 TB/s bandwidth, 50 PFLOPS NVFP4 inference
- **NVLink 6**: 3.6 TB/s GPU-to-GPU, full all-to-all topology across 72 GPUs
- **BlueField-4 DPU**: 64-core Grace CPU offloads infrastructure (networking, storage, security)
- **ICMS** (Inference Context Memory Storage): Pod-level flash tier for KV-cache → 5× tokens/sec improvement
- **DGX SuperPOD**: 8× NVL72 racks as validated AI factory deployment unit
- Training: 10T MoE model with **¼ the GPUs** vs Blackwell; Inference: **10× lower cost per token**
- See: [[concepts/nvidia-vera-rubin]]

### NVIDIA Dynamo
- Inference architecture designed for agentic coding workloads
- Three-plane architecture: Request, Control, Storage & Events
- Key components: Planner, Router, [[concepts/kv-aware-routing]], KVBM, NIXL
- Addresses KV recomputation waste and memory pressure in agentic contexts

### GPU Hardware
- Foundation for local AI inference and training
- Connects to [[concepts/inference-hardware]] and [[concepts/dgx-spark-local-llm-server]]
- **NPCF Linux gap (Nov 2026)**: RTX Spark laptops throttle to ~780 MHz on native Linux because the Windows-only Nvidia Platform Controllers and Framework holds the encrypted power table — the open kernel driver alone is not the full stack. See [[concepts/nvidia-platform-controllers-and-framework]].

## Recent Activity (April—May 2026)
- Published Dynamo architecture documentation for agentic inference
- Tweet about agentic coding bottlenecks received 454 bookmarks
- **Nemotron 3 Nano Omni** — Released April 2026. 30B parameters, 256K context length. Open multimodal model with leading accuracy and highest efficiency in the Nemotron family. Tweet received 471 bookmarks, 1149 likes, 393K impressions.
- **China market share drops to 0%** — Jensen Huang confirms at Citadel Securities event (May 2026). From 95% to 0% share of China's AI accelerator market. Citing US export policy as "already largely backfired." $4.5B in charges in Q1 FY2026. 10-K filing warns of "material and adverse impact" from effective foreclosure from China. Huawei Ascend, Cambricon, Moore Threads filling the gap.


### Q1 FY2027 Earnings: $81.6B Revenue, AI Infrastructure Era (May 2026)

NVIDIA reported Q1 FY2027 results with record AI infrastructure revenue:

| Metric | Value | Growth |
|--------|-------|--------|
| Revenue | **$81.6B** | +85% YoY, +20% sequential |
| Data Center Revenue | **$75.2B** | +92% YoY |
| Q2 Guidance | **~$91B** | ±2%, assumes zero China DC compute revenue |
| Share Repurchase Authorization | **$80B** added | — |

**Segment Restructuring**: NVIDIA reorganized reporting into:
- **Data Center — Hyperscale**: Large cloud providers
- **Data Center — ACIE** (AI Compute Infrastructure & Edge): Enterprise AI deployments
- **Edge Computing**: IoT, robotics, autonomous systems

**Jensen Huang**: *"The largest infrastructure expansion in human history."*

- **China exposure**: Revenue assumed to be $0 on the compute side due to export restrictions, though the 10-K filing warns of "material and adverse impact" from effective foreclosure from the Chinese market. [[concepts/nvidia-vera-rubin]] and [[entities/nvidia]] overall strategy now focuses on AI factory-scale deployments worldwide.

### Jensen Huang's First X Post — Open-Source AI Statement (July 2026)

On July 27-28, 2026, NVIDIA CEO Jensen Huang made his **first-ever post on X/Twitter** — a lengthy statement backing open-source AI. The post came in response to rumors that the Trump administration was considering banning US companies from using Chinese open-weight models. Huang's statement was subsequently endorsed/signed by OpenAI, Google, and other major AI companies.

This is significant because:
- It marks Huang's debut on X/Twitter, a platform he had never personally used before
- Positions NVIDIA as a champion of open-source AI, consistent with its Nemotron open model strategy
- Responds to the open-weight regulation debate (see [[concepts/open-weight-ai-regulation]])

## LPS Strategy — Land, Power, Shell (Aug 2026)

> *Source: [[raw/articles/2026-08-17_jensenhuang_securing-infrastructure-intelligence.md|Jensen Huang X Article — "Securing the Infrastructure of Intelligence" (Aug 17, 2026)]]*

Jensen Huang published a long X article introducing **LPS (Land, Power, Shell)** as "the next strategic resource" for AI factories — and announced that NVIDIA is now selectively securing LPS capacity itself, applying the same supply-chain discipline it uses for chips to the physical sites that host compute.

**PORTS-Pike Technology Campus (Portsmouth, Ohio)**:
- NVIDIA partnered with **SB Energy** (SoftBank affiliate) to secure LPS capacity at PORTS-Pike; **OpenAI will be the tenant**, building and operating a world-class AI factory on NVIDIA's full-stack DSX AI factory platform
- Initial deployment: **4.25 GW** of AI factory capacity; NVIDIA may extend the arrangement to the remaining **3.75 GW** of the site
- Each generation of deployed NVIDIA AI factory systems at the site could represent **~1.5M NVIDIA GPUs (~$150-200B in NVIDIA revenue)**; the 20-year-term site supports multiple upgrade cycles
- NVIDIA's support is limited to defined portions of lease and power payments plus a specified residual-value commitment (not the full site cost), phasing in as data centers reach service between 2028 and 2030

**Scale of the OpenAI opportunity**:
- OpenAI's existing and planned NVIDIA compute commitments: **~12 GW through 2030**, expandable to ~16 GW if the PORTS-Pike extension is exercised — roughly **$600B of NVIDIA compute opportunity**

**Strategic framing**:
- Most NVIDIA customers (CSPs, investment-grade enterprises) will continue to secure LPS themselves; the vast majority of LPS hosting NVIDIA compute stays customer-secured. NVIDIA targets only "exceptional sites" with visible, durable demand
- Huang addresses the circular-financing critique directly: "No. OpenAI will pay the lease." — positions the guarantee as supply-chain input securing, with CUDA making compute "versatile, fungible" and therefore rentable/financeable even if OpenAI departs
- Framing: frontier labs are constrained not by algorithms or demand but by compute availability; LPS is now a first-class NVIDIA competitive asset, and "NVIDIA is the full-stack AI infrastructure platform"

**Context**: This is the official confirmation of the NVIDIA–SB Energy OpenAI-backed data center deal that [[entities/ed-zitron]] had dissected in late July as "the final boss of circular financing" (Zitron's "The More You Buy, The More You Lose" analysis: WSJ-reported $250B financing guarantee for a 10GW SB Energy site, SB Cosmos spread widening 351→536bps, Lucent/Winstar parallel). Huang's post supplies the exact guarantee structure (4GW / 20-year / residual-value-limited, phased 2028-2030) that Zitron's version could only infer from the WSJ report.

## Nemotron Open Model Strategy

Led by [[entities/bryan-catanzaro|Bryan Catanzaro]] (VP Applied Deep Learning Research), NVIDIA's Nemotron effort represents a unique open model strategy:

### "AI as Infrastructure" Thesis
NVIDIA views AI as foundational infrastructure — like the internet — that should be openly developed so organizations across every sector can customize it for their specific needs.

### Two Jobs of Nemotron
1. **Systems R&D** — Understanding AI workloads to design better NVIDIA hardware (GPUs, interconnects, memory). The expensive experimentation justifies internal investment.
2. **Ecosystem Support** — Enabling broader AI ecosystem growth drives NVIDIA's business. "Whenever AI is able to grow in any sort of direction, that's an opportunity for us to grow our business."

### Organizational Scale
- **~500 full-time** technical staff on Nemotron technologies
- **~2,000 interested** contributors across NVIDIA
- Decentralized "volunteer" culture with "Pilot in Command" structure for 20 project areas

### Open Dataset Releases (2025)
NVIDIA releases pretraining datasets (CC-v2, CC-Math-v1, Code-v2, Specialized-v1) taking on legal risk that few other companies accept. They also release post-training recipes and NeMo Gym RLVR datasets.

### "Intelligence per Second" Philosophy
Catanzaro's prediction: models that optimize for compute acceleration (intelligence per unit time) will win because they train on more data, get more post-training cycles, and iterate faster during deployment.


### NeMo Agent Toolkit v1.7.0 (May 2026)

NVIDIA released **NeMo Agent Toolkit v1.7.0** with notable new features:

| Feature | Description |
|---------|-------------|
| **AI coding agent skills** | New coding agent capabilities integrated into the toolkit |
| **ATOF v0.1** | Agentic Trajectory Observability Format — aligned specification for agent trace data |
| **Arize AX OTLP exporter** | OpenTelemetry protocol exporter for Arize AI observability |
| **Token streaming** | Streaming support for ReAct Agent |
| **Exa Search API** | Internet search tool integration |
| **ATIF trajectory exporter** | Phoenix visualization support for agent trajectories |
| **Consent-gated telemetry** | Runtime telemetry for NAT CLI commands (privacy-first) |

**Breaking changes**: OpenAI dependency migration 1.x→2.x; removed optuna, chain, openinference from core; removed nvidia-nat-vanna package.

Source: raw/articles/2026-05-27_nemo-agent-toolkit-v1-7-0.md

### NVIDIA SkillSpector

NVIDIA released **SkillSpector**, an open-source tool for inspecting AI agent skills:
- Open-source tool for **inspecting, defining, validating, and testing** AI agent skill definitions
- Available at [https://github.com/nvidia/skillspector](https://github.com/nvidia/skillspector) (note: 'skillspector' in the GitHub repo name is intentional)
- Allows developers to define schemas, validate skill implementations, and test agent skill definitions against expected behavior

### RTX Spark (Windows PC AI Agent Platform)

NVIDIA and **Microsoft** announced **RTX Spark**, a Windows PC AI agent platform:
- Enables AI agents to run **locally on Windows PCs** with NVIDIA RTX acceleration
- Essentially a **Windows-based local agent runtime** for AI agents
- Brings local AI agent capabilities to the Windows ecosystem, leveraging RTX GPUs for inference

## CEO Transition (November 2026)

On **November 12, 2026**, the Board announced that **Jensen Huang resigned as President, CEO, and Board member, effective immediately**, ending 33 years at the helm. **CFO Colette Kress** was named **Interim CEO** (retaining her EVP/CFO role) while the Board searches for a permanent successor; **Harvey C. Jones** (ex-Synopsys CEO) became NVIDIA's **first-ever Chair of the Board**. Stock fell **−8% premarket → −13% at the open**. The day before, Huang had agreed to behind-closed-doors congressional testimony (Mast/Moolenaar/Crawford) by Thanksgiving after subpoena threats. Full coverage: [[events/nvidia-ceo-transition-2026]]; person page: [[entities/jensen-huang]].

Key open question for the AI industry: whether interim leadership still executes NVIDIA's committed **multi-billion-dollar backstop of Anthropic's IPO** ([[events/anthropic-ipo-roadshow-2026]]) and the circular-financing structures Huang personally underwrote ([[concepts/ai-infrastructure-circular-financing]]) — Gary Marcus calls him "the ringmaster of all the insane circular financing" and says "all that might collapse."

### External analysis: Steve Blank on the succession problem (Nov 15, 2026)

Two days after the resignation, [[entities/steve-blank|Steve Blank]] published
**"What's Next For Nvidia?"** — the sharpest external framing the wiki has of why
this transition is structurally different from an ordinary CEO change. His read:
Huang reinvented NVIDIA *three times* (CUDA 2006, deep learning 2012, integrated
datacenter racks via Mellanox 2020), and those were business-model transitions, not
product transitions — so the risk is not a bad quarter, it is the loss of the only
person who could make that class of bet.

Blank's NVIDIA-specific hazards:

- **No successor, no chair, no plan**: Huang anointed no one and left the board the
  same day he left the job; NVIDIA now has a board "in crisis" led by its
  **first-ever Chair** — and boards in crisis reach for stability, which "gets you
  an execution CEO by a different road." His screening test: ask candidates what
  they have *built under uncertainty*.
- **The org chart cannot survive him**: ~60 direct reports, no one-on-ones, no
  long-term plans. "No one else can run a company with 60 direct reports," so the
  first act of any successor is adding management layers — the trigger for the
  creative death spiral (creatives leave, executors replace them, the mission
  becomes "just another job").
- **The brand and the diplomat are the same person**: beyond being the external
  face, Huang was the internal decision touchstone and personally set NVIDIA's
  foreign policy in Washington, Beijing and Taipei. "No Nvidia operating VP has done
  that job," and the successor inherits congressional investigators asking how many
  restricted chips reached China.
- **Customers are competitors, and the hedge is the first cut**: Google, Amazon,
  Microsoft, Meta, OpenAI and Tesla are all building their own silicon. Huang's
  countermeasures were annual new generations, the CUDA moat, and **~$50B invested
  in the AI labs that run on NVIDIA** — "it's likely these are the bets an execution
  CEO trims first."
- **The uncomfortable comparison**: Microsoft under Ballmer tripled revenue while
  missing search, mobile, media and cloud; Apple under Cook grew revenue and market
  cap enormously yet "missed badly on AI." Both were world-class stewards of a
  handed-down business model. Blank's summary of the next 2–3 years: the order book
  and CUDA make NVIDIA look fine **regardless of who is CEO**, which is exactly the
  window in which the wrong kind of CEO is hardest to detect. "Execution pays your
  salary, innovation pays your pension."

Raw: [[raw/articles/steveblank.com--2026-11-15-whats-next-for-nvidia--a8d1ffab.md]]

## Small robot-navigation model on Jetson Thor (Dec 2026)

NVIDIA published a blog (surfaced by the Superintel digest, Dec 4) on a **small model that teaches robots
to find their way**, deployed on **Jetson Thor** edge modules, with **Caterpillar** cited for
construction-site adaptation. Physical-ai/edge footprint beyond the datacenter lineup; body not ingested
(company blog, sitemap-monitor's beat). Raw: `raw/newsletters/2026-12-04-china-strikes-back-with-minimax-m4-and-qwen4.md`.

## Related

- [[entities/bryan-catanzaro]] — VP Applied Deep Learning Research, leads Nemotron open model effort
- [[entities/nvidia-nemotron-3-nano-omni]] — Nemotron 3 Nano Omni multimodal model
- [[entities/nvidia-nemotron-labs-diffusion]] — Nemotron-Labs-Diffusion tri-mode language model
- [[entities/nemotron-cascade-2]] — Nemotron Cascade 2 model
- [[concepts/nvidia-vera-rubin]]
- [[concepts/nvidia-dynamo]]
- [[concepts/kv-aware-routing]]
- [[concepts/inference]]
- [[concepts/inference-hardware]]
- [[concepts/dgx-spark-local-llm-server]]
