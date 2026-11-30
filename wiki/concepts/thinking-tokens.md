---
title: "Thinking Tokens"
type: concept
created: 2026-04-25
updated: 2026-11-30
tags:
  - concept
  - reasoning
  - reasoning-model
  - token-economics
  - cost-optimization
  - test-time-compute
aliases:
  - thinking tokens
  - reasoning tokens
  - thinking budget
related:
  - concepts/test-time-scaling
  - concepts/tree-of-thoughts
  - concepts/thinkingcap
  - concepts/illusion-of-thinking
  - concepts/token-economics
sources:
  - "https://seangoedecke.com/programming-with-ai-agents-as-theory-building/ (context: agent reasoning logs)"
  - "HN 2026-10-23 — ThinkingCap (39% cheaper thinking, accuracy unchanged)"
---

# Thinking Tokens

**Thinking tokens** (a.k.a. *reasoning tokens*) are the tokens a reasoning model emits in its internal chain-of-thought before producing a visible answer. Since o1/R1-style models (late 2024 onward), they are the dominant cost and latency driver of inference — and, increasingly, a **tunable efficiency dimension separable from capability**.

## Summary

- Reasoning models "think out loud" internally: every unit of [[concepts/test-time-scaling]] is paid for in thinking tokens.
- The core 2025-2026 engineering question shifted from *can models think?* to *how many thinking tokens does this task family actually deserve?*
- A growing toolchain (budget caps, per-task allocation, thought compression, early-exit) treats the thinking budget as a first-class hyperparameter.

## Key Ideas

- **Thinking tokens are the bill for test-time compute.** Chain-of-thought-style search ([[concepts/tree-of-thoughts]]) was externalized into the model itself: instead of sampling N candidates and scoring them, the model spends thousands of internal tokens exploring, backtracking, and verifying. That internalization is what makes the token count — not the prompt — the primary cost lever.
- **Thinking-token counts exploded with capability.** From early CoT (~hundreds of tokens) to R1-style models emitting 10K-60K+ reasoning tokens on hard tasks, with behaviors like self-correction loops and "aha moments" inflating counts further. Cost per query became dominated by thinking, not output.
- **Thinking length is compressible.** The clearest demonstration: [[concepts/thinkingcap]] (Oct 2026) — a RL training recipe that cuts thinking tokens ~39% with *no accuracy loss*, hitting hardest exactly where long thinking was wasteful and leaving it alone where length earned its cost. Operational insight: **token budgets should be allocated per task family, not globally**.
- **Not all thinking is real thinking.** [[concepts/illusion-of-thinking]] (Apple, 2025) is the skeptic's counterweight: on problems scaling beyond training distribution (Tower of Hanoi), long thinking traces can be elaborate pattern-matching rather than genuine planning — meaning some thinking tokens purchase *confidence theater*, not correctness.

## Techniques for Controlling Thinking Tokens

| Technique | Mechanism | Example |
|-----------|-----------|---------|
| **Budget capping** | Hard/soft cap on reasoning tokens per request; provider "thinking effort" knobs | Claude extended-thinking budgets, GPT-5 reasoning-effort levels |
| **Trained restraint** | RL reward shaping penalizes token count at equal accuracy | [[concepts/thinkingcap]] (vLLM drop-in, same recipe, -39% thinking) |
| **Per-task allocation** | Route simple queries to low/no thinking, reserve budgets for hard families | hybrid-reasoning models, router-based dispatch |
| **Early exit / self-termination** | Model decides when it has "enough" reasoning and answers | learned EOS-on-confidence, overthinking mitigation |
| **Thought compression** | Summarize or prune the chain before/while generating | distilled CoT, latent-space reasoning research |

## Terminology

- **Thinking token**: a reasoning-trace token billed but typically hidden from the user (sometimes exposed as a summary).
- **Thinking budget / thinking effort**: the configured or learned allowance of thinking tokens for a request.
- **Overthinking**: spending thinking tokens past the point of accuracy gain — the waste target of ThinkingCap-style training.
- **Underthinking**: cutting the budget so far that the model skips verification steps it needed; the failure mode budget-cutting must avoid.

## Graph Structure Query

```
[thinking-tokens] ──measures──→ [concept: test-time-scaling]
[thinking-tokens] ──contrasts──→ [concept: illusion-of-thinking]
[thinking-tokens] ──optimized-by──→ [concept: thinkingcap]
[thinking-tokens] ──successor-of──→ [concept: tree-of-thoughts]
[thinking-tokens] ──part-of──→ [concept: token-economics]
```

> Thinking tokens are the priced currency of [[concepts/test-time-scaling]]; [[concepts/thinkingcap]] is the canonical demonstration they can be cut without capability loss; [[concepts/illusion-of-thinking]] warns that raw thinking-token count is not evidence of reasoning quality; the idea descends from externalized search in [[concepts/tree-of-thoughts]].

## Related Concepts

- [[concepts/test-time-scaling]] — the scaling paradigm thinking tokens pay for
- [[concepts/tree-of-thoughts]] — the 2023 externalized-search ancestor
- [[concepts/thinkingcap]] — trained reduction of thinking tokens
- [[concepts/illusion-of-thinking]] — skepticism about thinking-token productivity
- [[concepts/token-economics]] — separating and pricing thinking vs output tokens
- [[concepts/ai-industry-economics]] — thinking-token cost at inference-market scale

## Sources

- ThinkingCap HN discussion (2026-10-23) — 39% thinking-token reduction, accuracy unchanged
- Apple Research, *The Illusion of Thinking* (2025)
- See also: [[concepts/kimi-k2-thinking]], [[concepts/mai-thinking]] for thinking-model releases
