---
title: "ModernBERT"
type: concept
created: 2026-04-25
updated: 2026-11-28
tags:
  - concept
  - encoder-model
  - transformer
  - transformers
  - information-retrieval
  - embeddings
  - long-context
  - rope
  - open-source
  - model
aliases:
  - ModernBERT
  - ModernBERT-base
  - ModernBERT-large
sources:
  - https://huggingface.co/answerdotai/ModernBERT-base
  - https://huggingface.co/answerdotai/ModernBERT-large
  - https://huggingface.co/blog/modernbert
  - https://arxiv.org/abs/2412.13663
status: active
---

# ModernBERT

**ModernBERT** is a modernized, bidirectional, encoder-only Transformer (BERT-style) family released in **December 2024** as a collaboration between **Answer.AI**, **LightOn**, and friends. It brings a decade of post-BERT architectural advances to the encoder backbone, pre-trained on **2 trillion tokens** of English text and code with a native **8,192-token context length**. It is the backbone architecture behind embedding models such as IBM's [[entities/ibm-granite-embedding|Granite Embeddings]].

Where BERT (2018) was a 512-token, absolute-position, masked-LM workhorse, ModernBERT is what a BERT would look like if it were designed today: rotary positions, alternating local/global attention, Flash Attention, GeGLU activations, and long-document training. It is intended as a drop-in modernized encoder for retrieval, classification, and semantic-search workloads where decoder-only models are inefficient.

## Why It Matters

Encoder-only models remain the dominant backbone for **retrieval, ranking, classification, and embedding** tasks — areas where a bidirectional encoder outperforms a causal decoder on latency and quality per parameter. Before ModernBERT, the default encoder (BERT/RoBERTa) had not been fundamentally re-architected in years and suffered from short context, expensive padding, and outdated components. ModernBERT closes that gap and is released **open-source under Apache 2.0**.

## Architecture

ModernBERT keeps the classic Transformer-encoder skeleton but replaces nearly every dated component:

| Component | BERT (2018) | ModernBERT (2024) |
|-----------|-------------|-------------------|
| **Positional encoding** | Learned absolute positions | **Rotary Position Embeddings (RoPE)** — relative, length-extrapolatable |
| **Attention** | Full global attention | **Local–Global Alternating Attention** (mostly local, periodic global layers) |
| **Attention kernel** | Dense, padded | **Flash Attention** + **unpadding** (pack variable-length sequences) |
| **Activation** | GELU | **GeGLU** |
| **Normalization** | Post-LN | **Pre-LN** |
| **Context length** | 512 | **8,192 native** |
| **RoPE base** | — | Tuned **7e8 base frequency** for long-document extrapolation |

- **Rotary Positional Embeddings (RoPE)** provide long-context support and better length generalization than learned absolute positions. See [[concepts/positional-embeddings]].
- **Local–Global Alternating Attention** restricts most layers to a local sliding window and interleaves periodic full (global) attention layers — preserving long-range access while cutting the quadratic cost over long inputs.
- **Unpadding + Flash Attention** removes padding waste and fuses attention kernels, yielding large throughput gains during both training and inference.

## Model Variants

| Variant | Layers | Parameters | Context | License |
|---------|--------|-----------|---------|---------|
| **ModernBERT-base** | 22 | ~149M | 8,192 | Apache-2.0 |
| **ModernBERT-large** | 28 | ~395M | 8,192 | Apache-2.0 |

## Training

- Pre-trained on **~2 trillion tokens** of English text and source code — the code-heavy mix makes it strong at code retrieval and hybrid text+code semantic search.
- Training used Flash Attention, unpadding, and long-document packing to hit the 8k native context efficiently.
- Available from `transformers >= 4.48.0` (`AutoModelForMaskedLM` / `fill-mask` pipeline); Flash Attention 2 recommended for best efficiency.

## Evaluation & Adoption

ModernBERT reports strong results across **MTEB**-style retrieval, classification, and QA tasks relative to its size, and its long native context removes the truncation handicap that plagued older encoders on document retrieval. Adoption signals include:

- **IBM Granite Embeddings** — uses ModernBERT-base as backbone with Matryoshka Representation Learning (see [[entities/ibm-granite-embedding]]).
- **`gte-reranker-modernbert-base`** (Alibaba-NLP) — a widely-used text-ranking/reranker model built on the ModernBERT backbone.
- Popular sentence-transformer fine-tunes (e.g. MSMARCO variants) on top of ModernBERT-base.

It is a frequent backbone choice across the late-interaction / retrieval ecosystem alongside [[concepts/colbert|ColBERT]] and [[concepts/gte-moderncolbert|GTE-ModernColBERT]].

## Limitations

- **English + code only** — no multilingual pretraining (contrast with BLOOM / multilingual encoders).
- **Masked LM at base** — retrieval/qa/classification require fine-tuning; it is not a zero-shot generative model.
- 8k native context is long for an encoder but still bounded; very long documents may require chunking or a dedicated long-context retrieval approach.

## Related Concepts

- [[concepts/information-retrieval]] — the primary application domain
- [[concepts/colbert]] — late-interaction retrieval built on encoder backbones
- [[concepts/gte-moderncolbert]] — LightOn's ModernBERT-based late-interaction model
- [[concepts/positional-embeddings]] — RoPE, a core ModernBERT component
- [[concepts/transformer-architecture]] — the underlying architecture family
- [[concepts/mteb]] — the benchmark suite where encoders are compared
- [[concepts/embeddings]] — embedding models frequently use ModernBERT backbones
- [[entities/lighton]] — co-developer of ModernBERT
- [[entities/ibm-granite-embedding]] — production embedding family built on ModernBERT

## Sources

- [ModernBERT-base on Hugging Face](https://huggingface.co/answerdotai/ModernBERT-base)
- [ModernBERT-large on Hugging Face](https://huggingface.co/answerdotai/ModernBERT-large)
- [Introducing ModernBERT (Hugging Face blog)](https://huggingface.co/blog/modernbert)
- [ModernBERT & ModernBERT2 arXiv preprint (2412.13663)](https://arxiv.org/abs/2412.13663)
