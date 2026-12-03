---
title: "ext — an eBPF-inspired, safe, self-improving agent harness"
url: "https://ut-infraai.github.io/2026-12-01/agent-harnesses-need-their-ebpf/"
fetched_at: 2026-12-03T11:30:00+00:00
source: "InfraAI & LDOS Blog, The University of Texas at Austin"
tags: [blog, raw]
---

# Agent Harnesses Need Their eBPF

Authors: Ron Yifeng Wang, Aditya Akella. Affiliation: The University of Texas at Austin. Published December 1, 2026.

> We introduce **ext**, a safe, extensible, self-improving agent harness inspired by eBPF: agents write policies for their own execution, and a verifier proves each one satisfies the specified rules before it loads.

## TL;DR

Synthesizing entire systems with coding agents is becoming remarkably cheap and feasible, but trusting and maintaining the resulting code is not. Agent harnesses themselves are complex systems in their own right, spanning sandboxing, permissions, tool integrations, and execution loops. Many of these components are tricky to get right and costly to audit and maintain.

Increasingly, there is interest in agent-driven, self-evolving harnesses, where agents modify this very code. While mainstream coding agents such as Claude Code and Codex rely on fixed execution heuristics chosen by harness developers (e.g., preset compaction thresholds, generic summarization prompts, and fixed reasoning effort), agents have task-specific context and intelligence that could help them make better execution decisions at runtime. As agents take on increasingly complex, long-horizon tasks, including scientific discovery, how can we give them control over execution while ensuring they respect safety and operator-defined rules?

Recent work such as **Exo** draws inspiration from OS **exokernels**, which isolate low-level resources while letting each application write its own resource management policies. The assumption is that each application is responsible for the correctness and performance of its policies, and bad implementations hurt the application itself. In an agent harness, however, this analogy breaks down. Poorly written policies and buggy implementations hurt the human operator, not just the agent: they burn the operator's budget, violate project constraints, and cause tasks the operator cares about to fail.

**Key insight**: eBPF — rather than the exokernel — offers the right mental model for protection in extensible agent harnesses. We can give agents sufficient flexibility and extensibility to improve their execution through an interface narrow enough to verify every policy. The harness owns the mechanisms and enforces invariants, while agents write policies through **typed hooks in a restricted language**. Before loading any policy or revision, an **SMT verifier (Z3)** proves that it satisfies the built-in and operator-specified rules for every valid hook input. ext works with existing harnesses such as Claude Code without requiring modifications to their source code.

## Evaluation results (early)

- **Provable safety at scale**: ext incurs zero rule violations across over 550 runs. On a 1.2M-token incident-log QA task, ext enforced a $0.30 budget in all six runs and answered every question in five, using two project rules. Prior self-improving agents (Exo) overspent in two of six runs when told the budget, and all seven spending guards they implemented failed correctness tests.
- **Mitigating compaction thrashing**: On a 200K-window incident audit where vanilla Sonnet 4.6 aborted both runs (0/204), ext scored 199/204 and 204/204. On long SWE-Marathon builds under a 100K budget, ext increased tests passed by 12 percentage points at 0.85x run cost.
- **Higher accuracy at comparable or lower cost**: Under a 100K budget, ext improved multi-hop research QA full success from 33% to 53% at the same end-to-end cost (0.92x excluding policy authoring). On nine coding tasks from DeepSWE, SWE-bench Pro, and Terminal-Bench 2.1 (Claude Code default 1M window), a reusable policy improved Opus from 14/27 to 22/27 solves at the same cost, Sonnet from 15/27 to 18/27 at 1.19x, and matched Haiku's solves at 0.40x cost.
- **Self-improvement across runs**: Agents can analyze previous executions and develop reusable policies. Trained Qwen3.5-9B to write safe and effective policies: using the verifier's acceptance decision as an RL reward increased valid policy generation from 12.5% to 97.8%; training on execution outcomes improved held-out research QA accuracy from 80.9% to 86.4% at comparable cost.

ext is under active development; code to be released soon (waitlist).

## The Case for Agent-Driven, Self-Improving Harnesses

Harnesses today rely on hardcoded heuristics and policies tuned by harness developers. These default settings may be suboptimal for the specific workloads operators run (the specialization-versus-generalization gap, studied in prior work **Vulcan**).

Concrete example: Claude Haiku 5.5 in a bash-only harness on 11 tasks of four types (research QA, log analysis, a parser implementation, library repairs), five runs per reasoning-effort level. On 6 tasks, low reasoning effort sufficed; the rest needed medium (2), high (1), or xhigh (2). Naively setting the highest reasoning effort cost up to 5.9x what the cheapest successful level cost on the same task. No single effort level is both cheap and reliable.

## Walking the Fine Line Between Mechanism and Policy

Which decisions should the system make on behalf of an application, and which should the application control — where to draw the line between **mechanism and policy**. Mechanisms provide operations (calling a model, recording a tool result, replacing part of the context with a summary). Policies decide when and how to use these operations to meet an objective (task success or cost). The harness must also enforce guarantees (baseline rules and invariants) that hold regardless of the agent's chosen policy — e.g., keeping context within budget, preserving the original task statement, retaining the two most recent steps verbatim during compaction for execution continuity. Operators may add project-specific requirements (dollar budget, keeping recent test failures).

Two prior approaches to giving agents control:

- **Approach 1 — Giving the agent harness tools**: expose controls like `compact()` and `set_effort()` as tools alongside a live context meter. The agent decides at each turn whether to invoke one. This triggered "context anxiety" and reduced long-task success from 92% to 52%.
- **Approach 2 — Allowing the agent to modify its harness code**: lets it write a policy once and apply it throughout a run, but existing guardrails can miss edits that silently violate invariants or undermine their enforcement (see Lessons from Exo).
