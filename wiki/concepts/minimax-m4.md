---
title: "MiniMax M4"
created: 2026-12-04
updated: 2026-12-17
type: concept
tags:
  - model
  - multimodal
  - mixture-of-experts
  - open-weight
  - china
  - inference
aliases:
  - "MiniMax-M4"
  - "M4"
sources:
  - raw/articles/2026-12-04_minimax_minimax-m4.md
  - https://news.ycombinator.com/item?id=50747624
  - raw/newsletters/2026-12-04-china-strikes-back-with-minimax-m4-and-qwen4.md
  - raw/articles/2026-12-17_fireworks-ai_minimax-m4-fireworks.md
confidence: medium
related:
  - [[concepts/minimax-m3]]
  - [[concepts/minimax-sparse-attention]]
  - [[entities/minimax]]
  - [[concepts/open-weight-vs-closed-llm-gap]]
---

# MiniMax M4

**MiniMax-M4** is [[entities/minimax|MiniMax]]'s open-weight, natively multimodal Mixture-of-Experts model announced 2026-12-03 (~514 HN points), successor to [[concepts/minimax-m3|M3]]. Weights were announced as "coming soon" at release; the technical report leads with **hardware/system co-design for compute efficiency across diverse accelerators**.

## Spec highlights (from the technical report)

- **2.74T total parameters, 66B active per token, 1M-token context window**, natively multimodal MoE.
- **MiniMax Sparse Attention 2 (MSA2)** + **MFlashKV**: runtime KV caches offloaded directly to SSDs without latency loss, mitigating HBM capacity constraints (successor line to [[concepts/minimax-sparse-attention|MSA]]).
- **Hardware-aware design** pushes workloads to the hardware power wall for high compute utilization.
- **RL scale-out-then-scale-in**: train specialized models in parallel across clusters with domain experts, then consolidate via **multi-teacher on-policy distillation (MOPD)**.
- Claims frontier-of-open-weights performance on long-horizon coding/agentic tasks; on the **Huawei Ascend 950DT** accelerator M4 reportedly beats many smaller open models running on GB300 in throughput/latency.

## Reception & significance

- HN read it as part of a wave of Chinese labs (GLM 5.3, DeepSeek 4.1, MiniMax M4) clustering near last quarter's frontier ("Any model in Gemini 3, GPT 5 series"), with only Google/OpenAI/Anthropic at the next tier.
- The Ascend-950DT efficiency claims were flagged as evidence relevant to the export-controls debate — one commenter: "insane cost efficiency serving on Huawei chips, even more than GB300. Maybe Jensen's fears were warranted."
- Distillation-dependence debate: skeptics argue Chinese labs rely on distilling proprietary models; others counter that export controls (hardware), not distillation, are the binding constraint.

## Huawei-chip independence framing (Superintel digest, Dec 4)

Superintelligence's "China strikes back with MiniMax M4 and Qwen4" lead story (Kim Isenberg, Dec 4)
frames M4 explicitly as China's answer to Amazon's Ergo release days earlier: *"Amazon released Ergo on
Tuesday. By Friday morning, MiniMax had shown a giant model built to run on Huawei chips, and Alibaba
had put out a Qwen4 model small enough for one graphics card."* Key framing points:

- MiniMax **says its model runs on Huawei chips** — the digest presents "design the model around the
  weaker chips China can actually get" as M4's strategic thesis, directly targeting the assumption that
  US chip curbs slow this class of progress.
- The digest concedes the gap MiniMax itself admits: US models still lead the hardest coding tests.
- Paired release data: OpenAI annualized revenue **$50B, flat for two months**; Cognition valuation
  **$78B** after a $3B+ raise; people identify AI images from Epoch AI's fidelity study at **54%** —
  barely above guessing.

See [[concepts/amazon-ergo]] (same-week US open-weight counter-programming) and
[[concepts/us-china-ai-competition]].

## Fireworks Specialized Intelligence Index results (Dec 17, 2026)

Fireworks' SII practitioner evaluation is the first structured third-party pricing-vs-quality read on M4 — four professional-work benchmarks, all placing M4 near the top of the field at a fraction of the cost of the closed models it trails:

| Benchmark | M4 score / rank | Nearest rival(s) | Cost contrast |
|---|---|---|---|
| LAB: Contracts (contract drafting, 50 tasks × 3 attempts) | **13.3% all-pass** (90.3% criterion pass), 2nd of 21 | Gemini 4 Carbon 14.0%; Grok 4.7 13.0% | $1.95/attempt vs Grok's $5.01 (−61%) |
| τ³-Banking (multi-step support agents) | **53.8**, 6th of 27 | GPT-6.3 Astra 53.6 | $0.16/trial vs Astra's $1.62 (~10×) |
| CorporateBench (enterprise knowledge work) | **76.2**, 6th of 18 | Gemini 3.8 Flash +1.4 pts | $0.37/task vs $1.18 (−69%) |
| RedlineBench (contract redlining) | **55.4**, 2nd of 16 | GPT-6 Astra (max reasoning) 62.8 | $0.82/task vs $9.26 (>11×) |

- Fireworks ranks M4 **first among open-weight models** on its Specialized Intelligence Index (SII, see [[entities/fireworks-ai]]), and was one of the first inference platforms to serve it.
- **Serverless pricing**: $0.80 / $0.05 cached / $3.10 per MTok (Standard); $1.20 / $0.075 / $4.65 (Priority). Full 1M-token window, image input, and tool use available on both tiers.
- The pattern — within-a-couple-points of the closed leader at one-tenth to one-eleventh the price on domain-specific practitioner tasks — is the strongest price-performance datapoint for M4 to date and reinforces the SII thesis "price/token ≠ task cost" ([[concepts/open-weight-vs-closed-llm-gap]]).

## Caveats

- Weights not yet published at page creation; benchmark claims are self-reported by MiniMax. Confidence: medium until third-party evals land.

## Related

- [[concepts/minimax-m3]] — predecessor; MSA lineage
- [[concepts/open-weight-vs-closed-llm-gap]] — Raschka's lag measurements frame this release
- [[concepts/qwen-4-max]] — same-cycle frontier open-weight competition

## Sources

- https://github.com/MiniMax-AI/MiniMax-M4
- HN: https://news.ycombinator.com/item?id=50747624
