---
title: "SYNTH"
type: concept
aliases:
  - synth
  - Pleias SYNTH
created: 2026-04-25
updated: 2026-12-15
tags:
  - concept
  - synthetic-data
  - pretraining
  - open-source
sources:
  - raw/articles/2026-12-14_pleias_medibaguette-2b-healthcare.md
---

# SYNTH

**One-line summary**: Pleias' data-generation pipeline (in beta as of Dec 2026) that converts authoritative source corpora into millions of synthetic *question + reasoning trace + answer* triples — and, distinctively, feeds them into **pretraining** rather than only into instruction tuning.

## Overview

Most synthetic-data practice treats generated Q/A pairs as post-training material. SYNTH's bet is that in **knowledge-intensive domains** a synthetic corpus can carry a large share of the *pretraining* budget: generate questions with reasoning traces from authoritative passages, then pretrain on them directly. The claimed payoff, from the medical run, is that a 2B model pretrained on ~100B tokens of mostly synthetic medical data came within 4.3 points of Qwen3.5-2B on 9 medical MCQ benchmarks and beat it on HealthBench — "carefully chosen data can beat quantity". See [[concepts/pleias]] → medibaguette-2b and [[raw/articles/2026-12-14_pleias_medibaguette-2b-healthcare]].

## How the medical SYNTH mix was built (Dec 2026)

- **17.4M synthetic questions**, each with a reasoning trace and an answer, generated with SYNTH from **MIRIAD** passages plus public drug leaflets and health-authority pages in **five languages**.
- **Ultra-FineWeb-L3** filtered down to medical rows as generic pretraining filler.
- Existing open traces reused rather than regenerated: **Qwen traces** from Intelligent-Internet and OpenMed.
- Additional synthetic QAs and varied output formats generated from the **Open-Access-Commercial subset of PubMed**.
- **TranslateGemma 12B** translated 4.49M MIRIAD QA pairs into French, German and Dutch — multilingual coverage bought with translation, not with native-language scraping.
- Everything consolidated and released as `PleIAs/medical-synth` and `PleIAs/medical-synth-combined-dataset` (sufficient to replicate the models).

## What SYNTH is not (from the same release)

- Not a substitute for the architecture work: medibaguette still needed **Gated DeltaNet + full attention (3:1)** and two **Engram** table memories; SYNTH supplied the data, not the compute-efficiency story.
- Not self-evaluating: the HealthBench scores used a Gemma-4-31B judge that also supplied the round-2 RL reward — a circularity the authors disclose, so SYNTH-trained model scores need an external judge before comparison with published numbers.

## Open questions

- Where is the domain ceiling? Medicine has a bounded, citable evidence base; it is unclear how the same recipe behaves in domains where ground truth is contested or scarce.
- Reasoning-trace provenance: the traces come from a frontier teacher via SYNTH. How much of the distilled capability is the teacher's, and does that bound the student on out-of-corpus questions?
- Ratio sensitivity: the medical run mixed synthetic and non-synthetic rows (Ultra-FineWeb-L3, reused Qwen traces) with no published ablation of the synthetic fraction.

## Related Pages

- [[concepts/pleias]] — the lab behind SYNTH
- [[concepts/synthetic-data]] — broader technique family, including distillation and self-instruct
- [[concepts/scaling-hypothesis]] — data quality vs token count
- [[entities/dorialexander]] — announces SYNTH-trained releases
