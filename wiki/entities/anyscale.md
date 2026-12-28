---
title: "Anyscale"
created: 2026-07-19
updated: 2026-12-28
type: entity
tags:
  - company
  - infrastructure
  - architecture
  - ray
  - nscale
  - physical-ai
sources:
  - raw/articles/anyscale.com--blog-building-highly-available-and-scalable-online-applicati--7faef8c2.md
  - raw/articles/anyscale.com--blog-online-resource-allocation-with-ray-at-ant-group--487de159.md
  - raw/articles/anyscale.com--blog-anyscale-signs-definitive-agreement-to-join-nscale--b919a211.md
  - raw/articles/anyscale.com--blog-introducing-the-anyscale-physical-ai-skill--46582823.md
  - raw/articles/anyscale-com-blog-migrating-claude-code-traffic--c5507b61.md
  - raw/articles/anyscale-com-blog-building-a-multi-cloud-full-stack-ai-platf--85c5ccd7.md
  - raw/articles/anyscale.com--blog-machine-learning-for-developers--0229e13a.md
  - raw/articles/anyscale.com--blog-end-to-end-llm-workflows-guide--80bcda55.md
related:
  - concepts/ray
  - entities/ant-group
---

# Anyscale

Anyscale is the company behind [[concepts/ray|Ray]], the open-source distributed computing framework. Founded by the creators of Ray at UC Berkeley's RISELab, Anyscale commercializes Ray for ML infrastructure, offering managed Ray clusters and enterprise tooling.

## Core Product: Ray

Ray provides a simple distributed API for Python workloads:
- `@ray.remote` decorator for task parallelism
- Actor model for stateful distributed computation
- Flexible scheduling across heterogeneous clusters
- Integration with ML ecosystem (training, serving, tuning)

## Enterprise Deployments

### Ant Group — Ray Serving at Scale
Ant Group built **Ant Ray Serving**, an online service framework based on Ray:
- **Scale**: 60,000 cores, 5,000 nodes
- **Use cases**: Payment strategy computation, marketing, order allocation
- **SLA**: 99.99% availability (< 1 hour downtime/year)
- **Events**: Production-tested through Double Eleven, Double Twelve, and Chinese New Year promotions
- **Architecture**: Serverless platform for Java/Python code as online services
  - Deployment, scaling, traffic routing, and monitoring
  - Users focus on business logic; Ray handles distribution

Source: [[raw/articles/anyscale.com--blog-building-highly-available-and-scalable-online-applicati--7faef8c2.md]]

### Ant Group — Online Resource Allocation
A flexible, high-performance online resource allocation system based on Ray:
- **Scale**: 6,000+ CPU cores
- **Applications**: Marketing, search, recommendation, advertising
- **Core problem**: Maximize ROI under resource constraints (LP optimization)
- **Architecture**: Three-tier computation:
  - **Online**: Synchronous RPC, ms-level latency, high availability
  - **Nearline**: Real-time planning, seconds-level latency
  - **Offline**: Flow estimation, minutes-level latency
- **Key innovation**: LP duality for real-time decision-making with dual variables as fast serving parameters
- **Components**: Real-time model calibration, traffic prediction, constraint correction, large-scale LP optimization

Source: [[raw/articles/anyscale.com--blog-online-resource-allocation-with-ray-at-ant-group--487de159.md]]

## Nscale Acquisition (Aug 2026)

Anyscale signed a definitive agreement to join **Nscale**, a neocloud provider focused on physical AI infrastructure. Key points:
- **Ray doubling down**: Expanding investment in Ray + open-source community under PyTorch Foundation governance (Google, NVIDIA, Microsoft contributing)
- **Nscale**: Multi-gigawatt pipeline, vertical integration from land/power to data centers, among first to deploy **GB300 NVL72** at scale
- **GPU capacity**: Anyscale Platform customers gain access to Nscale compute
- **Multi-cloud**: Anyscale Platform continues across all major clouds post-closing
- **Revenue**: 70%+ QoQ revenue growth in the past quarter
- **Nscale plans** to join PyTorch Foundation as Platinum member

The rationale: software must co-optimize with rack/cluster topology, hardware heterogeneity, and disaggregated compute. Joint optimization across the stack is now essential.

Source: [[raw/articles/anyscale.com--blog-anyscale-signs-definitive-agreement-to-join-nscale--b919a211]]

## Physical AI Skill (Aug 2026)

