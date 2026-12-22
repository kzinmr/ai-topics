---
title: "Chris Albon"
type: entity
created: 2026-12-22
updated: 2026-12-22
tags:
  - person
  - researcher
  - ai-researcher
  - nonprofit
  - open-data
sources:
  - raw/newsletters/2026-12-22-the-industrial-benchmark-complex-and-data-science-for-ai.md
related:
  - "[[concepts/agentic-eval-engineering]]"
  - "[[concepts/benchmark-industrial-complex]]"
---

# Chris Albon — ML Lead, Wikimedia Foundation

**Chris Albon** leads **machine learning and data platform engineering at the Wikimedia Foundation**. He is co-author of *Machine Learning with Python Cookbook* (O'Reilly).

## Role & Work

- **Wikimedia Foundation**: responsible for ML systems serving Wikipedia — including the model that catches vandalism/edit abuse across the encyclopedia's **300+ language editions**.
- **Task-level evals over leaderboards**: because leaderboard scores say little about whether a model can detect malicious edits in the specific languages Wikimedia serves, his team builds evals around Wikimedia's own tasks rather than adopting public benchmark rankings. See [[concepts/agentic-eval-engineering]].
- **"Log everything you hardcode"**: after his Wikipedia summarizer agent silently capped input reading at word 300, he now requires agents to log every hardcoded decision — a rule he says catches such a decision every single time.
- **Eval externalities**: uses the example "the eval passes and support calls go up" to show a model can win on the measured task while creating work elsewhere in the organization.

## Appearances

- **Vanishing Gradients** (Dec 22, 2026): "The Industrial Benchmark Complex and Data Science for AI" with host [[entities/hugo-bowne-anderson]], [[entities/shreya-shankar]], and [[entities/hamel-husain]].

## Publications

- *Machine Learning with Python Cookbook* (O'Reilly, co-author).

## Related Pages

- [[concepts/agentic-eval-engineering]] — operational rules from the Dec 2026 episode
- [[concepts/benchmark-industrial-complex]] — the leaderboard critique discussed
- [[entities/hamel-husain]] / [[entities/shreya-shankar]] — co-panelists
