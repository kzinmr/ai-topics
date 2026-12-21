---
title: "Data Mixing Superscaling"
type: concept
created: 2026-12-21
updated: 2026-12-21
tags:
  - scaling-laws
  - training
  - datasets
  - optimization
  - llm-training
  - information-theory
sources:
  - raw/articles/2026-12-13_arxiv_when-does-data-mixing-superscale.md
---

# Data Mixing Superscaling

**Superscaling** — coined in [arXiv:2612.21025](https://arxiv.org/abs/2612.21025) "When Does Data Mixing Superscale?" (Chen, Goldfeder, Su, Liu, Hu; 13 Dec 2026) — describes the regime where *less mixed data gives a better learning limit than single-source data*, i.e. data mixing saves data budget rather than merely shifting the constant term of a scaling curve.

## Core idea

The paper's headline claim, as amplified by curator [[entities/gm8xx8]]:

> *"the next equalizer is not model architecture, but mastery over data behavior. source complementarity can improve the scaling exponent, not just the prefactor."*

This reframes data mixing as an **exponent-level** lever, not a prefactor-level optimization. Two sources with *identical* standalone learning curves can yield *different* mixing gains, because what matters is how their **task-relevant information overlaps** (complementarity), not their individual quality.

## Method

Results are characterized analytically through **Gaussian linear regression** — a tractable proxy that makes the scaling behavior provable rather than empirical. All results are extended to **self-supervised learning**. Numerical experiments corroborate the theory. Code is released.

## Three main results

1. **Overlap determines gains.** Sources with identical standalone learning curves give different mixing gains when their task-relevant information overlaps differently. Complementarity, not per-source quality, is the operative variable.
2. **Random acquisition can be slower than any fixed set.** Poor source combinations *slow averaged learning* under random (online) acquisition, even though almost every fixed set learns faster. Adding *independent* sources removes this slowdown; optimal *reallocation* of existing sources does **not**. (Independence, not rebalancing, is the cure.)
3. **Complementarity gaps block optimal scaling.** Even *zero-density* gaps in complementarity prevent the optimal mixed **minimax** scaling; the paper establishes sharp conditions for attaining it.

## Positioning

Sits in the scaling-laws / data-curation lineage alongside [[concepts/data-scaling-limits]] and [[concepts/data-filtering-scaling-laws]]. Where the Bitter-Lesson-for-data-filtering line argues compute overtakes hand-curated filtering, this paper gives a formal account of *when mixing itself wins* and identifies complementarity as the quantity to engineer. The exponent-vs-prefactor distinction is the practical stake: a prefactor gain is a constant-factor discount on data budget, an exponent gain changes the asymptotic return to data.

## See Also

- [[concepts/data-scaling-limits]]
- [[concepts/data-filtering-scaling-laws]]
- [[concepts/scaling-laws]]
- [[entities/gm8xx8]] — curator who surfaced the paper