Anyscale introduced the **Physical AI Skill** for robotics and autonomous driving workloads built on Ray. Covers six workload classes:
1. **VLA fine-tuning** (imitation learning/SFT) — π0, SmolVLA, OpenVLA, GR00T-N1.5, Alpamayo-1.5
2. **Offline/open-loop VLA RL post-training** — using logged trajectories with Cosmos-RL (GRPO/RLVR)
3. **Online/closed-loop VLA RL post-training** — with AlpaSim, Isaac Lab simulators
4. **Robot policy serving** — Ray Serve HTTP endpoints with GPU-isolated simulator workers
5. **World-model training** — Cosmos-Predict2, diffusion world models
6. **Simulator-native RL** — Isaac Lab, MuJoCo MJX, Unreal Engine 5.7

The skill scopes workloads, makes systems decisions explicit, and generates code + compute configs. Extends Anyscale Agent Skills into physical AI following the LLM post-training skill.

Source: [[raw/articles/anyscale.com--blog-introducing-the-anyscale-physical-ai-skill--46582823]]

## Claude Code Traffic Migration: Opus 5.5 → Self-Hosted GLM-5.3 (Dec 2026)

On Dec 10, 2026 Anyscale published a first-party account of moving **production Claude Code traffic from Claude Opus 5.5 to self-hosted GLM-5.3** across its engineering org (where 90% of Ray repo commits are already AI-co-authored). It is the wiki's most detailed primary-source case study of an enterprise frontier-API exit.

**Stack**: Claude Code runs *unmodified* against a **LiteLLM gateway** that routes to either (a) GLM-5.3-NVFP4 on Anyscale Services (Ray Serve LLM + vLLM 0.31.0) or (b) **Claude Opus 5.5**, which handles images/documents and errors/over-window fallback. Sticky sessions at two levels: gateway pins backend in Redis for 24h; inside the deployment, Ray Serve LLM's **KVAwareRouter** prefers the replica holding the session's KV prefix.

