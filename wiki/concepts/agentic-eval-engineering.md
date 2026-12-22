---
title: "Agentic Eval Engineering"
type: concept
created: 2026-12-22
updated: 2026-12-22
tags:
  - evaluation
  - agent-evaluation
  - agentic-engineering
  - trace-analysis
  - decision-model
  - benchmark-framing
sources:
  - raw/newsletters/2026-12-22-the-industrial-benchmark-complex-and-data-science-for-ai.md
related:
  - "[[concepts/benchmark-industrial-complex]]"
  - "[[concepts/its-hard-to-eval-is-a-product-smell]]"
  - "[[entities/hamel-husain]]"
  - "[[entities/shreya-shankar]]"
  - "[[entities/chris-albon]]"
---

# Agentic Eval Engineering

The practitioner discipline of evaluating LLM agents *for your own product and users*, as opposed to consuming public leaderboards. Synthesized from the Dec 22, 2026 Vanishing Gradients episode "The Industrial Benchmark Complex and Data Science for AI" ([[entities/hugo-bowne-anderson]] with [[entities/chris-albon]], [[entities/shreya-shankar]], and [[entities/hamel-husain]]). It is the operational counterpart to the [[concepts/benchmark-industrial-complex]] critique: if leaderboards cannot be trusted for deployment decisions, here is what builders do instead.

## Operational Rules

### 1. Build task-level evals from your own domain (Albon, Wikimedia)
Wikipedia spans 300+ languages; a leaderboard score "might tell you very little about whether the model can spot a bad edit in the languages you need." Albon's team builds tests around Wikimedia's own tasks (e.g., malicious-edit detection across the languages Wikipedia actually serves) rather than adopting public benchmark rankings. Corollary: *"Would you swap out the model that catches vandalism on Wikipedia because a new one topped a leaderboard?"*

### 2. Log everything the agent hardcodes (Albon)
A Wikipedia summarizer agent had quietly set its own cutoff — it stopped reading inputs at word 300. Albon's rule: **make agents log every hardcoded decision**; he says the log file catches such a decision *every single time*. Silent, undocumented constants are a primary agent-failure surface.

### 3. Triage long agent traces by cheap statistics (Husain)
Runs that take hours are unreadable end-to-end. Hamel prioritizes traces worth reading using **tool-call counts, number of turns, and latency** — a triage index that gives you a starting point before manual inspection.

### 4. Autopsy failed runs for grader bugs (Husain)
*"The agent got it right and the grader marked it wrong."* Opening failed runs finds bugs in the answer key, the grading logic, and even in **how the benchmark hands the agent its tools**. An eval system is software and must be debugged like software.

### 5. Decision models are classifiers — use the confusion matrix (Husain)
A decision model (the "should this pass/fail" judge) is a classifier; set its threshold from a confusion matrix, because **a missed failure and a false alarm cost different amounts**. See the decision-model eval methodology post by Husain & Saha.

### 6. Two agents at 70% are not equal (Husain)
Failure *distribution* matters as much as aggregate score: one agent reliably handles the same subset of tasks; the other can fail on any task, forcing you to check every output. The second costs far more operational trust than its 70% suggests.

### 7. Watch for eval externalities (Albon)
*"The eval passes and support calls go up."* A model can win on the measured task while creating work elsewhere in the business — the measured metric is a proxy, and business-level telemetry is part of the eval stack.

### 8. Avoid user simulation (Shankar)
Shreya tells people to avoid simulated users — including her own attempts among the ones she would not trust. *"Your simulated user needs an eval too."*

## Open Proposals

- **Agent traces as business data** (Shankar): mining past agent interactions to see what worked with customers like the one you are selling to now.
- **Public trace repository**: met with *"Hell no, I'm not sharing my traces"* (Husain) — the runs other builders could learn the most from are exactly the ones tied to proprietary product traffic.

## Related Pages

- [[concepts/benchmark-industrial-complex]] — the leaderboard critique this answers
- [[concepts/its-hard-to-eval-is-a-product-smell]] — eval difficulty as design smell
- [[concepts/evaluation/agent-evaluation-methodology]] — methodology index
- [[concepts/evaluation/trace-analysis]] / [[concepts/evaluation/agent-observability]] — adjacent disciplines
- [[entities/hamel-husain]], [[entities/shreya-shankar]], [[entities/chris-albon]] — the practitioners
