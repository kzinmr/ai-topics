---
title: "Copilot Fusion — model orchestration for coding agents"
type: concept
created: 2026-12-09
updated: 2026-12-09
tags: [github-copilot, coding-agents, model-routing, orchestration, microsoft, developer-tooling, agent-platform, cost-optimization]
sources:
  - raw/articles/2026-12-09_github-copilot-fusion.md
  - raw/articles/2026-12-09_hn-copilot-fusion.md
related:
  - "[[concepts/github-copilot-agent-platform]]"
  - "[[concepts/model-routing]]"
---

# Copilot Fusion — model orchestration for coding agents

**Copilot Fusion** is GitHub's generally-available, per-turn **model-orchestration system** for agentic coding, announced December 7, 2026 ([GitHub blog](https://blog.github.com/ai-and-ml/copilot-fusion-1-among-coding-agents-at-one-third-the-cost/)). Rather than the developer picking one model, Fusion chooses *which models to use, how they collaborate, and how hard each should think* on **every turn** of a coding task. It reached **#1 on the Artificial Analysis Coding Agent Index at ~1/3 the per-task cost of Claude Code with Opus 5.5 (max)** — the day's notable coding-agent story (204 HN pts).

## How it works

- An hour-long coding task can take **hundreds of model calls**; most are routine (read a file, run a test, fix an import) and only a few decide success. Sending every call to the strongest model overpays; sending all to a cheap one fails hard turns. Fusion's job is to tell them apart turn-by-turn without the routing decision costing more than it saves.
- The developer picks an **effort level** — Standard, High, or Max. Each level is a cost weight plus a set of **allowed plans** (workflow pattern + a model + a reasoning effort per role). Standard allows a handful of efficient plans; **Max opens up 150+ plans** including the strongest models at highest reasoning. Within a level, Fusion scores the turn's requirements and walks an **ordered decision table**.
- **Root-model stickiness:** by default Fusion prefers the closest plan that keeps the current root model and workflow shape. In an online experiment, this cut root-model changes from **52% → 37%** of turns. It switches only when the task genuinely changes; the switch cost grows with history length and current-cache warmth.
- **Cache discipline:** Fusion Max hits a **95% cache hit rate** on the Artificial Analysis index — tied for best among the top five agents — despite moving work between models.
- Grew out of the **Project HydraFusion** research preview; now on all Copilot plans.

## Benchmarks (GitHub's claims)

| Metric | Copilot Fusion Max | Comparison |
|---|---|---|
| Artificial Analysis Coding Agent Index | **#1** | ~1/3 the per-task cost of Claude Code + Opus 5.5 (max) |
| Terminal-Bench 4.1 resolution | **71.2%** | +5.4 pp over Opus 5.5 / Fable 5.2 |
| Cost vs Fable 5.2 | **−88%** | vendor-reported |
| Cost vs Opus 5.5 | **−57%** | vendor-reported |

These are **vendor-reported** benchmarks; treat the cost/comparison numbers as GitHub's own framing.

## The HN reaction: routing is opaque

The recurring complaint was not the scores but **opacity** — a theme shared with the [[concepts/model-routing]] critique:

- *"I tried hydrafusion and I didn't like it. You totally couldn't see what the agents were doing, you only saw a prompt that an agent was doing something."* (sebazzz)
- *"too opaque and too inconsistent in terms of which model it uses and causes a lot more errors."* (ZeroCool2u)
- A counter-philosophy: *"the goal should be that you can [fire a prompt and walk away]... Micromanagement is not how you get the most out of them"* (danielbln) — the disagreement is over whether visibility or autonomy is the correct default for agentic coding.

## Assessment

- **Confidence: high** on what Fusion is and how it routes (first-party engineering post). **Confidence: low/medium** on the head-to-head cost/benchmark claims (single-source vendor benchmarks, no independent replication in-thread).
- Durable relevance: a production case of **per-turn model routing/orchestration** — the "orchestrator decides, developer doesn't pick a model" pattern — which is why it cross-links to [[concepts/model-routing]] and sits beside the platform page [[concepts/github-copilot-agent-platform]].

## Related

- [[concepts/github-copilot-agent-platform]] — the broader Copilot agent platform
- [[concepts/model-routing]] — the routing/orchestration pattern & its opacity critique

## Sources

- [Copilot Fusion — The GitHub Blog](https://blog.github.com/ai-and-ml/copilot-fusion-1-among-coding-agents-at-one-third-the-cost/)
- [HN discussion (item 50811663, 204 pts)](https://news.ycombinator.com/item?id=50811663)
