---
title: "Token Pooling (Late-Interaction Index Compression)"
type: concept
aliases:
  - token-pooling
  - hierarchical token pooling
created: 2026-04-25
updated: 2026-12-16
tags:
  - concept
  - late-interaction
  - information-retrieval
  - embeddings
  - memory-efficiency
sources:
  - raw/articles/2026-09-03_hcompany_neomme-multimodal-native-multilingual-encoder.md
  - raw/articles/modal.com--blog-kepler-case-study--1e794358.md
status: draft
---

# Token Pooling (Late-Interaction Index Compression)

## Summary

**Token pooling** is the technique of merging similar per-token embeddings in a
late-interaction (ColBERT-style) multi-vector index to shrink storage
dramatically with minimal ranking-quality loss. Because late-interaction
encoders emit one vector *per token* (vs. one pooled vector per document in
dense retrieval), their indexes are enormous — token pooling (typically
cluster + mean over neighboring token vectors) is the main lever that makes
multi-vector search practical at scale.

## The Problem It Solves

| Index type | Vectors stored | Typical size |
|---|---|---|
| Dense retrieval | 1 per document | ~KBs per doc |
| Late interaction (ColBERT-style) | 1 per token | **~1.5 MB per 2048x2048 page** (NeoMME measurement) |

A 2048x2048 document image encodes to ~4,200 float32 vectors (~2.1 MB). Without
compression, late-interaction indexes cost orders of magnitude more to store
and scan than dense indexes — the storage tax that has historically kept
multi-vector retrieval from replacing dense retrieval in production.

## How It Works

1. **Cluster + mean pooling** — group token vectors that are close in embedding
   space and replace each group with its centroid (pool factor = group size).
2. **Asymmetric quantization** — compress stored document vectors (int8 or
   binary) while keeping query vectors at high precision, since queries are
   never stored.
3. The two compose: pooling cuts vector *count*, quantization cuts *width*.

## Reference Numbers (NeoMME, H Company, Sep 2026)

From the [[events/neomme-release-sep-2026]] release (260M/800M multimodal
encoders with dual dense + late-interaction heads):

| Configuration | Size per page | Compression | Quality |
|---|---|---|---|
| Baseline float32 | ~1.5 MB | 1x | 100% nDCG@10 |
| Pool factor 10 + int8 | 39 kB | 39x | >99% |
| Pool factor 8 + int8 queries + binary docs | 6 kB | **255x** | >95% |

The pool-factor-8 / binary-doc configuration is the striking result: two-and-a-half
orders of magnitude smaller at only a 5% relative nDCG@10 loss.

## Graph Structure Query

```
[token-pooling] ──part-of──→ [concept: late-interaction-retrieval]
[token-pooling] ──enables──→ [concept: colbert] (production-scale indexes)
[token-pooling] ──exemplified-by──→ [event: neomme-release-sep-2026]
[token-pooling] ──combines-with──→ [concept: quantization]
```

## Related Concepts

- [[concepts/late-interaction-retrieval]] — the multi-vector paradigm token pooling compresses
- [[concepts/colbert]] — canonical late-interaction model family
- [[concepts/gte-moderncolbert]] — ModernColBERT variant
- [[events/neomme-release-sep-2026]] — source of the reference compression numbers

## Sources

- Raw: `wiki/raw/articles/2026-09-03_hcompany_neomme-multimodal-native-multilingual-encoder.md` (NeoMME architecture & compression tables)
- Raw: `wiki/raw/articles/modal.com--blog-kepler-case-study--1e794358.md` (token-pooling mention in a production embedding workload)
