---
title: "BLOOM"
type: concept
created: 2026-04-25
updated: 2026-11-28
tags:
  - concept
  - model
  - foundation-models
  - open-source
  - multilingual
  - text-generation
  - open-data
  - transformer
aliases:
  - BLOOM
  - BigScience BLOOM
  - BLOOM-176B
sources:
  - https://huggingface.co/bigscience/bloom
  - https://arxiv.org/abs/2211.05102
  - https://bigscience.huggingface.co/
status: active
---

# BLOOM

**BLOOM** (BigScience Large Open-science Open-access Multilingual language model) is a **176-billion-parameter** open-access, multilingual autoregressive large language model released in **July 2022** by the **BigScience** collaborative — a one-year, open-science project involving over **1,000 researchers** from ~60 countries, hosted on Hugging Face and funded primarily by France's Open Philanthropy / CNRS / Inria ecosystem and Hugging Face.

At release, BLOOM was the **largest open-access (open-weight) language model in the world** and the flagship achievement of the BigScience workshop. It was a deliberate counterpoint to closed, proprietary frontier models: the weights, training code, training data provenance, and a detailed model card were all published for research use.

## Key Facts

| Attribute | Detail |
|-----------|--------|
| **Parameters** | 176B |
| **Architecture** | Decoder-only Transformer (GPT-style) |
| **Release** | July 2022 (HF paper Nov 2022, arXiv:2211.05102) |
| **Team** | BigScience (1,000+ researchers, 60+ countries) |
| **License** | Responsible AI (RAIL) license — open weights with usage restrictions |
| **Languages** | 46 natural languages + 13 programming languages |
| **Training data** | ~366 languages represented; 1.6TB / 384B tokens in The BigScience ROOTS corpus |
| **Compute** | 384 A100 80GB GPUs on Jean Zay (IDRIS, France) |

## Multilingual Scope

BLOOM's distinguishing feature was its genuine **multilingual breadth**, trained on 46 natural languages spanning 92% of the world's speakers — including many **low-resource languages** rarely covered by English-centric models (e.g., Yoruba, Igbo, Wolof, Swahili, and numerous Indic and African languages) plus 13 programming languages. This multilingual, inclusive-data philosophy was central to the BigScience mission.

## Training Data: The BigScience ROOTS Corpus

BLOOM was trained on **The BigScience ROOTS** corpus — a 1.6TB collection of 384B tokens assembled across 46 natural and 13 programming languages. The corpus's construction was itself a documented, transparent effort: contributors catalogued webcrawl, encyclopedic, and social/technical sources, with explicit discussion of **data governance, deduplication, and toxicity** — an unusual level of openness for a frontier model.

## Governance & Open-Science Philosophy

BigScience pioneered several practices that became reference points for the open-model movement:

- **Fully open artifacts** — weights, code, and a comprehensive model card documenting biases and limitations.
- **Inclusive, volunteer-driven research** — no single company owned the effort; governance ran through open working groups.
- **Transparent data provenance** — the ROOTS datacard documented where training data came from and what was excluded.
- **Responsible-use licensing (RAIL)** — open access paired with enumerated prohibited uses rather than a fully permissive license.

## Limitations & Legacy

- **Decoder-only GPT architecture** with a ~2k context window (small by later standards).
- **Instruction-following was limited** at launch; the community produced BLOOMZ (fine-tuned for instruction following via the BigScience "crosslingual" tuning effort).
- Superseded as the "largest open model" crown within months by models such as OPT-175B, YaLM, and later the Llama family — but BLOOM established that a distributed academic collective could build a frontier-scale open model.
- Its multilingual and data-governance emphasis remains influential for work on **low-resource languages** and **open training-data documentation** (see [[concepts/open-data]]).

## Related Concepts

- [[concepts/open-data]] — BLOOM's transparent ROOTS corpus and datacard
- [[concepts/transformer-architecture]] — the decoder-only GPT-style architecture
- [[entities/llama-3]] — later open-weight model that inherited the "largest open model" role
- [[concepts/modernbert]] — modernized open encoder (contrast: encoder vs decoder, English-only vs multilingual)
- [[concepts/transformers-library]] — the Hugging Face ecosystem that hosted BigScience

## Sources

- [BLOOM on Hugging Face](https://huggingface.co/bigscience/bloom)
- [BLOOM: A 176B-Parameter Open-Access Multilingual Language Model (arXiv:2211.05102)](https://arxiv.org/abs/2211.05102)
- [BigScience project site](https://bigscience.huggingface.co/)
