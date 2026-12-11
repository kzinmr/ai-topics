---
title: "LLM Training Fundamentals"
type: concept
aliases:
  - llm-training-fundamentals
created: 2026-04-25
updated: 2026-12-11
tags:
  - concept
  - training
  - reasoning
status: active
related:
  - concepts/post-training/_index
  - concepts/fine-tuning
  - concepts/olmo-open-language-model
sources:
  - https://github.com/mlabonne/llm-course
  - https://github.com/rasbt/LLMs-from-scratch
  - raw/articles/github.com--mlabonne-llm-course--dc69b86c.md
---

# LLM Training Fundamentals

**LLM training fundamentals** is the pre-post-training layer of knowledge: what it takes to build a language model from tokens to a competent base model. It is the "LLM Scientist" curriculum layer beneath [[concepts/post-training/_index|post-training]] (SFT/RLHF/RL) and above applied usage.

## The Pipeline

```
tokenizer → pretraining (next-token prediction) → ablation/scaling
          → (post-training: SFT, preference opt, RL — separate pages)
```

1. **Tokenizer**: BPE/SentencePiece training, vocabulary size vs multilingual coverage vs sequence-length efficiency trade-offs.
2. **Architecture**: decoder-only transformers — attention variants (MHA/GQA/MLA), positional encodings (RoPE and successors, see [[entities/sebastian-raschka]]'s positional-embeddings deep dive), normalization placement (pre/post/QK-norm), activation functions (SwiGLU), init schemes.
3. **Data**: the dominant lever — web scraping, deduplication, quality classifiers (FineWeb-Edu-style), and corpus mix. The 2026 measurement ([[raw/articles/2026-09-09_dwarkesh_pretraining-progress-is-mostly-data]]): **~1.51x YoY compute-efficiency gains from data vs ~1.24x from model architecture** (2019–2024 era, small-model regime).
4. **Optimization**: learning-rate schedules (with scaling laws over model size and D/N), optimizers (AdamW → Muon lineage, see [[entities/you-jiacheng]] / modded-nanogpt), batch-size warmup, gradient clipping, loss-spike handling.
5. **Distributed training**: FSDP/ZeRO sharding ([[concepts/pytorch-fsdp]]), pipeline/tensor parallelism, mixed precision, kernel-level speed (FlashAttention).
6. **Evaluation during training**: validation loss, OLMES-style task suites, downstream probes at checkpoint ladders.

## What the Fundamentals Explain About 2026 Models

- **Why architecture progress looks small at small scale**: innovations (MoE, sparse attention, norm placement, kernels) mostly *remove scaling constraints* — enabling bigger/stabler runs rather than speeding small runs (the "container ship vs sailboat" argument).
- **Why data curation flips with scale**: small models need aggressively filtered corpora; frontier models are ~100x overtrained and tolerate (even benefit from) raw volume.
- **Why reproducibility is rare**: full recipes (data mixture + hyperparameters + checkpoints) are published only by open-science efforts — [[concepts/olmo-open-language-model|OLMo]], Pythia.

## Canonical Curricula

| Resource | Focus |
|---|---|
| [mlabonne/llm-course](https://github.com/mlabonne/llm-course) | Three-track roadmap: Fundamentals → LLM Scientist → LLM Engineer; basis of the *LLM Engineer's Handbook* |
| [rasbt/LLMs-from-scratch](https://github.com/rasbt/LLMs-from-scratch) | Build GPT-style models end-to-end in PyTorch ([[entities/sebastian-raschka]]) |
| [nanoGPT / modded-nanogpt](https://github.com/KellerJordan/modded-nanogpt) | Minimal training loop + speedrun-optimized techniques |
| [[concepts/olmo-open-language-model|OLMo technical reports]] | Fully-open real training recipes |

## Related Concepts

- [[concepts/post-training/_index]] — everything after the base model
- [[concepts/reasoning-models-from-scratch-course]] — training reasoning models from zero
- [[concepts/diffusion-language-models]] — alternative training objective (mask-prediction vs next-token)
- [[concepts/llm-course-roadmap]] — wiki's roadmap index into these pages
- [[concepts/hundred-page-ml-book]] — adjacent compact-textbook pattern

## Sources

- [[raw/articles/github.com--mlabonne-llm-course--dc69b86c]] — mlabonne/llm-course README
- [rasbt/LLMs-from-scratch](https://github.com/rasbt/LLMs-from-scratch)
- [[raw/articles/2026-09-09_dwarkesh_pretraining-progress-is-mostly-data]] — data-vs-model compute efficiency study
