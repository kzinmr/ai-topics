---
title: "ML in Production (Applied ML Systems)"
type: concept
aliases:
  - machine-learning-in-production
  - applied ML
  - MLOps
created: 2026-04-25
updated: 2026-12-11
tags:
  - concept
  - mlops
  - evaluation
  - ai-agents
status: active
related:
  - entities/eugene-yan
  - concepts/llm-evaluation-harness
  - concepts/ai-agents
sources:
  - https://huyenchip.com/mlops/
  - https://eugeneyan.com/writing/
  - https://github.com/eugeneyan/applied-ml
---

# ML in Production (Applied ML Systems)

**ML in production** is the practice — and the discipline of failure modes — around shipping machine-learning systems that serve real users at scale: data pipelines, model serving, evaluation, monitoring, and the organizational scaffolding that keeps a probabilistic system trustworthy under change. It is where most ML value is created and most ML projects die.

## Key Ideas

- **The system, not the model**: production ML value is dominated by problem framing, data quality, latency/cost budgets, and maintenance — not leaderboard score. The canonical diagram ("Designing Machine Learning Systems", Chip Huyen) puts *data validation* and *training-serving skew checks* before model choice.
- **Feedback loops as architecture**: production systems differ from benchmarks because predictions feed back into the world (ranking → clicks → retraining data). Silent feedback loops are a first-class failure mode.
- **Monitoring is evaluation that never stops**: offline evals gate deployment; online monitoring (drift, calibration decay, business metrics, guardrail hit-rates) detects the world moving after release. See [[concepts/model-drift]].
- **The 90/10 rule of latency and cost**: for LLM-era systems, serving cost per request and tail latency, not accuracy, usually decide whether a feature ships.
- **Ghost knowledge** (Eugene Yan's term): the practical, unwritten lessons of applied ML that only emerge from shipping — the reason curated company case studies ([[https://github.com/eugeneyan/applied-ml|applied-ml]], 28.7K stars) are a primary curriculum.

## Canonical Practitioner Canon

| Source | Contribution |
|---|---|
| [[entities/eugene-yan]] — eugeneyan.com | Pattern language for LLM systems: evals-first development, RAG patterns, prototyping → production ladder |
| Chip Huyen — *Designing Machine Learning Systems* (O'Reilly) | The end-to-end production ML reference: data pipelines → serving → monitoring |
| Huyen's MLOps book (free online) | Iteration-speed taxonomy (MLOps levels 0→2) |
| Google "Hidden Technical Debt in ML Systems" (NeurIPS'12) | Original taxonomy: glue code, feedback loops, configuration debt, testing debt |
| Google "Rules of ML" | Organizational rules of thumb (monitor everything, serve the simplest model) |

## LLM-Era Additions

Production ML for LLMs reuses the classical discipline but adds:

- **Evals as the new test suite** — LLM-as-judge, golden sets, regression gates: [[concepts/llm-evaluation-harness]], [[concepts/evals-for-ai-agents]]
- **Prompt/context versioning** — prompts are deployable artifacts; changes need the same gating as model swaps
- **Serving economics** — caching ([[concepts/prompt-caching]]), batching, quantization decide feasibility: [[concepts/llm-inference]]
- **Agent-specific failure modes** — drift across tool APIs, compounding error over long horizons: [[concepts/agent-model-drift]]

## Related Concepts

- [[entities/eugene-yan]] — the wiki's primary figure for this domain (applied-ml, open-llms; Amazon → Anthropic)
- [[concepts/fine-tuning]] / [[concepts/post-training/_index|post-training]] — production post-training pipelines
- [[concepts/ai-agents]] — the current dominant production-ML workload
- [[concepts/technical-debt]] (not yet a page) — classical framing extended to ML

## Sources

- [eugeneyan.com — writing](https://eugeneyan.com/writing/)
- [applied-ml (GitHub)](https://github.com/eugeneyan/applied-ml)
- [MLOps: Continuous delivery and automation pipelines in ML (Google)](https://www.oreilly.com/content/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning/)
- [Designing Machine Learning Systems — Chip Huyen](https://huyenchip.com/mlops/)
