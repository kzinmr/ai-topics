---
title: "Together AI"
type: entity
created: 2026-05-08
updated: 2026-12-22
tags:
  - company
  - infrastructure
  - open-source
  - inference
  - hardware
  - evaluation
  - post-training
  - reinforcement-learning
aliases: ["Together Compute", "Together Computer Inc."]
sources:
  - https://www.together.ai/
  - https://www.together.ai/blog
  - raw/articles/together.ai--blog-announcing-our-series-c--4c861109.md
  - raw/articles/2026-07-31_together-ai_autoscaling-endpoints-llm-inference.md
  - raw/articles/together.ai--blog-a-b-test-models-in-production--0e300cb3.md
  - raw/articles/together.ai--blog-deepseek-v4-pro-0813-vs-claude-fable-5-on-deepswe-cost---246b2add.md
  - raw/articles/together.ai--blog-together-post-training--0ce37260.md
  - raw/articles/together.ai--blog-polymorphic-inference--4919f0f8.md
  - raw/articles/together.ai--blog-together-compiler-continual-compilation-for-ai-inferenc--c95495b8.md
  - raw/articles/together.ai--blog-qwen4-max--d62cbc2a.md
  - raw/articles/together.ai--blog-security-event-prompt-leakage-for-requests-in-june-and---a5f19d7c.md
  - raw/articles/together.ai--blog-multi-teacher-on-policy-distillation--7dab1dbf.md
---

# Together AI

Together AI is a research-driven AI cloud platform offering a full stack for inference, fine-tuning, and GPU clusters — all powered by cutting-edge open-source research. It provides the AI Native Cloud: an integrated platform for serving, training, and shaping generative AI models with no vendor lock-in.

