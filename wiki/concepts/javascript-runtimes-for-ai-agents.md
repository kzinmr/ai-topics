---
title: "JavaScript Runtimes for AI Agents"
type: concept
aliases:
  - javascript-runtimes-for-ai-agents
created: 2026-04-25
updated: 2026-12-16
tags:
  - concept
  - agent-runtime
  - ai-agents
  - developer-tooling
sources:
  - wiki/concepts/ai-cost-of-js-frameworks.md
status: redirect
---

# JavaScript Runtimes for AI Agents

> **Lean alias.** This 2026-04-25 bulk-import stub never earned standalone
> content. The JS-runtime-in-agent-stack discussion lives on
> [[concepts/ai-cost-of-js-frameworks]] (economic/cost angle) and the
> general sandboxing/execution topic is covered under agent-runtime pages.
> Retained as an alias point because `index.md` and
> [[concepts/ai-cost-of-js-frameworks]] carry inbound links to this slug.

## Scope (what a future enrichment would need to justify this page)

A standalone page here is only worth creating once there is source material
comparing **how agents execute JavaScript** across runtimes — Node.js, Deno,
Bun, QuickJS-in-WASM, and sandboxed serverless (V8 isolates, E2B/Modal-style
microVMs) — along axes like cold-start latency, syscall/permission isolation
for untrusted LLM-generated code, npm compatibility, and startup cost per
tool invocation. Until such raw sources are ingested, do not pad this page.

## Related Pages

- [[concepts/ai-cost-of-js-frameworks]] — cost/economics side of JS in agent stacks
- [[concepts/agent-orchestration-runtime]] — runtime layer for agent execution
- [[concepts/deep-agents-runtime]] — an example agent runtime design
