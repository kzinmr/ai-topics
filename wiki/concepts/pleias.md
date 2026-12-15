---
title: "Pleias"
type: concept
aliases:
  - pleias
  - PleIAs
created: 2026-04-25
updated: 2026-12-15
tags:
  - concept
  - research-lab
  - open-source
  - model
  - synthetic-data
  - pretraining
  - healthcare
sources:
  - raw/articles/2026-12-14_pleias_medibaguette-2b-healthcare.md
  - raw/articles/2026-11-14_muninn.austegard_editing-monad-weights-to-stop-loops.md
---

# Pleias

**One-line summary**: A French open-model lab (co-founded by [[entities/dorialexander]] / Pierre-Carl Langlais) whose signature method is **synthetic-data-first pretraining** — generating high-density question/reasoning/answer corpora with its SYNTH pipeline and beating scale with curation, most visibly with `medibaguette-2b` (Dec 2026), a 2B medical model trained on ~100B tokens that came within 4.3 MCQ points of Qwen3.5-2B.

## Overview

Pleias builds specialized open models rather than frontier generalists. Its published approach has two recurring ingredients:

1. **SYNTH** ([[concepts/synth]]) — a pipeline that turns authoritative source corpora into millions of synthetic question / reasoning-trace / answer triples, which are then used for *pretraining*, not only for instruction tuning.
2. **Architecture borrowing** — Pleias adopts recent public architecture ideas quickly and ships them as open tooling, e.g. an **Engram (DeepSeek, 2026) plug-in for Megatron-LM and vLLM** (`Pleias/megatron-engram`).

The lab runs public "Advent of models" release runs — in December 2026, daily releases through the winter break.

## Releases

| Release | Date | Notes |
|---|---|---|
| **medibaguette-2b** (base + chat) | Dec 14, 2026 | 2B healthcare model, one of 5 winning teams of the **NVIDIA Open Model Codefest 2026**; presented at NVIDIA GTC Berlin Public Sector Forum, Oct 20, 2026 |
| **Pleias-OCR** | Dec 11, 2026 | Document-processing model; uses Engram in its handwriting modules |
| **Synth-Ethics** | Dec 2026 | "One moral question, 16 different answers" |
| Monad weight-editing work | Nov 2026 | See [[concepts/activation-steering]], [[raw/articles/2026-11-14_muninn.austegard_editing-monad-weights-to-stop-loops]] |

## medibaguette-2b in brief

Full write-up: [[raw/articles/2026-12-14_pleias_medibaguette-2b-healthcare]].

- **Data**: 2 epochs of a medical SYNTH mix — **17.4M synthetic questions with reasoning** built from MIRIAD passages, public drug leaflets and health-authority pages in five languages; Ultra-FineWeb-L3 filtered to medical rows; Qwen traces from Intelligent-Internet/OpenMed; synthetic QAs from the Open-Access-Commercial PubMed subset; TranslateGemma 12B translated 4.49M MIRIAD QA pairs into FR/DE/NL.
- **Architecture**: Qwen3.5-2B shape (32 layers, hidden 2,048, ctx 4,096); **24 Gated DeltaNet layers + full attention every 4th (3:1)**; **two Engram table memories (2.0B params)** before layers 1 and 19, keyed on hashes of the last 2 and 3 token ids. **1.97B active / 3.97B total** parameters; the tables cost only ~2% per training step.
- **Post-training**: two short TRL RL rounds (<4h each on one b300 node) — verifiable-reward medical MCQs, then HealthBench-style synthetic conversations graded by Gemma-4-31B — combined as a **weighted sum of weight updates added to the base**.
- **Results**: 9 medical MCQs (10,963 Qs): base 50.9 / chat **55.1** vs Qwen3.5-2B 59.4. HealthBench (5,000 convs): base 34.7 / chat **38.8** vs Qwen3.5-2B 34.2. **Caveat the authors state themselves**: their HealthBench judge is Gemma-4-31B and is also the round-2 RL reward model, so these HealthBench numbers are not comparable with published ones.
- **Open artifacts**: `PleIAs/medibaguette-2b-base`, `PleIAs/medibaguette-2b-chat`, `PleIAs/medical-synth`, `PleIAs/medical-synth-combined-dataset` (replicable), `PleIAs/MIRIAD-translated`, `PleIAs/PARHAF-translated`, `Pleias/megatron-engram`.

## Open questions

- Is the "data beats scale" result generalizable outside knowledge-dense, narrow domains like medicine, where the target distribution is small enough for synthetic coverage to saturate?
- How much of medibaguette's multilingual advantage over Qwen3.5-2B (FR/DE/NL) is architecture versus the TranslateGemma-translated MIRIAD data?
- Self-judged HealthBench (same model for reward and eval) is a real circularity risk; no external judge results have been published.

## Related Pages

- [[concepts/synth]] — Pleias' synthetic-data generation pipeline (now in beta)
- [[concepts/synthetic-data]] — the broader technique family
- [[entities/dorialexander]] — co-founder, announces releases on X
- [[concepts/activation-steering]] — Monad weight editing
- [[concepts/scaling-hypothesis]] — data-quality-vs-token-count tension
