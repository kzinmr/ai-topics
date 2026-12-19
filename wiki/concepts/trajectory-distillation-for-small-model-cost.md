---
title: "Trajectory distillation for small-model cost reduction"
type: concept
created: 2026-12-19
updated: 2026-12-19
tags: [fine-tuning, small-language-model, distillation, cost, tool-use]
sources:
  - raw/articles/2026-12-19_morphik-finetuned-4b-invoice-coding.md
confidence: high
---

# Trajectory distillation for small-model cost reduction

**Trajectory distillation** (a.k.a. *replay* or *agent-trajectory SFT*) is a recipe for replacing a
frontier model with a much smaller [[concepts/small-language-models|small language model]] on a
**narrow, high-volume, tool-using task**: record the frontier model's full tool-call trajectories on
labelled data, keep the runs that match ground truth, and supervised-fine-tune a small model to imitate
the *next action* — with loss applied **only to tool calls and the final answer**, not the prompt.

This page documents the recipe via a 2026 production case study and connects it to
[[concepts/fine-tuning|fine-tuning]], [[concepts/model-distillation|distillation]], and
[[concepts/model-routing|model routing]].

## Canonical case study — Morphik invoice coding (Dec 2026)

Morphik (back-office AP/AR + compliance automation) moved **~80% of its production AI workload** from
frontier models to fine-tuned small models. The invoice-coding example:

| | Baseline | Fine-tuned |
|---|---|---|
| Model | [[entities/anthropic|Sonnet]] 4.6 | Qwen3.5-4B (LoRA) |
| Cost / invoice | 11.85¢ | **3.77¢ (~68% cut)** |
| Accuracy | held-out Sonnet-level | matched |
| Dev-set gain | — | **+61 invoices correct** (553-invoice set) |

### Recipe
1. **Pick a label-rich task** with a real ground-truth signal (here, the GL codes customers entered in
   their ERP) and a metric that is cheap to measure (approval rate = % outputs accepted without edits).
2. **Generate trajectories** with a strong teacher (Qwen3.8-Max, chosen because it scored ≈ Sonnet 4.6 on
   the val set), running it **~5× per input** and keeping the best run per input — including tool calls and
   tool returns → **2,307 trajectories**.
3. **SFT the small model with LoRA** on those trajectories; at each step predict the teacher's next action
   given the history. **Mask the loss to tool calls + final answer only.**
4. **Freeze tools in time** for eval reproducibility — the vendor-history tool can otherwise leak the
   answer on reruns; restrict each invoice's tool views to records predating its upload date.
5. **Keep eval data temporally disjoint** from training (training data predates all eval invoices).

### When the tradeoff pays off
- Task is **narrow + repeated at high volume** (per-unit frontier cost dominates).
- You have **real ground-truth labels** to build a trustworthy eval.
- Your harness/tools can be **frozen** for reproducible comparison.
- Estimate ROI = (frontier per-unit cost − small-model serving cost) × volume vs fine-tuning cost.

## Caveats / contested observations

- **Newer ≠ better on a narrow task**: Morphik reports Sonnet 4.6 beat *newer* Sonnet versions and even
  "GPT-6 Sol" on invoice-coding evals. Single-company, internal eval → confidence limited; a reminder to
  re-benchmark on your own workload rather than assuming latest = best. (See
  [[concepts/silent-model-capability-degradation]].)
- The whole result is a **vendor-reported internal eval** — not independently replicated.
- Trajectory distillation transfers *behaviour* (which tool to call, how to answer), not necessarily the
  teacher's broad reasoning — it is strongest exactly where the task distribution is tight. Compare the
  limits noted in [[concepts/distillation-does-not-transfer-censorship]].

## Related
- [[concepts/fine-tuning]]
- [[concepts/model-distillation]]
- [[concepts/small-language-models]]
- [[concepts/model-routing]]
- [[concepts/coding-agents/agentic-coding]]
