---
title: "Relic-Y2K (point-in-time models)"
created: 2026-12-19
updated: 2026-12-19
type: concept
tags:
  - model-release
  - open-weight
  - forecasting
  - ai-in-science
  - pretraining
  - benchmark
  - hn-popular
sources:
  - raw/articles/2026-12-19_general-reasoning-relic-y2k.md
---

# Relic-Y2K (point-in-time models)

General Reasoning (GR) released **Relic-Y2K-20B-Chat** (Dec 18, 2026), the first "point-in-time language model" in the Relic series: pre-trained only on text written **before December 31, 1999**. The 21st century is a future it has never seen — which makes previously-unverifiable questions verifiable again. Open weights on Hugging Face; ChatY2K web app; GR API at $0.10/$0.30 per M tokens.

## The core idea: verification speed, not verifiability

GR argues the important axis is not verifiable vs. non-verifiable but **how fast a domain verifies**. Long-horizon forecasts and new scientific theories *are* checkable — eventually. Gravitational waves: predicted 1916, detected 2015. Higgs: proposed 1964, found 2012. Modern models can't simulate rediscovery because they saw the outcome in training data; a 1999-cutoff model lets history become a testbed for ten-year forecasting and scientific-discovery ability without waiting decades. GR credits prior work: talkie, ChronoGPT, Ranke-4B.

## HN reaction (146 pts, 62 comments)

- ChatY2K playfulness: asking the model "will the internet be a good thing?" returns 1990s-shaped worries (privacy, access to harmful material); users report being "shattered" by asking it to reason backward from true future events (rodface).
- The sober reading (annzabelle, conductr): Relic's "predictions" for known outcomes are mostly **an average of pre-2000 literature**, not novel insight — and the real question is whether frontier models share the same flattening blind spot, given their growing role in training pipelines for students/juniors ("long winter of less novel discovery" is now casual-dad-sport-practice conversation).

## Why it matters

Point-in-time models are a **measurement instrument** for two live debates: (1) AI forecasting capability (vs. retrieval of memorized futures), and (2) whether LLM training compresses knowledge toward literature-averages, relevant to the [[concepts/intellectual-debt]] / deskilling discussion. It also gives labs an eval harness for "discovery" claims that doesn't leak from the test set into training data.

## Related

- [[concepts/prediction-markets]]
- [[concepts/llm-citation-seeding]] — adjacent literature-averaging concern (see wiki concepts directory)
- [[concepts/open-source-ai]]

## Sources

- raw/articles/2026-12-19_general-reasoning-relic-y2k.md (gr.inc, Dec 18 2026)
- HN discussion: https://news.ycombinator.com/item?id=50946994
