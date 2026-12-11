---
title: "OLMo — Open Language Model"
type: concept
aliases:
  - olmo-open-language-model
  - OLMo
  - OLMo 2
  - OLMo 3
created: 2026-04-25
updated: 2026-12-11
tags:
  - concept
  - model
  - open-source
  - training
status: active
related:
  - entities/ali-farhadi
  - concepts/qlora
  - concepts/test-time-scaling
sources:
  - https://allenai.org/olmo
  - https://github.com/allenai/OLMo
  - https://arxiv.org/abs/2402.00838
  - raw/articles/2026-09-09_dwarkesh_pretraining-progress-is-mostly-data.md
  - raw/articles/2026-09-14_interconnects_open-source-ai-reading-list.md
---

# OLMo — Open Language Model

**OLMo** (Open Language Model) is a fully-open family of language models from the **Allen Institute for AI (Ai2)**. Where most "open" models release only weights (or weights + a thin model card), OLMo releases **everything**: training code, data curation pipelines, checkpoints, optimizer states, evaluation logs, and the full training recipes. This makes it the reference substrate for open *science* about LLM training rather than just open *access* to a model.

## Why "fully open" matters

The OLMo thesis is that reproducible transparency is a research contribution in itself:

- **Data**: Dolma — an auditable, ~3T-token corpus with documented filtering/deduplication stages, released alongside the model.
- **Code**: the full training stack (originally built on TRLX/JAX, later PyTorch), from tokenizer to eval harness.
- **Checkpoints & logs**: intermediate checkpoints at regular intervals plus training/validation loss curves, enabling studies of *how* a model was trained (probing, data attribution, mechanistic interpretability) rather than only *what* it can do.
- **Evaluation**: OLMES — Ai2's evaluation suite (a combination of ~10 task types) used to measure compute-efficiency gains over time.

## Lineage

| Generation | Year | Notes |
|---|---|---|
| **OLMo 1** (7B / 13B) | 2024 | First fully-open model incl. data + code (arXiv:2402.00838) |
| **OLMo 2** | 2024 | Architecture modernization: layer/QK norms, parallel attention+MLP; ships **small-model ladders** with prescribed optimal hyperparameters |
| **OLMo 3** | 2025 | Adds RL post-training / thinking variants to the fully-open lineage |

Interconnects (Nathan Lambert) lists the **Pythia → OLMo → OLMo 2 → OLMo 3** technical reports as the canonical reading path for understanding the state of the art in *fully open* model training.

## OLMo as a scientific control group

Because Ai2 publishes small-model ladders with prescribed hyperparameters, OLMo-2 is frequently used as a **fixed reference recipe** for training-dynamics ablations:

- In the Dwarkesh Patel / Ai2 "pretraining progress is mostly data" study (Sep 2026), the team swept model recipes from **GPT-2 (2019) to OLMo-2 (2025)** against data corpora from OpenWebText (~9B tokens) to UltraFineWeb, measuring year-over-year compute-efficiency gains of ~1.24x (model side) vs ~1.51x (data side). OLMo-2's layer and QK norms were among the model-side innovations measured — and its published small-model ladders let the authors skip learning-rate fitting at their ablation scale.
- **OLMoTrace** (Ai2, 2025) — a data-attribution tool released under the OLMo umbrella that reveals the origins of an open model's training data, extending the transparency thesis to provenance auditing.

## Position in the open-model ecosystem

| Model family | Openness | Steward |
|---|---|---|
| **OLMo** | Weights + data + code + logs + recipes | Ai2 (nonprofit) |
| Pythia | Weights + checkpoints + data mix (EleutherAI) | EleutherAI |
| Llama | Weights (community license), closed data | Meta |
| Mistral | Weights, closed data | Mistral AI |

OLMo's nonprofit stewardship (Ai2) and full-stack release distinguish it from corporate "open-weight" releases — a distinction central to the open-source-AI policy debates covered in [[entities/ali-farhadi]].

## Related Concepts

- [[entities/ali-farhadi]] — Ai2 CEO (through 2026, then Microsoft) and OLMo's institutional champion
- [[concepts/olmes]] (not yet a page) — Ai2's eval suite used in OLMo compute-efficiency studies
- [[concepts/test-time-scaling]] — OLMo 3 thinking variants
- [[concepts/llm-training-fundamentals]] — training-stack concepts OLMo's recipes document
- [[concepts/quantization-overview]] — contrast: open-weights-only releases vs OLMo's full release

## Sources

- [OLMo project page (Ai2)](https://allenai.org/olmo)
- [OLMo GitHub](https://github.com/allenai/OLMo)
- [OLMo paper (arXiv:2402.00838)](https://arxiv.org/abs/2402.00838)
- [[raw/articles/2026-09-09_dwarkesh_pretraining-progress-is-mostly-data]] — OLMo-2 as reference recipe in pretraining ablations
- [[raw/articles/2026-09-14_interconnects_open-source-ai-reading-list]] — fully-open technical report canon
