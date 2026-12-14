---
title: Daniel van Strien
type: entity
handle: "@vanstriendaniel"
created: 2026-04-10
updated: 2026-12-14
tags:
  - person
  - model
  - huggingface
  - education
  - training
  - open-source
sources:
  - https://danielvanstrien.xyz/ai-patterns-for-glam/
  - https://danielvanstrien.xyz/ai-patterns-for-glam/intro.html
  - https://github.com/davanstrien/polars-hf
  - https://github.com/davanstrien/uv-scripts-for-ai
  - raw/articles/2024-01-24_hamel-husain_creating-curating-cleaning-data-for-llms
  - raw/articles/2026-08-19_vanstriendaniel_bl-book-images-crop-search.md
  - raw/articles/2026-08-25_vanstriendaniel_britannica-illustrated-pages.md
  - raw/articles/2026-10-02_huggingface.co_jobs-training.md
  - https://huggingface.co/spaces/davanstrien/historical-illustration-search
  - https://huggingface.co/docs/hub/jobs-training
  - raw/articles/github.com--davanstrien-curation-decision-recipe--2026-10-29.md
  - https://github.com/davanstrien/curation-decision-recipe
  - https://huggingface.co/spaces/davanstrien/prelinger-moments-space
  - https://github.com/davanstrien/saturate
  - https://github.com/davanstrien/ocr-bench
  - https://huggingface.co/datasets/biglam/britannica-illustrated-pages/viewer/captions
  - https://huggingface.co/small-models-for-glam/historic-newspaper-photo-detector-rfdetr
  - https://huggingface.co/small-models-for-glam/historic-newspaper-photo-detector-dfine
---

## Related Entities

- [[entities/martin-kleppmann]]


# Daniel van Strien (@vanstriendaniel)

