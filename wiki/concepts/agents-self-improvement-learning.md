---
title: "Agents, Self-Improvement, Learning"
type: concept
created: 2026-04-25
updated: 2026-11-30
tags:
  - concept
  - ai-agents
  - self-improving
  - recursive-self-improvement
  - rsi
  - agent-training
aliases:
  - agents-self-improvement-learning
  - agent self-improvement
  - self-improving agents
related:
  - concepts/agents-that-build-themselves
  - concepts/language-model-weight-self-rewriting
  - concepts/karpathy-rl-agents
  - concepts/weight-space-programming
sources:
  - raw/articles/2026-06-07_anthropic_recursive-self-improvement.md
  - raw/articles/2026-09-11_hebbia_you-cant-short-the-singularity.md
  - raw/articles/2026-07-04_lilianweng-harness-engineering-self-improvement.md
---

# Agents, Self-Improvement, Learning

Hub concept for the 2025-2026 body of work on AI systems that improve *other* AI systems — from practical harness-level self-improvement (agents that refine their own skills, prompts, and training pipelines) to the theoretical end-state of **recursive self-improvement** (RSI): an AI fully designing its own successor.

## The Improvement Spectrum

Self-improvement is not one thing. Wiki sources organize into four layers, ordered by what gets modified:

| Layer | What improves | Mechanism | Wiki page |
|-------|--------------|-----------|-----------|
| **L1 Harness/skills** | prompts, skills, tool configs | agent edits its own scaffolding (self-improvement loops for SKILL.md, self-healing tests) | [[concepts/agent-skills]], warp self-improvement-loop posts |
| **L2 Training signal** | reward functions, RL pipelines | agents run experiment loops (AutoResearch/Karpathy Loop), system-prompt-as-reward (RULER) | [[concepts/karpathy-rl-agents]] |
| **L3 Weights** | model weights directly | weight self-rewriting, weight-space programming | [[concepts/language-model-weight-self-rewriting]], [[concepts/weight-space-programming]] |
| **L4 Full RSI** | the whole research cycle incl. architecture | AI designs/trains its successor — "closing the loop" | [[concepts/agents-that-build-themselves]] |

Most deployed "self-improving agents" in 2026 are L1-L2; L3-L4 remain research and argument.

## Anthropic's Evidence Base (June 2026)

*When AI builds itself* (Anthropic Institute — Favaro & Clark) is the canonical measurement document for L1→L2 progress:

- **8x** code shipped per engineer per quarter vs 2021-2025; **>80%** of merged code authored by Claude (May 2026, up from low single digits pre-Claude Code).
- Task-length horizon **doubling every ~4 months** (was 7): 4 min (Opus 3, 2024) → 1.5 hr (Sonnet 3.7) → 12 hr (Opus 4.6); weeks-scale tasks projected 2027.
- Benchmarks: SWE-bench 2% → 93.9%; CORE-Bench <20% → 85% (research reproduction) in under a year; MLE-Bench 16.9% → 64.4%.
- Claude shipped 800+ fixes in April 2026 cutting an API error class 10x; median researcher self-reports ~4x output.
- Three declared futures: **Continuation / Acceleration / Failure** — RSI "not inevitable" but "could come sooner than most institutions are prepared for."

## Skeptic and Accelerationist Counterparts

- **Skeptics**: [[concepts/agents-that-build-themselves]] collects the critiques of the RSI thesis (I.J. Good's intelligence-explosion argument, its hidden assumptions — ease of problem-to-instance generation, architecture discovery from data, evaluation as proxy for value).
- **Accelerationists**: Hebbia's *You Can't Short the Singularity* (Sivulka, 2026-09-10) argues markets fall to AI in a predictable order, private markets next, and betting against capability growth is structurally losing — the Maeslantkering "switch model of the tide" metaphor: a binary model of AI progress misses the shape of the curve.
- **Practitioner bridge**: Lilian Weng's harness-engineering essay ([[raw/articles/2026-07-04_lilianweng-harness-engineering-self-improvement]]) frames self-improvement as environment design, not magic — L1 work is where the leverage actually is today.

## Key Ideas

- **Self-improvement is incremental, not eureka**: Anthropic's framing — paradigm ideas (Transformer, MoE) arrive years apart; the "99% perspiration" of scaling-breaking-fixing is what agents automate first.
- **The bottleneck migrates outward**: writing code → reviewing code → proposing research directions. Each layer automates and pushes the human constraint one level up (review becomes the bottleneck when generation outpaces it).
- **Verifiability gates self-improvement**: loops close only where feedback is cheap and trustworthy ([[concepts/karpathy-rl-agents]]); domains without verifiers resist self-improvement — this is why L1-L2 progress is lumpy across task families.
- **Safety framing**: full RSI raises loss-of-control risk; Anthropic explicitly asks for the *option* to slow/pause frontier development with coordination mechanisms, rejecting unilateral pauses.

## Graph Structure Query

```
[agents-self-improvement-learning] ──includes──→ [concept: karpathy-rl-agents] (L2)
[agents-self-improvement-learning] ──includes──→ [concept: language-model-weight-self-rewriting] (L3)
[agents-self-improvement-learning] ──contrasts──→ [concept: agents-that-build-themselves] (skeptic view of L4)
[agents-self-improvement-learning] ──evidenced-by──→ [raw: 2026-06-07_anthropic_recursive-self-improvement]
[agents-self-improvement-learning] ──relates-to──→ [concept: technological-singularity]
```

## Related Concepts

- [[concepts/agents-that-build-themselves]] — the RSI thesis and its critiques (the deep page)
- [[concepts/karpathy-rl-agents]] — training-signal layer (L2)
- [[concepts/language-model-weight-self-rewriting]] — weights layer (L3)
- [[concepts/weight-space-programming]] — editing models as programs
- [[concepts/harness-engineering]] — the L1 discipline
- [[concepts/technological-singularity]] — the historical idea this literature revives

## Sources

- Anthropic Institute, *When AI builds itself* (2026-06-04) — [[raw/articles/2026-06-07_anthropic_recursive-self-improvement]]
- George Sivulka, *You Can't Short the Singularity*, Hebbia (2026-09-10) — [[raw/articles/2026-09-11_hebbia_you-cant-short-the-singularity]]
- Lilian Weng, harness-engineering & self-improvement essay (2026-07) — [[raw/articles/2026-07-04_lilianweng-harness-engineering-self-improvement]]
