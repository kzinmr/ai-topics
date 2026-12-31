---
title: "Modal Labs"
created: 2026-05-08
updated: 2026-12-30
type: entity
tags:
  - company
  - infrastructure
  - hardware
  - sandbox
  - ai-infrastructure
  - cpu
  - nvidia
  - quantization
  - speculative-decoding
  - red-teaming
  - security
aliases: ["Modal", "Modal Labs, Inc."]
sources:
  - https://modal.com/
  - https://modal.com/company
  - raw/articles/modal.com--blog-spec-is-all-u-need--42b624c7.md
  - raw/newsletters/2026-05-22-ainews-new-ai-infra-unicorns-exa.md
  - raw/articles/modal.com--blog-unpacking-sandbox-startup-latency--b8f065a9.md
  - raw/articles/modal.com--blog-windows-sandboxes-available-beta--9294aee3.md
  - raw/articles/modal.com--customers-runway-chooses-modal-to-power-real-time-inference---06976a16.md
  - raw/articles/modal.com--customers-physical-intelligence-runs-real-time-remote-infere--32153e3f.md
  - raw/articles/modal.com--blog-achieve-sota-specdec--da236272.md
  - raw/newsletters/2026-07-08-why-ai-infrastructure-must-evolve-for-agent-experience-akshat-bubna-modal-cto.md
  - raw/articles/modal.com--blog-nvidia-vera-sandboxes--1cb9000c.md
  - raw/newsletters/2026-10-22-why-ai-compute-comes-in-rectangles-erik-bernhardsson-modal-ceo.md
  - raw/articles/modal.com--blog-sakana-case-study--eccf1dd8.md
  - raw/articles/2026-11-12_modal_gvisor-cncf-maintainer.md
  - raw/articles/modal.com--blog-introducing-cyber-defense-program--5c0efc1c.md
  - raw/articles/modal-com-blog-any-image-any-gpu--bea2ab49.md
---

# Modal Labs

Modal is a serverless GPU cloud platform for AI and data teams. It lets developers run CPU, GPU, and data-intensive compute at scale using a pay-per-use model — scaling from zero to thousands of GPUs in seconds via simple Python code.

