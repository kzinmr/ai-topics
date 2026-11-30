---
title: "Karpathy RL Agents"
type: concept
created: 2026-04-25
updated: 2026-11-30
tags:
  - concept
  - agentic-engineering
  - reinforcement-learning
  - agentic-rl
  - autoresearch
  - agent-training
aliases:
  - karpathy-rl-agents
  - karpathy-loop
  - system prompt learning
related:
  - concepts/harness-engineering/agentic-workflows/karpathy-rl-agents
  - concepts/agents-self-improvement-learning
  - concepts/agents-that-build-themselves
  - entities/andrej-karpathy
sources:
  - raw/articles/avichawla-rl-agents-karpathy-system-prompt-learning-2026-04-28.md
  - "https://github.com/karpathy/autoresearch/"
  - "https://www.youtube.com/watch?v=kwSVtQ7dziU"
  - "https://github.com/OpenPipe/ART"
---

# Karpathy RL Agents

Umbrella concept for Andrej Karpathy's 2025-2026 theses on **reinforcement learning for LLM agents** — spanning two distinct but related threads: (1) the **Agentic Research Loop** ("Karpathy Loop" / AutoResearch), where agents autonomously run the AI-research experiment cycle; and (2) **"system prompt learning"**, the argument that the system prompt is an under-used learning signal that RL training should exploit instead of hand-crafted scalar reward functions.

> Canonical deep-dive for thread (1): [[concepts/harness-engineering/agentic-workflows/karpathy-rl-agents]] (Karpathy RL Agents — Agentic Research Loop). This page is the hub and additionally documents thread (2).

## Thread 1 — The Agentic Research Loop ("Loopy Era")

Karpathy's March 2026 [AutoResearch](https://github.com/karpathy/autoresearch/) project (a ~630-line script) plus No Priors podcast elaboration: agents read `train.py`, propose hypotheses, run experiments, read results, and iterate — autonomously and continuously. Full details, quotes, and the vibe-coding → agentic-engineering transition are on the canonical sub-page linked above.

## Thread 2 — System Prompt Learning

Documented in Avi Chawla's April 2026 X article *"How top AI labs are building RL agents in 2026"*:

> "He argued in 2025 that we're missing a major learning paradigm for LLMs, something he tentatively called 'system prompt learning.' The core idea is that the system prompt carries a richer signal than a scalar reward, and RL training should be finding ways to leverage that signal rather than relying solely on hand-crafted reward functions."

**Sourcing caveat (from the raw article):** no specific Karpathy tweet/post uses the exact term "system prompt learning" — it is likely Chawla's coinage summarizing Karpathy's broader 2026 arguments (Sequoia Ascent fireside chat on verifiability; his April 2026 tweet that verifiable domains are "easily amenable to reinforcement learning training"). Treat the label as contested attribution.

### The RL lineage it sits in

| Generation | Method | Verification | Cost |
|-----------|--------|--------------|------|
| **RLHF** (2022, InstructGPT) | human rankings → reward model → PPO | human preference | 4 full-size models in memory |
| **RLVR** (Jan 2025, DeepSeek R1) | rule-based verifiers (math answers, compilers) | deterministic | GRPO drops critic → 2 models (R1-Zero: 15.6% → 77.9% AIME) |
| **RULER / LLM-as-judge** (2026, OpenPipe ART) | judge scores N trajectories *relatively* against the system prompt | system prompt as implicit rubric | works with cheap judges (Qwen3 32B) |

**The gap Karpathy's idea targets:** RLVR only covers math/code. Most agent workflows (RAG, support, summarization) have no deterministic verifier, and hand-written reward functions are brittle and must be rewritten whenever the system prompt changes. If the system prompt already *is* the task specification, it should be the reward signal — RULER's relative scoring against the system prompt is the practical embodiment.

## Key Insight

Both threads share one Karpathy framing: **agent training and agent research are both loops that should be closed with verifiable feedback** — experiments self-score in AutoResearch; system prompts self-score in RULER-style RL. This places the concept inside the broader self-improvement stack ([[concepts/agents-self-improvement-learning]], [[concepts/agents-that-build-themselves]]) at the *training-signal* layer rather than the weights layer.

## Graph Structure Query

```
[karpathy-rl-agents] ──author──→ [entity: andrej-karpathy]
[karpathy-rl-agents] ──part-of──→ [concept: agents-self-improvement-learning]
[karpathy-rl-agents] ──canonical-subpage──→ [concept: harness-engineering/agentic-workflows/karpathy-rl-agents]
[karpathy-rl-agents] ──embodies──→ [concept: autoresearch / karpathy-loop]
[karpathy-rl-agents] ──relates-to──→ [concept: agents-that-build-themselves]
```

## Related Concepts

- [[concepts/harness-engineering/agentic-workflows/karpathy-rl-agents]] — canonical Agentic Research Loop page
- [[concepts/agents-self-improvement-learning]] — the umbrella self-improvement taxonomy
- [[concepts/agents-that-build-themselves]] — RSI thesis and its critiques
- [[concepts/ai-agents]] — general agent landscape

## Sources

- Avi Chawla, *How top AI labs are building RL agents in 2026* (X article, 2026-04-28) — [[raw/articles/avichawla-rl-agents-karpathy-system-prompt-learning-2026-04-28]]
- [karpathy/autoresearch](https://github.com/karpathy/autoresearch/)
- No Priors podcast — https://www.youtube.com/watch?v=kwSVtQ7dziU
- [OpenPipe/ART](https://github.com/OpenPipe/ART) (RULER)
