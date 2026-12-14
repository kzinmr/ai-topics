---
title: "Historic Newspaper Photograph Detector — RF-DETR-Medium & D-FINE-Medium (small-models-for-glam)"
type: source
source_urls:
  - "https://huggingface.co/small-models-for-glam/historic-newspaper-photo-detector-rfdetr"
  - "https://huggingface.co/small-models-for-glam/historic-newspaper-photo-detector-dfine"
author: "Daniel van Strien (@vanstriendaniel), Hugging Face"
org: "small-models-for-glam"
published: 2026-12-14
captured: 2026-12-14
captured_by: x-accounts-scan
domain: huggingface.co
tags: [vision, ocr, document-intelligence, datasets, huggingface, open-source]
confidence: high
note: "Captured via HF model API + raw README.md (clean markdown), not HTML scrape."
---

# Historic Newspaper Photograph Detector (RF-DETR + D-FINE)

Two object-detection checkpoints that **find photographs on scanned 19th/20th-century newspaper
pages**, returning a bounding box + confidence score per photo. Published by Daniel van Strien
(Hugging Face Machine Learning Librarian) under the `small-models-for-glam` org; tweet + models
2026-12-14. License Apache-2.0. Both fine-tuned on the *same* training mix so the pair is a
direct architecture trade-off study.

## What counts as a photograph

Detects halftone, rotogravure, and photogravure photographs — including on black-and-white
microfilm scans — plus halftone reproductions of paintings/other artworks printed in press
reviews. **Excludes** woodcuts, engravings, line drawings, cartoons, maps, and charts.

## The two variants

| | RF-DETR-Medium (default) | D-FINE-Medium |
|---|---|---|
| Architecture | `RFDETRMedium` — DINOv2 ViT backbone, 896×896, single class `photograph`, fine-tuned from COCO | `DFineForObjectDetection`, 19.4M params, 1024×1024, single class, fine-tuned from `ustc-community/dfine-medium-coco` |
| Precision | **Highest** — 0 false positives across 261 Austrian+Japanese zero-photo pages | 4 false positives on those 261 pages at thr 0.50 (1/161 NewsEye-AT, 3/100 NDL) |
| ONNX size | 128 MB FP32 | 75 MB FP32 |
| Load path | `rfdetr` package / ONNX | Native `transformers` (`AutoModelForObjectDetection`) / ONNX |
| CPU throughput | ~1.9 pg/s (4 threads) | ~2.75 pg/s (4 threads) — faster on CPU |
| GPU throughput | ~86 pg/s (bs=1), ~390 pg/s (bs=16, torch.compile) | ~42 pg/s (bs=1), ~190 pg/s (bs=16) |
| Recommended threshold | 0.45 (0.65–0.70 for noisy scans) | 0.55 (0.60–0.65 noisy) |
| Files | `checkpoint_best_ema.pth`, `onnx/rfdetr-medium.onnx`, `predict.py` | `model.safetensors`, `onnx/model.onnx`, `predict.py` |

**Rule of thumb stated in the cards:** RF-DETR is the default (best precision, used to extract the
99,086 photographs in `biglam/europeana-newspaper-photographs`); D-FINE wins when you want native
`transformers` loading and faster CPU inference.

## Training data

Fine-tuned on a mix of historical US + European newspaper pages: human annotations from the
Library of Congress `biglam/loc_beyond_words` project + automatically labelled pages from Europeana
and other public collections (`Teklia/Newspapers-finlam`, `ai-historian/german-newspaper-pages`,
`biglam/britannica-illustrated-pages`, NewsEye). Includes **>4,900 hard-negative pages** (blank,
degraded scans, dark scanner borders) plus synthetic fading, 1-bit binarization, and double-page
spread augmentations. Two Gemma 4 models (`Gemma-4-26B-A4B`, `Gemma-4-31B`) helped label five
additional eval collections; disagreements were visually audited.

## Evaluation (8 archives, 1,703 pages; AP@50)

| Archive | Pages | RF-DETR AP@50 | D-FINE AP@50 |
|---|---:|---:|---:|
| EU-360 (6 Europeana libraries) | 360 | 0.9436 | 0.9122 |
| US Beyond Words val (LoC 1900–22) | 712 | 0.8469 | 0.8380 |
| French (Teklia/Newspapers-finlam) | 98 | 0.9319 | 0.9439 |
| German (ai-historian) | 152 | 0.8091 | 0.8231 |
| Britannica illustrated 1900–29 | 100 | 0.8268 | 0.8505 |
| Binarized Austrian (ICPR 2020 NewsEye) | 20 | 0.9760 | 1.0000 |
| Austrian zero-photo (NewsEye-AT) | 161 | 0 FP | 1 FP @0.50 |
| Japanese (NDL test) | 100 | 0 FP | 3 FP @0.50 |
| Five additional collections | 470 | 0.8893 | 0.8978 |

RF-DETR manual check: 1,207 Europeana crops at 0.45 → 3 false positives (0.25%), all scoring <0.55.

## Known limitations (D-FINE card)

Sometimes misses photographs printed directly on white background (product photos, coins, cut-out
portraits without borders) and photos in heavily binarized ads where large display text dominates.

## Usage

`predict.py` (runnable via `uv run <raw-url>`) prints JSON detections (`box_xyxy` in original
pixels + `score`), optionally saves an annotated page with `--out`, and ships
`apply_photo_guardrails` for large archival runs — removes duplicate/nested boxes and filters large
boxes over blank areas. ONNX-only path: resize to 896×896 + ImageNet mean/std (RF-DETR) or 1024×1024
scaled to [0,1] without normalization (D-FINE).

Positioned in Daniel van Strien's "small models for GLAM" line — practical, Apache-licensed,
CPU-friendly detectors for cultural-heritage archives, alongside `bl-crop-tighten-rfdetrseg-clip10`
and `ultrabert-380m-curation`.
