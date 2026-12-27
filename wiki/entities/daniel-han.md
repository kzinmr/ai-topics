---
title: Daniel Han
type: entity
created: 2026-04-10
updated: 2026-12-27
source: "x-account"
tags:
  - person
  - reinforcement-learning
  - open-source
  - infrastructure
  - fine-tuning
sources:
  - https://x.com/danielhanchen/status/2136129345462911311
  - https://x.com/danielhanchen/status/2136383212045939163
  - raw/articles/2026-07-15_danielhanchen_inkling-1bit-gguf-quants.md
  - raw/articles/2026-12-04_danielhanchen_qwen4-engram-kld.md
  - raw/articles/2026-07-15_danielhanchen_inkling-unsloth-studio.md
  - raw/articles/2026-07-29_unsloth_kimi-k3-local-inference.md
  - raw/articles/2026-07-31_unsloth_deepseek-v4-flash-0731-gguf.md
  - raw/articles/2026-10-11_unsloth_sandboxing-in-studio.md
  - raw/articles/unsloth.ai--docs-models-qwen3.8-next--2026-11-04.md
  - raw/articles/2026-11-19_unsloth_amd-npu-desktop.md
---


# Daniel Han (@danielhanchen)

| | |
|---|---|
| **X/Twitter** | [@danielhanchen](https://x.com/danielhanchen) |
| **GitHub** | [github.com/danielhanchen](https://github.com/danielhanchen) |
| **Hugging Face** | [hf.co/danielhanchen](https://hf.co/danielhanchen) |
| **Blog** | [unsloth.ai/blog](https://unsloth.ai/blog) |
| **Role** | Co-founder & CEO at Unsloth AI (YC S24) |
| **Education** | UNSW Sydney — Data Science & Actuarial/Law (3.83/4 GPA) |
| **Known for** | 2-30x faster LLM fine-tuning, GRPO optimization, open-source ML tooling |
| **Bio** | Former NVIDIA engineer turned open-source ML infrastructure builder. Co-founded Unsloth AI with brother Michael to democratize LLM fine-tuning — making training 2x faster with 70% less VRAM. Unsloth has 150M+ downloads and 57K+ GitHub stars. |

## Overview

**Daniel Han** is co-founder and CEO of **Unsloth AI**, a Y Combinator S24 startup that builds open-source tooling to dramatically accelerate LLM fine-tuning and reinforcement learning. Alongside his brother **Michael Han** (Design/Product/Engineer), Daniel has built Unsloth into one of the most widely used open-source ML libraries, with over 150 million downloads and 57,000+ GitHub stars.

What makes Daniel's story remarkable is the technical depth. Unsloth is not a PyTorch wrapper — it performs **actual operator-level optimization** with manual autograd derivatives and chained matrix multiplication, custom CUDA kernels, and Triton-based operators. The library supports 500+ model architectures and was among the first to support every new Meta, Google, and Alibaba model release.

Before Unsloth, Daniel spent 8 years combining production ML engineering with numerical optimization. At NVIDIA, he sped up t-SNE by **2000x** and reduced SVD memory usage in cuPy by ~50%. He has fixed over 20 bugs in major open-source LLMs including Llama, Gemma, Mistral, and Phi. His earlier open-source package **HyperLearn** is used by NASA and Microsoft for accelerated ML workflows.

Unsloth's biggest breakthrough came in early 2025 with their **memory-efficient GRPO (Group Relative Policy Optimization)** implementation, slashing memory usage by 90% compared to existing trainers. This allowed researchers to train reasoning models like DeepSeek R1 on a single consumer GPU — a democratization milestone that brought post-training within reach of students and individual developers worldwide.

In 2026, Unsloth expanded beyond training into inference with **Unsloth Studio**, a unified web UI for running LLMs locally on Mac, Windows, and Linux. The studio features auto-dataset creation from PDF/CSV/DOCX, self-healing tool calling and code execution, and side-by-side model comparison with GGUF export. Unsloth was prominently featured at **NVIDIA GTC 2026** across official blog posts, session slides, and the DGX ecosystem partner list alongside vLLM, Ollama, and LM Studio.

Daniel's philosophy centers on accessibility: *"AI shouldn't be an exclusive club. The next great AI breakthrough could come from anywhere — students, individual researchers, or small startups."* This belief in democratizing ML infrastructure drives every Unsloth product decision, from supporting free Colab T4 GPUs to keeping the core library fully open-source.

## Core Ideas

### Kernel-Level Optimization Over Framework Abstractions

Daniel's core technical philosophy is that **real speedups come from operator-level CUDA/Triton kernels**, not from higher-level framework abstractions. Unsloth manually derives matrix differentials for the attention mechanism with LoRA adapters, brackets LoRA weights for optimal FLOP calculations, and implements in-place operations to conserve memory.

The results speak for themselves:
- **2-30x faster training** compared to standard Hugging Face + FA2 approaches
- **70-90% less VRAM** usage through custom gradient checkpointing and async memory offloading
- GRPO on Qwen2.5 (1.5B) runs on just **7GB VRAM** vs. 70GB+ with other trainers
- 20K context length GRPO uses **54GB** vs. **510GB** in other trainers

> *"Unsloth's gradient checkpointing provided the majority of the memory reductions (70%), as we smartly offload asynchronously to system RAM. The rest (20%) of savings comes from our memory efficient GRPO implementation."* — Daniel Han, LinkedIn post on GRPO optimization

### Democratizing LLM Training

The central mission behind Unsloth is making advanced ML training accessible to everyone:

- **Consumer hardware is enough** — A single RTX 4090 can fine-tune meaningful models
- **Free Colab works** — T4 GPU with 16GB VRAM is sufficient for many fine-tuning tasks
- **Students shouldn't be locked out** — Fine-tuning used to require serious infrastructure and deep expertise; now a single engineer can go from idea to working model in a day

Daniel documented this progression in the Unsloth blog: *"Three years ago, fine-tuning a language model required serious infrastructure and deep expertise. Today, the combination of tools like Unsloth, free compute from Colab, and efficient training methods like GRPO means that a single engineer can go from idea to working fine-tuned model in a day."*

### The Hard Parts Remain

Despite making training accessible, Daniel is clear about what hasn't become easy:

> *"That doesn't mean it's trivial. The hard parts — data curation, reward function design, evaluation, deployment — still require significant expertise. Making training faster doesn't eliminate the need for understanding."*

Unsloth addresses the compute bottleneck, but the ML engineering challenge of defining good rewards, curating quality datasets, and properly evaluating models remains squarely on the developer.

### Open Source First, Always

Unsloth ships as fully open-source with a business model built around ecosystem adoption:

- **150M+ downloads** validate the infrastructure-level adoption
- **57K+ GitHub stars** make it one of the most starred ML libraries
- **519 PRs** in the first year alone, showing massive community engagement
- **120+ models** on Hugging Face, covering the full spectrum from Llama to Qwen to Gemma

The belief: ecosystem adoption creates more long-term value than licensing restrictions.

### Technical Deep-Dives as Education

Daniel consistently shares the mathematical and engineering details behind Unsloth's optimizations, serving as both documentation and education for the ML community:

1. **GRPO's exp(q - q.detach()) trick** — *"TRL used exp(q - q.detach()), which evaluates to exp(0) = 1, so it should be removed right? It turns out we must add it for proper gradient flow in backward pass. It's a numerical stability trick similar to what we see in GAN training pipelines."*

2. **Reverse KL vs. Forward KL** — *"Reverse KL, Forward KL, or the biased Reverse KL seem to have similar losses — GRPO uses an unbiased Reverse KL term."*

3. **Model choice nuances** — *"With 15GB VRAM, Unsloth allows you to transform any model up to 15B parameters like Llama 3.1 (8B), Phi-4 (14B). QLoRA and LoRA support came after the initial full fine-tuning implementation."*

## Key Work

### Unsloth AI (2024–present)

**Open-source framework** for LLM fine-tuning and reinforcement learning:

| Feature | Impact |
|---------|--------|
| Custom CUDA/Triton kernels | 2-30x faster training, 70% less VRAM |
| GRPO implementation | 90% memory reduction vs. existing trainers |
| 500+ model architectures | Supports every major model release day-one |
| Unsloth Studio (2026) | Web UI for local training, inference, and comparison |
| vLLM integration | 20x more throughput, 50% VRAM savings |
| Dynamic 4-bit quants | 1.58bit Dynamic R1 GGUF format |
| **Inkling 1-bit GGUF (Jul 2026)** | Collab with Thinking Machines: 86% size reduction (270GB vs 1.9TB), 74.2% top-1% accuracy |
| **Inkling in Unsloth Studio (Jul 2026)** | Interleaved tool calling, web search + code execution, numerical reasoning levels (0.0–0.99), vision + audio |
| **Kimi K3 GGUF (Jul 2026)** | Dynamic 1-bit quantization: 594GB (62% smaller than 1.56TB), UD-IQ1_S retains 78.9% accuracy, custom llama.cpp fork for vision |
| **DeepSeek-V4-Flash GGUF (Jul 2026)** | 10 quantization variants (UD-Q8_K_XL to UD-IQ1_S) for local inference of 284B/13B-active MoE model with 1M context |

**Unsloth Studio** features:
- Auto-creates datasets from PDF, CSV, DOCX
- Self-healing tool calling and code execution
- Side-by-side model comparison + GGUF export
- Local Mac, Windows, Linux support

### HyperLearn (2018–present)

Open-source library for **2-2000x faster ML algorithms**:
- Works across all hardware — NVIDIA, Intel, AMD GPUs
- Used by **NASA** and **Microsoft**
- Implements optimized linear algebra routines (SVD, Cholesky, CSR)

### NVIDIA GTC 2026 Feature

Unsloth was prominently featured at NVIDIA GTC 2026 across official materials:

- Official NVIDIA blog: [Fine-Tune LLMs on RTX GPUs With Unsloth](https://blogs.nvidia.com/?p=88326)
- Technical blog: [Train LLM on Blackwell with Unsloth](https://developer.nvidia.com/blog/train-llm-on-an-nvidia-blackwell-desktop-with-unsloth-and-scale-it/)
- DGX ecosystem partner list alongside vLLM, Ollama, and LM Studio

Investment analysis scored Unsloth at **8.10/10** (highest in the OSS index):
- **Ecosystem (8.5)**: De facto community standard
- **Tech moat (8.0)**: Kernel-level optimization across 500+ architectures creates real switching costs
- **PMF (8.5)**: 150M downloads indicates infrastructure-level adoption
- **Gap**: Team scale — two founders, ~$500K raised, largest gap between project impact and organizational capacity

### Community & Education

- **GPU MODE lectures** — Educational content on ML systems and optimization
- **Hugging Face + NVIDIA collaboration** — RL training courses
- **Open-source contributions** — 19 releases, 519 PRs across `unslothai/unsloth`, `unslothai/llama.cpp`, `ggml-org/llama.cpp`, and `vllm`

## Blog / Recent Posts

| Post | Date | Topic |
|------|------|-------|
| **Qwen4-35B-A3B: How to Run Locally** (docs + X thread) | Dec 2026 | Day-zero **Unsloth Dynamic v3.1 (UD3.1)** quants for **Qwen4-35B-A3B** (35B/3B-active MoE, 1M ctx, agentic coding + vision; Qwen claims 61.8 DeepSWE v1.1 / 21.2 Terminal-Bench 4.1). **UD-Q4_K_XL = 95.0%** across GSM8K/MATH-500/CRUXEval-O/MMLU-Pro vs **95.3% BF16** (300 q × 4 samples, thinking on). **UD3.1 ported to MLX — claims 87% lower KLD than generic MLX quants.** Engram (SSD-stored hashed n-gram table, ~30% of a 4-bit quant) ships as a swappable file in BF16/Q8_0/Q5_1/IQ4_NL; KLD sweep across those precisions at 512- and 32K-context on a 12-eval suite (tool calls, chat, multilingual) → **a Q8_0 engram table cut mean KLD ~6% on UD-Q4_K_XL, and BF16 gave no further gain** (i.e. Q8_0 is the practical ceiling). RULER-style needle/variable-tracking at 32K/64K/128K: UD-Q8_K_XL (plus Q3_K_XL, IQ4_XS, Q4_K_XL) score 1.000. 3-bit runs on 18 GB RAM + 20 GB SSD engram. All figures vendor-run. [docs](https://unsloth.ai/docs/models/qwen4), [thread](https://x.com/danielhanchen/status/2128743179440767058) |
| **AMD NPU: Run Models Locally Guide** | Nov 2026 | **Unsloth Desktop now supports AMD NPUs** — collab with AMD to run local models on Ryzen AI PCs with XDNA 2 NPUs (Strix/Krackan/Gorgon Point + Strix Halo, future AMD NPU devices out of the box). Claims *"2–4× less energy per token"* vs GPUs. AMD FastFlowLM runtime, Q4NX 4-bit format, GGUF→Q4NX CPU conversion, OpenAI/Anthropic-compatible endpoints, managed+SHA-256-pinned Lemonade/FastFlowLM. [docs](https://unsloth.ai/docs/get-started/install/amd/amd-npu), AMD blog: *Unlocking the AMD Ryzen AI NPU for Unsloth Desktop* |
| **Qwen3.8-Flash-Next GGUFs + mix-n-match engrams** (docs) | Nov 2026 | Updated Unsloth Dynamic V3.1 GGUFs for Qwen3.8-Flash-Next claim 15% higher accuracy on Terminal Bench / DeepSWE at 256K context (32GB+ RAM). New guide section lets users swap the **engram** (hashed n-gram memory table) precision independently of the main quant — BF16 / Q8_0 / Q5_1 / IQ4_NL — "seamlessly", trading knowledge-table fidelity for RAM headroom on a fixed budget. [docs](https://unsloth.ai/docs/models/qwen3.8-next#mix-n-match-engrams), [HF](https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF) |
| **Sandboxing in Unsloth** (docs) | Oct 2026 | OS-level sandboxing for Studio tool calls, auto-enabled by default: MXC on Windows 11 24H2+, Bubblewrap on Linux, Seatbelt on macOS. Two modes — "low" (software string/AST/regex checks, 1-3ms) vs "high" (true OS sandbox, 50-164ms per call). Blocks rm/dd/sudo/curl/ssh/eval etc., strips secret env vars, refuses Studio credential files, caps processes/memory (8GB)/CPU (600s). Built with the Windows MXC team. [docs](https://unsloth.ai/docs/new/studio/sandboxing-in-unsloth) |
| **Inkling 1-bit GGUF Quants** | Jul 2026 | Collab with Thinking Machines: 86% smaller quantized Inkling model with multimodal support |
| **Inkling in Unsloth Studio** | Jul 2026 | Tool calling, web search, code execution, vision + audio for Inkling locally |
| **Kimi K3 GGUF Dynamic 1-bit** | Jul 2026 | 594GB dynamic quantization, custom llama.cpp fork for K3 vision, Unsloth Studio support |
| **DeepSeek-V4-Flash GGUF** | Jul 2026 | 10 quantization levels for DeepSeek-V4-Flash (284B), UD-Q8/UD-Q4/UD-IQ variants |
| **How to tune your own LLM with GRPO, Common Crawl and Unsloth** | 2025 | Production guide to fine-tuning with free Colab compute |
| **Train your own R1 reasoning model locally (GRPO)** | Feb 2025 | Reproducing DeepSeek's "aha moment" on 7GB VRAM |
| **GRPO: 90% Memory Reduction** | 2025 | Technical deep-dive into memory-efficient GRPO |
| **20x More Throughput with Unsloth x vLLM** | 2025 | 50% VRAM savings in inference via Unsloth Dynamic 4-bit quants |
| **Introducing Unsloth** | Dec 2023 | Initial launch announcement and vision |
| **Fine-tune Vision Models Now!** | 2025 | Multimodal model support announcement |

## Related People

- [[entities/andrej-karpathy]] — nanochat/auto-research; both focus on democratizing ML access
- [[entities/hynek-schlawack]] — Open-source maintenance and sustainability philosophy
- [[entities/eugene-yan]] — Applied ML practitioner sharing production ML lessons
- [[entities/daniel-van-strien]] — Hugging Face community builder

## X/Twitter Activity

Daniel is active on X/Twitter (@danielhanchen, 1,800+ followers) where he shares:
- **Unsloth product launches** — New model support, Studio features, GRPO updates
- **CUDA/Triton kernel optimization** — Technical deep-dives into memory efficiency
- **LLM fine-tuning guides** — Step-by-step tutorials for community
- **Reinforcement learning workflows** — GRPO, Online DPO, PPO, RLOO implementation details
- **New model support** — First-day support for Llama, Gemma, Qwen, DeepSeek releases
- **NVIDIA partnership** — GTC features, Blackwell optimization, DGX ecosystem
- **GGUF quantization releases** — Timely quants for major model releases (Kimi K3, DeepSeek-V4-Flash), often within days of launch
- **Community engagement** — Bug fixes, student support, answering technical questions
- **Day-zero quant requests answered in-thread** — Han personally fields requests for new hardware-targeted quants and links the resulting build (Dec 2026, see below)

### Qwen4-35B-A3B MLX 4-bit for Apple silicon (Dec 8, 2026)

Replying to a user (@allozdemir) asking the Unsloth team for *"a quantized version of Qwen 4 35B A3B optimized for a MacBook Pro with the M5 chip and 24 GB of unified memory"*, Han answered directly with the ready-made build — *"Hi yes! Would https://huggingface.co/unsloth/Qwen4-35B-A3B-MLX-4bit help — it auto loads in **Unsloth Desktop** as well if you select it!"* ([tweet](https://x.com/danielhanchen/status/2130433852569276755)). Two durable facts:

- Unsloth ships **MLX** (Apple-metal) quants of the Qwen4-35B-A3B MoE, not only GGUF — consistent with the UD3.1-to-MLX port he documented earlier (claiming **87% lower KLD than generic MLX quants**; see [[#Blog / Recent Posts|Qwen4-35B-A3B docs row]]).
- **Unsloth Desktop auto-loads** selected HF quants, i.e. the desktop app resolves community HF repos directly rather than only shipping its own catalog.

This is a support-style reply, but it is the canonical pointer for "where is the Qwen4-35B-A3B MLX 4-bit build and does Unsloth Desktop use it" — worth logging as a one-line product fact rather than a page. Context: Qwen4-35B-A3B is the open MoE tier of the [[entities/qwen|Qwen4]] line (35B total / 3B active); the 24 GB M5 constraint is exactly the consumer-hardware niche Unsloth targets.

His posting style is **technical, data-driven, and education-focused** — he shares actual benchmarks, mathematical derivations, and implementation details rather than marketing speak.

### Support routing (Dec 19, 2026)

A support-style reply in which Han directed a user to file a bug as a GitHub issue at `github.com/unslothai/unsloth/issues` ([tweet](https://x.com/danielhanchen/status/2134246232461893934)). Logged as a recurring support-handling pattern (route bug reports to the public issue tracker), not a new product fact.

### NemoChonk "overthinking" was a harness artifact, not a quant defect (Dec 24, 2026)

Han publicly debugged third-party results showing his lossless **UD-Q8_K_XL / UD-Q4_K_XL NemoChonk GGUFs "overthinking" 3–4x versus vLLM**: llama.cpp had been run with `preserve_thinking = False` while vLLM ran with `preserve_thinking = True`, so the GGUF runs had to rethink from scratch on every turn ([tweet](https://x.com/danielhanchen/status/2136129345462911311)). The offending template was pinpointed to `nemochonk_tools.jinja#L18` in NielsRogge's `harbor-hf-jobs` (Harbor on HF Jobs). Full writeup: [[queries/nemochonk-preserve-thinking-benchmarking-artifact]].

### UD-Q4_K_XL vs UD-IQ4_XS naming under review (Dec 25, 2026)

Replying to @bnjmn_marie, Han clarified the two quantization schemes referenced in the [[entities/muse-glimmer|Muse Glimmer]] INT4/NVFP4 QAT analysis ([Unsloth docs](https://unsloth.ai/docs/models/muse-glimmer#int4-nvfp4-qat-analysis)): **`UD-Q4_K_XL` = lossless INT4 GGUF**, whereas **`UD-IQ4_XS` = UD3.1 derived from BF16**. He noted the INT4 definition itself is confusing and offered to check with the Meta team, and drew a methodological distinction — **QAD minimizes KLD(BF16, Q)** while **QAT maximizes benchmark scores**. He said he is "inclined to swap `UD-Q4_K_XL` with `UD-IQ4_XS`", i.e. potentially relabel/re-promote the BF16-derived quant as the flagship lossless INT4 tier ([tweet](https://x.com/danielhanchen/status/2136383212045939163)).

Durable value: this is Han's own statement of Unsloth's **quant-tier naming semantics** (what "lossless" attaches to, and whether the reference is BF16 or the original checkpoint) and of the QAD-vs-QAT criterion the team uses to choose which quant to ship as flagship. The rename was *proposed, not announced* as of Dec 25, 2026 — treat the current labels as still authoritative until the docs change.