**Quality (their own eval, 50 real internal tasks, 3 blind Claude judges — which may favor Opus)**: GLM-5.3 **6.3/10 vs Opus 5.5 8.5/10**; on independent rankings Opus leads clearly (Artificial Analysis index 32 vs 59; Arena Agent Index #35 vs #2) but GLM wins AutomationBench 48.2 vs 40.0. GLM-5.3 needs **no fine-tuning** for routine work; frontier work (hard LLM system design, cross-system bugs) still goes to Opus. Common pattern: **Opus as main agent, GLM as subagent workers** to preserve Opus limits.

**Key engineering results**:
- **Decode Context Parallelism** (`decode_context_parallel_size=8`) sharded the MLA KV cache across GPUs along the token dimension: **1.84M → 15.5M tokens/node (7.6x)**; TTFT p50 53–135s → 1.0–3.8s; cache-hit 31–73% → 91–96%; 2.2x completed requests; no preemptions.
- **DCP-router block-size mismatch**: vLLM emits KV events in 512-token blocks under DCP but the router expected 64 — silently discarding every event (tens of thousands of `ParentBlockNotFound`) while still reporting `router_mode=kv`. Fixing the effective block size: +26% requests, +35% output tok/s, dropped events 25,101 → 0.
- Router tuning: `DYN_ROUTER_PREFILL_LOAD_SCALE=16` cut TTFT p90 13.1s → 7.2s; `max_num_seqs` 48 → 96 cut it 29.9s → 7.8s. MTP at 3 draft tokens (vs 5): +10.9% throughput, −14% median ITL.
- Capacity: 2× 8xB200 nodes support **96 concurrent sessions at 64.3 output tok/s/GPU** within TTFT p90 ≤ 10s / ITL p50 ≤ 50ms; TTFT rises sharply near 190 sessions.
- Gateway adaptations for Claude Code: low reasoning effort on auto-mode's two-stage permission checks (vanilla GLM burned its stage-1 budget on reasoning and timed out); 5-level Claude `/effort` mapped onto GLM's 3 levels; image/document blocks detected anywhere (incl. tool results) route to Opus, then old images become `[image omitted: text-only backend]` so one screenshot doesn't pin a session to Opus.

**Economics**: blended effective price at 95% cache-hit, input:output ratio 142:1 — Opus 5.5 **$0.58**/M tokens, GLM-5.3 API **$0.35**/M, self-hosted B200 at $5.50/GPU-hr **$0.17**/M → **up to 3.4x cost reduction** ("up to 71% less than Opus 5.5 list"). Break-even vs Opus list at **29%** fleet utilization (vs 48% vs the GLM API list price); human-only usage (5–10h/weekday ≈ 15–30% of the week) straddles the break-even, so they fill off-peak hours with autonomous agents and eval suites.

Companion: [[concepts/coding-agents/model-routing]] (LiteLLM rule-based routing + fallback), [[concepts/local-llm/self-hosting-ai-development]] (break-even utilization math), [[concepts/ai-gateway]]. See also the same-day strategy post below.

Source: raw/articles/anyscale-com-blog-migrating-claude-code-traffic--c5507b61.md

## Walking away from Nscale: full-stack AI cloud (Dec 2026)

On Dec 9, 2026 (Robert Nishihara, Philipp Moritz, Ion Stoica + CEO Keerti Melkote) Anyscale announced it had **walked away from the Nscale acquisition** signed in Aug 2026 (see [[#Nscale Acquisition (Aug 2026)]]), will keep working with cloud partners, and is instead building a **full-stack offering that includes the compute** — first GPU deals signed, capacity from providers worldwide. Ray remains open source under the PyTorch Foundation.

The post doubles as a proof-point ledger: **Ray is the RL substrate for Microsoft MAI, NVIDIA Nemotron, Z.ai GLM, Reflection and Mistral models**, plus nearly every major open-source RL framework (veRL, NeMo-RL, SkyRL, slime). Enterprise: Coinbase post-trained an open model beating frontier models on quality *and* cost; Notion expects >90% embeddings-cost cuts; Grab 10x training speedups. Physical AI is the fastest-growing segment (Bedrock Robotics 85x compute in <1yr; Torc Robotics GPU utilization 30–40% → ~90%); AI-for-science (Lila Sciences, Periodic Labs) is next. Roadmap: Ray Sandboxes (gVisor + GPU, built with Google's GKE team), KubeRay in CNCF, and rebuilding Ray's core for **100,000+ node** data-center-scale clusters.

The reversal — neocloud acquisition → independent GPU-owning full-stack platform — is a live instance of the platform-thickness question in [[concepts/inference-provider-wrapper-problem]].

Source: raw/articles/anyscale-com-blog-building-a-multi-cloud-full-stack-ai-platf--85c5ccd7.md

## Made With ML joins Anyscale (Dec 2026)

On Dec 27, 2026, **Terry Tang** announced that **Made With ML** — his ML-education platform, one of the most popular ML GitHub repositories with **40K+ community members and 1M+ monthly visitors** across industry and academia — and its author have joined **Anyscale**, launching a new **"ML for Developers" course** built on 8+ years of helping F500 companies and startups productionize ML.

The post is structured as a diagnosis of the recurring obstacles every ML team hits regardless of context — obstacles that motivated the joining rather than founding another tooling company:

- **Scale**: data size, model size, or serving volume eventually bottlenecks every team; "far more pervasive today with the explosion of LLMs and generative AI workloads."
- **Integrations**: end-to-end ML systems require stitching data ingestion → training → tuning → serving with MLOps components (tracking, testing, monitoring, CI/CD); the alternative is either painful bespoke assembly or lock-in to a "catch-all platform that couldn't leverage best of breed tools."
- **Dev to Prod**: what works on a laptop breaks on a cloud cluster; inefficient team handoffs and forcing ML practitioners into Kubernetes/Terraform slow iteration and raise maintenance burden.

Tang's prior work had centered on moving early teams from ad-hoc training/serving to MLOps + CI/CD maturity, and mature teams off rigid platforms (Kubeflow, SageMaker, Spark ML, Vertex) toward scalable, open, developer-friendly workflows. Strategically, the acquisition extends Anyscale's Ray developer-education funnel (cf. [[concepts/ray]] end-to-end LLM workflows below) — Made With ML is content-side top-of-funnel for the Ray/Anyscale platform.

Source: [[raw/articles/anyscale.com--blog-machine-learning-for-developers--0229e13a.md]] (anyscale.com, Dec 27 2026)

## Why Ray Matters for AI

Ray's significance in the AI ecosystem:
- **Training**: Distributed training at scale (PyTorch, TensorFlow integration)
- **Serving**: [[concepts/ray|Ray Serve]] for model serving with batching, model composition
- **Tuning**: Ray Tune for hyperparameter optimization
- **Data**: Ray Data for distributed data processing
- **RL**: RLlib for reinforcement learning at scale

## Sources

- Anyscale Blog, "Building Highly Available and Scalable Online Applications on Ray at Ant Group"
- Anyscale Blog, "Online Resource Allocation with Ray at Ant Group"
