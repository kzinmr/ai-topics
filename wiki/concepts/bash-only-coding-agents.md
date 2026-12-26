---
title: "Bash-only coding agents"
type: concept
created: 2026-12-26
updated: 2026-12-26
tags: [coding-agents, tool-calling, tool-use, agent-harness, agent-tooling, token-efficiency, cost-optimization, agentic-coding]
confidence: medium
related:
  - "[[concepts/how-coding-agents-work]]"
  - "[[concepts/coding-agents/coding-agents]]"
  - "[[concepts/outer-harness]]"
  - "[[concepts/token-economics]]"
  - "[[entities/anthropic]]"
sources:
  - raw/articles/2026-12-26_ytimesy_bash-only-coding-agent.md
---

# Bash-only coding agents

A **Dec 25, 2026** controlled experiment (ytimesy, HN 104 pts) arguing that the standard four file-editing tools most coding agents expose — **read, write, edit, bash** — are now redundant: with frontier models (GPT-6.3 Astra, Opus 5.6), **bash alone** is sufficient, and cheaper. The claim reframes a core harness-engineering design decision: whether richer tool schemas still earn their token cost.

## The experiment

Ten tasks targeting what historically broke shell-based editing (nested quotes, backticks, Makefile tabs, Windows line endings, near-identical blocks), each with a hidden check that runs the code **and fails if any unrelated file changed**. Four models × 10 tasks × 3 runs, once with all four tools, once with **bash only** — same agent, prompts, machine; only the tool list changed. With bash only, the tool description was a single line: *"bash runs shell commands; read, create and change files with it too."*

## Findings

- **All 240 runs passed** both ways — removing read/write/edit cost zero correctness.
- **20–38% fewer input tokens** with only bash, on every one of the ten tasks (largest: near-identical-block edits −44%, Makefile/shell −40%).
- **`read` was never used** — not once across 120 runs where it was available.
- **Models default to bash anyway.** Given all four tools, `edit` usage is low and collapsing across generations (bash calls of 100 / 86 / 82 / 70 out of 120 for GPT-6 Astra / GPT-6.3 Astra / Opus 5.5 / Opus 5.6); Opus 5.6 used `edit` only 2 times and **never used `edit` on code in real work**.

The mechanism is the same one behind [[concepts/token-economics]] in general: fewer tools → fewer tokens re-read at every step → fewer steps → lower cost. As models improve, the original justification for read/write/edit (early models botched sed and rewrote whole files) no longer holds.

## Why people still keep the tools (HN)

The thread largely accepted the token findings but pushed back on **permissions and safety**, which is the real reason the richer toolset persists:

- **Permission granularity** — per-tool grants are easier to manage than parsing what a bash string will touch (Gigachad, 542458). Sandboxed agents often still expose a purpose-built `git` tool outside the sandbox.
- **Blast radius** — bash can `rm` a repo or exfiltrate data; a no-network sandbox helps but "doesn't prevent uploading your private data to God knows where" (gf000).
- **`apply_patch`** — some practitioners found it beat read/write/edit on GPT-5.x (taosx), though results evened out by GPT-6.1 Sol (hkpatel): "as the models get better they require less hand-holding."
- **Ergonomics vs capability** — "if you have a shell you have all tools you may ever need" (nextaccountic); many bash calls become one-off Python scripts anyway (andai).

## Assessment

Single-author, single-machine, ten synthetic tasks — `confidence: medium`. But the direction of the result (tools as a **cost/hand-holding tax** that frontier models increasingly don't need, offset by **sandboxing** as the actual reason to keep them) is a live harness-engineering question and consistent with the wider Dec 2026 push toward minimal, code-mode-driven agents.

## Related

- [[concepts/how-coding-agents-work]] — tool-loop architecture
- [[concepts/coding-agents/coding-agents]] — hub
- [[concepts/outer-harness]] — harness design
- [[concepts/token-economics]] — why tool count costs tokens