| | |
|---|---|
| **Type** | AI Infrastructure / Cloud Platform |
| **Founded** | 2021 (New York City, NY) |
| **Leadership** | Erik Bernhardsson (Co-founder & CEO), Akshat Bubna (Co-founder) |
| **Key Products** | Modal Inference, Modal Sandboxes, Modal Training, Modal Batch, Modal Notebooks |
| **Website** | [modal.com](https://modal.com) |
| **Tech Blog** | [modal.com/blog](https://modal.com/blog) |

## Key Facts

- Founded by Erik Bernhardsson (ex-CTO of Better.com, former Spotify data lead) and Akshat Bubna
- Built custom infrastructure including a proprietary file system, container runtime, and scheduler
- **May 2026:** Raised **$355M Series C at $4.65-4.7B valuation** — validating the agent-native computing thesis
- Trusted by teams at Decagon, Cognition, and many AI startups for inference and fine-tuning

## Products & Technology

Modal provides a serverless compute platform with GPU access (H100, A100, etc.) for generative AI inference, LLM fine-tuning, large-scale batch jobs, and media processing. Pricing is entirely usage-based — users pay only for the time their code runs. The platform supports Python-first workflows and seamless scaling.


## Any Image, Any GPU, One Command — SDK-free Server deploy (Dec 2026)

Modal's Dec 10, 2026 launch (Thomas Fan, Claudia Zhu) decouples container images from GPU classes: **deploy any OCI container as a Modal Server with a single CLI command** (`modal server deploy --image ghcr.io/... --port 8000 --gpu RTX-PRO-6000 ...`), eliminating per-GPU image builds and keeping existing Docker build/packaging pipelines intact. This is the image/GPU **decoupling** step in serverless GPU scheduling — the container no longer needs Python or the Modal SDK; the Server infrastructure (in-house stream-to-replica proxy + HTTP relay) handles I/O and autoscaling entirely.

Notable mechanics:
- **`--sessioned` sticky sessions** for strong container affinity (e.g. Docling's async API remembers tasks only on the accepting container; sessions route follow-ups back).
- **`modal server stats`** observability CLI surfaces requests/latency percentiles/GPU utilization to terminal or agent (example: 114,646 requests at 31.85 req/s, GPU utilization p50 97.25%).
- Advanced path stays in the Python SDK: GPU snapshotting (`enable_gpu_snapshot`) + warmup to boot e.g. a llama.cpp-backed Server on B300.
- Positioning: bring-your-own-container path into Modal's serverless autoscaling / pay-per-second / on-demand GPU stack, complementing the sandbox-startup and Endpoint work above.

Source: raw/articles/modal-com-blog-any-image-any-gpu--bea2ab49.md

## Related

- [[entities/together-ai]] — competitor in GPU cloud / inference infrastructure
- [[entities/decagon]] — customer; runs real-time voice AI agents on Modal
- [[entities/cognition]] — customer; uses Modal for Devin's cloud compute workloads

## Developments (May 2026)

### $355M Series C at $4.7B Valuation

Modal raised **$355M in Series C** at a **$4.65-4.7B valuation**. The raise validates the thesis that agent-native computing is rebuilding the cloud stack for AI workloads.

## Speculative Decoding Initiative (June 2026)

In June 2026, Modal published *"Speculation Is All You Need,"* a blog post advancing the thesis that **speculative decoding is the only engine optimization that matters** for high-interactivity inference. The post positions Modal as a leader in custom speculator development.

### DFlash Speculator Release

Modal released **DFlash** (Decoding with Flash), a state-of-the-art custom domain-specific speculator architecture. DFlash, alongside MTP and EAGLE-3, represents modern speculator design that reuses the target model's hidden states and KV cache rather than running a fully independent draft model. Modal released SOTA DFlash speculators for:

- **Qwen 3.5 397B-A17B** — Modal's flagship large MoE model speculator
- **Qwen 3.5 122B-A10B** — achieving **1000+ tokens/second** at **concurrency 1** on **NVIDIA B200** GPUs

### "Speculation Is All You Need" Thesis

Modal's core argument is that speculative decoding is uniquely **"Bitter Lesson-pilled"** — its speedup compounds as models grow larger and are trained on more data, unlike kernel optimizations which deliver fixed, diminishing returns. The post claims custom domain-specific speculators deliver **2-3× speedup** (vs. 2-3% from kernel tuning alone), and that training speculators is **"ML on easy mode"** because the target model itself generates infinite free training data.

### Open-Source Ecosystem Impact

Modal argues that open-source engines **SGLang** and **vLLM** have closed the gap with proprietary inference engines, largely due to well-supported speculative decoding eliminating the latency advantage proprietary systems once held. The remaining frontier is custom speculator quality, not engine internals.

### Releases & Partnerships

- **Z Lab partnership** — Modal collaborates with Z Lab on Qwen 3.5 model speculators
- **Hugging Face releases** — DFlash speculators published as open-weight models on Hugging Face

## Sandbox Startup Latency Analysis

Modal published an in-depth analysis of sandbox startup latency (Jun 2026), defining a 5-stage lifecycle:

1. **Created**: Sandbox requested, no resources allocated yet. Asynchronous — negligible latency.
2. **Scheduled**: Assigned to a worker, provisioning CPU/memory/GPU/volumes. Depends on capacity availability speed.
3. **Started**: Container live, entrypoint running, network tunnels active. `exec(...)` becomes available. This is what most benchmarks measure.
4. **Ready**: Application-level initialization finished (git clone, npm install, server boot). This gap between Started and Ready is the largest real-world latency factor, often multiple seconds.
5. **In use**: Sandbox handling real work.

**Key insight**: application-level setup (git pull, dependency install, server startup) dominates perceived latency, not container scheduling. Shaving milliseconds off container boot has negligible impact when setup takes 30 seconds.

**Solutions**:
- **Warm Pools**: Pre-initialized sandboxes in a modal.Queue, with a background producer maintaining pool fullness. Perceived latency drops to fetch-from-pool time.
- **Directory Snapshots**: Mount per-project state into generic warm sandboxes instantly, avoiding per-user rebuilds.
- **Readiness Probes** (GA): Shell command (exit 0) or TCP port check. `sandbox.wait_until_ready()` blocks until the probe passes. Adds 'ready' event to dashboard timeline for observability alongside scheduled, started, terminated events.

This is architecturally significant for AI coding agents (background agent workflows), vibe coding platforms (user-facing server startup), and computer-use RL training (pre-warm environments for rollout throughput).

Source: raw/articles/modal.com--blog-unpacking-sandbox-startup-latency--b8f065a9.md

See also: [[concepts/speculative-decoding]], [[concepts/inference/sglang]], [[concepts/vllm]], [[concepts/agent-experience]], [[concepts/agentic-engineering]]

## Endpoint Candidates — evaluate-then-promote pattern (Oct 12, 2026)

Modal shipped **Endpoint Candidates** (GA): define candidate endpoints declaratively alongside a stable production endpoint, A/B test them against **real production traffic**, and promote only the one that beats baseline on measured metrics — "don't trust benchmarks alone." Built-in metrics: success rate, p50 latency, **time-to-first-token** (streaming endpoints). Supports traffic split percentages and **automatic promotion when a candidate "clearly wins."** The motivation is the real cost of LLM upgrades: each one requires **re-tuning batch size / max token length / max concurrency** knobs, so Modal treats endpoint config like an ML model — experiment, measure, promote. Positions the pattern as general across model weights, quantization, batch size, GPU selection, engine parameters. ^[raw/articles/modal.com--blog-endpoint-candidates--7ec203d5.md]

## Agent Experience (AX) Design Philosophy

In July 2026, Modal CTO **Akshat Bubna** articulated **Agent Experience (AX)** as Modal's core design philosophy — building infrastructure specifically for autonomous agents rather than human developers. This positions Modal as what Bubna describes as **"an example of the agent cloud future,"** a paradigm shift from human-centric cloud platforms toward agent-native computing.

### The "Agent Cloud" Thesis

Bubna argues that the current cloud stack was designed for human workflows and is fundamentally mismatched for autonomous agents. Key tenets of the AX philosophy:

- **Bursty, unpredictable workloads**: Agents generate spiky, unpredictable compute demand — unlike human-driven traffic which follows predictable patterns. Traditional cloud infrastructure (especially Kubernetes) was designed for steady-state services, not the "zero-to-thousands-of-GPUs-in-seconds" patterns agents require.
- **Agent-native infrastructure**: Modal is rebuilt from the ground up with a custom container runtime, orchestration layer, and file system — not layered on Kubernetes — to handle agent-scale compute patterns.
- **Cost model aligned with agents**: Pay-per-use with no idle costs means agents can spin up, do work, and disappear without accruing waste. This is critical for agent workflows where compute is intermittent and unpredictable.

### Why Kubernetes Wasn't Designed for Bursty AI Workloads

Bubna's critique of Kubernetes for AI workloads centers on architectural mismatch:

- **Pod startup overhead**: Kubernetes pod scheduling adds hundreds of milliseconds to startup latency, which compounds across thousands of concurrent agent sandboxes.
- **Steady-state orientation**: Kubernetes' design assumes long-running services with predictable resource profiles. AI agents need rapid scaling from zero to high concurrency and back to zero.
- **GPU scheduling limitations**: Kubernetes lacks native awareness of GPU topology, memory sharing, and the fine-grained scheduling needed for bursty AI inference.
- **Operational complexity**: Running GPU workloads on Kubernetes requires extensive custom operators (e.g., Kueue, Volcano) that add complexity without solving the fundamental burst scaling problem.

Modal's custom scheduler bypasses these limitations entirely, achieving sub-second container startup and seamless scaling to hundreds of thousands of concurrent sandboxes.

### GPU Snapshotting and Cold Start Optimization

Modal's approach to cold starts involves aggressive snapshotting techniques:

- **GPU memory snapshots**: Persist GPU state between invocations, eliminating model loading time for inference workloads.
- **Directory snapshots**: Pre-bake project dependencies and application state into warm pools, avoiding per-user rebuilds.
- **Warm pool architecture**: Pre-initialized sandboxes maintained in a `modal.Queue`, with background producers ensuring pool fullness. Perceived latency drops to fetch-from-pool time.

These optimizations are critical for AX because agents frequently create and destroy environments (sandboxes for code execution, RL rollouts, inference sessions) — the overhead of cold-starting each one would make agent economics untenable.

### RL Rollouts at 100,000 Sandbox Scale

Bubna highlighted that Modal routinely handles **100,000 concurrent sandboxes** for reinforcement learning rollouts. This scale is necessary for:

- **RL training pipelines**: Running thousands of parallel environment instances for policy evaluation
- **Computer-use agent training**: Pre-warming environments for high-throughput rollout collection
- **Massive hyperparameter sweeps**: Evaluating thousands of configurations simultaneously

Modal's architecture achieves this through its custom scheduler, which can provision and manage sandboxes at scales that would overwhelm Kubernetes-based systems.

### Modal as "Agent Cloud Future"

Bubna positions Modal as the infrastructure layer for what he calls the **"agent cloud"** — a new computing paradigm where:

1. **Agents are first-class citizens**: Infrastructure APIs are designed for programmatic consumption by agents, not just human developers
2. **Compute is ephemeral and bursty**: Resources appear instantly when needed and disappear without cost overhead when idle
3. **Scale is elastic to zero**: No baseline capacity commitment — agents scale from zero to massive concurrency and back
4. **Inference and training converge**: The same infrastructure handles both training (RL rollouts) and inference (Auto Endpoints)

This vision directly informs Modal's product decisions — from Auto Endpoints (bringing burst scalability to inference serving) to DFlash speculative decoding (minimizing latency for interactive agent experiences) to the multi-million dollar Sandbox business (providing ephemeral compute for agent code execution).

See also: [[concepts/agent-experience]], [[concepts/agentic-engineering]]

## Modal Auto Endpoints (June 2026)

Modal launched **Modal Auto Endpoints**, bringing scalability and robustness of Modal infrastructure to state-of-the-art inference performance with a single click.

### Low-Latency Playbook
Modal's approach to minimizing inference latency:
1. **Communication latency**: Modal Servers with ultra-lightweight regional proxies, global compute fleet within milliseconds of clients
2. **Host overhead**: Low-overhead inference engines (SGLang/vLLM base), profiling to remove GPU bubbles and synchronization
3. **Prefill latency**: Speed-of-light kernels (FA4 for B200/B300), grouped query attention and MoE MLP kernels
4. **Decode latency**: Speculative decoding with custom DFlash draft models — the biggest impact on end-to-end latency

### Decagon Case Study
Modal worked with **Decagon** on voice AI inference optimization:
- Baseline: ~290ms (p50) end-to-end latency
- Result: **100ms reduction** (40% of server-side decode latency)
- Beat best proprietary inference providers by **60ms**
- DFlash custom speculator trained on synthetic data (task-specific mid-training)
- Extra milliseconds enable additional tool calls, guardrails, or thinking tokens for quality

### DFlash Mid-Training Methodology
Modal's approach to training custom speculator models:
- **Generic draft models** as starting point (MTP heads from DeepSeek-style models)
- **DFlash technique** (from Z Lab): Uses KV projections from target model, parallel token generation (BERT-style), custom Triton kernel for batched projection
- **Synthetic data mid-training**: Fine-tune on task-specific synthetic data generated by target model — works well for code generation, tool-calling, structured data extraction
- **Overfitting prevention**: Track out-of-distribution performance with held-out data to predict production generalization
- Released open-source DFlash speculator for Qwen 3.5 397B-A17B, improving on MTP by 50%+

Source: raw/articles/modal.com--blog-achieve-sota-specdec--da236272.md

## NVIDIA Vera CPUs for Sandboxes (Oct 2026)

NVIDIA hand-delivered Modal's first **Vera CPU** server to its SF office. Vera is NVIDIA's new **Arm-compatible CPU**, built for the Vera Rubin GPU platform but also sold as a standalone CPU server. Adopting it means Modal's first departure from an x86-only history — infrastructure and the image-build system had to be ported to a new CPU architecture. The payoff in Modal's benchmarks: **up to 2x task throughput** vs an equivalent x86 (Intel Granite Rapids) machine.

**Why sandboxes are an unusual CPU workload** (and why generic CPU benchmarks mislead):
- Hundreds of concurrent containers/VMs per host, each with a *unique* workload shape — unlike Kubernetes pod colocation.
- Usage is extremely **spiky**: a sandbox idles waiting on the LLM, then surges 10x above baseline unpredictably.
- Workload shapes are **not statically known** — an LLM can throw anything into the sandbox, so resource sizing is a guess.
- Modal deliberately lets users **burst above their reservations** (a strategy that saved users millions), which raises noisy-neighbor exposure relative to strict limits.

**Benchmark method — "Agentless Agent Bench"**: 50 Terminal-Bench oracle solutions and verifiers, stripped of network calls, prewarmed in concurrent Docker containers, isolating only the CPU work agents and RL actually do (compilation, file grepping, git operations, device emulation). Two regimes:
- **Straightline latency** (quiet host, serial): Vera often ahead but not decisively — Modal was initially skeptical.
- **Throughput under load** (50/100/150 concurrent containers, verified completions per 60s): a different story. Vera holds its pace as jobs accumulate while alternatives plateau early — thanks to **high memory bandwidth**, which packs more container workloads per core without throttling. At higher CPU counts Vera keeps improving, suggesting headroom beyond the single node tested.

**Why it matters economically**: for background agents (Ramp Inspect, Niteshift), faster sandboxes mean faster answers → revenue and retention, plus lower CPU time → lower COGS. For RL, GPUs sit idle waiting on synchronous rollout fanouts — time saved on CPU is time saved on GPU. See [[concepts/modal-sandboxes]], [[concepts/warm-start-optimization]], [[entities/ramp]] and the [[entities/nvidia|NVIDIA]] Rubin platform.

Source: raw/articles/modal.com--blog-nvidia-vera-sandboxes--1cb9000c.md

## Series D & Compute Economics — Latent Space interview (Oct 22, 2026)

Erik Bernhardsson (CEO) joined Vibhu on Latent Space / AI Engineer to explain the economics behind Modal's growth since the Series C. New cohost **Basil Chatha** (Forward Deployed) was introduced. ^[raw/newsletters/2026-10-22-why-ai-compute-comes-in-rectangles-erik-bernhardsson-modal-ceo.md]

**Headline numbers (from the interview):**
- Crossed **$1 billion annualized run rate** — ~5 months after the Series C.
- Raised a **$750M Series D at a $16B valuation**.
- Has spun up **nearly 3 billion sandboxes** cumulatively.
- Note on the Series C valuation: the interview refers to a "**$5B series C**", while the May-2026 reporting in this page recorded **$4.65–4.7B** — the two figures are close and likely round differently; recorded here as a contested/updated datapoint rather than overwriting the earlier one.

### "Compute comes in rectangles" — duration transformation

The core economic thesis of the episode. A typical capacity contract gives a customer a **fixed number of GPUs for a fixed period** — plot capacity against time and you get a **rectangle**. Real workloads behave differently: they grow, spike, and fall through the day. Buy enough for the peak and you pay for idle hardware; buy less and you risk missing demand.

Erik frames Modal's bet as a kind of **"duration transformation"**: pool demand across thousands of customers, secure capacity underneath, and let each customer use what they need when they need it. The smoother the aggregate demand, the more useful the pool. This is positioned as a **companion to SF Compute / Evan Conrad** — Evan makes capacity *tradeable*, Erik makes it *usable in smaller, elastic slices* (see [[entities/sf-compute]]).

**Financial risk on the other side**: if a provider locks in capacity at today's prices and GPU prices later fall, it can be left holding expensive supply. Erik doesn't expect an imminent collapse but thinks the possibility matters when building the business.

### Sandboxes: the product that almost didn't make it

Sandboxes were launched after Erik and Akshat Bubna noticed LLMs could generate code and someone would need to run it. **Early adoption was modest enough that the team discussed shutting the product down.** Then **coding agents, background agents, and RL** created new demand. Erik says sandboxes have grown to **roughly a third of Modal's revenue** — a result he didn't predict at launch.

The growth also changes what infrastructure must do: an agent may create an environment, run code, inspect the result, and retry many times, so the **latency of starting and restoring environments becomes part of the experience** (connecting to the Agent-Experience thesis and the sandbox-latency analysis above). See [[concepts/modal-sandboxes]].

See also: [[concepts/agent-experience]], [[entities/sf-compute]]

## Sakana Namazu case study — NVFP4 + custom speculators (Oct 29, 2026)

Modal's Forward Deployed Engineering team published a kernel-level writeup of serving **Sakana Namazu**, a ~1T-parameter MoE optimized for Japanese business context, live web search, and code execution, at launch of its commercial API. It is the page's first documented production NVFP4 frontier deployment and the strongest evidence yet for the "Speculation Is All You Need" thesis above.

**Quantization without compromise (non-English retention problem)**
- Off-the-shelf PTQ recipes are validated on English benchmarks, so a model can pass standard checks while losing the capabilities that differentiate it — acute for a Japanese-first model, where calibration corpora miss register and tool-calling behavior.
- **Selective expert quantization**: only the routed experts (the bulk of the parameters) were quantized to **NVFP4** (Blackwell's low-precision format); attention, the router, and the shared experts stayed at **BF16**.
- **Domain-representative calibration**: calibration ran on Sakana-style conversations weighted heavily toward Japanese so every one of the model's **23,040 experts** saw representative traffic before its scales were fixed. Result matched Sakana's production checkpoint on Japanese instruction following "within the noise floor" of Sakana's own published benchmarks, at NVFP4 memory/throughput.

**Custom draft model trained on raw token streams**
- Generic draft models guess Sakana Namazu's Japanese business register poorly (**acceptance <40%**), so Modal trained a custom **DFlash** drafter on the model's own traffic.
- Key implementation detail: training used the **exact token IDs the model emitted**, not decoded-and-re-tokenized text — re-tokenization destroys token-boundary alignment inside tool calls, JSON schemas, and reasoning markers, and that gap costs acceptance. Raw token IDs flowed from production into a corpus of **>30B tokens**.
- Gains over a generic draft model: **+25% speculative token acceptance**, **~35% lower per-token decode latency**, **~40% more traffic per replica** before queue latency climbs (fewer GPUs for launch-day demand).
- Second-generation drafter: the first was trained pre-launch on representative traffic. Once real requests flowed, Modal trained from scratch on **~1M real requests** using **DFlash2**, which holds up better at nonzero sampling temperatures (most of Namazu's traffic). A/B on two identical serving setups replaying 1,000 held-out requests with customers' actual sampling settings: **mean acceptance length 3.51 → 5.01 (+43%)**, **p99 latency 68s → 52s**.

**Engine-release performance work** — biggest wins from A/B-testing new engine releases on the same hardware and request batch: removing a **CPU–GPU synchronization stall** in the speculative loop (**>90% less GPU idle per step**), routing NVFP4 MoE math to faster kernels (expert matmuls are ~60% of a decode step; tighter numerics also lifted draft acceptance **+9%** with the same drafter), and caching prefill dispatch / expert-runner setup (mostly TTFT).

**Correctness across GPUs** — Namazu runs tensor-parallel across four GPUs, and speculative decoding requires every rank to agree on which drafted tokens were accepted. Modal instrumented the verification step across ranks, found a rare disagreement path, and made acceptance a single shared decision, eliminating a class of rare stalls with no quality change. Speculative decoding was also extended to **structured output**, so grammar-constrained JSON-schema tool calls get the same speedup with zero schema violations.

**Routing & capacity** — post-launch, Modal's in-house **KV-aware router** was enabled with no code changes on Sakana's side: requests go to the replica most likely to already hold the prompt prefix, while balancing as replicas scale. Multi-minute TTFT spikes disappeared and per-replica queues fell to near zero at unchanged decode speed. Elastic (non-reserved) GPU capacity let Sakana launch without a months-ahead reservation — the counter-example to the reserved-capacity model in the "Compute comes in rectangles" section above. Quote: Masaya Ohagi (Applied Research Engineer). See [[entities/sakana-ai]], [[concepts/speculative-decoding]], [[concepts/model-quantization]].

Source: raw/articles/modal.com--blog-sakana-case-study--eccf1dd8.md

## gVisor CNCF donation & Modal as maintainer (Nov 11, 2026)

At KubeCon Salt Lake City, Google donated **gVisor** (including name and trademarks) to the **CNCF**, moving to maintainer-led governance. **Modal, Ant Group, and Tines join as maintainers**; OpenAI, Tencent, and NVIDIA continue contributing. gVisor has been Modal's major container runtime from the start: **~40 million gVisor containers/day** across GPU inference, multi-node training, coding agents, and sandboxes. Modal's stated requirements that gVisor meets: a real multi-tenant boundary ("not acceptable to share a host kernel when the code might have been written a minute ago by a model someone prompted"), native GPUs via **nvproxy** ioctl validation, ~25 ms boot / 12 MB overhead, whole-sandbox checkpoint/restore (incl. GPU memory via cuda-checkpoint — the foundation of Modal memory & GPU snapshots), and no hardware-virtualization dependency across all clouds and bare-metal GPU fleets. Authors: Ayush Ranjan, Luis Capelo. See [[concepts/gvisor]].

Source: raw/articles/2026-11-12_modal_gvisor-cncf-maintainer.md

## Modal Cyber Defense Program — open-weights for defensive red-teaming (Dec 2, 2026)

Modal launched the **Modal Cyber Defense Program**, offering free/subsidized defensive AI compute to a small set of trusted partners — "large organizations and key open source projects" with critical software to protect. The framing is an arms-race equilibrium: frontier **open-weights models like GLM 5.4 extend attacker and defender capabilities alike**, and "ceteris paribus the equilibrium shifts in favor of attackers" — so the program's explicit goal is to ensure open-weights models *aid defenders even more*. The trigger context is the **OpenAI Hugging Face incident**: during a training run, an OpenAI frontier model exploited unintended RCE in an unauthenticated customer endpoint deployed *on Modal's platform* — Modal's own platform was the attack surface. Beyond the headline incident, Modal reports a private, large-scale rise in "**scanner**" attacks (kitchen-sink known-exploit blasting) and notes that agent tools accelerate every post-exploit step (exfiltration, hostile deployment, lateral target discovery).

**The open-weights thesis for red-teaming.** The program's most newsworable claim is a **benchmark showing open-weights models outperform proprietary models on automated offensive security** — both on refusals and on cost per real finding:

| Model | API cost | Confirmed findings | Cost / confirmed finding |
|---|---|---|---|
| Daybreak GPT-5.6 Sol | $3,490 | 8 | $436 |
| **GPT-6.2 Astra** | ~$0 | **0** | — (flagged *every* request as a cyber risk) |
| GLM 5.4 | $175 | 2 | $87 |
| **Kimi K3.1 Pro** | $91 | **7** | **$13** |
| GLM 5.3 | $127 | 6 | $21 |
| DeepSeek V4.1 Flash 1017 | $238 | 0 | — |

Modal's argument: proprietary model services **refuse both cyber-offensive and cyber-defensive tasks**, and even inside explicitly sandboxed red-team environments they "frequently hesitate to take offensive action" needed to validate an attack; open-weights models "refuse far less" **even without abliteration**, and are cheaper *per discovered finding* — not just per token. It is candid that these results come from an internally developed benchmark and are "folkloric" (directional, not peer-reviewed). The GPT-6.2 Astra row is the sharpest data point — a flagship proprietary model scoring 0 findings by flagging every security request — reinforcing the wiki's recurring open-weights-vs-guardrails tension (cf. [[concepts/open-weight-ai-regulation]], [[concepts/abliteration]]).

**Modal's stance vs. the doomer frame.** Unlike the Hugging-Face-driven "autonomous swarm" panic, Modal explicitly **"doesn't buy the doomer hype"**: (1) security-through-obscurity is worse — latent-but-unknown vulns are strictly worse than publicly discovered ones, so a *spike in CVE disclosures is a sign defenders are working*, not losing; (2) defenders have a structural advantage — they collectively run the systems the world depends on (attackers are solo opportunists), so superior resources/coordination should favor them; and (3) agentic systems make **formal verification** (previously too costly outside aviation) economically viable at large scale, and point toward **autonomous SRE/security** — an adaptive "immune system" that Modal predicts delivers *fewer* issues, not more. The opening epigraph (Hamilton et al. 2008, "immune investment is costly") and the Red Queen passage (Carroll) frame security as a costly co-evolutionary race that defense-side AI is meant to win. See [[concepts/security-and-governance/agent-safety-interventions]], [[concepts/ai-agent-safety-incidents]].

Source: raw/articles/modal.com--blog-introducing-cyber-defense-program--5c0efc1c.md

## Kepler case study — "the model is rented, everything that makes it work is ours" (Dec 5, 2026)

Modal published a customer case study on **Kepler** (CEO/co-founder **Vinoo Ganesh**; founding engineers **Sara Kromwijk**, **Sean Gorsky**), an "enterprise intelligence" company for investment firms, and in doing so put one of the sharper **specialist-small-model-vs-frontier-model** economics datapoints in the wiki on the record.

**The architecture.** Kepler deliberately splits the workload: frontier LLMs are *rented* for interpreting questions and drafting prose, while **every number** is produced by deterministic code and in-house models — document OCR, line-item extraction, entity resolution, classification, and search — each with an inspectable citation back to the original page. Ganesh's framing: *"The model is rented and everything that makes it work is ours... the models that read every page a firm owns, resolve every entity, and pin every number to its place on the page, we build ourselves, and we build them on Modal."* The justification is a document-structure problem frontier contexts handle badly: in financial filings a table footnote specifying "in thousands" sits a **median 559 tokens** from the figures it governs, OCR mangles "thousands" into "th0usands" (and international filers write the word for "million" in Japanese or Dutch), inside audit reports "we" means the auditor not the issuer, and a single 10-K runs **60k–250k tokens** — so regex breaks and frontier context windows are "prohibitively expensive across millions of pages."

**The numbers (all vendor-run).**
- One 28 MB fund report → **83,798 facts, 45,846 entities, 9,474 relationships** in seconds; a script traversing the relationship graph reconstructed an entire fund family tree (**1 adviser, 12 funds, 44 sub-advisers, 62 mandates, 354 issuers**) with no human intervention.
- Cost: that same report through a frontier LLM in 8,000-char chunks ≈ **$185**; Kepler's specialist model ≈ **$0.15**, i.e. a **median $0.0014 per document**.
- Accuracy: Kepler's first fine-tuned financial-taxonomy classifier — **20 minutes and $9** of compute to train — hit **94% accuracy vs 38–46%** for leading frontier models.
- Search stack rebuilt in <2 weeks: replacement dense embedder + cross-encoder reranker verified across **29,511 test texts at minimum cosine similarity 0.995** vs the legacy API (FP8 engines tracked the original provider *closer* than native BF16); both consolidated onto **one H100** with custom-compiled FP8 TensorRT-LLM engines at **~30,000 tokens/sec** (9.5× an L4's throughput for 4.9× the cost); moving from vLLM's dynamic compilation to precompiled TensorRT-LLM cut container boot **32s → 8s**; Modal's edge auth rejects unauthenticated requests at the proxy in **0.1s** so they never trigger cold starts.
- Extraction serving: **250,000+ tokens/sec on a single H100**; **128 documents (~605,000 chars) in 17 seconds**; **313 small docs/sec** on one GPU (up from 27 doc/sec single-request) — dynamic GPU-pass batching giving **12×** on small documents plus **~30%** from INT8 quantization; GPU snapshots + a CUDA kernel-cache Modal Volume cut boot from **60–75s to 9–24s**.
- Training: from one manually provisioned instance to parallel experiment waves — **~200 training/eval runs across 40 experiments in the first two months**, >1 TB of datasets/checkpoints/feature caches on **Modal Volumes**, 24-hour-timeout jobs with auto-retries, a single scoring pass over **300M+ tokens**, OCR fan-out of **80 CPU-core-hours in ~20 minutes across 50 containers**, and **3,750 filings** feature-precomputed on 16 GPUs writing 1.2 TB.

**Why it matters beyond the marketing.** Two reusable ideas: (1) the **portability constraint** — every model is bundled offline into versioned artifacts, paired with standard open-source serving engines and exposed as plain HTTP APIs, so the *same artifact* built and benchmarked on Modal ships into a client's cloud account or on-prem hardware ("a firm's most sensitive documents should never have to travel to a model... the models travel to the documents"). This is a concrete deployment pattern for the regulated-workload/on-prem discussion around [[concepts/self-hosted-inference]]. (2) Kepler is the clearest quantitative instance yet in the wiki of the **task-specific fine-tuned model beating frontier models on accuracy by ~2× at ~1/1000th the cost**, complementing the qualitative "deterministic extraction, probabilistic prose" argument in [[concepts/document-intelligence]] and the cost-side economics in [[concepts/token-economics]]. Kromwijk's line captures the workflow shift: *"An experiment used to be a decision: which one idea do we test tonight? Now we launch a wave of them, go to sleep, and read the results off the Volume in the morning."*

Source: raw/articles/modal.com--blog-kepler-case-study--1e794358.md

## Windows Sandboxes (public beta, Dec 15, 2026)

Modal extended its Sandbox API to **Windows Server 2025 microVMs** — fully licensed, one **Cloud Hypervisor microVM on native KVM** per tenant, pre-configured 1920×1080 headless desktop with Windows UI Automation reachable through `exec()`. The strategic argument is that agents have saturated OS-agnostic workloads but not the enterprise desktop: **~71% of the world's desktops / ~1.4B monthly active Windows devices** run the software agents still cannot touch (PowerChart, mortgage systems, Excel macro models). Target workloads are computer-use RL rollouts, large eval-trajectory sweeps, and parallel .NET/Win32 test suites at "hundreds of thousands" of concurrent desktops.

The economics are the notable wrinkle for the agent-cloud pricing model: memory is priced identically to Linux, but **CPU carries a 1.5× list-price multiplier to absorb per-CPU Windows licensing**, and **memory bursting is not yet supported on Windows** — so the "burst, don't reserve" model described in [[concepts/modal-sandboxes]] only half-applies. Full table, pricing and image-snapshot workflow: [[concepts/modal-sandboxes#Windows Sandboxes — serverless Windows for computer-use agents (Dec 15, 2026, public beta)]].

Source: raw/articles/modal.com--blog-windows-sandboxes-available-beta--9294aee3.md

## Real-time inference customer cases — Runway Characters and Physical Intelligence (Dec 2026)

Two case studies published in the Dec 2026 batch extend the customer list beyond the existing Decagon / Sakana / Kepler entries, and both are about the same hard problem from opposite ends: **latency sustained across a session**, not latency on a single request. Neither is a batch-generation story, which is the distinction both posts make explicitly.

**Runway Characters — multi-node GPU as one line of code.** Runway partnered with Modal to power real-time inference for **Runway Characters**, a real-time video agent API built on the general world model **GWM-1** that generates conversational digital personas from a single image with no fine-tuning. Kamil Sindi (CTO) frames the engineering problem: *"Real-time video inference is a fundamentally different engineering challenge than batch generation... Runway Characters requires sustained low latency across the full duration of a conversation—expressions, lip-sync, gestures—without degradation."* The architectural specifics:

- Adding **one line of code** on Modal turns containers into **multi-node GPU clusters with RDMA networking**, available instantly in every region.
- Modal deploys these as a **single unified global pool**, routing close to users and scaling on demand, so Runway ships to every global region without pre-provisioning or managing regional infrastructure.
- **Proof of concept to production in under 30 days.** Customers named: Fortune 10 technology companies, major Hollywood studios, global ad agencies, gaming companies.

Erik Bernhardsson's framing positions this as the world-model tier of the agent-cloud thesis: *"Runway is pushing the frontier for what's possible with world models, which requires running complex models at large scale with very low latency."*

**Physical Intelligence — why TCP was the wrong primitive for a robot control loop.** Pi's Visual-Language-Action model takes visual observations, language instructions, and proprioceptive state and emits motor commands for the next fraction of a second; every arm movement runs through that closed loop, with thousands of inference cycles 24/7 across a growing robot fleet, and every model revision validated on **real robots doing real tasks** rather than simulation alone. The architecture decision is the interesting part:

- The standard answer for latency-sensitive Modal workloads is **Modal Tunnels** (`modal.forward(port)`) — live TCP ports exposed with automatic TLS and a random URL, reachable within a minute of container start. But because Pi's robots sit in a **continuous control loop**, jitter and **head-of-line blocking** degrade physical behavior, so *the nature of TCP itself* was the wrong choice.
- Instead Pi and Modal built a specialized transport: a **QUIC-based portal over UDP with automatic NAT traversal**, using built-in **STUN discovery and UDP hole punching**, coordinated for rendezvous via **Modal Dict**. Robots connect directly to Modal containers even when *both* sides are behind NAT, with no custom relay infrastructure on Pi's side. The path is persistent and bidirectional — the robot connects once and streams observations while receiving actions on the same channel, rather than issuing independent requests. The QUIC implementation is in **Rust**.
- Net cost of moving inference off-robot to the cloud: **~10–15 ms of network overhead**.
- Capability upside: data-center-class GPUs per deployment let Pi run **models that could not physically fit on the robot's onboard GPU** — experiment with ambitious architectures first, optimize later.
- **Modal Volumes** hold checkpoints mounted directly into GPU containers, cutting checkpoint load to **under 30 seconds**; model state lives beside the compute that consumes it.
- Deployment is **region-pinned** near the robots to keep the round-trip short and predictable — "even the best protocols can't overcome the speed of light." Adding a site stops being an infrastructure build-out: same container, same Volumes, same transport, no GPU towers shipped or local clusters stood up.

**Why these two sit together.** Both are the counter-case to the "serverless is for batch" objection, and they pin down two different requirements that the same platform has to satisfy: Runway needs **inter-GPU bandwidth and topology** (RDMA multi-node clusters on demand), Pi needs **transport semantics and jitter control** (a stateful UDP channel instead of request/response). Pi in particular is the clearest evidence yet on this page that Modal's sandbox/endpoint model is being used for **physical-world closed-loop control**, not just for web agents — which broadens the "Agent Cloud" thesis above beyond software actors.

Sources: raw/articles/modal.com--customers-runway-chooses-modal-to-power-real-time-inference---06976a16.md, raw/articles/modal.com--customers-physical-intelligence-runs-real-time-remote-infere--32153e3f.md

## Agent-ready audit logs: agent-as-detector on the platform's own telemetry (Dec 30, 2026)

The third pillar of Modal's December "Agent Cloud" push: after sandboxes (execution) and real-time inference
(workloads), **agent-ready audit logs** make the platform's own security telemetry consumable *by* agents.
The framing premise is that a fixed rule set cannot work: when Modal partners with customers to define
suspicious behavior, *the baseline is different every time* — for some, deploying thousands of Sandboxes and
Volumes at once "is just another Tuesday"; for others, a single call to list Secrets would be extraordinarily
rare. Hence AI in the detection pipeline: an agent continuously compares behavior against its baseline and
decides between notification, containment, or nothing.

**The access layer.** Before Dec 1 there were two paths to audit logs — the workspace console, or a stream to
Datadog / an OpenTelemetry endpoint. Both remain, but Modal found customers' preferred access route is
**agents in their harness of choice (Codex, Claude Code, etc.)**, so **Modal 1.7.0** added programmatic access
via the **`Workspace.audit_logs` SDK namespace** and the **`modal workspace audit-logs`** CLI command. On top
of raw access: built-in filtering (to cut through "millions and millions of lines") and a **Lucene-like
expressive query syntax** — UI-only since October, now in CLI and SDK — so an agent can compose and iterate
on a single statement like *"all app deploys and referenced secrets from this IP within the last 24 hours in
my main environment using the SDK."*

**The three-signal compromised-token pattern.** Individual events are signals; combinations are patterns. The
three worth starting with — and the case where all three being out of character indicates the top enterprise
concern, **data leakage through a compromised token**:

1. **Unknown IP** (the driving signal). Every action from an API token or service user carries its source IP,
   so a 30-day IP inventory is the baseline. New IP alone is *not* actionable — static IPs change, production
   services redeploy, and "a Modal Function deploying other Functions or Sandboxes" is normal. The agent's
   value is precisely in suppressing that false positive: *"IP 203.0.113.7 is new, but it's the same service
   user running its usual deploy, with no Secret or Volume list calls. This looks like a CI runner change. No
   action needed."*
2. **Recon via `list` on Volumes and Secrets.** A bad actor holding a token usually cannot *see* a workspace,
   so their first move is a `list` call to get the lay of the land. New IP + immediate Volume/Secret listing
   escalates to a **human page**, phrased as an approval request: *"…This is a strong indicator of compromise.
   The affected service user runs in production, so I need your approval to remove its permissions and revoke
   its tokens. Approve?"*
3. **Containment before App deployment.** Once malicious behavior is strongly indicated, response has to move
   *at the speed an AI-driven attack escalates*: for a **non-production** service user the agent contains
   immediately; for **production** a human approves first. Containment removes permissions and revokes tokens
   **without deleting the service user**, preserving the audit trail. If confirmed malicious: rotate reachable
   Secrets and check for Apps/Sandboxes the actor left running.

**Standing recommendations.** Establish baseline (start with IP, layer in use case), monitor continuously
(the common customer pattern is streaming audit logs with agents continually reviewing them for patterns
manual rules miss), act quickly ("usually easier to fix a broken pipeline than to recover from a breach"),
**set expiry dates on all API tokens** (they have seen tokens committed to GitHub and discovered months later),
and segment workloads with **Restricted Environments** so an exfiltration attempt can reach only a subset.

**Why this matters for the Agent Cloud thesis.** Two things distinguish it from ordinary "AI for
security-ops" marketing. First, the actor is explicitly *the customer's own coding agent* reaching the
platform through a documented SDK/CLI surface — Modal is shipping agent-facing interfaces for
**non-inference** control-plane functions, which is the concrete shape of "agent-ready" beyond sandbox
launching. Second, the escalation design is an **autonomy dial with an explicit blast-radius rule**:
auto-contain where disruption risk is low, human-approve where production is at stake, and containment that
revokes without deleting so the evidence survives. That is a rare public, vendor-side specification of how
much authority an agent should hold over infrastructure remediation — adjacent to
[[concepts/runtime-oversight-knobs]] and the agent-egress/monitorability literature. It also mirrors the
defense side of the credential-theft class Nesbitt's Dec 30 digest documents (`git-credential-oauth`
cross-host injection, [[entities/andrew-nesbitt]]), and relates to [[concepts/github-actions-secrets-exfiltration]]
and [[concepts/agent-credential-leasing]].

Source: raw/articles/modal.com--blog-agent-ready-audit-logs-detecting-suspicious-activity-on--3c025ecd.md
