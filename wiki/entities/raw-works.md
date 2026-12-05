---
title: "Raymond Weitekamp (@raw_works)"
type: entity
created: 2026-04-21
updated: 2026-12-02
tags:
  - entity
  - person
  - rlm
  - dspy
  - lab
  - agent-skills
  - decision-model
  - coding-agents
status: complete
website: https://raw.works
handle: "@raw_works"
aliases: ["raw_works", "RAW Works", "Raymond Weitekamp"]
related: [dspy, recursive-language-models, recursive-decision-models, system-one-models, longcot, alex-zhang, stanford-nlp, typesafe-ai, omar-khattab]
sources:
  - raw/articles/raw-works-rlms-new-reasoning-models-2026-04-20.md
  - raw/articles/raw-works-rlms-sota-on-longcot-2026-04-19.md
  - raw/articles/2026-10-01_raw-works_recursive-decision-models.md
  - raw/articles/2026-05-12_raw-works_engineering-skills.md
  - raw/articles/2026-05-11_raw-works_code-execution-as-reasoning.md
  - raw/articles/2026-03-27_raw-works_mycelium-git-notes-agent-network.md
  - raw/articles/2026-02-12_raw-works_ypi-recursive-coding-agent.md
  - raw/articles/2026-06-20_raw-works_machine-studying-library-and-lab.md
  - https://raw.works/
  - raw/articles/2026-11-11_raw-works_ai-engineer-rdm-os1-talk.md
  - raw/articles/2026-12-02_raw-works_recursive-language-models-as-memory-systems.md
---

# Raymond Weitekamp (@raw_works)

**Role:** ML researcher, RLM (Recursive Language Model) practitioner
**Blog:** [raw.works](https://raw.works)
**X:** [@raw_works](https://twitter.com/raw_works)

## Overview

Raymond Weitekamp is an ML researcher focused on **Recursive Language Models (RLMs)** and DSPy-based scaffolding. His work has demonstrated that small open-source models with RLM scaffolding can outperform much larger closed models on long-reasoning benchmarks.

## Key Research Contributions

### RLMs Achieve SOTA on LongCoT (April 2026)

Demonstrated that DSPy.RLM with small Qwen3 models achieves SOTA on [LongCoT](https://longcot.ai/) benchmark:

| Model | LongCoT-Mini | LongCoT-Full |
|-------|-------------|--------------|
| Qwen3-8B + dspy.RLM | 6.5% (#7) | — |
| Qwen3.5-9B + dspy.RLM | 17.2% | 15.69% (SOTA) |
| Qwen3.5-27B + dspy.RLM | — | 22.18% (king) |
| GPT-5.2 | — | 9.83% |

> "Same model. Same weights. No fine-tuning. The scaffold is doing 100% of the lifting."

### RLM Blog Posts on raw.works

Published two foundational articles on RLMs:

1. **["RLMs are the New Reasoning Models"](https://raw.works/rlms-are-the-new-reasoning-models/)** (April 20, 2026)
   - Comprehensive history of reasoning + tool use in LLMs
   - Timeline from Chain-of-Thought (2022) to RLMs (2025-2026)
   - Three failure modes: Long Context, Memory, Long Reasoning

2. **["RLMs are SOTA on LongCoT"](https://raw.works/rlms-are-sota-on-longcot/)** (April 19, 2026)
   - Benchmark results showing RLM scaffolding beating GPT-5.2 with small models
   - Full LongCoT benchmark (2500 questions) validation

3. **["Recursive Language Models as Memory Systems"](https://raw.works/recursive-language-models-as-memory-systems/)** (Feb 11, 2026; reshared on X 2026-12-02 as *"vanilla rlm is itself a very powerful memory system"*)
   - Benchmarks RLM / DSPy.RLM on **LongMemEval** after seeing Mastra.AI's "observational memory" SOTA result. Raw saved at `raw/articles/2026-12-02_raw-works_recursive-language-models-as-memory-systems.md`.
   - Best result: **dspy.RLM + observational memory (Pydantic-typed) on Gemini 3 Flash = 89.8%** (~$0.035/query) — a Top-5 LongMemEval entry with only helper functions on top of `dspy.RLM`. Mastra (GPT-5-mini) leads at 94.87%.
   - Key findings: (a) *RLMs are powerful memory systems with no pre-processing*; (b) DSPy's enforced structured output keeps Gemini models "on the rails" vs the freeform standalone RLM package — Flash matched Pro inside DSPy.RLM (87.2% vs standalone-RLM Flash 58%); (c) cheap/fast models reach near-SOTA under RLM scaffolding.
   - Speculative claim: RLM-as-test-time-scaling may be **orthogonal to model size**, the way built-in CoT reasoning models gained separately from parameter count.
   - Caveat noted: ~$400 of GEPA prompt optimization *regressed* the score (89.8% → 87.8%) — overfit to small val sets. Several DSPy.RLM improvements upstreamed via stanfordnlp/dspy#9295.

## Technical Focus

- **RLM scaffolding**: Using DSPy.RLM to enable recursive prompting over long contexts
- **Long-reasoning benchmarks**: LongCoT, Oolong, LongMemEval
- **Small model + strong scaffold**: Proving scaffold quality > raw model size

## aiDotEngineer Talk: "Your Agent Doesn't Need an LLM for Every Decision" (Nov 11, 2026)

Weitekamp's talk on **"Operating System One"** went live on the aiDotEngineer YouTube channel
([video](https://www.youtube.com/watch?v=hFNbPmzzcEs), announced via
[tweet](https://x.com/raw_works/status/2120533459227562414) on 2026-11-11).

Content (per the official description):

- Extends the now-mainstream **RLM harness pattern** from generative LLMs to **decision models**
  (fast classifiers, a.k.a. **System One models**) — building "far more efficient workflows for
  coding agents, information retrieval and computer use."
- Public video presentation of **Recursive Decision Models (RDMs)** — see
  [[concepts/recursive-decision-models]] (first written up on raw.works, Oct 1, 2026).
- Introduces **"Operating System One"** — his vision for *real-time interfaces*, the interactive
  counterpart to System One decision models.
- Previews **oSo** — a new **computer-use decision agent** (https://oSo.computer).

Canonical resources: https://recursivedecisionmodels.com · https://github.com/rawwerks/rdm ·
https://openprose.ai

> Full transcript saved at `transcripts/hFNbPmzzcEs_ai-engineer-raymond-weitekamp-operating-system-one.md`
> (~7,900 words; the initial yt-dlp caption pull hit YouTube 429, retrieved via
> `youtube-content` helper instead). Notable beyond the RDM write-up: the talk names two further RDM
> primitives — **the Map** (shared pointer interface between decision model and LLM) and **the
> Arbiter** (write-lock gate for speculative parallel decisions) — and demos a pure-RDM Factorio
> agent plus **Earshot**, a real-time voice precursor to oSo (~45 ms learned latency).

## Related Entities

- [[entities/alex-zhang]] — Original RLM paper author
- [[concepts/dspy]] — DSPy framework (RLM reference implementation)
## Sources

- [raw.works](https://raw.works) — Blog
- [X: @raw_works](https://twitter.com/raw_works) — Profile
- [LongCoT-Mini results tweet](https://twitter.com/raw_works/status/2045208764509470742) (April 17, 2026)
- [Full benchmark results tweet](https://twitter.com/raw_works/status/2045581200622841941) (April 18, 2026)
- [27B results tweet](https://twitter.com/raw_works/status/2045818627006279745) (April 19, 2026)