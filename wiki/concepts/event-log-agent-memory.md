---
title: "Bitter Lesson for Agent Memory (Event-Log Agentic Search)"
created: 2026-12-06
updated: 2026-12-06
type: concept
tags: [agent-memory, memory-systems, bitter-lesson, agentic-search, retrieval, context-engineering, agent-architecture, rag]
sources:
  - raw/articles/2026-12-06_hatchery_the-bitter-lesson-for-agent-memory.md
confidence: medium
---

# Bitter Lesson for Agent Memory (Event-Log Agentic Search)

Claim from Hatchery (Dec 6, 2026; HN 50779419, 367 points): letting an agent run SQL
queries and search **over its own immutable event log** beats or matches specialised
memory systems on all major memory benchmarks, and — the bitter-lesson part — the
advantage **grows with model intelligence**. It is the agent-memory instance of Sutton's
thesis: general methods (search + learning) outrun hand-built memory pipelines.

## Core argument

- **Memory systems lose information at write time.** Every pipeline that summarises,
  distils or embeds at ingest discards task-relevant detail it could not know was
  relevant. Compaction is the same failure at the context-window boundary.
- **Agentic search defers compression to query time.** An append-only event log keeps
  the raw record; what to distil is decided *when the question is known*, by the model
  that has the question. The authors propose a design built on a **hierarchy of derived
  views over an immutable event log** — materialised summaries are caches, never the
  source of truth.
- **Information-theoretic framing.** Anthropic's definition (knowledge an agent gains
  from experience and retains between sessions) is sharpened to: *memory is information
  from the past that reduces uncertainty about the future*. With memory, plausible
  futures narrow around ground truth; without it, they spread into a wide cone.
- **Control-theory taxonomy.** They classify systems along encoding / consolidating /
  retrieving × **open-loop vs closed-loop**. Open-loop (Mem0, Supermemory, Mastra)
  decides writes by conditions and handcrafted domain models; closed-loop lets the
  agent itself write through tool calls, paying latency and inference cost inside the
  turn. Claude, Codex and Letta run hybrids.

## Reception (HN, 367 points)

The most-upvoted objections are about the **baseline**, not the thesis:

- *CGamesPlay*: no vector search was tested alongside FTS — on the DolphinBench sample
  it is unclear how "blue bottle" gets recalled as a restaurant for the query "order one
  small latte". Suspects **FTS plus embeddings of the raw events** would win outright.
- *bob1029*: FTS plus **query-term expansion by the same frontier LLM** effectively bakes
  semantic search in for a one-time indexing cost.
- *kepano*: the conclusion is unsurprising but practically good news — keeping your own
  logs in **sqlite or markdown** means you retain ownership of the data that vendors
  would otherwise store and sell back.
- *mr_roboto*: Claude's built-in memory is "a disaster" on large projects — injects ~50 KB
  of memories per turn for things the model could resolve just-in-time; his workaround is
  a rule that no memories are allowed.
- *jsemrau*: many agents conflate conversational short-term memory, agent state, and
  long-term evidence storage, which makes relevance judgement impossible.

## Assessment

`confidence: medium` — single first-party vendor blog (Hatchery sells an agent product),
benchmark suite reported but no independent replication, and the FTS-only baseline is
contested in the thread. The architectural distinction (defer compression to query time;
derived views are caches) is the durable part and is independent of whether their numbers
reproduce.

## Related

- [[concepts/rich-suttons-bitter-lesson]] — the parent thesis
- [[concepts/bitter-lesson-agent-harnesses]] — same argument applied to harnesses
- [[concepts/memory-systems-bitter-lesson]] — prior bitter-lesson-meets-memory treatment
- [[concepts/ai-agent-memory]] — the general agent-memory landscape
- [[concepts/materialized-agent-memory]] — derived views as caches over a log
- [[concepts/context-engineering/context-compaction]] — compaction as lossy encoding
- [[concepts/just-in-time-agent-memory]] — resolve-at-query-time alternative