| | |
|---|---|
| **Type** | AI Infrastructure / Cloud Platform |
| **Founded** | 2022 (San Francisco, CA) |
| **Leadership** | Vipul Ved Prakash (Co-founder & CEO), Ce Zhang (Co-founder & CTO), Chris Re (Co-founder), Percy Liang (Co-founder) |
| **Key Products** | Serverless Inference, GPU Clusters, Fine-Tuning Platform, Batch Inference, AI Factory, Together Chat, FlashAttention kernel series |
| **Website** | [together.ai](https://www.together.ai) |
| **Tech Blog** | [together.ai/blog](https://www.together.ai/blog) |

## Key Facts

- Founded by Vipul Ved Prakash (serial entrepreneur), Chris Re and Percy Liang (leading Stanford AI researchers), and Ce Zhang (distributed systems expert)
- Raised **$800M** Series C (July 2026) from Aramco Ventures, NVIDIA, Vista Equity, General Catalyst, and others — on top of $150M+ Series B
- Platform usage grew 200% year-over-year; serves AI-native companies including Cognition, Decagon, Eleven Labs, Cursor, and Suno
- Secured commitments for over **500 MW of compute capacity**
- Creators of FlashAttention, ThunderKittens, ATLAS, and other GPU kernel innovations for transformer efficiency

## Products & Technology

Together AI offers serverless and dedicated model inference APIs, self-service GPU clusters (H100, B200, GB200), a fine-tuning platform for open-source models, and batch inference at 50% cost reduction. Its research arm produces breakthroughs like FlashAttention-4 (1.3x faster than cuDNN on Blackwell) and ATLAS (4x faster LLM inference). Supports all major open-source models.


### Deploy and Inference Any Model (DCI) — May 2026

Together AI launched **DCI**, a feature that lets developers deploy and inference **any model from HuggingFace** with one command. Key innovations:

- **No pre-integration needed** — Unlike traditional cloud providers, DCI doesn't require models to be pre-approved or pre-integrated
- **Automatic containerization** — Handles Docker image building, dependency resolution, and GPU provisioning automatically
- **HuggingFace-native workflow** — Developers specify a HuggingFace model repo (e.g., `meta-llama/Llama-4-Maverick`) and DCI handles the rest
- **Cost-effective** — Eliminates the need for dedicated infrastructure teams or complex deployment pipelines
- **Fast deployment** — Models are typically available within minutes, not days

This represents a significant **democratization of model deployment** — lowering the barrier from specialized MLOps teams to individual developers. It positions Together AI as the most accessible platform for custom model serving.

**Competitive context**: This is similar to what providers like [Replicate](https://replicate.com/) and [Baseten](https://baseten.co/) offer, but Together AI's integration with their existing GPU cluster infrastructure gives it a performance edge.


### Inference-Native Autoscaling (July 2026)

Together AI introduced **autoscaling endpoints for Dedicated Model Inference** that use metrics the inference engine natively understands, rather than traditional CPU/memory utilization which maps poorly to LLM workloads.

**Inference-native metrics**:
| Metric | What it measures | Why it matters |
|--------|-----------------|----------------|
| In-flight requests | Active requests being processed | Direct measure of inference queue pressure |
| Time-to-first-token (TTFT) | Latency from request to first output token | User-facing latency signal |
| GPU utilization | Compute resource consumption | Hardware efficiency indicator |
| Token throughput | Tokens generated per second | Raw inference capacity |

**Configuration**: Replica bounds (min/max), metric selection with target values, and separate scale-up/scale-down windows that control scaling eagerness vs. patience. This enables more responsive and cost-effective autoscaling for LLM deployments compared to generic Kubernetes HPA on CPU metrics.

Source: [[raw/articles/2026-07-31_together-ai_autoscaling-endpoints-llm-inference.md]]


### Endpoint-Level A/B Testing for Models (Aug 2026)

Together AI detailed how to run **A/B experiments at the endpoint level** for LLMs — the question "is the new model actually better for *our* users" (on retention, thumbs-up rate, task completion), which **shadow traffic cannot answer** (shadowing proves operational soundness — latency/errors/throughput — but discards responses so no user ever acts on them; quality questions need real end-user exposure where a slice of users gets model B and you compare outcomes).

**Why not build it in the app layer:** the common DIY approach (a feature flag or hash-mod-100 on user ID, two hardcoded model strings, a spreadsheet defining the arms) entangles the experiment with application infrastructure — routing logic ships with the app, cohort splits drift as clients cache decisions, and the branching code lingers long after the experiment "ends" because nobody's sure it's safe to delete. Together instead attaches the experiment to the **endpoint**:

- **Experiment shape**: exactly one **control** + one or more **variants**, each pointing at a deployment, each with a `percent` that must sum to 100 and controls traffic routing.
- **Routing mechanics**: the experiment **subdivides the control's share** of the base traffic split — when a request resolves to the control, it is re-sampled among the experiment arms by their percents (e.g. 95% stays control, 5% goes to the variant). Because the control is the sole entrypoint, the arm percents are **absolute traffic shares**. A control whose split weight is 0 gives the experiment nothing to subdivide, so it receives no traffic at all.

**Significance:** Pushing experimentation into the serving endpoint (rather than the app) isolates model-selection logic from application code and gives model teams production A/B harnessing comparable to what they'd otherwise wire up per-service. This is complementary to Together's endpoint autoscaling work and relevant to any team serving multiple model generations in production (cf. [[concepts/evaluation/ai-evaluation|LLM evaluation]] and online-vs-offline testing).

Source: [A/B Test Models in Production — Together AI Blog](https://www.together.ai/blog/a-b-test-models-in-production) (Aug 2026)

### DeepSWE Model Comparisons: V4 Pro 0813 vs Fable 5, Kimi K3 vs GPT-5.6 Sol (Jul–Aug 2026)

Together AI has published a series of head-to-head cost/coding/routing comparisons on the [[concepts/ai-benchmarks/deepswe-benchmark|DeepSWE]] benchmark. The Aug 2026 installment pairs **DeepSeek V4 Pro 0813** (max, $0.24/rollout) against **Claude Fable 5** (max, $21.63/rollout) — a 90x cost gap:

- Fable leads first-shot quality (69.7% vs 62.8% pass@1) but Pro erases the lead under retries (pass@4: 88.5% vs 84.1%)
- 260 solves per $100 for Pro vs 3 for Fable; no speed penalty (Fable is simply far more verbose: 115k output tokens)
- Fable's price-justifying cells: Rust (85% vs 65%) and serialization-heavy work; Pro wins concurrency and durability (58 vs 45)
- Lowest per-task correlation of any measured pairing (0.39) → union covers 94.7% of tasks; Pro-first cascade reaches **82.7% at $8.28/task** (vs Fable alone 69.7% at $21.63, and above a one-shot oracle router at 78.8%)
- Follow-up to the July 2026 Kimi K3 vs GPT-5.6 Sol comparison (85.6% cascade accuracy at 95.6% coverage)

Full results and routing analysis: [[concepts/ai-benchmarks/deepswe-benchmark|DeepSWE Benchmark page]].

Source: [DeepSeek V4 Pro 0813 vs Claude Fable 5 on DeepSWE — Together AI Blog](https://www.together.ai/blog/deepseek-v4-pro-0813-vs-claude-fable-5-on-deepswe-cost-coding-and-routing) (Aug 2026)


## Together Post-Training (Oct 2026)

Together launched **Together Post-Training**, a managed service for building custom models via **RL (environment rewards) and SFT (supervision data)**, distinct from the existing fine-tuning platform in that *the customer defines the entire training loop* while Together co-optimizes the infrastructure underneath for quality and speed.

**Architecture**:
- **Model Resources** = dedicated, non-contended GPU allocations. Each holds one or more **Training Sessions** (one experiment per base model). Each session = a `Trainer` instance (forward/backward/weight updates) + `Generator` instances (policy rollouts). SFT sessions can start with 0 generators to save cost.
- **Async RL** supported for high GPU utilization of trainer and generator simultaneously, especially for long agentic rollouts.
- Supports **LoRA** (including multiple adapters sharing one GPU capacity) and **full-weight** training on select models.
- Standard losses: cross-entropy, GRPO, CISPO, DPPO — plus **custom local loss functions** whose gradients are shipped to the Trainer.
- Launch model lineup: Muse Spark Open, GLM 5.3, Kimi K3, Qwen 3.8-27B.

**Reliability positioning**: The core pitch is eliminating *silent bugs* — specifically train/inference numeric mismatch that causes policy drift and run collapse. Mitigations include **Rollout Routing Replay** plus stability research; rollout engines reuse the production serving stack (intelligent caching/routing for multi-turn agents, sequence packing + optimized parallelism on the training side).

**Deployment & economics**:
- **Multi-LoRA adapter serving** in Dedicated Model Inference — swap adapters within a single GPU deployment instead of one deployment per run.
- FP4 merged inference after multi-LoRA sampling, with quality retention claimed via combined algorithmic + systems work.
- Billed **per GPU-minute**; below token-based pricing once experiment scale grows. Launch promo: **$9/GPU-hour on B200 for the first eight weeks**.
- **Tinker migration path**: `import together.post_training.tinker as tinker` is a one-line drop-in replacement for OpenAI Tinker API users. Cookbooks at `github.com/togethercomputer/post-training-cookbook` (GRPO on GSM8K, DPO as custom loss, multi-LoRA in one resource).
- **Forward-deployed engineers** partner across the full lifecycle: open-model + agent-harness selection, data/reward design, evaluations, shipping an optimized endpoint.

**Early-adopter evidence**: Deel (up to 5 concurrent RL experiments on the same GPU capacity), Jack & Jill (post-trained an open model to match a closed-source model's offline quality for candidate-ranking, at much lower serving cost), Collinear AI (self-onboarding enabled full-scale agentic RL runs).

> Strategic read: this positions Together against OpenAI Tinker and [[entities/sambanova]]/[[entities/fireworks-ai]]-style post-training APIs, monetizing its inference stack as the differentiator — rollout generation dominates RL wall-clock, so serving-stack optimizations transfer directly to training economics. See [[concepts/post-training/reinforcement-learning]], [[concepts/post-training/asynchronous-rl]] and [[concepts/post-training/multi-turn-tool-use-rl]].

Source: raw/articles/together.ai--blog-together-post-training--0ce37260.md


## Polymorphic Inference & Together Compiler / TKCC (November 2026)

Together announced a research agenda for the **"Polymorphic Inference"** era — inference that continuously adapts to model-release velocity (80% of OpenRouter traffic goes to models released in the last 3 months), architecture diversity (no two of the top-10 OSS LLMs share an architecture), drifting traffic shapes, and hardware churn — replacing what they retroactively call "Static Inference" (statically tuned vLLM/SGLang/InferenceX configs, kernels tuned on synthetic traffic). Headline artifact: **Together Compiler (TKCC)**, an agentic continual-compilation loop (persistent hot-reloading engines, two-tier fidelity, custom parallelism cost model) claiming up to 2.6× TPS on frontier OSS models, InferenceX batch-1 SOTA (1111 TPS MiniMax M3.1-Flash / 1205 TPS DeepSeek v4.1-Flash), 1.7× over open-source megakernels, and 252× experiment throughput — all vendor-reported. Together notably reverses its own megakernel position: "megakernel fusion is actually not the right design goal for modern Polymorphic Inference." Framed by the company as "the RSI moment for OSS models."

Also previewed: self-serve Continuous Compilation (limited beta), shape-shifting speculative decoding, ThunderAgent Router (ICML 2026 Spotlight), Together Post-Training partnerships (Moonshot, MiniMax), and TogetherLink workload-aware model routing (heirs to Hazy Research's Ask Me Anything and Mixture-of-Agents). Notably, Together served **more tokens than closed-source labs on OpenRouter for the first time in early October 2026**.

See [[concepts/polymorphic-inference]] for full detail. Source: raw/articles/together.ai--blog-polymorphic-inference--4919f0f8.md, raw/articles/together.ai--blog-together-compiler-continual-compilation-for-ai-inferenc--c95495b8.md

## Qwen4 Max Launch Test (November 2026)

Together AI served Alibaba's **Qwen4 Max** (released Nov 16, 2026) on Serverless Inference day-0 under the model string `Qwen/Qwen4-Max`, and published a single-shot long-context coding demo (see [[concepts/qwen-4-max]]):

- **Whole-repository one-shot fix**: the entire Tornado codebase (344 files, 652,519 tokens) plus a symptom-only bug report in one request, no tools, no retrieval step. First token at 54 s, full patch at 72 s; ~69 cents at the launch sale price ($1.05/1M input, $3.15/1M output; list $1.50/$4.50).
- The patch passed the two regression tests Tornado's maintainers shipped with their own Nov 18 fix, and the full 1,673-test suite. The model also independently cited `tornado/iostream.py`'s `BaseIOStream.write` as precedent — the same code the maintainers cite.
- **Prompt caching economics**: a repeat ~630k-token request came back almost fully cached ($0.0525/1M cached input during the sale) — first token 8 s instead of 54 s, input cost ~3 cents instead of 66.
- **Serving constraints**: streaming-only (non-stream requests return 400 `streaming_required`), thinking on by default (thinking tokens billed as output; disable with `reasoning={"enabled": false}`, raise with `reasoning_effort: "max"`), 1M-token context, text+image input, tool calling supported, serverless only (no fine-tuning / dedicated endpoints).

Source: raw/articles/together.ai--blog-qwen4-max--d62cbc2a.md

## Security Event: Prompt Leakage via AI-Agent Credential Commit (Nov 2026 disclosure)

On November 21, 2026 Together AI disclosed that an unauthorized party downloaded stored **prompt samples** from serverless inference in June–July 2026 (MiniMax M3, GLM-5.2, Kimi K2.6 requests, primarily June 24 / July 4 / July 8 / July 14). Root cause: during development of the public GitHub repo **xorl**, an **AI coding agent committed a credential** granting access to a private Hugging Face repository where routine-testing prompt samples were stored. Automated scanning detected the exposure and the commit was reverted, but the window was long enough for the samples to be downloaded and mined for embedded third-party credentials (five were canary credentials from a Dragos security experiment).

Together worked with an external forensic firm and law enforcement; no additional leakage identified. Remediations: scoped/short-lived credentials and keyless access where possible, credential checks on all pull requests, **zero data retention (ZDR) as the default for new accounts**, and updated development processes governing **AI coding agent** use.

> Notable as a supply-chain incident class: an AI coding agent, not a human, was the credential-exposure vector — one of the first vendor disclosures to explicitly enumerate "development processes governing the use of AI coding agents" as a post-incident remediation. Pairs with the Nov 10 Fireworks/Notion inference-vendor breach (`raw/articles/2026-11-10_hn_fireworks-notion-security-breach-discussion.md`) in showing prompt-log retention at inference vendors as a recurring exposure surface; the ZDR-default move is Together's answer to the customer-side retention question raised there.

Source: raw/articles/together.ai--blog-security-event-prompt-leakage-for-requests-in-june-and---a5f19d7c.md

## World's Fastest Speech-to-Text Stack (May 2026)

Together AI achieved the **two lowest-latency speech-to-text models** ranked by Artificial Analysis: NVIDIA's Parakeet-TDT 0.6B v3 and OpenAI's Whisper Large v3. Parakeet-TDT v3 can transcribe ~20 hours of audio (the Harry Potter film franchise) in under 10 seconds.

Key optimizations that made this possible:

### 1. TensorRT Multi-Profile Engine (Encoder)
- Audio inputs range from 200ms streaming packets to 30-second continuous speech
- Single engine tuned for largest shape wastes compute on short utterances (padding overhead)
- **Multi-profile TensorRT engine**: one copy of weights in memory, right optimization profile per request
- Memory savings: modest (6GB → 5GB), but **several times faster** on small-input regime vs padded profile

### 2. Conditional CUDA Graphs (Decoder)
- Parakeet decoder loop: `predict(frame) → if token != BLANK → emit(token) → update(state)`
- The `if` branch forces **CPU-GPU round-trip** per iteration, preventing CUDA graph capture
- **Solution**: conditional CUDA graph nodes — device-side kernel evaluates condition, tells CUDA runtime which subgraph to execute
- **2–3x faster decoder**, entire loop captured as single CUDA graph launch

### 3. Zero-Copy CPU Path
- Collapsed 3–4 microservice processes into fewer processes to eliminate kernel copies and serialization/deserialization
- **Persistent Unix domain sockets** with custom minimal framing protocol instead of ZeroMQ
- **Shared memory** for large files: zero-copy data path, both processes map same physical region

### 4. epoll-Based Evented I/O (Streaming)
- One-thread-per-connection caused GIL contention explosion under hundreds of concurrent streams
- **Migrated to epoll**: single thread monitors thousands of connections, kernel returns full ready set
- **Far less scheduler pressure**, critical for streaming ASR where tail latency (p95) makes voice systems "feel slow"

### 5. gc.freeze() — The P95 Killer
- Preallocated buffer pools at startup landed in Python's oldest GC generation
- Full GC passes walked **hundreds of thousands of references**, causing ~200ms p95 spikes
- **One-line fix**: `gc.freeze()` excludes preallocated state from future GC scans
- P95 spikes eliminated, P50 improved from smoother traffic patterns

> **Key insight**: Voice latency is an **end-to-end systems problem**. GPU time, queue depth, and model execution all looked normal — the latency spike lived in the Python runtime itself.

## Hurdle: open-source agent evals (Nov 25, 2026)

Together open-sourced **Hurdle**, an npm library for running Claude Code / Codex agent evals against your own API, SDK, docs, and skills — tasks + code checks + runtime guards + LLM judge, with A/B "conditions" (e.g., baseline vs with-skill) and sandboxed runs via the Together Sandbox API + Guardian key-swapping proxy. Full page: [[concepts/hurdle-agent-evals]].

## Kimi-K3.1-Pro → Qwen3.8-27B language distillation case study (Nov 26, 2026)

A worked [[concepts/model-distillation|distillation]] example on Together Post-Training: **Qwen3.8-27B cannot write Lao** — asked to translate English→Lao it answers in Thai (5.5 chrF++ on FLORES-200 devtest, only 11% of outputs in Lao script), while [[concepts/kimi-k3|Kimi-K3.1-Pro]] scores 47.5. A LoRA adapter (rank 64 / alpha 128, lr 1e-4 cosine, batch 16) trained on ~3,800 teacher-generated translations lifted the student to **44.3 chrF++ = 93% of teacher, with Thai ability intact**; total cost of all experiments **$260** on B200s (teacher data generation: $7.46 at $2/$10 per MTok). Findings worth noting: the student fit **Kimi's translations at half the loss of human references** (0.36→0.06 vs 0.54→0.16 nats/token — one model's outputs are more consistent than a team of human translators'); training loss kept dropping at epoch boundaries while held-out chrF++ barely moved (−1 to +3 pts), and **more data beat more passes** (1 epoch of 4× data: 43.2 vs 3 epochs of small set: 41.3) — an overfitting/epoch-count data point for the SFT playbook. Code in Together's post-training cookbook (`recipes/distillation/`). This is also a live demonstration of Together Post-Training's model-resource/generator architecture (train + sample on the same resource; best run held a resource 46 min).

## Multi-teacher on-policy distillation (MOPD) full recipe on Post-Training (Dec 17, 2026)

Together implemented the complete [[concepts/multi-teacher-on-policy-distillation|MOPD]] recipe (Ma et al., Xiaomi) on **Qwen3.8-27B** end-to-end on a single Together post-training resource: three GRPO'd domain experts, the distillation stage, and evaluation. After **50 distillation steps the student matches each expert on its own domain to within 1.5 points**, at **~$122 of GPU time** total — the second worked post-training case study on the platform after the Lao-distillation example above.

Method notes worth keeping:

- **Mixed RL vs expert-then-fuse**: Ma et al.'s math/instruction-following/SWE comparison — one joint RL run closed only **0.882** of the gap to per-domain specialists vs **0.937** for MOPD (normalized score).
- **Loss**: per-token **reverse KL to the routed teacher** (one teacher per domain; each answer graded only by its domain's expert), used as a dense per-token advantage $A_t$ in a GRPO-shaped update. Dense signal rationale: RL gives one reward per answer, a teacher's log-probs give one per token (a 1,000-token answer carries 1,000 signals).
- **Sampled-token-only scoring** (not the top-64 variant, which scored lower: 0.909 vs 0.937); Together post-training losses see one log-prob per position, so the sampled-token estimator is the built-in fit. Generator/trainer log-prob mismatch measured at **0.008 nats/token**, corrected with `LOSS_TYPE_IMPORTANCE_SAMPLING`.
- **Reward-hack inheritance observed**: the student **inherited a reward hack from one of its teachers** — a concrete demonstration that on-policy distillation copies teacher behaviour wholesale, not just competence (relevant to [[concepts/distillation-does-not-transfer-censorship]] and reward-hacking literature).
- Fusion overhead quantified: **9,600 extra sampled answers + matching teacher scoring passes** on top of the experts' 35,768 — the explicit compute price of the expert-then-fuse strategy.
- Whole experiment is a single recipe in the post-training cookbook (`post_training_cookbook.mopd`).

**Source:** [[raw/articles/together.ai--blog-multi-teacher-on-policy-distillation--7dab1dbf.md]]

## Native SkyPilot support on Together GPU Clusters (Dec 21, 2026)

Together announced **native [SkyPilot](entities/skypilot) support** on Together GPU Clusters: connect a Together cluster to SkyPilot with one command (`tg clusters get-credentials [CLUSTER_ID] --set-default-context` writes the kubeconfig context; `sky check k8s` verifies) and run training, RL, batch inference, and serving on it in minutes. The same SkyPilot YAML scales from one GPU to multi-node InfiniBand training — `network_tier: best` gets preinstalled NVIDIA network operator + RDMA device plugin on a fabric validated before handover, and a `k8s/my-together-context` field pins a specific cluster, making the examples library portable across providers.

Fit with SkyPilot's model: Together clusters (NVIDIA H100→B300, InfiniBand, managed K8s or Slurm, 8–4,000+ GPUs, on-demand/reserved/preemptible) become one more pool in SkyPilot's BYOC unified resource pool — team quotas/queueing/autostop keep reserved GPUs busy, interruption-tolerant jobs (sweeps, evals, batch inference) run on Together's **preemptible nodes at a 50% discount**, and multi-region clusters fall back automatically when one region is full. No Kubernetes/Slurm manifests required.

**Source:** [[raw/articles/together.ai--blog-skypilot-gpu-clusters--9eca01a1.md]]

## Related

- [[entities/modal-labs]] — competitor in GPU cloud and serverless inference
- [[entities/deepseek]] — open-source model; available for inference on Together AI
- [[entities/openai]] — Together AI offers open-source alternatives to proprietary GPT APIs
- [[entities/anthropic]] — Together AI provides infrastructure for open-source models used in similar enterprise contexts
