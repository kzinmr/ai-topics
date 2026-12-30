---
title: "Perplexity pplx-embed"
created: 2026-12-30
updated: 2026-12-30
type: entity
tags:
  - entity
  - model
  - search
  - rag
  - open-source
  - late-interaction
  - multimodal
aliases:
  - pplx-embed
  - pplx-embed-v2-late
  - pplx-embed-v2-late-9b
  - pplx-embed-v2-late-0.6b
sources:
  - https://huggingface.co/perplexity-ai/pplx-embed-v2-late-9b
  - path: raw/articles/2026-12-30_huggingface_pplx-embed-v2-late-9b.md
  - https://arxiv.org/abs/2610.29523
  - https://www.perplexity.ai/hub/blog/multimodal-embeddings-beyond-a-single-vector
related:
  - perplexity
  - denseon-lateon
  - embeddings
related_concepts:
  - late-interaction-retrieval
  - colbert
  - pylate
---

# Perplexity pplx-embed

**pplx-embed** is [[entities/perplexity|Perplexity]]'s family of open-weights retrieval / embedding models, released on the Hugging Face Hub under `perplexity-ai/`. The **v2-late** generation (2026) is a set of **multimodal late-interaction (ColBERT-style) retrievers** for text, images and visual documents — the strongest open retrievers recommended by [[entities/late-interaction|Late Interaction]] in late December 2026.

## Model family

| Model | Params (active) | Type | Dim | License |
|-------|-----------------|------|-----|---------|
| `pplx-embed-v1` | 596M | dense (single-vector) | — | — |
| `pplx-embed-v2-late-0.6b` | ~600M (340M active) | multi-vector late interaction | 128 / token | MIT |
| `pplx-embed-v2-late-9b` | ~9B (7.4B active) | multi-vector late interaction | 128 / token | MIT |

HF model-card metadata for `pplx-embed-v2-late-9b`: created 2026-07-20, last modified 2026-10-22, 50 likes / 745 downloads, tags `sentence-transformers`, `qwen3_5`, `mteb`, `multilingual`, `arxiv:2610.29523`.

## Architecture

- **Backbone**: Qwen3.5 converted to **bidirectional attention** (a ColBERT-style requirement — causal-only encoders underperform for MaxSim scoring).
- **Scoring**: one **128-dim vector per token**, query–document similarity via **MaxSim** ([[concepts/late-interaction-retrieval|late interaction]]).
- **Shared embedding space across sizes**: the 0.6B model can query an index built with the 9B model — a cheap-query / expensive-index serving pattern.

## Training

- Distilled from an **internal 18B ColBERT teacher** trained on pair + triplet data.
- Distillation objective is **token-level, LEAF-style** (ACL 2026 long paper 2008).
- 0.6B: full fine-tune. 9B: last **eight transformer layers fully fine-tuned**, remaining transformer layers and the vision encoder adapted with **LoRA**.

## Benchmarks (Public ViDoRe v3, nDCG@10)

| Model | Image | Markdown |
|-------|-------|----------|
| pplx-embed-v2-late-0.6b | 62.3 | 61.2 |
| pplx-embed-v2-late-9b | **65.2** | **64.7** |

## Positioning vs other open retrievers

- The 596M dense **pplx-embed-v1** was already a top BEIR entry at sub-1B scale — it beat the 149M [[entities/denseon-lateon|DenseOn]] (56.47 vs 56.20 NDCG@10) and remained the largest model ahead of LateOn after BEIR decontamination ([[entities/denseon-lateon#Decontamination Results]]).
- v2-late moves Perplexity from the dense lane into the **multi-vector / ColBERT lane**, adding image + visual-document inputs (ViDoRe) rather than competing on BEIR text alone.
- Compared with LightOn's sub-150M ColBERT line ([[entities/denseon-lateon|LateOn]], [[concepts/pylate|PyLate]]), pplx-embed-v2-late trades much larger parameter counts for multimodality and document-image retrieval.

## Usage notes

- Requires `sentence-transformers >= 6.0.0` and `transformers >= 5.4.0`; loaded via `MultiVectorEncoder` (native ST modules, no `trust_remote_code` custom code).
- Text-only and image-only batches must be encoded in **separate calls**; mixed text+image inputs unsupported.
- **PyLate gotcha**: PyLate inserts Q/D markers at position 2, while this model expects them **first** — cross-library reuse needs an adjustment.

## Sources

- Model card: https://huggingface.co/perplexity-ai/pplx-embed-v2-late-9b (raw captured at `raw/articles/2026-12-30_huggingface_pplx-embed-v2-late-9b.md`)
- Technical report: Krimmel et al., *pplx-embed-v2-late Technical Report*, arXiv:2610.29523 (2026)
- Perplexity blog: "Multimodal embeddings beyond a single vector" (JS-gated; not scraped 2026-12-30)
- Surfaced via X: @lateinteraction recommendation, 2026-12-26
