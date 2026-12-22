---
title: "Verifiability Asymmetry: Coding vs. Taste"
type: concept
created: 2026-12-22
updated: 2026-12-22
tags:
  - evaluation
  - ai-product
  - agentic-engineering
  - coding-agents
  - ai-slop
sources:
  - raw/newsletters/2026-12-21-how-i-ai-opus-5-6-sonnet-5-6-review-great-code-terrible-taste.md
---

# Verifiability Asymmetry: Coding vs. Taste

An explanatory model for why LLM capability improves unevenly across task domains: **model improvement speed tracks how verifiable a task's outcomes are**. Code is easy to verify (tests pass or fail, builds compile, benchmarks run), so coding capability compounds fast. Product judgment and visual/design taste are hard to verify, so models lag there — and the popular prompt *"just make it good"* no longer works without strong human direction or a real design system to ground the model.

The thesis was articulated by practitioner Claire in her one-week review of Claude Opus 5.6 / Sonnet 5.6 for Lenny's How I AI (Dec 21, 2026): *"Engineering speed has outpaced product and design taste."*

## Concrete Evidence from the Review

- **One-shot holiday 3D games** (*Santa's Midnight Route*, *Ice and Dust Racing*, *Ninety North*, *World of Wrapcraft*) are impressive prototypes — but Claire considers them *"slop until experienced game designers add real craft."* Coding ability alone does not produce finished quality when taste is the bottleneck.
- **Design system presence flips outcomes**: Opus delivered a strong ChatPRD redesign *because* it had a clear design system to follow; *Ninety North* improved when grounded in an existing reference (*Ari Dutilh's Small SF*). Left entirely on its own, the model's taste is wildly inconsistent.
- **References beat greenfield prompts** — the same mechanism: a reference is a proxy verifier for taste, importing a human-validated standard.
- **Budgeted autonomy works where verification is definable**: overnight runs succeed when given an evidence bar (tested pull request + documented remaining work) — i.e., when the run can *self-verify*. See the operational rules in [[concepts/claude/opus-5-6]].

## Why It Matters

- **Explains the benchmark-to-product gap**: leaderboards measure mostly verifiable tasks; the lagging capabilities are exactly the unverifiable ones product work depends on. Adjacent to [[concepts/benchmark-industrial-complex]] (what leaderboards fail to measure) and [[concepts/its-hard-to-eval-is-a-product-smell]] (eval difficulty as product smell — here, tasks where eval is *impossible* rather than merely hard).
- **Prescribes workflow**: keep humans on taste-critical decisions; give models references, design systems, and evidence bars; use multi-model workflows that route unverifiable "product thinking" to whichever model handles it best (in Claire's stack, Gemini 4 Neon) and verifiable execution to the coding leaders.
- **Hiring/skill implication**: as verification-able engineering gets cheap, scarce value shifts to judgment — the same conclusion Shreya Shankar reaches from the eval side ("the harder work is choosing what to measure", [[entities/shreya-shankar]]).

## Related Pages

- [[concepts/claude/opus-5-6]] / [[concepts/claude/sonnet-5-6]] — the release reviewed
- [[concepts/its-hard-to-eval-is-a-product-smell]] — complementary eval-difficulty thesis
- [[concepts/benchmark-industrial-complex]] — what verifiable leaderboards miss
- [[concepts/ai-slop]] — the artifact class the thesis predicts