| | |
|---|---|
| **X** | [@vanstriendaniel](https://x.com/vanstriendaniel) |
| **Blog** | [danielvanstrien.xyz](https://danielvanstrien.xyz) |
| **GitHub** | [davanstrien](https://github.com/davanstrien) |
| **Role** | Machine Learning Librarian at Hugging Face |
| **Known for** | Datasets curation, synthetic data pipelines, GLAM AI integration, reasoning datasets, [[concepts/ai-patterns-for-glam\|AI Patterns for GLAM]] book |
| **Bio** | Daniel van Strien is a Machine Learning Librarian at Hugging Face, where he focuses on datasets, data infrastructure, and making ML accessible. He previously worked at the British Library on the Living with Machines project and has a background in economic and social history, libraries, and digital humanities. |

## Overview

Daniel van Strien occupies a unique and increasingly critical position at the intersection of open-source AI, data infrastructure, and the cultural sector. As a Machine Learning Librarian at Hugging Face, he works on the foundation of machine learning — data and datasets — ensuring that the tools and infrastructure for building AI are accessible, well-documented, and thoughtfully curated.

His career path is distinctive: starting in economic and social history at Glasgow University, he moved into digital humanities and library science, spending significant time at the British Library on the **Living with Machines** project — a landmark UKRI-funded initiative bringing together computational linguists, curators, data scientists, software engineers, geographers, and historians to study the impact of industrialization. This interdisciplinary background gives him a perspective on AI that is rare in the field: he understands not just how to build models, but how data is created, curated, preserved, and made usable by diverse communities.

At Hugging Face, Daniel has become one of the most prolific contributors to the dataset ecosystem. His blog is a treasure trove of practical, hands-on tutorials covering topics from fine-tuning vision-language models for art history classification to building semantic search tools for the HF Hub, from distilling reasoning from frontier models into smaller classifiers to efficient batch inference with vLLM. He writes with a clarity and pragmatism that makes advanced ML techniques accessible to researchers, developers, and cultural heritage professionals alike.

One of Daniel's most significant recent contributions has been his work on **reasoning datasets**. In 2025, as the AI community raced to replicate and build on DeepSeek-R1's reasoning capabilities, Daniel curated the "Datasets Wrapped 2025: Reasoning" collection on Hugging Face — a comprehensive roundup of the year's most important reasoning datasets spanning math, science, medicine, creative writing, and historical analysis. This collection alone includes datasets with hundreds of thousands to millions of entries from organizations like GlaiveAI, Meta, NVIDIA, and the open-source community.

## Core Ideas

### Data as the Foundation of AI

Daniel's core philosophy is that AI systems are only as good as the data they're built on, and that the process of curating, cleaning, and documenting datasets is as important as model architecture or training methodology. At Hugging Face, he focuses on making this foundational work visible, accessible, and reproducible.

His work on the HF Hub has emphasized that datasets are not static artifacts but living resources that need active maintenance, documentation, and community engagement. He has built tools like the awesome-synthetic-datasets repository and the hub-semantic-search-mcp project to help researchers discover and navigate the growing universe of ML datasets.

### Synthetic Data and Reasoning Distillation

A major theme in Daniel's recent work is **synthetic data generation** for training and evaluation. He has written extensively about using reasoning models like QwQ-32B and DeepSeek-R1 to generate synthetic reasoning traces that can then be used to distill reasoning capabilities into smaller, more efficient models.

In his March 2025 post "Using QwQ to generate a reasoning dataset for structured data extraction," he demonstrated a complete pipeline using Curator and vLLM to generate reasoning traces for model card data extraction — showing that medium-sized reasoning models can democratize the creation of high-quality synthetic data for niche tasks. As he noted: *"Whilst we already had access to models that could produce reasoning traces, QwQ-32B is much smaller than many of these models, making the cost and time involved in generating reasoning traces much more manageable."*

His January 2025 post on distilling DeepSeek reasoning to ModernBERT classifiers showed how reasoning traces from frontier models could be used to generate synthetic labels for training smaller, more efficient classifiers — a practical approach to democratizing reasoning capabilities.

### GLAM Sector and AI Integration

Drawing on his background at the British Library, Daniel has been a leading voice on how AI can serve the **GLAM sector** (Galleries, Libraries, Archives, Museums). In March 2026, he published **[[concepts/ai-patterns-for-glam|AI Design Patterns for Information Professionals]]**, a work-in-progress book documenting practical AI design patterns for information professionals — covering discovery, structured extraction, evaluation, and infrastructure. His June 2025 post "Who Benefits? Rethinking Library Data in the Age of AI" presents a framework for libraries to transition from being mere data providers to becoming active AI partners — co-developing tools that enhance discovery, improve collections, and advance responsible AI.

His earlier work includes building image search engines for British Library book illustrations using Hugging Face datasets, deploying ML into archival workflows with flyswot, and creating metadata generation pipelines that combine text and tabular models for web archive collections. This work has consistently emphasized that AI in cultural heritage must be built collaboratively, with deep respect for the communities whose data is being processed.

### Efficient, Accessible ML Workflows

Daniel is a strong advocate for making ML accessible to researchers and practitioners who don't have access to large compute resources. His tutorials consistently demonstrate how to achieve professional results using free or low-cost tools:

- **Disk-free training**: Combining Hugging Face Streaming with Unsloth to train LLMs directly from the Hub on Colab/Kaggle/HF Jobs — no local GPU required.
- **Cost-efficient OCR**: Re-processing digitized collections using open-source VLMs for approximately $0.002 per page.
- **Cloud VLM fine-tuning**: Using TRL + HF Jobs to fine-tune models like Qwen2.5-VL for specialized tasks (e.g., Iconclass art history classification) without local infrastructure.
- **Efficient inference**: Deploying vLLM + UV Scripts on HF Jobs to run Qwen3-30B-A3B across 4 GPUs with automatic prompt filtering and tensor parallelism.

### Community-Driven Evaluation

Daniel has been a vocal advocate for **community evals** over black-box leaderboards. In his article "Community Evals: Because we're done trusting black-box leaderboards over the community," he argues that transparent, community-driven evaluation processes are essential for building trust in AI systems and ensuring that benchmarks reflect real-world use cases rather than gaming behavior.

## Key Work

### Datasets & Collections

- **awesome-synthetic-datasets** — A curated collection of papers and resources about synthetic dataset generation.
- **Datasets Wrapped 2025: Reasoning** — A comprehensive Hugging Face collection cataloging the year's most important reasoning datasets, including entries from GlaiveAI (177GB of reasoning traces), Meta (1.1M backtranslated questions), NVIDIA (306K reasoning problems), and many others.
- **FineWeb2 filtering pipelines** — Demonstrated high-performance filtering of large HF datasets using Polars, enabling researchers to work with massive web corpora efficiently.
- **Hygge Data** — Trained lightweight, disposable curation models for Scandinavian text filtering using FineWeb-C.
- **DPO datasets collection** — Curated datasets that support Direct Preference Optimization for model alignment.

### Models & Fine-tuning

- **Iconclass VLM** (davanstrien/iconclass-vlm) — Fine-tuned Qwen2.5-VL-3B using SFT to generate ICONCLASS codes (art history metadata classification). Built with TRL + HF Jobs — single UV script, no GPU needed locally.
- **Living with Machines models** — Contributed to multiple models developed during the British Library project, including genre classification models and OCR quality assessment tools.
- **ModernBERT classifiers with distilled reasoning** — Demonstrated pipeline for distilling reasoning from DeepSeek models into smaller ModernBERT classifiers for production use.

### Tools & Infrastructure

- **polars-hf** — A pure-Python IO plugin for [[concepts/polars]] that enables reading and writing Hugging Face Hub Buckets (HF's S3 alternative for private/working data) with native LazyFrame scan, pushdown, and streaming. Fills the gap while native `hf://buckets/...` support is proposed upstream in Polars.
- **uv-scripts-for-ai** — A repository of self-contained PEP 723 UV scripts for data & ML tasks: OCR (30+ models), vision, audio transcription, embeddings, inference, synthetic data generation, and more. Each script is one portable file runnable via `uv run` locally or `hf jobs uv run` on managed GPUs. Ships a ready-to-use agent skill for AI agents to discover, run, and adapt recipes.
- **hub-semantic-search-mcp** — An [[concepts/mcp]] server for semantic search across the Hugging Face Hub, enabling natural language queries like "Find around 10 reasoning Hugging Face datasets published in 2025 focusing on topics other than maths and science."
- **Genstruct 7B** — Contributed to an instruction-generation model designed to create valid instructions given raw text, part of the synthetic data generation ecosystem.
- **bl-crop-tighten-rfdetrseg-clip10** (`small-models-for-glam` org, Aug 2026) — RF-DETR segmentation model that tightens crops on British Library book images to the object of interest; trained entirely by distillation from weak labels (no human annotations), $3.24 GPU for the 1M-image corpus. Pairs with the `biglam/british-library-book-images` dataset and the `davanstrien/bl-images-search` semantic-search Space.
- **britannica-illustrated-pages** (`biglam` org, Aug 2026) — 115,293 illustrated pages from Encyclopaedia Britannica editions 1 (1768)–14 (1929), uploaded to the HF Hub as a public-domain corpus for VLM research and digital humanities.
- **ColPali + Qdrant pipelines** — Built multivector indexing and search systems for specialized document datasets (e.g., UFO document collections).

### Academic & Institutional Work

- **Living with Machines** (British Library, 2019–2024) — Contributed to this UKRI-funded interdisciplinary project studying the impact of industrialization through computational methods. Key outputs include the "Language of Mechanisation" publication and dataset (Journal of Open Humanities Data, 2024), newspaper classification models, and OCR quality assessment research.
- **"Metadata Might Make Language Models Better"** — Paper exploring how structured metadata can improve language model performance, developed through the Living with Machines collaboration.
- **"Can we use machine learning to classify whether a book is 'fiction' or 'non-fiction' from its title?"** (2022) — Built a book genre classification model using training data created by British Library staff.
- **"The impact of OCR on downstream Natural Language Processing tasks"** (2020) — Research on how OCR quality affects NLP pipeline performance.

## Blog / Recent Posts

| Date | Title | Topic |
|------|-------|-------|
| Oct 2026 | **Train Models on Jobs — new HF docs page** (X, Oct 2) | New official Hugging Face Jobs docs page covering fine-tuning/training via `hf jobs uv run` / `hf jobs run` across **Transformers, TRL, Unsloth, Axolotl, Diffusers**. Each example is capped to a smoke run finishing in minutes on a single A10G for ~$0.10. Covers the anatomy of a training Job (uv script vs Docker image, `-s HF_TOKEN`, `--flavor`, `--timeout`, `--` separator), pre-run checks (smoke test, disk fit, step-rate time estimate, per-GPU launch, pinning), detach/logs/wait lifecycle, and output persistence via `--push_to_hub` or mounted Storage Buckets. Ends with "Use Jobs from a coding agent: the hf CLI skill lets Claude Code, Codex and Cursor launch and watch these runs for you" — the agent-first framing Daniel has pushed throughout 2026. 🔗 [docs](https://huggingface.co/docs/hub/jobs-training) |
| Sep 2026 | **Historical Illustration Search — 1.49M illustrations, one search** (X, Sep 11 & 15) | HF Space `davanstrien/historical-illustration-search`: unified semantic search over British Library + Britannica collections (1.49M illustrations, 1500s–1920s). Find similar images, download full-resolution images or transparent PNG cutouts with source links. Exposes an **API for agents** — demoed an agent autonomously finding and downloading a public-domain 1823 whale engraving (with source link) for a DeepSeek blog post, no image generation needed. |
| Aug 2026 | **115K Britannica illustrated pages (1768–1929)** (X, Aug 25) | `biglam/britannica-illustrated-pages` dataset — 115,293 illustrated pages from Encyclopaedia Britannica 1st (1768) to 14th (1929) edition, public domain, on the HF Hub |
| Aug 2026 | **1M British Library book images: crop-tightening model + semantic search** (X, Aug 18–19) | `biglam/british-library-book-images` dataset (1M public-domain book images, `crop_masks` config); RF-DETR segmentation model `bl-crop-tighten-rfdetrseg-clip10` distilled from weak labels — zero human annotations, $3.24 GPU for the full corpus; `davanstrien/bl-images-search` Space for text-to-image semantic search with clean cutouts |
| Jun 2026 | **polars-hf** — Read & Write HF Hub Buckets with Polars | Pure-Python IO plugin for HF Buckets; PEP 723 scripts for HF Jobs |
| Jun 2026 | **uv-scripts-for-ai** — 30+ OCR models, one command each | Self-contained UV scripts for OCR, vision, audio, embeddings, inference — built for humans and agents |
| Feb 2026 | Re-OCR Your Digitised Collections for ~$0.002/Page | Open-source VLM-based OCR for GLAM collections |
| Jan 2026 | Train on Massive Datasets Without Downloading | HF Streaming + Unsloth for disk-free LLM training |
| Mar 2026 | **[[concepts/ai-patterns-for-glam\|AI Design Patterns for Information Professionals]]** | Book (WIP): practical AI design patterns for GLAM and information professionals |
| Jul 2025 | Efficient Batch Inference with vLLM + UV Scripts | Scaling Qwen3-30B across 4 GPUs on HF Jobs |
| Jun 2025 | Who Benefits? Rethinking Library Data in the Age of AI | AI integration strategy for GLAM sector |
| Sep 2025 | Fine-tuning VLMs for Art History | TRL + HF Jobs for Iconclass classification |
| Apr 2025 | Efficient Inference for ModernBERT Classifiers | vLLM deployment for dataset cleaning |
| Mar 2025 | Using QwQ to Generate Reasoning Datasets | Synthetic reasoning data for structured extraction |
| Jan 2025 | Distilling DeepSeek Reasoning to ModernBERT | Synthetic labels for smaller classifier training |
| Dec 2024 | Filtering FineWeb2 using Polars | High-performance large dataset filtering |
| Oct 2024 | ColPali + Qdrant for Document Search | Multivector indexing and retrieval |
| May 2024 | Synthetic Dataset Generation: Self-Instruct | Self-Instruct methodology for synthetic text |
| Jan 2024 | **[[raw/articles/2024-01-24_hamel-husain_creating-curating-cleaning-data-for-llms\|Creating, Curating, and Cleaning Data for LLMs]]** | Conference talk with David Berenstein (Argilla). DPO/KTO/ORPO data formats, synthetic data pitfalls, annotation tooling. [[transcripts/2024-01-24_hamel-husain_creating-curating-cleaning-data-for-llms\|Transcript]] |

## Related People

- **Lewis Tunstall** — Co-author of the Hugging Face Diffusion Models Course; ML engineer at Hugging Face focused on open-source tooling.
- **Simon Willison** — Fellow advocate for accessible, practical AI tooling; both write extensively about using LLMs for real-world tasks.
- **Hamel Husain** — Both write practical guides on the HF ecosystem and contribute to open-source ML tooling.
- **Jeremy Howard** — fastai founder; Daniel has referenced fastai workflows in his tutorials.
- **Living with Machines team** — Interdisciplinary collaboration including computational linguists, curators, data scientists, and historians at the British Library.

## X Activity Themes

Daniel's X activity (@vanstriendaniel) centers on:

1. **Dataset Discovery & Curation** — Sharing new datasets on the Hugging Face Hub, highlighting interesting collections, and building tools for semantic dataset search.
2. **Practical ML Tutorials** — Posting step-by-step guides on fine-tuning, inference optimization, and synthetic data generation using open-source tools.
3. **GLAM Sector AI** — Advocating for responsible AI integration in libraries, archives, and museums; sharing case studies and best practices.
4. **Open Source Advocacy** — Promoting open-source models, datasets, and tools; emphasizing community-driven development over closed systems.
5. **Reasoning Models & Synthetic Data** — Discussing the latest developments in reasoning models (DeepSeek, QwQ) and their applications for synthetic data generation.
6. **Hugging Face Ecosystem** — Regular updates on new HF features, datasets, models, and community initiatives; active participation in HF community discussions.
7. **Cost-Efficient ML** — Sharing techniques for running ML workloads on free/cheap infrastructure
8. **Agent-Ready Tooling** — Building tools designed for both human and AI agent use: UV scripts with `--help`, PEP 723 metadata, and `hf jobs uv run` sandboxing; polars plugins with native LazyFrame APIs; agent skills for recipe discovery and execution. (Colab, Kaggle, HF Jobs) to democratize access to AI capabilities.

## Recent X Activity

### Nov 18, 2026 — Britannica captions complete: 158,595 illustrated pictures described

Follow-up milestone on `biglam/britannica-illustrated-pages`: every illustration from the **1st (1768)**
and **11th (1911)** editions now carries a description — **158,595 pictures**, each annotated with *what it
shows*, its *printed caption*, and *the article it comes from*. This extends the Aug 2026 release (115,293
illustrated *pages*, 1768–1929) down to the picture level with structured triple metadata, turning the
corpus into a VLM-research / digital-humanities dataset where each image links back to its source article.
[dataset viewer](https://huggingface.co/datasets/biglam/britannica-illustrated-pages/viewer/captions).

### Oct 29, 2026 — Open curation decision model (ultrabert-380m-curation)

Released a fully open recipe (data + model + evals) for a **380M decision model for data curation**,
fine-tuned from UltraBERT-380M with gliclass. Given a text and named, typed questions (topic, format,
educational value, difficulty), it returns a probability per option. Headline result: scored
**1,020,000 FineWeb pages in ~19 min / ~$5 on Hugging Face Jobs** — ~25% judged product pages, 6%
passed an "educational, not spam" filter, 1 in 1,020,000 rated "outstanding". Training data released
with source, labeller, and licence per row; the whole pipeline runs as three `hf jobs uv run` UV
commands. His argument: "Small decision models live or die by their training data, and few releases
say how that data was built… Time for some more data releases!"
See raw: `raw/articles/github.com--davanstrien-curation-decision-recipe--2026-10-29.md`;
[model card](https://huggingface.co/davanstrien/ultrabert-380m-curation),
[recipe repo](https://github.com/davanstrien/curation-decision-recipe).

### Oct 28, 2026 — Baidu Unlimited-OCR-2 throughput demo

Ran Baidu's new **Unlimited-OCR-2** on one GPU on Hugging Face Jobs: 1,456 pages of witchcraft/demon/
vampire books in 12 min 32 s (~$0.75, nearly 2 pages/sec), sharing the UV script with an experimental
`--live-port` live view of pages/text as they stream in
([script](https://huggingface.co/datasets/uv-scripts/ocr/blob/main/unlimited-ocr2-live.py)). Another
data point in his "cost-efficient ML on HF Jobs" series.

### Oct 31, 2026 — Prelinger moments (decision model for film discovery)

Applied the decision-model pattern to video: [Prelinger moments](https://huggingface.co/spaces/davanstrien/prelinger-moments-space)
searches 1,864 public-domain Prelinger films by VLM caption, then answers a yes/no question —
**Liquid AI's d1-2B** decision model checks 3 frames per result clip and jumps to one it labels yes
(e.g. "anyone wearing a mask?"). Related: [[entities/liquid-ai-lfm3]].

## Recent X Activity

### Dec 14, 2026 — Historic newspaper photograph detectors (RF-DETR + D-FINE pair)

Released two Apache-2.0 object-detection checkpoints that **find photographs on scanned 19th/20th-century
newspaper pages** (box + confidence per photo), under the `small-models-for-glam` org:
[RF-DETR-Medium](https://huggingface.co/small-models-for-glam/historic-newspaper-photo-detector-rfdetr)
and [D-FINE-Medium](https://huggingface.co/small-models-for-glam/historic-newspaper-photo-detector-dfine).
Both fine-tuned on the *same* US+European training mix (LoC `biglam/loc_beyond_words` human annotations +
auto-labelled Europeana/NewsEye/Finlam/German pages, >4,900 hard-negative pages, fading/binarization/
double-page augmentations), so the pair is a clean architecture trade-off study:
- **RF-DETR** (DINOv2 ViT, 896², 128 MB ONNX) = default — highest precision, **0 false positives** across
  261 Austrian+Japanese zero-photo pages; used to extract the 99,086 photos in `biglam/europeana-newspaper-photographs`.
- **D-FINE** (19.4M params, 1024², 75 MB ONNX) = loads natively in `transformers` and runs faster on CPU
  (~2.75 vs ~1.9 pg/s), but 4 FPs on those 261 pages.
Detects halftone/rotogravure/photogravure photos (incl. microfilm scans) but excludes woodcuts, engravings,
cartoons, maps, charts. Evaluated across 8 archives / 1,703 pages; ships `predict.py` with
`apply_photo_guardrails` (dedupe/nest removal + blank-area filter) for archival runs. Extends the "small
models for GLAM" line alongside `bl-crop-tighten-rfdetrseg-clip10` and `ultrabert-380m-curation`.
Raw: `raw/articles/huggingface.co--historic-newspaper-photo-detector--2026-12-14.md`.

### Nov 26, 2026 — asm-llm-qwen3: Qwen3-0.6B in pure x86-64 assembly, built & served via HF Jobs

Published a container image `cr.hf.co/davanstrien/asm-llm-qwen3:latest` (638 MB, linux/amd64) plus the
build script in a Storage Bucket ([image](https://huggingface.co/containers/davanstrien/asm-llm-qwen3),
[bucket](https://huggingface.co/buckets/davanstrien/gists/tree/asm-llm-jobs-image-2026-11-26)).

- Upstream: `alesha-pro/llm.asm` — Qwen3-0.6B inference written in pure x86-64 assembly; the Linux build
  is a **14.7 KB static binary** with 614 MiB Q8_0 weights.
- `build-asm-llm-image.sh` builds that binary *inside a Hugging Face Job*, exports the weights, and pushes
  to the Hub registry `cr.hf.co` with `crane`. **No Docker daemon** — the image is busybox + one layer.
  Run it back as a Job: `hf jobs run --flavor cpu-upgrade -- timeout 5m cr.hf.co/davanstrien/asm-llm-qwen3:latest sh -c 'asm-llm -m /models/qwen3-0.6b-q8_0.asmbin -p "..." -n 128 -t $CPU_CORES'`
- Field notes on Jobs as a build/serve environment: no KVM (Linux build only, not the repo's bare-metal OS);
  decode 40–68 tok/s at 8 threads on `cpu-upgrade` but 5 tok/s on one run — host-dependent; the binary defaults
  to 32 threads so you must pass `-t $CPU_CORES` or the CPU quota throttles it; Jobs can only pull **public**
  `cr.hf.co` images; Container Images are in **private beta**. Code MIT, weights Apache-2.0.
- Extends his "cost-efficient ML on HF Jobs" series into the Container Images registry, and pairs with
  [[concepts/model-quantization]] (Q8_0 weights bundled into the image layer).

Raw: `raw/articles/2026-11-26_huggingface.co_davanstrien-asm-llm-qwen3-container.md`

### Nov 13, 2026 — saturate + ocr-bench: batch inference & per-collection OCR leaderboards

Announced two new open-source tools for evaluating models on *your own* data rather than public
leaderboards:

- **[saturate](https://github.com/davanstrien/saturate)** — batch inference for datasets: rows in,
  any OpenAI-compatible endpoint out, resumable parquet output. Its distinguishing feature is
  *congestion-aware concurrency* — it auto-tunes parallelism against the endpoint, "no tuning".
  Daniel ran everything with [[concepts/vllm]] via his batch tool.
- **[ocr-bench](https://github.com/davanstrien/ocr-bench)** — per-collection OCR leaderboards using
  **VLM-as-judge**: instead of one global OCR ranking, each user's document collection gets its own
  leaderboard scored by a vision-language model.
- Also pointed at **[HF "Run on Jobs"](https://huggingface.co/spaces/uv-scripts/run-on-jobs)** for
  running the cheapest candidate model on your own pages — e.g.
  `lightonai/LightOnOCR-3-0.8B` — completing the "screen the cheap models on your own corpus first"
  workflow: saturate for batch runs, ocr-bench to compare models on your collection.

Fits his "Community-Driven Evaluation" and "cost-efficient ML on HF Jobs" themes: local,
collection-specific evaluation over benchmark-leaderboard chasing.

## Related Concepts

- [[concepts/polars]] — The Polars DataFrame library that polars-hf extends with HF Bucket support
- [[concepts/uv-scripts-for-ai]] — Daniel's companion project of self-contained UV scripts for AI/ML
- [[concepts/uv]] — The uv Python package manager (Astral) that powers the script ecosystem
- [[concepts/pep-723]] — Inline script metadata standard enabling self-contained UV scripts
- [[concepts/huggingface-jobs]] — HF Jobs: managed GPU infrastructure for running UV scripts

## See Also

- [[entities/_index]]
- [[entities/daniel-de-laney]]
- [[entities/rehan-van-der-merwe]]
- [[entities/daniel-han]]
