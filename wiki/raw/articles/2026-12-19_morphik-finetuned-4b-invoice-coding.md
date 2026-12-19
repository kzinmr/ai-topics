---
title: "Why we finetuned a 4B model to code invoices (Morphik)"
url: "https://www.morphik.ai/guides/why-we-finetuned-a-4b-model-to-code-invoices"
source: "morphik.ai"
date: "2026-12-19"
fetched_at: "2026-12-19T11:05:00Z"
hn_discussion: "https://news.ycombinator.com/item?id=50955200"
hn_points: 20
tags: [fine-tuning, small-language-model, distillation, cost]
source_type: "official_blog"
confidence: high
---

# Why we finetuned a 4B model to code invoices

Source: Morphik (morphik.ai) engineering guide. Company uses AI to automate back-office work
(AP/AR financial workflows and compliance/auditing).
HN: https://news.ycombinator.com/item?id=50955200 (20 points as of fetch).

## TL;DR

Morphik moved **~80% of its production AI workload** from frontier models to **fine-tuned small
models**, while matching Sonnet-level accuracy on a held-out eval and cutting inference cost by
**~68%**. The invoice-coding example: inference cost dropped from **11.85¢ to 3.77¢ per invoice**
(a ~68% reduction) using Anthropic's **Sonnet 4.6** as the baseline.

## Pipeline

Invoice workflow: upload/email → scanned PDF → **Model 1 (parsing)** → structured invoice data →
**Model 2 (itemization & GL coding)** → GL-coded line items → ledger/ERP. The post focuses on
**Model 2**.

**Tools given to Model 2** (the harness is a tool-using agent):
- Search vendors — fuzzy search active vendors by name
- Vendor history — for a vendor id, list accounts previously used + example of how the most recent
  bill was coded
- Search accounts — fuzzy + keyword search over the chart of accounts
- Calculate — a calculator
- Error-reporting — a "give up" button

Structured output describes how the invoice will be entered into the ledger; a human approves/edits,
which makes **approval rate** (% outputs accepted without edits) the primary eval metric.

## Evaluation design

- Kept prompt, tools, and validation logic identical; only the model changed.
- **"Froze the tools in time":** the vendor-history tool can leak the answer if an invoice is
  rerun. Fix: for each invoice, tools only see records from before the day it was uploaded.
- Eval sets: 553 invoices (Oct 20–30) for dev, 400 (Nov 1–13) for testing. **Finetuning data
  predates both**; eval invoices kept out of training (all later dates) so the model only sees bills
  it never saw.
- Side note: in some invoice-coding evals, **Sonnet 4.6 outperformed newer Sonnet versions and even
  GPT-6 Sol**.

## Training-data generation (distillation recipe)

Ground truth = final GL codes in the customer's ERP, but no record of *how* the human looked up the
right accounts. Solution:
1. Use **Qwen3.8-Max** (scored almost identically to Sonnet 4.6 on the 553-invoice val set) to
   generate trajectories.
2. Run Qwen3.8-Max **~5 times per invoice** on a separate set (invoices before Oct 20); compare each
   answer to the customer's ERP entry; **keep the best run** including tool calls + tool returns.
3. Ended with **2,307 runs**.
4. **SFT of Qwen3.5-4B with LoRA** on those runs; at each step the 4B predicts what Qwen3.8-Max did
   next given everything seen so far. **Loss computed only on the model's tool calls and final
   answer** (replay/trajectory distillation).

## Results

- On the 553-invoice dev set, finetuning got **61 more invoices right** vs baseline (exact match with
  ERP as proxy for approval-without-edits).
- Net: ~80% of production workload on finetuned smalls; Sonnet-level accuracy on the held-out eval;
  ~68% inference cost reduction (11.85¢ → 3.77¢/invoice).

## When the tradeoff works (author's guidance)

Finetuning a small model pays off when: (a) the task is narrow and repeated at high volume, (b) you
have ground-truth labels (here, real ERP GL codes) to build a reliable eval, (c) the harness/tools
can be frozen for reproducible evals, and (d) approval-rate-style metrics make model swaps cheap to
measure. Estimate ROI by comparing per-unit frontier cost against fine-tuning + small-model serving
cost at your volume.

## Notes
- Primary source fetched server-rendered; confidence high.
- Model names (Qwen3.8-Max, Qwen3.5-4B, Sonnet 4.6, GPT-6 Sol) are as stated by Morphik.
