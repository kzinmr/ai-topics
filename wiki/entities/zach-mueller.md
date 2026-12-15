---
title: Zach Mueller
type: entity
handle: "@TheZachMueller"
created: 2026-04-10
updated: 2026-12-15
tags:
  - person
  - model
  - huggingface
  - training
  - pytorch
  - optimization
  - open-source
sources:
  - raw/articles/2026-05-04_accelerate-fsdp-deepspeed-guide.md
  - transcripts/2024-01-12_maven_fsdp-deepspeed-accelerate-office-hours.md
  - https://muellerzr.github.io/
  - https://muellerzr.github.io/blog/
  - https://muellerminute.substack.com/
  - raw/articles/2026-07-13_muellerminute_learning-pi-through-force.md
  - https://huggingface.co/nvidia/DeepSeek-V4.1-Flash-1017-NVFP4
---


# Zach Mueller (@TheZachMueller)

| | |
|---|---|
| **X** | [@TheZachMueller](https://x.com/TheZachMueller) |
| **Blog** | [muellerzr.github.io/blog](https://muellerzr.github.io/blog) |
| **GitHub** | [muellerzr](https://github.com/muellerzr) |
| **LinkedIn** | [Zachary Mueller](https://www.linkedin.com/posts/zachary-mueller-135257118_today-hugging-face-accelerate-v0280-activity-7173366050145685504-Rj9j) |
| **Hugging Face** | [muellerzr](https://huggingface.co/muellerzr) |
| **Role** | Technical Lead for Accelerate, Hugging Face |
| **Known for** | Hugging Face Accelerate library, distributed training expertise, gradient accumulation research, PyTorch DDP tutorials |
| **Bio** | Zach Mueller is the Technical Lead for Hugging Face Accelerate, a library that simplifies distributed training across multiple GPUs, TPUs, and mixed-precision setups. He is widely recognized for his deep technical writing on PyTorch distributed systems, gradient accumulation optimization, and reproducible training pipelines. His blog has become a go-to resource for ML engineers looking to scale their training efficiently. |

## Overview

Zach Mueller is one of the most authoritative voices in **distributed deep learning training** within the open-source AI community. As the Technical Lead for **Hugging Face Accelerate**, he maintains the library that sits between raw PyTorch Distributed Data Parallel (DDP) and the high-level Hugging Face Trainer API, providing a flexible middle ground that makes distributed training accessible to a broad range of developers.

Accelerate has become a critical piece of infrastructure in the Hugging Face ecosystem. It is used by transformers, diffusers, peft, and countless community projects to handle multi-GPU training, mixed precision, gradient accumulation, and device placement without requiring developers to write boilerplate distributed code. Mueller's leadership has driven major releases including v0.28.0, which introduced DataLoaderConfig for future-proofing, XLA GPU support, FSDP plus QLoRA mixed precision configurability, and mpirun support for multi-CPU training via Intel collaboration.

Beyond his work on Accelerate, Mueller is known for his exceptional technical blog posts that dive deep into PyTorch distributed internals. His series on **gradient accumulation** is particularly notable for identifying and fixing subtle bugs that cause significant performance degradation in multi-GPU training setups. His post on the "dreaded drop in speed" demonstrated a 2x speedup on multi-node setups and a 25 percent speedup on single-node setups simply by correctly implementing PyTorch's no_sync context manager.

## Core Ideas

### Distributed Training Accessibility

Mueller's core philosophy with Accelerate is that distributed training should not require deep expertise in PyTorch's distributed internals. In his foundational blog post "From PyTorch DDP to Accelerate to Trainer, mastery of distributed training with ease" (Oct 2022), he walks through the full spectrum from raw DDP code to Accelerate wrappers to the Trainer API, showing how each level of abstraction reduces boilerplate while maintaining performance.

> The goal of Accelerate is to let you write training code once and run it anywhere -- single GPU, multi-GPU, TPU, or mixed precision -- without modification.

### Gradient Accumulation Optimization

Mueller's research on gradient accumulation has been highly influential. His key insight is that in distributed PyTorch training, every backward call triggers inter-GPU synchronization, which can cause massive slowdowns if not properly managed. His two-part blog series ("PyTorch, Gradient Accumulation, and the dreaded drop in speed" and "PyTorch, Gradient Accumulation, and the dreaded lack of reproducibility") identified critical bugs that affect most training frameworks.

The key findings:
1. **no_sync must wrap both forward and backward** during accumulation steps, not just backward
2. **Loss calculation must account for total items seen** across all gradient accumulation steps to ensure reproducibility
3. **gather operations across GPUs** are needed for exact reproducibility, but Accelerate's reduce utility provides a close approximation with minimal overhead

His work on this issue was conducted in collaboration with the **Unsloth team**, who had originally identified the reproducibility problem, and with colleagues **Marc Sun** and **Yoach Lacombe** on the Transformers team at Hugging Face.

### PyTorch Best Practices

Mueller consistently advocates for understanding the layers beneath abstractions. His blog posts always start with raw PyTorch code before showing how Accelerate simplifies it, ensuring that readers understand what is happening under the hood. This pedagogical approach has made his content valuable for both beginners learning distributed training and experienced engineers debugging performance issues.

## Key Work

### X Activity (Oct 2026)

- **2026-10-30**: "It's here 😍 Thank you @NVIDIAAI 🫡" announcing the arrival of NVIDIA's official
  NVFP4 quant of DeepSeek-V4.1-Flash-1017 on the Hub (96 likes / 29 bookmarks) — see
  [[events/2026-10-30-nvidia-deepseek-v4.1-flash-nvfp4]]. Consistent with his documented use of
  NVFP4 checkpoints (GLM-5.2-NVFP4) in his Pi deep-research pipeline.

### Hugging Face Accelerate

| Milestone | Version | Details |
|---|---|---|
| **DDP Tutorial Blog** | v0.23+ | From PyTorch DDP to Accelerate to Trainer |
| **DataLoaderConfig** | v0.28.0 | Deprecated legacy arguments for future-proofing |
| **XLA GPU Support** | v0.28.0 | Gradient accumulation on XLA devices |
| **FSDP plus QLoRA** | v0.28.0 | Configurable mixed precision for parameter-efficient fine-tuning |
| **mpirun Support** | v0.28.0 | Multi-CPU training via Intel collaboration |
| **notebook_launcher** | Various | Utility for starting multi-GPU training from Jupyter notebooks |

### Gradient Accumulation Research

| Post | Date | Key Finding |
|---|---|---|
| [PyTorch, Gradient Accumulation, and the dreaded drop in speed](https://muellerzr.github.io/blog/gradient_accumulation.html) | 2024 | no_sync wrapping both forward and backward yields 2x multi-node speedup |
| [PyTorch, Gradient Accumulation, and the dreaded lack of reproducibility](https://muellerzr.github.io/blog/gradient_accumulation_part2.html) | 2024 | Loss calculation must account for total items seen across grad accum steps |

The reproducibility research was particularly impactful because it addressed a subtle bug that affected gradient computation in distributed settings: since data is split across n GPUs, each GPU has no knowledge of how many total items are seen across a step, leading to inconsistent loss calculations. Mueller's solution uses Accelerate's gather and reduce utilities to fix this with minimal performance impact.

### Hugging Face Blog Contributions

Mueller is a regular contributor to the official Hugging Face blog, where his technical tutorials have been widely referenced:

| Post | Date | Upvotes |
|---|---|---|
| From PyTorch DDP to Accelerate to Trainer | Oct 2022 | 43 |
| How Accelerate runs very large models thanks to PyTorch | Sep 2022 | 16 |
| mmBERT: ModernBERT goes Multilingual | Sep 2025 | 139 |

### Community Impact

Mueller's Accelerate work underpins training infrastructure used by thousands of ML practitioners. The library is a dependency for Hugging Face Transformers, Diffusers, PEFT, and many other projects in the ecosystem. His gradient accumulation research has directly influenced how these libraries handle distributed training, with fixes propagated throughout the Hugging Face stack.

## Blog and Recent Posts

| Date | Title | Summary |
|---|---|---|
| Sep 2025 | [mmBERT: ModernBERT goes Multilingual](https://huggingface.co/blog) | Community blog post on extending ModernBERT to multilingual tasks |
| 2024 | [PyTorch, Gradient Accumulation, and the dreaded lack of reproducibility](https://muellerzr.github.io/blog/gradient_accumulation_part2.html) | Part 2 of gradient accumulation series; addresses reproducibility issues in distributed training with solutions using Accelerate gather and reduce |
| 2024 | [PyTorch, Gradient Accumulation, and the dreaded drop in speed](https://muellerzr.github.io/blog/gradient_accumulation.html) | Foundational post identifying no_sync optimization patterns that yield 2x speedup on multi-node training |
| Oct 2022 | [From PyTorch DDP to Accelerate to Trainer](https://huggingface.co/blog/pytorch-ddp-accelerate-transformers) | Comprehensive tutorial walking through all three levels of distributed training abstraction |
| Sep 2022 | [How Accelerate runs very large models thanks to PyTorch](https://huggingface.co/blog) | Technical deep-dive into Accelerate's large model handling capabilities |

## Cross-References

- [[concepts/post-training/accelerate]] — Lead developer of Hugging Face's distributed training launcher
- [[concepts/post-training/pytorch-fsdp]] — FSDP is one of the backends Accelerate supports
- [[concepts/deepspeed]] — DeepSpeed is the alternative backend Accelerate abstracts over
- [[entities/pi]] — Pi (coding-agent); Mueller migrated his "Model Memo" deep research pipeline from Claude Code to Pi
- [[concepts/glm-5-2]] — Used GLM-5.2-NVFP4 as the driver/orchestrator model in his Pi pipeline
- [[concepts/kimi-k2-7-code]] — Used Kimi K2.7 Code as the subagent retriever in his Pi pipeline

## Related People

- [[entities/tom-aarsen]] -- Both Hugging Face engineers working on core ML infrastructure; Tom focuses on embeddings while Zach focuses on training
- [[entities/hamel-husain]] -- Open-source ML tooling advocate; shared community in Hugging Face ecosystem
- **Marc Sun** -- Hugging Face Transformers team; collaborated on gradient accumulation reproducibility fixes
- **Yoach Lacombe** -- Hugging Face Transformers team; collaborated on gradient accumulation reproducibility fixes
- **Sylvain Gugger (sgugger)** -- Co-creator of Accelerate; Mueller works closely with him on the library
- **Unsloth team** -- Collaborated on gradient accumulation reproducibility research
- **Intel Corporation** -- Collaboration on mpirun support for multi-CPU training in Accelerate

## Mueller Minute Substack (2025–)

Mueller launched **The Mueller Minute** (https://muellerminute.substack.com/) in early 2025 — a weekly newsletter focused on distributed training concepts, model optimization techniques, and practical deep learning tips. As of August 2025, ~250 subscribers.

| Date | Title | Key Insight |
|------|-------|-------------|
| 2026-07-13 | [Learning `pi` through force](https://muellerminute.substack.com/p/learning-pi-through-force) | Migrated his "Model Memo" deep research pipeline from Claude Code to Pi using open-weight models (GLM-5.2-NVFP4 as driver, Kimi K2.7 Code as subagent). Self-improvement loop with reward structure (Slop Guard >70, numerical accuracy, completeness). Result: 36-page reports preferred over Claude Code's 21-page output, at fraction of API cost. [GitHub](https://github.com/muellerzr/learning-pi-through-force) |
| 2025-08-11 | [Quantization Aware Training](https://muellerminute.substack.com/p/quantization-aware-training) | QAT simulates quantization effects during training so models learn to be robust to precision loss. Results in models that quantize to INT8 with minimal accuracy degradation. Often used as final fine-tuning step after FP32 pre-training. |
| 2025-08-09 | [ZeRO-Infinity](https://muellerminute.substack.com/p/zero-infinity) | Extends ZeRO-3 with NVMe offloading. Memory-centric tiling breaks large layers into small tiles processed sequentially. Just-in-time prefetching hides latency. Enables training models far exceeding aggregate GPU capacity. |
| 2025-08-04 | [Reduce-Scattering](https://muellerminute.substack.com/p/reduce-scattering) | Collective communication combining reduce + scatter. Used in ZeRO2/ZeRO3 for efficient gradient aggregation. Each GPU gets a distinct shard of the reduced result rather than all-reduce then scatter. |
| 2025-07-25 | [CPU Offloading](https://muellerminute.substack.com/p/cpu-offloading) | Swapping model parameters/gradients/activations from GPU VRAM to CPU RAM when GPU memory is insufficient. DeepSpeed ZeRO-Infinity extends this to NVMe storage. Efficiency depends on overlapping transfers with compute. |
| 2025-07-13 | [Why We Shard Models](https://muellerminute.substack.com/p/why-we-shard-models-across-gpus-and) | 70B param model at half precision needs ~140GB for weights + ~280GB for optimizer states. ZeRO is DeepSpeed/FSDP's trick to make sharding automatic — just-in-time assembly of shards across GPUs. |

> *"ZeRO's magic is 'just-in-time assembly.' During training, every GPU keeps a tiny fraction of the total data. When a layer's weights are required, ZeRO fetches only that shard from the other GPUs (or NVMe if you're really pushed for space), runs the math, then ships the results back."* — Mueller Minute, July 2025

## Latest Blog Posts (muellerzr.github.io)

| Date | Title | Summary |
|------|-------|---------|
| 2025-09-03 | [The Workhorse is dead. Long live the Workhorse](https://muellerzr.github.io/blog/workhorse) | Follow-up to his dual 4090 build post. Details hardware evolution and lessons learned from running personal deep learning infrastructure. |
| 2025-08-13 | [Dummies Guide to Thunderbolt Clusters](https://muellerzr.github.io/blog/) | Practical guide to building multi-GPU clusters using Thunderbolt interconnects for researchers who can't afford InfiniBand. |
| 2025-07-13 | [Fine-tuning in a world of APIs](https://muellerzr.github.io/blog/) | Discusses how fine-tuning workflows have evolved with API-first model providers. |
| 2025-07-12 | [Announcing Scratch to Scale](https://muellerzr.github.io/blog/) | New course on large-scale training in the modern world. Covers everything from single-GPU experiments to multi-node distributed training. |
| 2025-04-28 | [Running HuggingChat fully locally with Docker](https://muellerzr.github.io/blog/) | Guide to self-hosting HuggingChat with Docker, emphasizing reproducibility and local-first AI deployment. |
| 2024-10-29 | [Gradient Accumulation: Reproducibility](https://muellerzr.github.io/blog/gradient_accumulation_part2.html) | Part 2 of gradient accumulation series. Addresses reproducibility bugs in distributed training. |
| 2024-06-02 | [Building a Dual 4090 Rig Under $6,000](https://muellerzr.github.io/blog/workhorse) | Detailed parts list and build guide for a dual RTX 4090 deep learning workstation. Covers P2P driver requirements, RAM sizing (≥2x VRAM), and thermal management. |

## Key Projects and Courses

| Project | Description |
|---------|-------------|
| **Scratch to Scale** | Comprehensive course on large-scale training (announced July 2025). Covers single-GPU → multi-node distributed training. Preorder pricing ~$1000 with $1500+ in compute credits. |
| **Mueller Minute** | Weekly Substack newsletter on distributed training, optimization, and deep learning infrastructure. Launched early 2025. |
| **H100 Performance Tests** | Open-source repository benchmarking T-FLOPS on 8×H100 nodes (CoreWeave). Found 25% improvement with FP8 vs BF16 on H100s. |
| **Hugging Face Docker Spaces** | Pioneered using HF Hub as Docker registry for reproducible research. Published tutorial Apr 2024. |
| **nemotron-decision-a10-kernels** (Dec 2026) | Published under the **Lambda** org as `lambda/nemotron-decision-a10-kernels`; source repo `muellerzr/nemotron-decision-a10-kernels`. Three HF-Kernels operators (`attend_last`, `scaled_mm`, `rmsnorm_quantize`) plus a Docker adapter that converts NVIDIA's `nemotron-3.5-decision-8b-nvfp4-ea3_v3.0` mixed NVFP4/FP8 weights to calibrated INT8 **at load time**, fusing residual+RMSNorm+quant. Target: ~100 ms decision latency on a single **NVIDIA A10**. See [[raw/articles/2026-12-15_huggingface_lambda-nemotron-decision-a10-kernels]]. |

## LLM Fine Tuning Course — Office Hours (Jan 2024)

Mueller was a guest on the **LLM Fine Tuning** course (Maven, taught by Dan Becker and Hamel Husain) office hours session, with Charles Frye co-hosting. Key points from the session:

- **Accelerate API design**: Gradient accumulation feature was rewritten 6-7 times under Sylvain Gugger's "no magic" philosophy — every API must be transparent and debuggable
- **GPU recommendations**: Prefers RTX A4500 over 4090 for rebuild (same VRAM, 1/4 power, 4× fit in same case). 2× RTX 4090 + FSDP for Llama 3 8B LoRA: 4-6 hours
- **FSDP vs DeepSpeed**: FSDP = all-or-nothing (model on GPU1, gradients on GPU2). DeepSpeed = per-layer offloading. "Does it all fit in memory? Use FSDP. Need offloading? Look at DeepSpeed."
- **Scaling laws**: Chinchilla still relevant for FLOP allocation, but Llama 3 showed you can train past optimal. Undertrained models are more steerable for fine-tuning
- **Learning advice**: "Just tweak with shit" — hands-on coding beats reading. Make learnings public. Community feedback via Twitter/Discord essential

**Full transcript:** [[transcripts/2024-01-12_maven_fsdp-deepspeed-accelerate-office-hours|Office Hours: FSDP, DeepSpeed and Accelerate]]

## Recent X Activity

### Dec 15, 2026 — Nemotron Decision kernels on a single A10

Mueller released his first open-source project in a while: `lambda/nemotron-decision-a10-kernels` on the Hugging Face Hub (source at `muellerzr/nemotron-decision-a10-kernels`), tagged `cuda`/`triton`/`vllm`/`int8`. His framing:

> "First OSS in a bit. I was challenged to try and get the model down to as close to 100ms on an A10 as possible. Still some room to grow, but honestly some really good latency here off such an old hardware! The @huggingface kernels"

Three HF-Kernels operators (`attend_last` single-row attention readout, `scaled_mm` INT8 GEMM with CUTLASS tile variants, `rmsnorm_quantize` fused RMSNorm+INT8 quant) plus a Docker adapter pinned to NVIDIA's Dec 4 vLLM build that converts the early-access `nemotron-3.5-decision-8b-nvfp4-ea3_v3.0` mixed NVFP4/FP8 checkpoint to calibrated INT8 at load time across the first 33 layers. The ~100 ms figure is Mueller's own claim; the Hub card publishes no latency table. Fits his standing interest in squeezing modern workloads out of older/cheaper silicon — compare [[entities/pi]] and his H100 T-FLOPS benchmarking. Full notes: [[raw/articles/2026-12-15_huggingface_lambda-nemotron-decision-a10-kernels]].

### Nov 12, 2026 — reaction to the NVIDIA CEO transition

Mueller tweeted an emotional response to Jensen Huang's resignation ("There are many emotions going
through me right now. But anger and upset are certainly a few.") alongside NVIDIA's official press
release. The event page — [[events/nvidia-ceo-transition-2026]] — covers the announcement (Huang
resigned as President/CEO/Board member effective Nov 12; CFO **Colette Kress** appointed interim
CEO; Harvey C. Jones first-ever Chair) and its aftermath, including the employee petition to bring
Huang back (Wired, Nov 13) and WSJ-reported internal friction over circular financing, which Kress
reportedly pushed to reduce.


