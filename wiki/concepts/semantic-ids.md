---
title: "Semantic IDs"
created: 2026-06-08
updated: 2026-12-02
type: concept
tags:
  - semantic-ids
  - generative-retrieval
  - model
  - search
  - tokenization
  - rag
  - dense-retrieval
sources:
  - raw/articles/2025-09-18_spotify-research_semantic-ids-generative-sr.md
---

# Semantic IDs

Semantic IDs are a method of representing items as discrete token sequences derived from learned embeddings, designed for use in LLM-based generative retrieval and recommendation systems. Unlike traditional approaches that assign unique or sequential identifiers to items, Semantic IDs encode meaningful semantic relationships — items with similar embeddings share token prefixes, enabling generalization to unseen items and better handling of cold-start scenarios.

## How Semantic IDs Work

1. **Embedding**: Items are encoded into dense vector representations using a model (content-based, search-tuned, or recommendation-tuned)
2. **Discretization**: Continuous embeddings are converted to discrete token sequences, typically using **RQ-KMeans** (Residual Quantization with K-Means clustering) or similar hierarchical quantization
3. **Generation**: An LLM generates these token sequences autoregressively as item identifiers in search/recommendation tasks

The key insight is that the *quality* of the Semantic IDs depends entirely on the underlying embedding space. Different task objectives (search vs. recommendation) produce fundamentally different token assignments.

## Approaches to Multi-Task Semantic IDs

When building a unified generative model for both search and recommendation, several strategies exist for constructing shared Semantic IDs:

| Approach | Description | Trade-off |
|----------|-------------|-----------|
| **Task-specific** | Separate Semantic IDs per task | Best single-task performance, poor cross-task generalization |
| **Separate tokens** | Each task has its own ID token set | No shared structure between tasks |
| **Fused SVD** | Embeddings reduced and concatenated | Moderate cross-task transfer |
| **Multi-task bi-encoder** | Joint fine-tuning for both tasks | Pareto-optimal balance across tasks |

Spotify Research (Penha et al., RecSys 2025) showed that multi-task bi-encoder Semantic IDs achieve the best trade-off on the Pareto frontier — no other cross-task method can improve one task without degrading the other.

## Relation to Generative Retrieval

Semantic IDs are a core component of the **generative retrieval** paradigm, where an LLM directly generates item identifiers rather than performing traditional index-based retrieval. This connects to:

- [[concepts/dense-retrieval]] — Semantic IDs encode dense embeddings into discrete tokens
- [[concepts/information-retrieval]] — Generative retrieval is an emerging subfield of IR
- [[concepts/tokenization]] — RQ-KMeans and similar methods are specialized tokenization for item representations
- [[entities/embeddings]] — The quality of the embedding space directly determines Semantic ID effectiveness

## Reception & teaching (2026)

- **Dec 2, 2026 — Maven lesson with Kim Falk.** [[entities/doug-turnbull]] promoted a free
  60-minute Maven session, **"Semantic IDs for Generative Recommender Systems"** (Dec 4, 2026,
  175 registered), taught by **Kim Falk** — principal-level recommender systems practitioner,
  Industrial PhD candidate at the University of Gothenburg (bandit-based exploration /
  long-term effects), ACM RecSys Industry Track co-chair, UMAP 2026 Industry Track Chair, and
  author of *Practical Recommender Systems* (Manning 2019) plus the finishing
  *AI Recommender Systems*.
  Syllabus positions the topic as a **paradigm shift in recsys**, not a technique: *"Recsys is
  moving beyond separate retrieval and ranking models toward systems that can generate items
  directly. Semantic IDs make that possible by giving LLMs a vocabulary for products, content,
  and other catalog entities."* The stated practitioner takeaway is evaluative — *"where
  generative models can outperform—or complement—traditional systems"* — i.e. the course sells
  a decision framework, not a recommendation to replace ranking.
  https://maven.com/p/5fb298/semantic-i-ds-for-generative-recommender-systems ·
  [tweet](https://x.com/softwaredoug/status/2128143985029808493) ·
  raw: [[raw/articles/maven.com--semantic-ids-for-generative-recommender-systems--3000c36f]]
  The presence of a dedicated commercial course on this in late 2026 is a market signal that
  Semantic IDs have moved from paper topic (Spotify, Google) to a skill practitioners are
  expected to buy.

## Open Questions

- Can Semantic IDs scale to billions of items while maintaining quality?
- How do Semantic IDs interact with [[concepts/rag-systems]] pipelines?
- What is the optimal granularity of the discrete token vocabulary?
- Can hierarchical Semantic IDs capture multi-faceted item semantics (genre + style + recency)?
- How do Semantic IDs compare to traditional inverted index approaches in production latency?
