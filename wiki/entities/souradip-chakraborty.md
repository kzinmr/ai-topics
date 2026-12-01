---
title: "Souradip Chakraborty"
type: entity
created: 2026-12-02
updated: 2026-12-02
description: "PhD researcher at UMD (Furong Huang group); co-first author of Pedagogical RL; multi-teacher on-policy distillation and RL-for-LM researcher"
aliases:
  - Souradip Chakraborty
  - souradip
tags:
  - person
  - researcher
  - reinforcement-learning
  - ml-research
related:
  - omar-khattab
  - noah-ziems
  - pedagogical-rl
  - multi-teacher-on-policy-distillation
  - furong-huang
sources:
  - raw/articles/noahziems.com--pedagogical-rl--4d49d100.md
confidence: medium
---

# Souradip Chakraborty

**Souradip Chakraborty** is a PhD researcher at the **University of Maryland (UMD)** in **Furong Huang's** group, and **co-first author of [[concepts/pedagogical-rl|Pedagogical RL]]** (May 14, 2026) alongside [[entities/noah-ziems|Noah Ziems]], with senior authorship from [[entities/omar-khattab|Omar Khattab]] (MIT).

## Known Affiliations

| Role | Organization |
|---|---|
| PhD researcher | University of Maryland (UMD) — [[entities/furong-huang|Furong Huang]] group |
| Co-first author | Pedagogical RL (May 2026), with MIT / UMD / Notre Dame / UCF |

## Key Contribution: Pedagogical RL

The paper's core claim — that RL and on-policy distillation use privileged information (gold answers, execution feedback) to *score* rollouts but not to *find* them — is the framing Chakraborty and Ziems led. Their fix is a two-part mechanism:

1. A **spike-aware pedagogy reward** that trains a privileged self-teacher to sample the *student's nearest successes* (`q*_θ(τ|x,c) ∝ π_θ(τ|x) · R(x,c,τ)`) rather than globally plausible-but-unlearnable trajectories.
2. **Surprisal-gated assimilation** — the student updates only on tokens it can actually absorb, avoiding distributional collapse from teacher shortcuts.

Reported effect: up to ~40% relative improvement on AIME with 2-3x fewer rollouts than GRPO-style baselines.

## Research Trajectory (per coauthorship record)

Verified footprint concentrates on **RL post-training for LLMs** and **distillation under privileged information**:

- **Pedagogical RL** (2026) — sampling-side fix for the on-policy exploration bottleneck.
- Shared lineage with [[concepts/multi-teacher-on-policy-distillation|multi-teacher on-policy distillation]] work, which the Pedagogical RL paper explicitly positions against (privileged self-teacher → blind sampler critique).

> **Confidence note**: this page is built from the verified Pedagogical RL author list and affiliation block only. No independent homepage or Google Scholar profile was reachable at ingestion time (the UMD `~souradip` page returns 404; Google Scholar blocked automated access). Do not treat any claim beyond the above as established — enrich when a primary source is available.

## Related

- [[entities/noah-ziems|Noah Ziems]] — co-first author, Laude/Notre Dame
- [[entities/omar-khattab|Omar Khattab]] — senior author, MIT
- [[entities/furong-huang|Furong Huang]] — UMD advisor (coauthor)
- [[concepts/pedagogical-rl]] — the paper
- [[concepts/multi-teacher-on-policy-distillation]] — the baseline it critiques

## Sources

- `raw/articles/noahziems.com--pedagogical-rl--4d49d100.md` — author list + affiliations (MIT/UMD/ND/UCF, equal-contribution marking)
- [Pedagogical RL announcement](https://noahziems.com/pedagogical-rl)
