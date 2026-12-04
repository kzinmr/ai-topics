---
title: "Prelude 9B (OpenEuroLLM)"
created: 2026-12-04
updated: 2026-12-04
type: concept
tags:
  - model
  - open-source
  - open-weight
  - europe
  - small-language-model
  - multilingual
sources:
  - raw/articles/2026-12-04_openeurollm_prelude-9b.md
  - https://news.ycombinator.com/item?id=50749376
confidence: high
related:
  - [[concepts/open-weight-vs-closed-llm-gap]]
  - [[concepts/open-source-ai-must-win]]
  - [[entities/hugging-face]]
---

# Prelude 9B (OpenEuroLLM)

**Prelude 9B** is the first official model from the **OpenEuroLLM consortium** — a dense, text-only base model announced 2026-12-03 that became the #1 HN AI story of the day (~914 points). Its distinguishing feature is not benchmark performance but **radical transparency**: the release includes the base model, pre-anneal and post-anneal checkpoints, intermediate checkpoints, the *training data*, training configuration and code, W&B training logs, and evaluation results — all under **Apache 2.0**.

## Key facts

- **Architecture**: closely follows Qwen 3 — 36 layers, dense decoder-only, untied embeddings, RoPE, WSD schedule.
- **Training**: European supercomputer **Leonardo** (CINECA), 1,024 GPUs, ~10 trillion tokens.
- **Tokenizer**: 256k SentencePiece BPE trained in-house for European languages (128k variant available).
- **Context**: trained at 4K, extended to 256k tokens.
- **Data mix**: 35 languages with a European flavour — DCLM, Nemotron-CC, FinePDFs, HPLT 3.0, MultiSynt/MT, Starcoder, Olmo-mix, MegaMath, FineMath; top-level mix is 80% English/math/code.
- **Status**: instruct/aligned versions pending.

## Why it matters (HN reception)

- Commenters drew a sharp line between "open weights" (press usage) and **genuinely open source, end-to-end** — Prelude was praised as the latter.
- The published training corpus was seen as defusing the "training-data theft" argument: "I can look at the data used for this and be confident it's clear of any legal landmines."
- Comparison points raised in-thread: **AI2 Olmo** (open up to 32B) and the **Marin** community effort (up to 500B) as prior fully-open lineages.
- Open questions raised: whether focusing pretraining on European multilinguality (rather than baking instruction/reasoning/tool-use into pretraining) hurts the small-model tier; whether a "Linux-kernel-style" community LLM is feasible; calls for a GPL-equivalent copyleft for open training data.

## Related

- [[concepts/open-weight-vs-closed-llm-gap]] — Raschka's Dec 3 quantification of the open-weight lag, same news cycle
- [[concepts/open-source-ai-must-win]] — the ideological frame HN comments invoke
- [[entities/hugging-face]] — distribution channel for the checkpoints

## Sources

- https://openeurollm.eu/blog/prelude-announcement
- HN: https://news.ycombinator.com/item?id=50749376
