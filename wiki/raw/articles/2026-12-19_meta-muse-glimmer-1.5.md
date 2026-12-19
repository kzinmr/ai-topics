---
title: "Introducing Muse Glimmer 1.5 (Meta Superintelligence Labs)"
url: "https://dev.meta.ai/models/muse-glimmer"
source: "dev.meta.ai"
company: "Meta"
date: "2026-12-19"
fetched_at: "2026-12-19T11:05:00Z"
hn_discussion: "https://news.ycombinator.com/item?id=50920000"
hn_points: 562
tags: [model, open-weight, meta, on-device, agentic-coding, multimodal, local-llm]
source_type: "official_product_page"
confidence: high
---

# Muse Glimmer 1.5

Source: dev.meta.ai/models/muse-glimmer (Meta Superintelligence Labs developer portal).
HN top story (562 points, ~176 comments) on Dec 18–19, 2026.

## What it is

> "Muse Glimmer 1.5 is our strongest local open model yet: a 30B model with best-in-class agentic and
> coding performance for its size, built to run on supported GPUs and compatible Macs."

- **30-billion-parameter dense multimodal language model** (successor to Muse Glimmer 1.0, Aug 2026).
- Apache 2.0 open weights; can be fine-tuned, quantized and deployed anywhere from a supported GPU to
  a compatible Mac.
- Positioning: **always-on local agents** — reliable tool calling, persistent state across restarts,
  self-managed memory for hours-long sessions; reads screens/documents and uses connected tools on your
  own machine (OSWorld, ScreenSpot).

## Benchmarks (vs Glimmer 1.0 high, Inkling 2 Mini, Qwen 3.8-27B, Qwen4-35B-A3B — all xhigh)

Agents:
- AA-Briefcase v1.1 Elo: **1,547** (vs 480 for Glimmer 1.0, 1,485 Qwen4-35B-A3B)
- GDP.pdf-AA: 26.8; AutomationBench-AA: 65.0; Terminal-Bench-Science 0.1-AA: 18.1
- Agents' Last Exam (ALE v1.1): 39.7

Coding:
- DeepSWE v1.1: **74.1** (vs 4.4 for Glimmer 1.0)
- FrontierCode-AA 2.0: 26.2; Terminal-Bench 4.1-AA: 34.9

Multimodal:
- OSWorld v2.1: 32.1; ScreenSpot Pro 72.6 / 83.9 (with Python); Chartography 29.8 / 78.0; VideoMME v2: 66.0

Multilingual:
- Omnilingual GAIA en/non-en: 84.0 / 73.0; Multiloko (with search) avg EM 74.9

Reasoning:
- HLE Diamond-AA: 24.7; AA-Omniscience v1.1: -5.9; MLCR-AA: 23.3

## Deployment / cookbooks

Official paths: vLLM (OpenAI-compatible API), llama.cpp (CPU/mixed/GPU), ExecuTorch (phones/tablets/edge
via PyTorch), plus quantization, speculative decoding, and prompting-guide cookbooks.

## Notes

- Product page fetched server-rendered; confidence high.
- Benchmark numbers are vendor-reported by Meta — cap independent confidence accordingly.
