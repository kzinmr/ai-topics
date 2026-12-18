---
title: Tom Aarsen
type: entity
handle: "@tomaarsen"
created: 2026-04-10
updated: 2026-12-18
tags:
  - person
  - model
  - nlp
  - huggingface
  - search
  - open-source
sources: []
---


# Tom Aarsen (@tomaarsen)

| | |
|---|---|
| **X** | [@tomaarsen](https://x.com/tomaarsen) |
| **Blog** | [tomaarsen.com](https://tomaarsen.com) |
| **GitHub** | [tomaarsen](https://github.com/tomaarsen) |
| **Hugging Face** | [tomaarsen](https://huggingface.co/tomaarsen) |
| **LinkedIn** | [Tom Aarsen](https://linkedin.com/in/tomaarsen) |
| **Role** | Machine Learning Engineer and Fellow, Hugging Face |
| **Known for** | Sentence Transformers library maintainer, NLTK maintainer, SetFit, SpanMarker, attention_sinks |
| **Bio** | Tom Aarsen is a Machine Learning Engineer and Fellow at Hugging Face, where he leads the Sentence Transformers library and contributes to NLTK. Based in the Netherlands, he has built a reputation as one of the most productive maintainers in the open-source NLP ecosystem, with hundreds of commits across multiple high-impact libraries. His work on efficient text embedding, few-shot learning, and named entity recognition has shaped how developers build semantic search and retrieval systems. |

## Overview

Tom Aarsen is one of the most active and influential maintainers in the open-source NLP and embeddings ecosystem. Since late 2023, he has been the lead maintainer of **Sentence Transformers**, the most widely used library for generating text embeddings in Python. In October 2025, it was officially announced that Sentence Transformers was transitioning from Iryna Gurevych's Ubiquitous Knowledge Processing (UKP) Lab at TU Darmstadt to **Hugging Face**, with Aarsen continuing to lead the project at its new home.

Aarsen's technical contributions span an impressive breadth of libraries. Beyond Sentence Transformers, he is a maintainer of **NLTK** (the Natural Language Toolkit), the creator of **SetFit** (efficient few-shot learning with Sentence Transformers for text classification), **SpanMarker** (Named Entity Recognition using span markers), and **attention_sinks** (a technique to extend LLM context windows with constant memory usage without retraining). He has published 12 packages on PyPI and maintains 139 public repositories on GitHub.

His commitment to open-source maintenance is extraordinary. In the week of March 25 to April 2, 2026 alone, Aarsen contributed 88 commits across sentence-transformers, huggingface/transformers, huggingface/skills, and his own projects. This level of sustained output makes him one of the most prolific maintainers in the Hugging Face ecosystem.

## Core Ideas

### Semantic Search and Embeddings

Aarsen's work on **Sentence Transformers** has fundamentally shaped how developers build semantic search systems. The library provides a simple API for generating dense vector embeddings of text, which can then be compared using cosine similarity for tasks like semantic search, semantic textual similarity scoring, clustering by semantic similarity, and paraphrase mining to identify duplicate or near-duplicate texts.

Under Aarsen's maintenance, Sentence Transformers v3.0 introduced modernized training pipelines, and v4.0 and beyond brought Cross Encoder improvements and Sparse Embedding support.

### Efficient Few-Shot Learning with SetFit

**SetFit** is Aarsen's framework for efficient few-shot text classification using Sentence Transformers. It eliminates the need for large labeled datasets by using contrastive learning to generate rich embeddings from just a handful of examples. This approach has become particularly valuable for teams building classification systems without access to massive training corpora.

### Named Entity Recognition with SpanMarker

**SpanMarker** is Aarsen's library for training NER models using a span-based approach. Rather than traditional token-level labeling, SpanMarker treats entity recognition as a span classification problem, which often yields better results for complex, multi-token entities. The library has 465 stars on GitHub.

### Context Window Extension with attention_sinks

Aarsen's **attention_sinks** project addresses one of the most pressing challenges in LLM deployment: extending models beyond their original training context length without retraining. By using constant-memory attention patterns, the technique allows existing models to process much longer sequences efficiently. The repository has 736 stars on GitHub.

## Key Work

### Sentence Transformers at Hugging Face

| Milestone | Date | Details |
|---|---|---|
| **v5.4 Release** | Apr 2026 | Cross-modality and multi-modality support; modularized CrossEncoder class |
| **Flash Attention 2** | Mar 2026 | Efficiency benchmarks and documentation for FA2 integration |
| **v3.0 Training** | Late 2023 | Modernized training pipelines for Sentence Transformer models |
| **v4.0 Cross Encoder** | 2024 | Cross Encoder improvements and Sparse Embedding support |
| **HF Transition** | Oct 2025 | Official move from UKP Lab to Hugging Face |

### Open-Source Libraries

| Repository | Description | Stars |
|---|---|---|
| **attention_sinks** | Extend LLMs to infinite length without retraining | 736 |
| **SpanMarkerNER** | Named Entity Recognition using Span Markers | 465 |
| **TheNounProjectAPI** | Python wrapper for The Noun Project API | 19 |
| **nltk_theme** | Sphinx theme for NLTK | 16 |
| **module_dependencies** | Gather module dependencies of source code | 13 |
| **Inflex** | Natural Language Inflection in English | 11 |

### PyPI Packages

| Package | Description | Last Released |
|---|---|---|
| **sentence-transformers** | Embeddings, Retrieval, and Reranking | Mar 2026 |
| **nltk** | Natural Language Toolkit | Feb 2026 |
| **setfit** | Efficient few-shot learning | Aug 2025 |
| **span-marker** | Named Entity Recognition | Jan 2025 |
| **attention-sinks** | Extend LLMs beyond training length | Nov 2023 |
| **adept-augmentations** | NLP training data augmentation | May 2023 |
| **peal** | PEFT for active learning | May 2023 |
| **module-dependencies** | Module dependency analysis | Jan 2022 |

### Hugging Face Contributions

Aarsen is a **Hugging Face Fellow** since July 2023 and full-time **Machine Learning Engineer** at Hugging Face since November 2023. His contributions extend beyond his own libraries to the broader Hugging Face ecosystem, including work on huggingface/transformers, huggingface/skills, and community model evaluations.

## V-SPLADE Endorsement (July 2026)

On July 8, 2026, Tom Aarsen posted a thread on X recommending the **V-SPLADE** model family from Naver as a top choice for sparse embedding-based document retrieval:

- **[naver/splade-v3](https://huggingface.co/naver/splade-v3)**: "the best text-only sparse embedding model" (for English)
- **[naver/v-splade-quality](https://huggingface.co/naver/v-splade-quality)**: Quality-optimized variant for document retrieval
- **[naver/v-splade-efficient](https://huggingface.co/naver/v-splade-efficient)**: Efficiency-optimized variant
- **Demo Space**: [V-SPLADE Document Retrieval](https://huggingface.co/spaces/hugging-apps/v-splade-document-retrieval) — Visual document retrieval via sparse lexical vectors, free and no login required

This endorsement is notable coming from the lead maintainer of Sentence Transformers, as SPLADE represents a **sparse lexical** approach to retrieval — complementary to the dense embedding paradigm that Sentence Transformers primarily serves.

## Blog and Recent Posts

| Date | Title | Summary |
|---|---|---|
| Jul 2026 | X: V-SPLADE thread | Recommended V-SPLADE models (naver/v-splade-quality, v-splade-efficient, splade-v3) for sparse embedding retrieval |
| Oct 2025 | [Sentence Transformers is joining Hugging Face!](https://huggingface.co/blog/sentence-transformers-joins-hf) | Official announcement of the library transition from UKP Lab to Hugging Face; outlines future roadmap and thanks contributors |
| Ongoing | [tomaarsen.com](https://tomaarsen.com) | Personal blog covering NLP research, library updates, and technical deep-dives |
| Ongoing | [HF Blog contributions](https://huggingface.co/blog) | Regular technical posts on Hugging Face blog covering embeddings, training, and model optimization |

## Related People

-  -- Shared interest in open-source AI tooling; Simon frequently references Sentence Transformers in his embeddings work
-  -- Both active in the Hugging Face open-source model community
- **Iryna Gurevych** -- Original creator of Sentence Transformers at UKP Lab, TU Darmstadt; Aarsen succeeded her as maintainer
- **Nils Reimers** -- Co-creator of the original Sentence Transformers paper and library
- **Marc Sun and Yoach Lacombe** -- Hugging Face Transformers team colleagues; collaborated on gradient accumulation reproducibility research

## MTEB Leaderboard v3 (June 2026)

Tom Aarsen announced an update to the MTEB Leaderboard in June 2026, highlighting the work of Roman Solomatin, Kenneth Enevoldsen, and Isaac Chung. The new version features:

- **Speed**: Significantly faster performance than the previous version
- **Customization**: Filtering by domain, language, modality, and individual tasks
- **Transparency**: Dataset inspection, zero-shot tracking, and training data visibility
- **Model comparison**: Pin models for head-to-head analysis
- **API**: Scores available via CSV download or API endpoint

The leaderboard is available at: https://huggingface.co/spaces/mteb/leaderboard

## NeoMME Promotion (September 2026)

On 2026-09-07 Aarsen promoted **NeoMME** on X — H Company's 260M/800M
multimodal-native, multilingual encoders (Apache 2.0), fine-tunable with Sentence
Transformers. He credited model authors @tonywu_71 and @Aurelien_L_, and pointed
developers at the H Company blog post covering architecture, training, and retrieval
results ("or point your Agent at the URL"). See [[events/neomme-release-sep-2026]].

### LightOnOCR-3 figure bug spot (Oct 8, 2026)

Aarsen caught and publicly confirmed a small bug in LightOn's LightOnOCR-3 release post — the
benchmark figure's legend listed LightOnOCR-2 but the plotted bars omitted it — engaging directly
with the authors on X to confirm it was a plotting issue rather than a results problem. A nice
example of the HF maintainer community providing informal review on release posts.
See [[entities/lighton]] (LightOnOCR-3). Source: [tweet](https://x.com/tomaarsen/status/2108277298743173616).

## KURE release thread (October 23, 2026)

On 2026-10-23 Aarsen amplified **KURE (Korea University REtrieval models)** from the
NLP & AI Lab at Korea University — calling it *"the first major model suite to support
all 4 Sentence Transformers model types"*: dense, sparse, and multi-vector embeddings
plus rerankers, all for Korean & English. His thread walked through the family:
- **KURE-v3** (~1.1B dense): one 2,048d vector per text with Matryoshka support down to
  256d; in the team's Korean eval, 1,024d retains ~99% of the full-size score, halving
  vector storage with little loss. Aarsen noted it is "really good on English retrieval too."
- **KURE-v2** (154M multi-vector, Aug 2026): MultiVectorEncoder, 128d per token, MaxSim late interaction.
- **Sparse-base/nano** (SparseEncoder) and **Reranker-base/nano** (1.7B / 149M CrossEncoder,
  freshly retrained base); reranker scores are relevance logits — higher is better even when all negative.
All stages usable through Sentence Transformers. Collection: https://huggingface.co/collections/nlpai-lab/kure
See [[events/kure-korea-retrieval-suite-2026]]. Source: [thread](https://x.com/tomaarsen/status/2113607601753620588).

Also on Oct 23, in a reply to @tulkenss, Aarsen pointed users at the Sentence Transformers
**SparseEncoder pretrained models** doc page (https://sbert.net/docs/sparse_encoder/pretrained_models.html)
as the canonical place to find sparse models. Source: [tweet](https://x.com/tomaarsen/status/2113527781145682364).

## Harness Adapters launch amplification (November 6, 2026)

On 2026-11-06 Aarsen posted *"Very glad to see this is now live!"* linking the Hugging Face blog post
**"Harness adapters: Safe RL for efficient agentic development"** by the `harness-hub` team (Younes Belkada,
Lysandre Debut, Nathan Habib), quote-tweeting the announcement that training runs are streaming on a public
live dashboard. The release ships **one LoRA adapter per (base model × agent harness)** — `pi`, `opencode`,
`hermes` — trained with GRPO/RL on verifiable tasks inside *unmodified* harnesses, targeting
**fewer tool calls at equal-or-better accuracy** for local agentic development, with `safeagents` blocking
reward-hacking tool calls. Models: `LiquidAI/LFM2.5-24B-A2B`, `LiquidAI/LFM3-1.7B`, and `webAI-Official/TwIL-8B`
as a never-agentically-trained experiment. See [[events/hf-harness-adapters-launch-2026]].
Source: [tweet](https://x.com/tomaarsen/status/2118721388873998444) · [blog](https://huggingface.co/blog/harness-hub/harness-adapters).

## MinishLab "blink" — small CPU-runnable embedding models (November 18, 2026)

On 2026-11-18 Aarsen posted a five-tweet thread amplifying **blink**, a new family of small static
(lexical) embedding models from **MinishLab** by Tom Lulens (`@tulkenss`) and Thomas van Dongen
(`@thomas_v_dongen`) — "Small, accessible embedding models that you can run on CPU are always welcome."

Mechanics he highlighted:

- **No transformer forward pass**: the models look up token vectors, average them, and normalize — so inference is CPU-only and needs no deep-learning framework when loaded via **model2vec** (NumPy-only). Since blink normalizes its embeddings, a plain dot product gives cosine similarity.
- **Sizes**: ~31 MB (blink-8M, 7.68M params) and ~256 MB (blink-multilingual-64M) of float32 weights, both **MIT licensed**, evaluated at 256d.
- **Reported English quality**: 55.35 on MTEB(eng, v2) and 46.70 nDCG@10 on decontaminated BEIR; blink-8M leads the seven static models in that comparison.
- **Cross-lingual retrieval**: blink-multilingual-64M searches 100+ languages with the same API — Aarsen's demo has an English query matching Dutch and Spanish password-reset instructions above an unrelated English sentence.
- Loadable via `model2vec`, `model2vec-rs`, or **sentence-transformers** (the library Aarsen maintains) — blink ships in the [minishlab/blink HF collection](https://huggingface.co/collections/minishlab/blink).

Context: static/lexical embeddings are the efficiency extreme of the embedding-model design space Aarsen
occupies as Sentence Transformers maintainer — see [[entities/embeddings]] for the theoretical limits of
single-vector retrieval, and his earlier sparse-embedding work under *X Activity Themes*.
Source: [tweet thread](https://x.com/tomaarsen/status/2123061190209491152) ·
[blink-8M](https://huggingface.co/minishlab/blink-8M) ·
[blink-multilingual-64M](https://huggingface.co/minishlab/blink-multilingual-64M) ·
[model2vec](https://github.com/MinishLab/model2vec).
Full thread text: `raw/articles/2026-11-18_tomaarsen_minishlab-blink-static-embeddings.md`.

## SPARSEUP-v2 release amplification (November 24, 2026)

On 2026-11-24 Aarsen posted a five-tweet thread amplifying **SPARSEUP-v2** from **Linkup Research** (Thibault Formal) — "they've been killing it on sparse models!" The new learned-sparse encoder reaches **57.2 nDCG@10 on BEIR-15 at 150M params**, matching LightOn's late-interaction LateOn and beating SlideOn at ~7× fewer retrieval FLOPS, with the best MTEB(eng,v2) sparse score (59.71). A full event page exists at [[events/2026-11-24-sparseup-v2-release]]; raw: `raw/articles/www.linkup.so--introducing-sparseup-v2-by-linkup--2026-11-24.md`.

Points Aarsen singled out:
- **Sparse embedding expansion made visible**: sparse embeddings add related terms absent from the input; Linkup's [interactive Space](https://huggingface.co/spaces/Linkup-Platform/sparseup-embed-v2-visualization) shows which vocabulary terms each token activates and which shared terms drive a query–document score.
- **Buildable-on pretraining**: unlike v1 (initialized from the multi-vector LateOn checkpoint), v2 pretrains directly in the sparse modality — which beats cross-modality init — and Linkup **released the post-CPT pretrained checkpoint** so others skip the ~3.5-day/4×H100 pretraining stage.
- **Practical API**: ModernBERT-base, 8,192-token English input, **Apache 2.0**; `SparseEncoder.encode_query`/`encode_document` add the query/document prefixes for you, so raw text can be passed directly.
- Three-ingredient recipe: sparse contrastive pretraining on 665M pairs + cross-encoder distillation + Matryoshka training.

Source: [thread](https://x.com/tomaarsen/status/2125257957726392731).

## OmniDeBERTa — Knowledgator's single-trunk multimodal encoder (December 10, 2026)

Aarsen posted a **six-tweet thread** amplifying **OmniDeBERTa** from **Knowledgator** (`@knowledgator`), closing with *"Congrats to @bioMikeee and everyone at @knowledgator on the release! 👏"* ([root](https://x.com/tomaarsen/status/2131054633644957697)). Aarsen is the amplifier, not an author; his thread is the source for the throughput and interoperability framings below, which the vendor blog does not lead with.

What he singled out, in the order he led with it:

- **Cost framing**: *"Base fills in masked words to caption images or transcribe English speech without a decoder. The Discriminator learns to spot replaced tokens, giving you a backbone to fine-tune for classification or entity recognition."* — i.e. the same trunk yields both a decoder-free generator and a fine-tuning backbone.
- **Throughput**: on **one RTX PRO 6000**, the 100M model encoded **5.6× the tokens/second of EmbeddingGemma 2 at 128 tokens per text, rising to 13× at 8,192 tokens**. He also recorded the *comparison conditions* the paper used — **FlashDeBERTa** for the student models, **PyTorch SDPA** for the teacher, each at its own best batch size — a practitioner-grade caveat most amplification threads omit.
- **Shared-vector-space interop**: *"All three embedders share EmbeddingGemma 2's 768-dimensional vector space, so you can mix and match models on either side of a search."* Practically: a small OmniDeBERTa can encode queries against an **EmbeddingGemma 2-built index without re-embedding a single document**.
- **Training economics**: *"The team trained the whole family on one node with 8 GPUs in about 18 days."*

Full write-up at [[concepts/omnideberta]]; publisher page at [[entities/knowledgator]]; raw: `raw/articles/knowledgator.com--blog-omnideberta--2026-12-10.md`. Links: [blog](https://www.knowledgator.com/blog/omnideberta) · [paper](https://arxiv.org/abs/2612.11176) · [collection](https://huggingface.co/collections/knowledgator/omnideberta) · [demo](https://huggingface.co/spaces/knowledgator/OmniDeBERTa).

## SPECTER3 — Ai2's paper/patent embedders and the `ubinary` trick (December 9, 2026)

Aarsen amplified **SPECTER3** from **Ai2** with *"Nice work, Ai2! 👏"* ([post](https://x.com/tomaarsen/status/2130614544674283528)). Four variants for **paper and patent search**: three dense models (**270M, 0.6B, 4B**) plus **SPECTER3-late (0.6B)**, which *"scores matches between individual query and document tokens"* — i.e. late interaction inside the same family, so latency/quality can be traded without switching architecture families.

The detail he led the thread with was not a benchmark but a **packing trick**:

> *Set `precision="ubinary"` to pack all **1,024 dimensions into 128 bytes**. You can then rank passages by counting how many bits differ from the query. Here the exoplanet query is closer to the passage about dimming starlight (379 bits differ) than the one about galaxy masses (448).*

That is an 8× byte reduction with ranking by **Hamming-distance bit counting** instead of a float dot product — no ANN index required at small-to-mid corpus scale. Same efficiency territory Aarsen has been charting all quarter from the sparse side ([[events/2026-11-24-sparseup-v2-release]], [[concepts/gte-moderncolbert]]), reached here from the dense side. No BEIR/MTEB numbers were in the captured portion of the thread, so SPECTER3 cannot yet be placed on the small-encoder SOTA table recorded there.

Raw: `raw/articles/huggingface.co--collections-allenai-specter3--2026-12-10.md` · [collection](https://huggingface.co/collections/allenai/specter3)

## google/embeddinggemma-biomed — biomedical 0.7B embedding (December 17, 2026)

Aarsen amplified Google's first domain-specialised entry in the EmbeddingGemma line in a reply to @sundarpichai: *"Awesome! The model: [...]"* ([tweet](https://x.com/tomaarsen/status/2133621958474596789)).

> *Feature Extraction model with 0.7B parameters.* — HF page description

The model is **google/embeddinggemma-biomed** — a ~0.7B parameter biomedical text-embedding release on the Gemma / [[concepts/gemma-family]] lineage, sitting next to Aarsen's own area of work as MTEB maintainer. Notable as a signal that the embedding-tier competition is now moving into **domain-specialised small models** rather than another general-purpose frontier embedder — same territory Aarsen has been charting all quarter from the sparse side ([[events/2026-11-24-sparseup-v2-release]], [[concepts/omnideberta]], [[concepts/gte-moderncolbert]]). The HF page itself was scraped in partial form (raw model-card README is auth-gated), so benchmark numbers / license / intended-use notes are not yet on file; see `raw/articles/huggingface.co--google-embeddinggemma-biomed--2026-12-17.md`.

## X Activity Themes

- **Sentence Transformers updates** -- Release announcements, feature additions, and migration guides
- **NLP research** -- Commentary on new embedding techniques, semantic search advances, and language model capabilities
- **Library maintenance** -- Bug fixes, dependency updates, and community support across multiple open-source projects
- **Hugging Face ecosystem** -- Integration work with Transformers, Skills, and other HF libraries
- **Developer tools** -- Posts about efficient development workflows, testing strategies, and CI/CD for ML libraries
- **Technical deep-dives** -- Detailed threads on Flash Attention, cross-modality support, and sparse embeddings

## See Also

- [[huggingface]] — AI community and model hub where Tom Aarsen maintains Sentence Transformers.
- [[sentence-transformers]] — Library for text embeddings that Tom Aarsen leads as maintainer.
- [[nltk]] — Natural Language Toolkit where Aarsen is a core maintainer.
- [[semantic-search]] — Search paradigm powered by Sentence Transformers embeddings.
- [[entities/embeddings]] — Dense vector representations for text, the core of Sentence Transformers.
