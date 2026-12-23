---
title: "Train Your Own Decision Model (Gradiated linden-1)"
type: concept
created: 2026-12-23
updated: 2026-12-23
tags: [decision-model, model-training, fine-tuning, open-weight, system-one, structured-outputs, qwen, gemma]
sources:
  - raw/articles/2026-12-21_gradiated_train-your-own-decision-model.md
confidence: medium
related:
  - "[[concepts/decision-model-playbook]]"
  - "[[concepts/recursive-decision-models]]"
  - "[[entities/typesafe-ai]]"
  - "[[concepts/ai-gateway-production-index]]"
  - "[[concepts/perplexity-decider]]"
  - "[[concepts/nvidia-nemotron-3-5-decision]]"
---

# Train Your Own Decision Model (Gradiated linden-1)

Gradiated staff engineer **Charley Carriero** (Dec 21, 2026, HN 188 pts) argues that decision models are not a new model *category* but **an evolution of traditional ML classifiers** — and that any team doing repetitive, high-throughput decision work should fine-tune its own small model instead of renting a hosted one. The proof: Gradiated trained **linden-1** in **one day** and it **outperforms [[entities/typesafe-ai|Jev]]**, the first decision model to appear on OpenRouter.

This is the practitioner counterweight to the [[concepts/decision-model-playbook]] (PostHog, "gate LLM calls") and the hosted offerings [[concepts/gemini/gemini-decision-2]] ($0.10/MTok) and [[concepts/nvidia-nemotron-3-5-decision]] (open, local). Gradiated's pitch is the **DIY open-weight** lane: start from an open-weight base that already beats Jev, then specialize.

## Why decision models are just classifiers

A decision model returns a **structured list of outcomes + the probability each is correct** — exactly what a classic classifier does. "Largeness" only matters for models spanning a broad landscape of disciplines; for repetitive workflows (content moderation, security checking) **small well-trained models are the fastest and most accurate** options. Carriero's framing demystifies the hype: decision models are System-1 classifiers ([[concepts/recursive-decision-models]], [[concepts/system-one-models]]) wearing an LLM's clothes.

The category is scaling fast: Jev appeared on OpenRouter only **13 weeks** before this post, and decision-model traffic was already **21% of all OpenRouter requests** (consistent with the 26% figure in [[concepts/ai-gateway-production-index]]).

## The mechanism: skip the decode phase

The technical core is a clean explanation of *why decision models are cheap* — and it is an inference-side trick, not an architecture change. A transformer splits work into two phases:

1. **Prefill** — every input token is processed **in parallel**; the model builds up context and produces the *first* output token.
2. **Decode** — the first output token is fed back autoregressively to produce the second, third, … until a stop token. This is where text generation (and cost/latency) actually accrues.

A decision model **keeps prefill, throws away decode**. The model is unchanged; only its implementation is altered to stop after the first forward pass. Demonstrated on the same prompt:

- **[[entities/gemma-4|Gemma]] 4 31B** (chat): "Should we build Uber for dogs?" → **171 output tokens** of playful prose ending in "C. No."
- **linden-1**: `{"choice": "No", "confidence": 0.162, "probabilities": {...}}` → **0 output tokens** (209 input tokens, 0 output).

## From vocabulary distribution to decision probabilities

At the end of prefill you have a probability vector over the **entire vocabulary** (Gemma's: 262,144 tokens) — the distribution for the *next token*, not the decision. The trick that makes this usable: **use the capital letters A/B/C as answer options.** Gemma's vocabulary contains each capital letter as a **single, distinct token**, so the probabilities of "A", "B", "C" *are already* the decision probabilities — you read them straight off the prefill logits without ever decoding. (The "first output token" the model technically produces is the most likely *word* of the would-be answer, which is discarded — hence "0 tokens.")

This is why picking a decision-adapted open-weight base matters: the widely-used open-weight decision model on OpenRouter is built on a small **[[entities/qwen|Qwen]] 3.8 27B** chat model; linden-1 is adapted from Gemma 4 31B. Adapting the capital-letter tokenization is the shared enabling move.

## Takeaway

Decision models are **cheap because decode is skipped**, and **small models win** on narrow, repetitive decisions. Gradiated's linden-1 result — one day of training to beat Jev — is a vendor self-report (confidence capped), but it concretely grounds the "train your own" thesis: fine-tune an open-weight decision-adapted base, exploit single-token A/B/C option encoding, and you get structured, calibrated decisions at a fraction of a frontier model's cost. Pairs with [[concepts/calibrated-escalation]] for deciding *when* to hand a low-confidence call back to a big model.

## See also

- [[concepts/decision-model-playbook]] — PostHog production patterns
- [[concepts/recursive-decision-models]] — System-1 structured-output decisions
- [[concepts/perplexity-decider]] — open-weight decision model comparison
- [[concepts/nvidia-nemotron-3-5-decision]] — NVIDIA's open 8B decision model
- [[concepts/ai-gateway-production-index]] — decision-model traffic share
