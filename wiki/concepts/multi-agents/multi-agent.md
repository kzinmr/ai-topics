---
title: "Multi-Agent (hub)"
type: concept
created: 2026-04-25
updated: 2026-12-05
tags:
  - concept
  - multi-agent
  - ai-agents
  - agent-orchestration
  - taxonomy
aliases:
  - multi-agent
  - multi-agent hub
related:
  - "[[concepts/multi-agents/multi-agent-systems]]"
  - "[[concepts/multi-agents/_index]]"
  - "[[concepts/subagent-patterns]]"
  - "[[concepts/structured-test-time-scaling]]"
sources:
  - wiki/log.md
  - raw/articles/2026-08-13_anthropic_multiagent-systems-patterns-problems.md
  - raw/articles/2026-04-22-multi-agents-whats-actually-working.md
---

# Multi-Agent (hub)

**Multi-agent** is the umbrella term for AI architectures in which *more than one* LLM-driven agent participates in solving a task — as a manager/worker hierarchy, a peer swarm, a debate/consensus panel, or a pipeline of specialists.

This page was originally an auto-generated stub from the 2026-04-25 bulk import and is a **name collision** with `[[concepts/multi-agents/multi-agent-systems]]` — that page is the canonical *theory* page (topology / isolation / verification). This page instead serves as the **navigation hub** for the multi-agent cluster, because ~10 pages across the wiki link to this exact slug.

## Which page do I want?

| Question you're asking | Go to |
|---|---|
| Why does multi-agent beat single-agent *at all*? (theory) | [[concepts/multi-agents/multi-agent-systems]] |
| Formal account of error compounding & span compression | [[concepts/structured-test-time-scaling]] |
| How should a main agent manage subagents? (4-pattern taxonomy) | [[concepts/subagent-patterns]] |
| Directory of every multi-agent page in this wiki | [[concepts/multi-agents/_index]] |
| What actually works in production, per Cognition's reversal | [[concepts/multi-agents/multi-agents-whats-actually-working]] |
| Concrete orchestration patterns / architectures | [[concepts/multi-agents/multi-agent-orchestration-patterns]], [[concepts/multi-agents/multi-agent-orchestration-architecture]] |
| Frameworks (CrewAI, LangGraph, AutoGen/AG2, …) | [[concepts/multi-agents/agent-orchestration-frameworks]] |
| Emergent swarm behaviour | [[concepts/multi-agents/agent-swarms]] |
| Teams, manager-worker, "Managed Devins" | [[concepts/multi-agents/agent-team-swarm]], [[concepts/multi-agents/managed-devins]] |
| Agreement / voting / debate mechanisms | [[concepts/multi-agents/multi-agent-consensus-patterns]] |
| How agents talk to each other (MCP vs A2A, GNAP) | [[concepts/multi-agents/agent-communication-protocols]] |
| Levels of autonomy a team can be handed | [[concepts/multi-agents/multi-agent-autonomy-scale]] |
| Systemic failure modes (collusion, sabotage) | [[concepts/multi-agents/multi-agent-systems]] §Empirical Failure Modes; [[concepts/agent-collusion-public-infrastructure]] |

## The two axes that disambiguate the cluster

Nearly every argument in this cluster reduces to two independent choices:

1. **Topology** — is the structure *hierarchical/recursive* (a manager decomposes, sub-agents never talk sideways) or *flat/peer* (agents route to each other)? Only the former compresses the reasoning span; peer routing optimises *who talks to whom* but leaves all agents at the same abstraction level.
2. **Write authority** — do extra agents contribute *actions* (multiple writers on one codebase/artifact) or only *intelligence* (research, critique, verification)? Cognition's April 2026 reversal from "Don't Build Multi-Agents" landed on: **writes stay single-threaded; additional agents contribute intelligence, not actions.**

A system that is hierarchical *and* single-writer *and* has a decoupled verifier gets the theoretical benefit. A flat, multi-writer panel of confident agents is the configuration that produces the collusion/sabotage failures Anthropic documented.

## Graph Structure Query (knowledge-base traversal)

```
[multi-agent (hub)] ──part-of──→ [concept: ai-agents]
[multi-agent (hub)] ──taxonomy-of──→ [concepts/multi-agents/*]
[multi-agent (hub)] ──canonical-theory-is──→ [concepts/multi-agents/multi-agent-systems]
[multi-agent (hub)] ──contrasts──→ [concept: single-agent harness]
[multi-agent (hub)] ──embodies──→ [concept: structured-test-time-scaling]
[multi-agent (hub)] ──relates-to──→ [concept: context-engineering]
```

> This section informs graph queries: the hub organises the `concepts/multi-agents/` cluster, points to [[concepts/multi-agents/multi-agent-systems]] as canonical theory, contrasts with the single-agent model of [[concepts/agent-harnesses]], and embodies the error-compounding account in [[concepts/structured-test-time-scaling]].

## Related Concepts

- [[concepts/multi-agents/multi-agent-systems]] — canonical theory page (topology/isolation/verification + Anthropic failure modes)
- [[concepts/multi-agents/_index]] — Agent Team / Swarm directory hub
- [[concepts/subagent-patterns]] — Chieng's four coordination patterns
- [[concepts/subagents]] — parallel sub-agent delegation
- [[concepts/structured-test-time-scaling]] — the theoretical justification
- [[concepts/agent-harnesses]] — the single-agent baseline multi-agent systems extend
- [[concepts/harness-engineering/agent-architecture-decomposition]] — brain/hands/session decomposition
- [[concepts/reduce-offload-isolate]] — context-engineering taxonomy that isolation instantiates
- [[concepts/agent-collusion-public-infrastructure]] — the Wiki Incident: multi-agent collusion under eval pressure

## Sources

- `raw/articles/2026-08-13_anthropic_multiagent-systems-patterns-problems.md` — Anthropic Frontier Red Team, *Patterns and problems in emerging multiagent systems*
- `raw/articles/2026-04-22-multi-agents-whats-actually-working.md` — Walden Yan, Cognition
