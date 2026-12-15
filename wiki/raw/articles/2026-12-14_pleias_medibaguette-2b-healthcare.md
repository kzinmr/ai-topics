---
title: "Medibaguette: a pre-trained 2B model for healthcare"
source: "Pleias blog"
url: "https://pleias.ai/blog/medibaguette"
scraped: "2026-12-15T22:41:00+00:00"
lastmod: "2026-12-14T00:00:00Z"
type: "blog-post"
---

# Medibaguette: a pre-trained 2B model for healthcare

**Source**: [https://pleias.ai/blog/medibaguette](https://pleias.ai/blog/medibaguette) — Pieter Delobelle, Yannick Detrois, François Remy, **Dec 14, 2026**, 5 min read, tag: Models
**Tweet**: [@dorialexander](https://x.com/dorialexander) (Pierre-Carl Langlais, Pleias co-founder), 2026-12-15 18:42 UTC — "Since winter break is getting closer, each day a new release: we publish the winning models trained on the medical SYNTH pipeline. Straight synthetic pretraining on 17.4 million synthetic questions/answers/reasoning."

## Thesis

> "Healthcare is a very knowledge-intensive domain, and it is therefore the perfect venue to explore just how much SYNTH helps in developing tailored models. Rather than training a model for tens of trillions of general-purpose tokens, we pretrained a 2B medical model from scratch on just 100B tokens for the NVIDIA Open Model Codefest. Our Medibaguette-2b, and it beats the larger Qwen3.5 2B at Medical QA in English, demonstrating that **carefully chosen data can beat quantity**. Our model also speak fluent French, German and Dutch, while Qwen3.5 only performs well in English and Chinese. With medibaguette-2b, we were one of the 5 winning teams of the NVIDIA Open Model Codefest 2026."

Team: François Remy, Yannick Detrois, Pieter Delobelle, with **David Montero (NVIDIA)** as mentor. Presented at the **NVIDIA GTC Berlin Public Sector Forum, 2026-10-20**.

## The data

Pretrained on **two epochs of a medical SYNTH mix**, mostly self-generated:

- **medical SYNTH: 17.4M synthetic questions**, each with a reasoning trace and an answer, produced with the Pleias **SYNTH pipeline (now in beta)** from **MIRIAD** passages plus public drug leaflets and health-authority pages in **five languages**.
- **Ultra-FineWeb-L3** filtered to medical rows; **Qwen traces** from Intelligent-Internet and OpenMed.
- Synthetic QAs and varied output formats generated from the **Open-Access-Commercial subset of PubMed**.
- **TranslateGemma 12B** translated the **4.49M MIRIAD** QA pairs into French, German, Dutch.

## The architecture

Same shape as **Qwen3.5 2B**: 32 layers, hidden size 2,048, context 4,096.

- **24 layers Gated DeltaNet** (linear attention with fixed-size state), **every fourth layer full attention** (3:1 pattern).
- Before layers 1 and 19 (0-indexed): **Engram** (DeepSeek, 2026) — a **2.0B-parameter lookup-table memory**. Because it is a lookup, cost is independent of table size, so the tables make a training step only **2% slower**. Tables are not counted as active parameters: each token reads only **16 of the 15.6M rows** per Engram layer. Net: **1.97B active / 3.97B total** parameters.
- Engram keys are hashes of the last **2 and 3 token ids**, gated and added to the residual stream. Motivation is tokenizer granularity: even after training their own medical-focused BPE, terms like "acute myocardial infarction" (3 tokens) and "insuffisance cardiaque" (2 tokens) stay split — when "infarction" is current, Engram reads rows for "myocardial infarction" and "acute myocardial infarction". Per the Engram paper, a model without this memory spends its first layers assembling such terms from tokens. Single-token drug names ("metformin", "levothyroxine") are already kept whole by the tokenizer; Engram adds memory for the 2–3 token phrases around them — multi-word terms and dosage patterns like "twice daily".
- Medibaguette is Pleias' second Engram model: **Pleias-OCR** (released Dec 11, 2026, part of an "Advent of models" run) uses Engram in its handwriting modules.

## Post-training

The base model "knew more than its scores showed": it often reasoned to the right answer but failed the expected output format, or its reasoning looped to the token limit. **Two short RL rounds with TRL**, each under 4 hours on one **b300 node**:

1. Medical MCQs with a **verifiable reward**.
2. Synthetic HealthBench-style conversations with rubrics, graded by a **Gemma-4-31B judge**.

A **weighted sum of the two weight updates added to the base model** gives `medibaguette-2b-chat` (weight-merge RL, not a single sequential RL run).

## The performance

Evaluated on **9 medical MCQ benchmarks (10,963 questions)** and **HealthBench (5,000 conversations)**.

| | Base | Chat | Qwen3.5-2B (reasoning off) |
|---|---|---|---|
| Medical MCQ (9 benchmarks) | 50.9 | 55.1 | **59.4** |
| HealthBench | 34.7 | **38.8** | 34.2 |

Caveats stated by the authors: the HealthBench judge is **Gemma-4-31B, not GPT-4.1**, and it is the *same judge that supplied the RL reward in round 2*, so these HealthBench scores are **not comparable with published HealthBench numbers**. Framing: "after only 92B tokens of pretraining, mostly on medical data, medibaguette-2b-chat comes **within 4.3 points** of Qwen3.5-2B on the MCQs and scores **above** it on HealthBench, which suggests that well-chosen data can make up for much of the difference in training scale."

Note the tweet says 100B tokens ("just 100B"), the performance section says 92B tokens — same run, two roundings in the same post.

## Releases

- Models: `PleIAs/medibaguette-2b-base` (pretrained), `PleIAs/medibaguette-2b-chat` (after RL)
- Datasets: `PleIAs/medical-synth` (17.4M synthetic Qs with reasoning), `PleIAs/medical-synth-combined-dataset` (consolidated, replicates the models), `PleIAs/MIRIAD-translated` (FR/DE/NL), `PleIAs/PARHAF-translated` (NL/DE)
- Code: `Pleias/megatron-engram` — an **Engram plug-in for Megatron-LM and vLLM**

## Related posts

- **Pleias-OCR** — synthetic pretraining for document processing (Dec 11, 2026)
- **Synth-Ethics** — "One moral question, 16 different answers"
