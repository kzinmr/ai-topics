---
title: "Qwen4 35B-A3B: How to Run Locally — Unsloth Documentation"
source: https://unsloth.ai/docs/models/qwen4
domain: unsloth.ai
captured: 2026-12-04
captured_by: x-accounts-scan (curl + tag-strip)
author_org: Unsloth
type: raw-article
---

# Qwen4 35B-A3B: How to Run Locally (Unsloth docs)

> **Note**: captured via curl + HTML tag-strip of a GitBook page. Some table cells were interleaved; reconstructed numbers are marked where uncertain.

## Model

Qwen4-35B-A3B is Qwen's **35B-total / 3B-active MoE** built for **agentic coding and vision**, with a **1,048,576-token native context window**. Unsloth positions it as "the strongest model under 50B parameters", citing **61.8 on DeepSWE v1.1** and **21.2 on Terminal-Bench 4.1**. It **reuses Qwen3.8-Flash-Next's architecture**, including the **engram** (hashed n-gram knowledge table) stored on SSD — **~30% of a 4-bit quant is the engram**. Unsloth manages the engram automatically, promoting it to RAM when there is headroom.

Unsloth had **day-zero access** from Qwen. Supports GGUF, MLX and NVFP4; MTP (multi-token prediction) is embedded in all quants for fast inference. Runs in llama.cpp or the open-source **Unsloth Desktop** GUI (macOS/Windows/Linux).

## Hardware requirements (RAM+VRAM or unified memory)

| 1-bit | 2-bit | 3-bit | 4-bit | 5-bit | 6-bit | 8-bit |
|---|---|---|---|---|---|---|
| 10–11 GB | 12–16 GB | 17–19 GB | 21–25 GB | 26–28 GB | 29–31 GB | 41 GB |

Recommended starting point: **4-bit UD-IQ4_XS** on a 24 GB machine (Mac unified memory, RTX 4090, RX 7900 XTX). **3-bit GGUFs run on 18 GB RAM with a 20 GB engram on SSD.** 16 GB GPUs (RTX 5080, RX 9070 XT2) → 2/3-bit.

## Sampling settings (hybrid thinking model)

| Parameter | Thinking | Non-thinking |
|---|---|---|
| temperature | 1.0 | 0.7 |
| top_p | 0.95 | 0.80 |
| top_k | 20 | 20 |
| min_p | 0.0 | 0.0 |
| presence_penalty | 0.0 (off) | 1.5 |
| repetition_penalty | 1.0 (off) | 1.0 (off) |

Output length: Qwen suggests up to 262,144 tokens for reasoning and 131,072 for the final response on agentic tasks. On small quants (UD-IQ1_S, UD-IQ1_M, UD-IQ2_XXS) set `min_p=0.01`, `presence_penalty=1.5` — Unsloth auto-applies this; smaller quants sometimes loop. Four reasoning efforts: `xhigh`, `high` (default), `low`, `off`. **Preserve Thinking** retains prior reasoning across turns for multi-turn task resumption.

## Quantization results

- **UD-Q4_K_XL scored 95.0%** across GSM8K, MATH-500, CRUXEval-O and MMLU-Pro vs **95.3% for BF16** (300 questions × 4 samples, thinking enabled).
- **MLX port**: Unsloth ported **UD3.1 to MLX**, claiming **87% lower KLD than generic MLX quants** and in line with the UD GGUFs — more MLX quants promised.
- Tool calling: **BFCL v3 AST** (200 items × 2 samples, thinking on, official sampling) on A100 80GB, compared item-paired against UD-Q8_K_XL with 95% bootstrap CIs. Several quants land within ~±1 point of the Q8 reference (e.g. UD-Q6_K_XL −0.4, UD-Q8_K_XL reference, UD-IQ4_NL +1.5 [−0.8, +4.0]).
- Long context: RULER-style needle-retrieval / variable-tracking set (thinking off, greedy) at 32K / 64K / 128K — **UD-Q8_K_XL scores 1.000 at all three lengths**; UD-Q3_K_XL, UD-IQ4_XS and UD-Q4_K_XL also 1.000 throughout.

## Engram table swaps (the Dec-2 KLD experiment)

The last GGUF file *is* the engram, and an `engram/` folder ships the same table at other precisions so **any quant can mix-and-match engram precision**. Full breakdown (relative RMSE vs BF16, mean KLD against UD-Q4_K_XL):

| Engram file | Type | Size | Rel. RMSE vs BF16 | Mean KLD vs UD-Q4_K_XL | Shared with |
|---|---|---|---|---|---|
| `…-engram-BF16.gguf` | BF16 | 40.96 GB | 0 | 0.0352 | lossless |
| `…-engram-Q8_0.gguf` | Q8_0 | 21.76 GB | 0.0053 | 0.0352 | UD-Q6_K, UD-Q6_K_XL, UD-Q8_K_XL |
| `…-engram-Q5_1.gguf` | Q5_1 | 15.36 GB | 0.0377 | 0.0358 | UD-Q5 quants |
| `…-engram-IQ4_NL.gguf` | IQ4_NL | 11.52 GB | 0.0758 | 0.0375 | UD-IQ1_S → UD-Q4_K_XL |

Mean KLD uses the same 11 evaluation sets as the quant tables. Separately, KLD was measured **per engram precision (IQ4_NL, Q5_1, Q8_0, BF16) on WikiText with 32K-token documents**:

> **A Q8_0 table reduced mean KLD by about 6% on UD-Q4_K_XL, and BF16 showed no improvement** over Q8_0.

That is the finding Daniel Han (@danielhanchen) amplified on X on Dec 4, 2026 — alongside the 95.0% vs 95.3% headline.

## Notes / gaps

- All benchmark and KLD figures are **vendor-run and vendor-claimed** (Unsloth), on their own eval suites; no third-party replication at capture time.
- The docs page is a GitBook; the "3x faster training / 500K context training" and Unsloth Desktop/Studio promotion around the content was not captured.
