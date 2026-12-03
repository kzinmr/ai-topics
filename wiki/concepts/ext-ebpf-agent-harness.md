---
title: "ext — eBPF-Inspired Verifiable Agent Harness"
type: concept
created: 2026-12-03
updated: 2026-12-03
tags:
  - agent-harness
  - harness-engineering
  - agent-runtime
  - agent-safety
  - ai-control
  - ebpf
  - formal-methods
  - formal-verification
  - self-improving
  - agent-governance
  - hn-popular
sources:
  - raw/articles/2026-12-03_ext-ebpf-agent-harness.md
related:
  - "[[concepts/harness-engineering|Harness Engineering]]"
  - "[[concepts/agent-sandbox-patterns|Agent Sandbox Patterns]]"
  - "[[concepts/shirudo-ebpf-shield-runtime|shirudo eBPF Shield Runtime]]"
  - "[[concepts/wish-factory|Wish Factory]]"
  - "[[concepts/ai-control|AI Control]]"
---

# ext — eBPF-Inspired Verifiable Agent Harness

**ext** is a research agent harness from the University of Texas at Austin InfraAI/LDOS group (Ron Yifeng Wang, Aditya Akella), announced 2026-12-01 (HN front page ~172 points). Its thesis: an agent harness should be extensible *and* provably safe, and the right OS analogy is **eBPF**, not the exokernel. Agents write policies for their own execution — when to compact, what reasoning effort to use, how to guard a dollar budget — but every policy must pass an **SMT verifier (Z3)** that proves it satisfies built-in and operator-specified invariants for *every valid hook input* before it is allowed to load.

> Vendor/authors' own benchmark numbers, single first-party source, code not yet released. `confidence: medium`.

## The problem: fixed harness heuristics are suboptimal

Coding agents now make synthesizing whole systems cheap, but trusting and maintaining the output is not — and the harness itself (sandboxing, permissions, tool integrations, execution loops) is a complex system that is costly to audit. Mainstream harnesses (Claude Code, Codex) bake in fixed execution heuristics chosen by the harness developer: preset compaction thresholds, generic summarization prompts, fixed reasoning effort. Yet the agent has task-specific context that could make better runtime execution decisions.

The authors' motivating data point: running Haiku 5.5 in a bash-only harness across 11 tasks (research QA, log analysis, a parser, library repairs), no single reasoning-effort level was both cheap and reliable — the naively-highest effort cost up to **5.9×** what the cheapest successful level cost on the same task. This is the specialization-vs-generalization gap from their prior work **Vulcan**.

## Mechanism vs policy, and why the exokernel analogy breaks

Classic OS question: which decisions does the system make for an application, and which does the application control? **Mechanisms** provide operations (call a model, record a tool result, replace part of the context with a summary); **policies** decide when/how to use them toward an objective (task success, cost). Regardless of the agent's policy, the harness must enforce invariants — context within budget, original task statement preserved, the two most recent steps kept verbatim during compaction — plus operator rules (a dollar budget, keep recent test failures).

Two prior approaches to handing control to agents both fail:

1. **Harness-as-tools** — expose `compact()` / `set_effort()` as tools plus a live context meter. Letting the agent see its own context budget triggered **"context anxiety"** and dropped long-task success from **92% → 52%**.
2. **Agent edits its own harness code** (the exokernel model, e.g. **Exo**) — an application writing its own resource policy is fine when bad policies only hurt that application. In an agent harness the analogy breaks: a buggy policy hurts the *operator* — burns their budget, violates project constraints, fails tasks they care about. Existing guardrails miss edits that silently violate invariants.

## ext's design: narrow verifiable hooks

ext keeps the harness in charge of mechanisms and invariant enforcement; agents author policies through **typed hooks in a restricted language** — narrow enough an interface that Z3 can prove each policy satisfies all rules for every valid input before load. It works with existing harnesses like Claude Code **without modifying their source**.

## Reported results (authors' evaluation, not independently verified)

- **Provable safety**: zero rule violations across **550+ runs**. On a 1.2M-token incident-log QA task, ext enforced a **$0.30 budget in all 6 runs** and answered every question in 5; prior self-improving agents (Exo) overspent in 2/6 runs and all seven of their spending guards failed correctness tests.
- **Compaction thrashing**: on a 200K-window incident audit where vanilla Sonnet 4.6 aborted both runs (0/204), ext scored **199/204** and **204/204**; on long SWE-Marathon builds under a 100K budget, +12 pp tests passed at 0.85× run cost.
- **Accuracy at cost**: multi-hop research QA full success **33% → 53%** at same cost (0.92× excl. policy authoring). On 9 coding tasks (DeepSWE, SWE-bench Pro, Terminal-Bench 2.1) a reusable policy moved Opus **14/27 → 22/27** at same cost, Sonnet 15/27 → 18/27 at 1.19×, matched Haiku at 0.40× cost.
- **Self-improvement**: agents analyze prior runs to develop reusable policies. Training Qwen3.5-9B with the verifier's accept/reject decision as an RL reward raised valid-policy generation **12.5% → 97.8%**; training on execution outcomes raised held-out research QA accuracy 80.9% → 86.4% at comparable cost.

## Positioning in the harness-engineering space

ext reframes harness extensibility as a **verified-policy** problem rather than a sandboxing problem — the mechanism/policy split plus a machine-checked proof obligation, instead of process isolation alone. It sits alongside [[concepts/harness-engineering|Harness Engineering]], contrasts with kernel-level isolation approaches like [[concepts/shirudo-ebpf-shield-runtime|shirudo eBPF Shield Runtime]] (which uses eBPF to *contain/observe* agents at OS level; ext uses the eBPF *verification* metaphor to let agents *specialize* their execution safely), and speaks to the same trust-in-self-modifying-systems concerns as [[concepts/wish-factory|Wish Factory]] and [[concepts/ai-control|AI Control]].

## See also

- [[concepts/harness-engineering|Harness Engineering]]
- [[concepts/agent-sandbox-patterns|Agent Sandbox Patterns]]
- [[concepts/shirudo-ebpf-shield-runtime|shirudo eBPF Shield Runtime]]
- [[concepts/ai-control|AI Control]]

## Sources

- UT Austin InfraAI/LDOS blog: https://ut-infraai.github.io/2026-12-01/agent-harnesses-need-their-ebpf/ (raw: `raw/articles/2026-12-03_ext-ebpf-agent-harness.md`)
