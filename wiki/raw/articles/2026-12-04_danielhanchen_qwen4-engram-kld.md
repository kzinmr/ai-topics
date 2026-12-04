---
title: "Daniel Han (@danielhanchen) — Qwen4 engram KLD experiment thread"
source: https://x.com/danielhanchen/status/2128743179440767058
domain: x.com
author: Daniel Han (Unsloth)
captured: 2026-12-04
captured_by: x-accounts-scan (xurl direct-ID lookup, 3-tweet chain)
type: raw-article
---

# Daniel Han — Qwen4 UD3.1 quant / engram KLD thread (Dec 4, 2026)

Three-tweet chain by @danielhanchen (root → mid → scanned reply). Retrieved via `xurl /2/tweets/<id>` direct-ID lookups.

## Root (2128743179440767058) — quoted a prior tweet (2128672937003917660)

> Qwen4 is here and we made some Unsloth Dynamic quants using a similar UD3.1 algo we did for Qwen3.8 & DeepSeek-V4.1!
>
> We also extended it to MLX 4bit having **87% lower KLD than generic MLX quants** & inline with UD. We also did some quick runs of MMLU Pro, MATH500, BFCL, RULER & more

## Mid (2128743183828107738)

> Unsloth UD3.1 **UD-Q4_K_XL scored 95.0%** across GSM8K, MATH-500, CRUXEval-O and MMLU-Pro, compared with **95.3% for BF16**. We tested 300 questions with four samples per q & thinking enabled for all quants
>
> For MLX we managed to **port UD3.1 to it** so more MLX quants from us in the future!

## Scanned reply (2128743188043386974) — the one the scan surfaced

> We ran **KLD comparing engram switching from IQ4_NL, Q5_1, Q8_0 and BF16** with 512ctx and longer 32K ctxs and across our 12 eval suite (tool calls, chat, multilingual etc) — they do well!
>
> **A Q8_0 table reduced KLD by about 6% on UD-Q4_K_XL.** More details in https://unsloth.ai/docs/models/qwen4

## Context

The "engram" is Unsloth's hashed n-gram knowledge table, inherited from the Qwen3.8-Flash-Next architecture and stored on SSD (~30% of a 4-bit quant). Unsloth ships it as a separate file with sibling precisions (BF16 / Q8_0 / Q5_1 / IQ4_NL) so any quant can mix-and-match engram precision independently of the weight quant. Full precision table and the doc's own framing (including "BF16 showed no improvement" over Q8_0) are in `raw/articles/unsloth.ai--docs-models-qwen4--2026-12-04.md`.

All figures are vendor-run on Unsloth's own eval suites.
