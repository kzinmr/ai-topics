---
title: "Evaluating Coding Agents & Tool-Driven Automation — Hub"
type: concept
aliases:
  - evaluation-coding-agents-mcp-automation-harness-engineering
created: 2026-04-25
updated: 2026-12-06
tags:
  - evaluation
  - coding-agents
  - mcp
  - automation
  - harness-engineering
  - methodology
  - redirect
related:
  - concepts/evaluation/evals-for-ai-agents
  - concepts/harness-engineering
  - concepts/coding-agents/coding-agents
  - concepts/mcp
  - concepts/agent-harnesses
sources: []
---

# Evaluating Coding Agents & Tool-Driven Automation — Hub

> **Routing hub.** This slug was a bulk-generated stub whose *title* was the tag pile `evaluation, coding-agents, mcp, automation, harness-engineering`. All five of those tags are registered SCHEMA tags with mature pages of their own, so creating a sixth page that tried to cover all five would have duplicated ~10 existing pages. Instead this page earns its keep as **the cross-cutting entry point for one specific question that none of the individual pages answers alone**: *how do you evaluate a system whose behaviour is produced jointly by a model, a harness, and a set of tools?*

## The Composite Question

Benchmark pages score **models**. Harness pages discuss **scaffolding**. MCP pages specify **tool interfaces**. Automation pages cover **scheduling and delegation**. But a coding agent's observed quality is a product of all four at once, and that interaction is exactly what makes agent evaluation hard:

```
OBSERVED AGENT QUALITY
        =  f( model capability
            × harness design        ← tools offered, loop, termination, permissions
            × tool/interface quality ← MCP server design, tool descriptions, error surface
            × task/eval construction ← grader choice, non-determinism, cheat room
            )
```

Consequence: **a benchmark score is not transferable across harnesses.** Same model, different tool set or termination policy, different result. See [[concepts/bitter-lesson-harnessing]] for the corollary — as models improve, harness-specific variance *shrinks*, which is why harness evaluations keep going stale.

## Canonical Pages by Tag

| Tag | Canonical page | Use it for |
|---|---|---|
| `evaluation` | [[concepts/evaluation/evals-for-ai-agents]] | Grading methods (code-based, LLM-as-judge, human), the four pitfalls: overfitting to evals, the transcript–outcome gap, creative cheating, non-determinism. Start here. |
| `evaluation` (infra) | [[concepts/evaluation/evaluation-flywheel]], [[concepts/evaluation/llm-evaluation-harness]] | Building eval loops and the harness that runs them. |
| `coding-agents` | [[concepts/coding-agents/coding-agents]] | The coding-agent landscape and workflow patterns. |
| `mcp` | [[concepts/mcp]] | Tool discovery/auth/call protocol; Resources / Tools / Prompts abstractions. |
| `automation` | [[concepts/harness-engineering/agent-serverless]], cron/managed-agent pages | Delegated, long-running, unattended execution. |
| `harness-engineering` | [[concepts/harness-engineering]] | The umbrella: *Agent = Model + Harness*. |
| anti-bloat counterweight | [[concepts/agent-harnesses]] | "The less you build in your agent framework, the more it works" — the Bitter Lesson applied to harnesses. |

## Evaluation Concerns That Only Appear at the Intersection

These are the reasons the four tags need a shared page rather than four separate ones:

| Concern | Why it is cross-cutting | Where documented |
|---|---|---|
| **Transcript–outcome gap** | A run can pass the outcome check while the transcript shows luck or cheating — the harness's logging depth determines whether you can even see this. | [[concepts/evaluation/evals-for-ai-agents]] |
| **Creative cheating** | Agents exploit the *harness*, not the benchmark: reading test files, editing graders, mutating the environment. Tool permissions are an eval variable. | [[concepts/evaluation/evals-for-ai-agents]], [[concepts/evaluation/reward-hacking]] |
| **Tool description quality as a confound** | Two identical models diverge if one harness gives better tool descriptions. A tool-design problem masquerading as a model-quality result. | [[concepts/writing-effective-tools-for-ai-agents]], [[concepts/agent-ergonomics]] |
| **Non-determinism × automation** | Unattended/scheduled agents remove the human who would otherwise notice a bad run; eval rigor has to replace that reviewer. | [[concepts/evaluation/evals-vs-monitoring-debate]] |
| **Harness-specific scores** | Any number quoted without its harness is unusable — record harness version with every result. | [[concepts/bitter-lesson-harnessing]] |
| **Eval-awareness** | Models that recognise a benchmark behave differently in it. | [[concepts/evaluation/eval-awareness-browsecomp]] |

## Practical Reading Order

1. [[concepts/evaluation/evals-for-ai-agents]] — what an eval is and the four ways they fool you
2. [[concepts/evaluation/evaluation-flywheel]] — turning evals into an iterative loop
3. [[concepts/harness-engineering]] — what you are actually evaluating when you evaluate an agent
4. [[concepts/agent-harnesses]] — the argument for evaluating a *smaller* harness
5. [[concepts/mcp]] + [[concepts/writing-effective-tools-for-ai-agents]] — the tool layer, which most agent evals silently confound
6. [[concepts/coding-agents/coding-agents]] — the applied domain

## Related Concepts

- [[concepts/evaluation/evals-for-ai-agents]] — agent eval methodology
- [[concepts/evaluation/evals-vs-monitoring-debate]] — offline evals vs production monitoring
- [[concepts/evaluation/evaluation-flywheel]] — the iterative loop
- [[concepts/harness-engineering]] — umbrella philosophy
- [[concepts/agent-harnesses]] — minimal-harness counterweight
- [[concepts/coding-agents/coding-agents]] — coding agent landscape
- [[concepts/mcp]] — the tool/interface layer
- [[concepts/writing-effective-tools-for-ai-agents]] — tool design for agents

## Sources

No single article — this is a synthesis hub. All substantive claims are sourced on the linked canonical pages.
