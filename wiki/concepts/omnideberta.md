---
title: "OmniDeBERTa — one bidirectional encoder for text, images and speech"
type: concept
created: 2026-12-10
updated: 2026-12-10
tags:
  - transformer
  - embeddings
  - multimodal
  - distillation
  - information-retrieval
  - nlp
  - open-source
confidence: medium
status: active
sources:
  - raw/articles/knowledgator.com--blog-omnideberta--2026-12-10.md
  - https://www.knowledgator.com/blog/omnideberta
  - https://arxiv.org/abs/2612.11176
  - https://huggingface.co/collections/knowledgator/omnideberta
related:
  - concepts/gliner-model-family
  - concepts/gliclass
  - entities/knowledgator
---

# OmniDeBERTa

**OmniDeBERTa** is a family of compact multimodal encoders from **Knowledgator** (released 2026-12-10, Apache 2.0) that replaces the usual *modality towers* of a multimodal embedding model with **a single DeBERTa-style bidirectional trunk**. One checkpoint, one tokenizer and one trunk embed, caption, transcribe and segment across text, images and speech.

- Paper: *OmniDeBERTa: Replacing Modality Towers with One Efficient Encoder* — arXiv:2612.11176
- Weights: https://huggingface.co/collections/knowledgator/omnideberta · Demo: https://huggingface.co/spaces/knowledgator/OmniDeBERTa

## The claim: modality towers, not the trunk, are what multimodal retrieval costs

Conventional multimodal embedders are assembled from separate towers. Knowledgator's teacher, **EmbeddingGemma 2**, maps text/image/audio into one 768-dimensional space but is internally a **270M text backbone + 170M vision encoder + 300M audio encoder (740M total)**, so an image costs ~300M parameters and a speech clip ~440M per forward pass. Because an embedding model runs on **every document at indexing time and every query at search time**, tower size is the deployment bill.

OmniDeBERTa keeps the teacher's vector space and drops the towers:

| Model | Total params | Active per input |
|---|---|---|
| 300M Embedder | 300M | 115M |
| 170M Embedder | 170M | 58M |
| 100M Embedder | 100M | 30M |
| **Base** | — | writes captions, transcribes speech, marks image regions from a phrase (no decoder) |
| **Discriminator** | — | learns to spot replaced tokens → backbone for classification / NER |

## Architecture in three moves

1. **Thin stems, shared trunk.** Text uses a factorised word embedding with the DeBERTa-v3 vocabulary; images are resized to 256×256 and cut into 256 16×16 patches; audio becomes a log-mel spectrogram compressed by two convolutions to one token per 40 ms. **The image and audio stems together hold 1.4M parameters.** All tokens share every attention layer, so a question attends to the image it is about.
2. **Per-modality FFN experts, fixed routing.** Each layer carries three feed-forward networks — one per modality — selected by a **fixed rule, not a learned router**. Three FFNs of capacity, one FFN of compute per token. This is where 300M total becomes 115M active.
3. **Task token at position 2**: `[EMBED]`, `[DESCRIBE]`, `[TRANSCRIBE]`, `[SEGMENT]`.

Two architectural details do the real work. **DeBERTa's purely relative attention extends to two-dimensional image positions for free** — image patches get 2-D relative positions without inventing a new positional scheme. And **masked language modelling plus cross-modal reconstruction run inside the same trunk**, which keeps token states rich enough that the *same* encoder can later write text and make token-level decisions — that is what makes Base and Discriminator possible without a decoder.

## Distillation: trained from scratch, supervised at two depths

The encoder is **trained from scratch**; EmbeddingGemma 2 is the only pretrained network used in training, and the student shares **neither its weights nor its tokenizer**. The teacher supervises two depths:

- **Layer 12** predicts discrete codes of the teacher's image/audio features for hidden patches and frames, where the codes come from clustering the teacher's separate encoder outputs — so the bottom twelve layers learn what the towers used to do.
- **The top layer** matches the teacher's pooled embedding and its neighbourhood geometry.

Post-hoc analysis shows a clean separation: **layers 1–12 are unimodal; cross-modal retrieval inside the trunk appears only in layers 13–16**, where everything is mapped into the shared space. Training consumed **~880B tokens** of text/image/speech, and the whole family was trained on **one node with 8× RTX PRO 6000 Blackwell GPUs in ~18 days**. The 170M/100M models keep half and a quarter of the 300M model's layers, distilled from it.

## Reported results (all vendor-run)

- **Text**: 300M Embedder **66.3 MTEB English v2** (−1.2 vs teacher); matches the teacher on semantic similarity, within 0.5–0.7 on pair classification, reranking, summarisation. **100M keeps 96.7% of the teacher's score at 30M active**, ranking above mini-gte (43M active) and bge-base-en-v1.5 (86M active).
- **Images**: **52.6** on MIEB English non-OCR = **91.5% of the teacher with 2.7× fewer active parameters per image**, placing it between DataComp CLIP ViT-B/32 and ViT-B/16 — both of which use dedicated vision encoders.
- **Throughput** (from the paper, via @tomaarsen): on **one RTX PRO 6000** the 100M model encoded **5.6× the tokens/second of EmbeddingGemma 2 at 128 tokens per text, rising to 13× at 8,192 tokens**. Authors used **FlashDeBERTa** for their models and **PyTorch SDPA** for the teacher, each at its own best batch size.
- **Interop**: all three embedders live in **EmbeddingGemma 2's 768-d space**, so a small OmniDeBERTa can serve queries against an EmbeddingGemma 2-built **index without re-embedding a single document**, and models can be mixed on either side of a search.

Treat every number above as **vendor-reported**; no third-party MTEB/MIEB submission is cited.

## Why it matters beyond one release

- **It is the encoder-side counter-thesis to decoder-only multimodality.** Where the field's dominant story is one autoregressive trunk consuming all modalities, OmniDeBERTa argues a *bidirectional* trunk can do the same for retrieval-and-decision workloads at a fraction of the active parameters. It is the continuation of Knowledgator's standing argument — the same one behind [[concepts/gliner-model-family]] and [[concepts/gliclass]] — that bidirectional encoders are an under-priced alternative to LLMs, now extended from text-only to any modality.
- **Shared-vector-space distillation is a deployment pattern, not just a training trick.** Aligning a small student to a large teacher's space (rather than merely its scores) lets you **swap the query encoder without rebuilding the index** — that decouples query-side cost from index-side quality, which is the practical blocker for cheaper retrieval in production.
- **MoE-without-a-router**: fixed per-modality FFN routing gets mixture-of-experts capacity with no load-balancing loss and no routing collapse risk, because the "router" is a modality label. A cheap idea worth noticing.

## Limitations

- **English-heavy claims** — the MIEB subset is English non-OCR and the transcription demo is English speech; multilingual coverage is unstated.
- Speech results are not on the scraped blog page (text + image only); arXiv:2612.11176 is the primary source for those.
- No third-party reproduction, no licence ambiguity concern (Apache 2.0) but also no independent latency table; the 5.6×/13× figures are batch-size- and kernel-matched by the authors' own choice.

## Related

- [[entities/knowledgator]] — publisher; needs an OmniDeBERTa row in its product table
- [[concepts/gliner-model-family]], [[concepts/gliclass]] — the same "cheap bidirectional encoder" thesis, text-only
- [[concepts/late-interaction-retrieval]] — the competing efficiency axis for retrieval quality
- [[entities/embeddings]] — vector-space framing of single-vector retrieval limits
