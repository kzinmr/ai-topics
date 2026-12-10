---
title: "Knowledgator"
type: entity
created: 2026-05-01
updated: 2026-12-10
tags:
  - company
  - lab
  - open-source
  - nlp
aliases: ["knowledgator", "Knowledgator Engineering"]
sources:
  - https://knowledgator.com
  - https://huggingface.co/knowledgator
  - https://github.com/Knowledgator
---

# Knowledgator

**URL:** https://knowledgator.com
**HuggingFace:** https://huggingface.co/knowledgator
**GitHub:** https://github.com/Knowledgator
**Discord:** https://discord.gg/dkyeAgs9DG

Open-Source ML research company specializing in information extraction technology using encoder-based models. Known for developing and releasing the GLiNER family (NER, classification, relation extraction).

## Key Products

| Product | Domain | Foundation |
|---|---|---|
| **[[concepts/gliclass]]** | Zero-shot text classification | DeBERTa / ModernBERT |
| **GLiNER** | Zero-shot named entity recognition | Multi-task encoder |
| **GLiNER-bi-V2** | Bi-encoder NER | bi-encoder |
| **GLiNER-X** | Multilingual NER | mDeBERTa |
| **GLiNER-BioMed** | Medical NER | Domain-specific |
| **GLiNER-relex** | Relation extraction | GLiNER-derived |
| **GLiNER-Linker** | Entity linking | GLiNER-derived |
| **GLiNER-PII** | PII (Personal Identifiable Information) detection | GLiNER-derived |
| **ModernGLiNER** | ModernBERT-based NER | ModernBERT |
| **ModernGLiClass** | ModernBERT-based classification | ModernBERT |
| **LLM2Encoder** | Encoder distillation from LLMs | Distillation technique |
| **[[concepts/omnideberta\|OmniDeBERTa]]** | Multimodal (text + image + speech) embedding / captioning / transcription / segmentation | DeBERTa-style single trunk, distilled from EmbeddingGemma 2 (Dec 2026) |

## OmniDeBERTa (December 10, 2026)

Knowledgator's first **multimodal** release: a family of compact bidirectional encoders that replace the usual separate vision/audio/text towers with **one DeBERTa-style trunk**, distilled into EmbeddingGemma 2's 768-dimensional vector space. Three Embedder sizes (300M/170M/100M total; **115M/58M/30M active per input**) plus a **Base** (decoder-free captioning, transcription, phrase-grounded image segmentation) and a **Discriminator** (replaced-token detection → fine-tuning backbone for classification and NER). Apache 2.0, weights on HF, paper at arXiv:2612.11176.

The durable claims: per-modality feed-forward experts with **fixed (not learned) routing** buy three-FFN capacity at one-FFN compute; **DeBERTa's relative attention extends to 2-D image positions for free**; the trunk was trained from scratch on **~880B tokens** on a **single 8× RTX PRO 6000 Blackwell node in ~18 days**; and because student and teacher share a vector space, a small OmniDeBERTa can answer queries against an **EmbeddingGemma 2-built index without re-embedding**. Vendor-reported: 66.3 MTEB English v2 (300M), 52.6 MIEB non-OCR (91.5% of teacher at 2.7× fewer active params/image), 5.6×–13× teacher throughput at matched batch sizes.

This is the natural extension of the company's standing thesis — that cheap bidirectional encoders out-economy LLMs on extraction and classification workloads ([[concepts/gliner-model-family]], [[concepts/gliclass]]) — from text-only to any modality. Amplified by Tom Aarsen in a six-tweet thread: [[entities/tom-aarsen]].

Full detail: [[concepts/omnideberta]] · raw: `raw/articles/knowledgator.com--blog-omnideberta--2026-12-10.md`

## HuggingFace Collections

Knowledgator manages the following collections on HF:
- GLiCLass-V3 — Latest zero-shot classification models
- GLiClass-Instruct — Instruction-following optimized models
- GLiClass-Multilang — Multilingual models
- GLiNER — All NER models
- Zero-shot text classification models — Comprehensive zero-shot classification catalog
- Universal token classification — Token classification models
- Information Extraction Datasets — Information extraction datasets

- OmniDeBERTa — single-trunk multimodal encoder (text/image/speech), see [[concepts/omnideberta]]

## Related Entities
- [[entities/gm8xx8]] — Curator (tracks GLiNER/GLiClass)
