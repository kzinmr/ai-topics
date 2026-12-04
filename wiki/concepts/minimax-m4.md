---
title: "MiniMax M4"
created: 2026-12-04
updated: 2026-12-04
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

## Caveats

- Weights not yet published at page creation; benchmark claims are self-reported by MiniMax. Confidence: medium until third-party evals land.

## Related

- [[concepts/minimax-m3]] — predecessor; MSA lineage
- [[concepts/open-weight-vs-closed-llm-gap]] — Raschka's lag measurements frame this release
- [[concepts/qwen-4-max]] — same-cycle frontier open-weight competition

## Sources

- https://github.com/MiniMax-AI/MiniMax-M4
- HN: https://news.ycombinator.com/item?id=50747624
