---
title: "AI Agents"
type: concept
created: 2026-04-25
updated: 2026-12-07
tags:
  - concept
  - ai-agents
  - taxonomy
sources:
  - "raw/newsletters/2026-12-05-claude-meetings.md"
aliases:
  - ai-agents
  - AI agent
  - autonomous agents
---

# AI Agents

> **Hub page.** "AI Agents" is the most-linked umbrella term in this wiki (70+ inbound references) but was kept a stub since the 2026-04-25 bulk import. This page now serves as the **taxonomy/triage map**: read this first to find the right specialized page, since virtually every sub-topic has its own canonical page.

## Definition

An **AI agent** is an LLM-driven system that, in a loop, (1) perceives task state from its environment, (2) plans and selects actions, (3) executes them via **tools** (code execution, browsers, APIs, file systems), and (4) observes results — iterating until a goal condition or budget is met. This contrasts with a single-shot "prompt → response" interaction and with fixed pipelines ("build agents, not pipelines"). Anthropic's operational definition: *a system where the model dynamically directs its own process and tool use* ([[concepts/building-effective-agents]]).

## The anatomy (Agent = Model + Harness)

```
        ┌──────────────────────────────────────────┐
        │                HARNESS                   │
        │  system prompt · tools · sandbox ·       │
        │  context mgmt · memory · permissions     │
        │  ┌────────────────────────────────────┐  │
        │  │            MODEL (LLM)             │  │
        │  │   plan → act (tool call) → observe │  │
        │  └────────────────────────────────────┘  │
        └──────────────────────────────────────────┘
                 ▲                    │
                 └──── environment ────┘
```

- **Model** — reasoning/tool-calling capability; see [[concepts/agent-model-drift]].
- **Harness** — everything around the model: [[concepts/harness-engineering]] (umbrella philosophy), [[concepts/agent-harnesses]], [[concepts/agent-harness-primitives]], [[concepts/outer-harness]].
- **Loop & orchestration** — [[concepts/agent-loop-orchestration]], [[concepts/subagents]], [[concepts/multi-agents/agent-orchestration]].
- **Context & memory** — [[concepts/context-engineering/_index]] (directory), [[concepts/ai-agent-memory]], [[concepts/ai-agent-memory-middleware]].
- **Tools** — [[concepts/writing-tools-for-agents]], [[concepts/programmatic-tool-calling]], [[concepts/agent-native-tool-fallacy]].

## Where the deep coverage lives

| Sub-topic | Canonical page(s) |
|---|---|
| Foundational patterns | [[concepts/building-effective-agents]], [[concepts/ai-agent-architecture]], [[concepts/agents-planning-orchestration]] |
| Harness/scaffolding | [[concepts/harness-engineering]], [[concepts/agent-scaffolding]], [[concepts/bitter-lesson-agent-harnesses]] |
| Human-side practice | [[concepts/agentic-engineering]], [[concepts/vibe-coding-vs-agentic-engineering]] |
| Long-horizon behavior | [[concepts/long-horizon-agents]], [[concepts/agents-scaffolding-composition-inference-scaling-hypothesis]] |
| Coding agents | [[concepts/how-coding-agents-work]], [[concepts/coding-agents/_index]] |
| Computer/browser use | [[concepts/computer-using-agent]], [[concepts/agentic-browsing]] |
| Agent–agent protocols | [[concepts/agent-communication-standards]], [[concepts/a2a-agent-protocol]], [[concepts/agent-client-protocol]] |
| Safety & security | [[concepts/ai-agent-safety]], [[concepts/ai-agent-security]], [[concepts/agentic-misalignment]] |
| Economics | [[concepts/agent-economics]], [[concepts/agent-execution-tax]] |
| Evaluation | [[concepts/evaluation/evals-for-ai-agents]], [[concepts/ai-benchmarks/gaia-benchmark]] |
| Production | [[concepts/production-ai-agents]], [[concepts/reliable-agent-patterns]] |
| Failure modes | [[concepts/ai-agent-traps]], [[concepts/agent-slop]], [[concepts/single-agent-ceiling]] |

## Terminology disputes

- **Agent vs. workflow** — Anthropic's "workflows" (predefined code paths) vs. "agents" (model-directed); contested boundary, see [[concepts/agent-vs-pipeline-architecture]].
- **"Agent" as marketing term** — many "agent" products are deterministic pipelines; see [[concepts/unharnessed-agents]] and [[concepts/agent-native-tool-fallacy]].
- **Agentic engineering ≠ AI agent engineering** — human-side usage patterns vs. system-side build patterns (see [[concepts/harness-engineering]] hierarchy).

## Personal knowledge agents (2027 roadmap)

Beyond task-specific assistants, search/consumer giants are explicitly repositioning their flagship surfaces as **proactive personal agents that act on the user's behalf**. The clearest documented case: an October 2026 internal roadmap from **Liz Reid** (Google's head of Search), obtained by Business Insider (reported by Search Engine Roundtable, Nov 30, 2026), plans to transform Google Search from "primarily finding to also doing" — a "personal knowledge agent" tuned to a user's interests, context, favorite creators and subscriptions that can "take action for you." Google declined to comment. Framed this way, the agent is defined less by model capability than by **accumulated personal context + delegation of action**, and is positioned as a retention/monetization moat ("Search will get better the more you use it"). See also [[entities/anthropic#Claude Duet — Proactive Personal Agent (October 21, 2026)]] for the same "proactive personal agent" pattern on the assistant side.

## Related

- [[concepts/harness-engineering]] — the umbrella philosophy
- [[concepts/building-effective-agents]] — Anthropic's pattern catalog
- [[concepts/agentic-engineering]] — the practitioner discipline
- [[concepts/production-ai-agents]] — deployment concerns
