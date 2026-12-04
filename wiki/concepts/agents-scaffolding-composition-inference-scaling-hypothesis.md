---
title: "agents, scaffolding, composition, inference-scaling, hypothesis"
type: concept
aliases:
  - agents-scaffolding-composition-inference-scaling-hypothesis
created: 2026-04-25
updated: 2026-12-04
tags:
  - multi-agent
  - orchestration
  - ai-agents
sources:
  - wiki/concepts/scaling-hypothesis.md
  - wiki/concepts/search-scaling.md
status: redirect
---

# Agents, Scaffolding, Composition, Inference-Scaling Hypothesis

> **Redirect / hub.** This page was an auto-generated tag-pile stub (its title
> was literally a comma-separated list of keywords). The concepts it points at
> have canonical pages:
>
> - [[concepts/scaling-hypothesis]] — gwern's Scaling Hypothesis (capability
>   emerges from scaling optimization pressure; the "strong"/"weak" variants)
> - [[concepts/search-scaling]] — extension of inference scaling to agent
>   search budgets
> - [[concepts/harness-engineering]] — "Agent = Model + Harness"; scaffolding
>   and composition as the engineering surface
> - [[concepts/subagents]] / [[concepts/back-of-house-patterns]] — composition
>   patterns for agents

## What This Page Captures

The unstated hypothesis behind much of agent engineering: **adding scaffolding
and composition around a fixed model produces capability gains that follow an
inference-scaling-like curve** — i.e., effort spent at inference time
(more tool calls, more subagents, more verification passes, more search)
substitutes for model-scale gains, the way test-time compute does for
reasoning models.

Relevant framings already documented in the wiki:

| Framing | Where | Core claim |
|---|---|---|
| Scaling Hypothesis | [[concepts/scaling-hypothesis]] | Capability is a function of optimization pressure, not architecture |
| Inference/test-time scaling | [[concepts/thinking-tokens]], [[concepts/scaling-hypothesis]] | More inference-time compute buys capability at deployment |
| Search scaling | [[concepts/search-scaling]] | Agent performance improves with search/exploration budget |
| Scaffolding/composition | [[concepts/harness-engineering]], [[concepts/subagents]] | Harness structure (tools, subagents, verification) converts compute into task success |

The open research question — why this stub never resolved — is whether
scaffolding gains *compound* with model scale (the strong reading) or merely
*shift* the compute/time tradeoff until models absorb the scaffolding
("the bitter lesson" pressure against permanent scaffolding advantages).

## Related Pages

- [[concepts/scaling-hypothesis]]
- [[concepts/search-scaling]]
- [[concepts/harness-engineering]]
- [[concepts/illusion-of-thinking]] — skeptic counterweight on what extra
  thinking tokens/compute actually buy
