---
title: "Cross-LLM Representation Transfer (Plato's Key)"
created: 2026-12-06
updated: 2026-12-06
type: concept
tags:
  - llm-internals
  - interpretability
  - mechanistic-interpretability
  - latent-space
  - ai-research
  - stanford
confidence: medium
sources:
  - raw/articles/2026-12-06_hazyresearch_platos-key.md
---

# Cross-LLM Representation Transfer (Plato's Key)

## Overview

"Plato's Key" is a Hazy Research (Stanford) result showing that **one LLM can directly use another LLM's internal representations without gradient descent** — a single orthogonal rotation plus one global scale, fit in closed form, is sufficient. Published as a blog post on 2026-11-25 (Vivien Cheng, Jerry Liu, Morris Yau, Chris Ré) and surfaced on Hacker News on 2026-12-06 (HN 50780294, 73 points).

The work is a functional test of the **Platonic Representation Hypothesis (PRH)** — the claim that neural networks converge toward a shared representation of reality. Prior work showed separately trained models learn *geometrically similar* representations, but "similar does not mean interchangeable." Plato's Key asks whether one model can use another's representations *in place of its own* — and answers yes, via a surprisingly simple change of coordinates.

## Method: extract → map → swap

Factual recall in LLMs behaves like a **key–value lookup**: early-to-middle layers build a "key" at the last subject token ("France"), which later layers use to retrieve a "value" ("Paris") from the weights. The experiment swaps the *key*, letting the recipient's own later layers retrieve the answer:

1. **Extract** the donor LLM's hidden state at "France".
2. **Map** it into the recipient's representation space via an orthogonal **Procrustes rotation** (computed via thin SVD) plus one global scale, fit in closed form on **fewer than 5,000 training facts** both models recall.
3. **Swap** it in for the recipient's state at "Germany" — the recipient's answer flips from "Berlin" to "Paris".

## Key results

- **Scale**: 20 model pairs, 8,800 facts, 16 relations (capitals, authors, etc.), across 12 base LLMs from 8 families (1.5B–27B parameters).
- **Chaining**: an A→B→C chain of rotations retains a median **99%** of the transfer accuracy of a direct A→C rotation.
- **Compression**: a rotation fit on only the top **256 principal components** retains a median 74% of full transfer accuracy; at 16 components it collapses to 4% — suggesting factual transfer lives in a low-dimensional shared space.
- **Dark memories**: some facts a model fails to recall are nevertheless *stored* ("dark memories"). Swapping in a rotated donor key can unlock them — e.g. the recipient answers "Denis Villeneuve" for *Interstellar* with its own key, but "Christopher Nolan" (the correct answer) when the donor's rotated key is substituted. Failures of recall can be rescued **by changing the key, not the weights**.

## Interpretation

The chaining and compression results are consistent with LLMs being **rotated views of one shared, lower-dimensional space** — if true, each LLM might need just one rotation into that shared space rather than a pairwise map for every pair. The authors frame this as opening directions such as **latent communication** between models (not yet a standalone wiki topic).

**Caveats**: single first-party source (author blog), base models only up to 27B, factual-recall task only; no third-party replication yet. `confidence: medium`.

## Related

- [[concepts/mechanistic-interpretability]] — key–value lookup framing of factual recall
- [[concepts/model-merging]] — sibling space of weight-space coordinate manipulations
- [[concepts/weight-space-programming]] — adjacent direct-manipulation-of-internals paradigm
- [[entities/hazy-research]] — the Stanford lab (Chris Ré's group)
- [[concepts/ai-research-automation]]
