---
title: "OmniDeBERTa — one small BERT-like encoder for text, images and speech (Knowledgator)"
source: https://www.knowledgator.com/blog/omnideberta
domain: knowledgator.com
captured: 2026-12-10
captured_by: x-accounts-scan (@tomaarsen thread)
type: vendor-blog
---

# OmniDeBERTa: one small BERT-like encoder for text, images and speech

**Publisher**: Knowledgator (`@knowledgator`), the open-source ML research company behind GLiNER / GLiClass.
**Blog**: https://www.knowledgator.com/blog/omnideberta (captured 2026-12-10)
**Paper**: https://arxiv.org/abs/2612.11176 — *OmniDeBERTa: Replacing Modality Towers with One Efficient Encoder*
**Weights**: https://huggingface.co/collections/knowledgator/omnideberta · **Demo**: https://huggingface.co/spaces/knowledgator/OmniDeBERTa
**Amplified by**: Tom Aarsen (@tomaarsen), 6-tweet thread, 2026-12-10 — root https://x.com/tomaarsen/status/2131054633644957697

## The problem: modality towers dominate the cost of multimodal embedding

Multimodal embedding models are normally assembled from separate towers — a language model plus a vision encoder plus an audio encoder — so hundreds of millions of parameters run per input. Knowledgator's framing of why that matters operationally:

> "The embedding model is called on every document at indexing time and on every query at search time, so its size and speed decide what such a system costs to run."

The teacher they distil from, **EmbeddingGemma 2**, maps text, images and audio into one 768-dimensional space, but internally it is a **270M text backbone with a 170M vision encoder and a 300M audio encoder in front of it — 740M parameters total**. Every image or audio clip passes through its own encoder *and then* the text model, so an image costs ~300M parameters and a speech clip ~440M.

OmniDeBERTa's goal: **the same vector space at a much smaller cost**.

## Architecture: one trunk, one expert per modality

A single bidirectional transformer reads text, images and audio **in one sequence**. Each modality enters through a thin stem:

- **Text** — factorised word embedding using the DeBERTa-v3 vocabulary.
- **Image** — resized to 256×256 and cut into **256 patches of 16×16**; patches get two-dimensional relative positions, which DeBERTa's purely relative attention extends naturally.
- **Audio** — log-mel spectrogram compressed by two small convolutions into **one token per 40 ms**.
- The image and audio stems together hold only **1.4M parameters**.

All tokens share every attention layer, so a question can attend to the image it is about and a caption to the patches it describes. In every layer **each modality has its own feed-forward expert, selected by a fixed rule rather than a learned router** — three FFNs of capacity per layer, but each token passes through only one. That is how 300M total parameters come down to **115M active per input**.

A task token at position 2 tells the model what to do: `[EMBED]`, `[DESCRIBE]`, `[TRANSCRIBE]`, `[SEGMENT]` (mask of image patches a phrase refers to). One checkpoint, one tokenizer, one trunk for all of it.

## Family and distillation

| Model | Total params | Active per input |
|---|---|---|
| OmniDeBERTa 300M Embedder | 300M | 115M |
| OmniDeBERTa 170M Embedder | 170M | 58M |
| OmniDeBERTa 100M Embedder | 100M | 30M |
| OmniDeBERTa **Base** | — | writes captions, transcribes speech, marks image regions from a phrase |
| OmniDeBERTa **Discriminator** | — | trained to spot replaced tokens; backbone for classification / entity recognition |

All released **Apache 2.0**. The encoder is **trained from scratch** — EmbeddingGemma 2 is the only pretrained network used in training, and the student shares neither its weights nor its tokenizer. The teacher supervises two depths:

1. **Layer 12** predicts discrete codes of the teacher's image/audio features for hidden patches and frames (codes come from clustering the teacher's vision and audio encoder outputs) — so the first twelve layers learn what the teacher's separate encoders do.
2. **The top layer** matches the teacher's pooled embedding and its neighbourhood arrangement.

Post-hoc analysis shows a clean division of labour: **layers 1–12 encode each modality; cross-modal retrieval inside the trunk appears only in layers 13–16**, where everything is mapped into the shared space. Masked language modelling and cross-modal reconstruction run in the same trunk, which keeps token states rich enough to later write text and make token-level decisions.

**Training scale**: the base model saw **~880B tokens** of text, image and speech data; the whole family was trained on **a single node with 8× NVIDIA RTX PRO 6000 Blackwell GPUs in ~18 days**. The 170M and 100M models keep half and a quarter of the 300M model's layers and are distilled from it.

## Results (all vendor-reported, Knowledgator blog)

- **Text** — 300M Embedder: **66.3 on MTEB English v2**, 1.2 points below the teacher's public result; matches the teacher on semantic similarity and is within 0.5–0.7 points on pair classification, reranking and summarisation. The **100M** model keeps **96.7%** of the teacher's score with 30M active parameters and ranks above mini-gte and bge-base-en-v1.5 (43M and 86M active). Some similar-size text-only models score higher — but they encode only text.
- **Images** — on MIEB's English non-OCR tasks, the 300M Embedder scores **52.6**, i.e. **91.5% of the teacher with 2.7× fewer active parameters per image**, placing it between DataComp CLIP ViT-B/32 and ViT-B/16 (which use dedicated vision encoders).
- **Throughput** (Aarsen's thread, from the paper) — on **one RTX PRO 6000**, the 100M model encoded **5.6× as many tokens/second as EmbeddingGemma 2 at 128 tokens per text, rising to 13× at 8,192 tokens**. The authors used **FlashDeBERTa** for their models and **PyTorch SDPA** for the teacher, each at its own best batch size.
- **Interoperability** (Aarsen's thread) — all three embedders share **EmbeddingGemma 2's 768-dimensional space**, so you can mix and match models on either side of a search: a small OmniDeBERTa can encode queries for an index built with EmbeddingGemma 2 **without re-embedding a single document**.

## Why this fits the encoder line the wiki already tracks

Knowledgator's prior releases (GLiNER, GLiClass, ModernGLiNER, LLM2Encoder) all argue for **bidirectional encoders as a cheap alternative to LLMs** for extraction and classification tasks — see [[concepts/gliner-model-family]] and [[concepts/gliclass]]. OmniDeBERTa extends that thesis from *text-only* to *any-modality* retrieval and token-level decisions, while adding a genuinely architectural claim: **relative attention (DeBERTa) generalises to 2-D image positions for free**, which is what lets one trunk replace three towers.

The **Base/Discriminator** split is the classic DeBERTa recipe re-used across modalities — masked filling gives generation-like behaviour (captions, transcripts) without a decoder, and a replaced-token Discriminator gives a fine-tuning backbone for classification and NER. The practical consequence for retrieval stacks: one Apache-2.0 checkpoint can serve embedding, captioning, transcription and segmentation on CPU-adjacent hardware budgets.

## Notes / gaps

- All benchmark and speed figures are **vendor-run and vendor-reported**; no third-party MTEB/MIEB submission is cited.
- Speech results are not reproduced on the blog page scraped this run (text and image numbers only); the arXiv paper (2612.11176) is the primary source for those.
- English-only claims are explicit for the MIEB subset and the transcription demo; multilingual coverage is not stated.
- Aarsen is the **amplifier**, not an author. His thread is the source for the throughput and interoperability framings quoted above.
