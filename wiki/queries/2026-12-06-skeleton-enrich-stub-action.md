---
title: "Skeleton-enrich daily: stub action log (2026-12-06)"
type: query
created: 2026-12-06
updated: 2026-12-06
tags:
  - query
  - wiki
  - methodology
sources:
  - wiki/log.md
---

# Skeleton-enrich daily: stub action log (2026-12-06)

> Snapshot note from the `skeleton-enrich-daily` cron run (2026-12-06 ~19:00 UTC).

## Status

| Metric | Value |
|---|---|
| `status: skeleton` pages (whole-tree scan) | **0** — streak continues since 2026-10-17 |
| Pages enriched this run | **6** (the 3 `redirectable` stubs + 3 tag-pile stubs with inbound demand) |
| Stub backlog | 334 → **328** |
| New SCHEMA.md tags | none — all tags pre-registered |
| Broken wikilinks found & fixed during pass | 4 |

## Enriched this run

| Page | Before | After | Pattern |
|---|---|---|---|
| [[concepts/security-and-governance/ai-safety-alignment-rlhf-scalable-oversight-interpretability]] | 488 B | ~7.9 KB | **Cluster hub** (~6 inbound). Routing table over the 6 canonical safety pages + the alignment / control / oversight / interpretability 2×2 frame (cause-vs-impact × internals-vs-supervision) with per-position failure modes, plus an inbound-link re-routing table. |
| [[concepts/security-and-governance/ai-safety-and-alignment]] | 352 B | ~2.4 KB | **Alias pointer** (~10 inbound). Duplicate-scope sibling of the hub → lean redirect with a direct-destination table + editor retargeting guidance. |
| [[concepts/evaluation-coding-agents-mcp-automation-harness-engineering]] | 484 B | ~6.1 KB | **Cross-cutting hub.** All 5 title-words are registered SCHEMA tags with mature pages, so a 6th survey page would duplicate ~10 pages. Scoped instead to the unanswered question: evaluating a system whose behaviour is jointly produced by model × harness × tools × eval construction. Composite-quality equation + 6 intersection-only concerns + reading order. |
| [[concepts/gpt/chatgpt-memory-bitter-lesson-extended]] | 536 B | ~4.8 KB | **Disambiguation hub** (0 inbound; taken for the pair-disambiguation it enables). Maps 5 title tags → 4 canonical pages; explains why the two bitter-lesson memory pages are not duplicates (product critique vs design guidance). |
| [[concepts/post-training/rlhf-dpo-orpo-kto-preference-optimization]] | 421 B | ~3.8 KB | **Alias + selection guide.** Exact-title duplicate of `rlhf-dpo-preference` with only a TODO. Adds decision shortcuts (binary telemetry→KTO, one-stage/small data→ORPO, pairs w/o reward budget→DPO, verifiable reward→GRPO, max quality→RLHF). |
| [[concepts/security-and-governance/ai-safety-military-governance-claude]] | 390 B | ~5.5 KB | **Cluster index.** Joined Claude's wargame win over trained military personnel to Anthropic's Feb-2026 "supply chain risk" blacklisting for refusing the **"any lawful use"** clause → **a usage policy on a frontier model is a pricing decision, not a control**. Evidence: clause = falsifiability fork; Mythos exception via DOD CTO; OpenAI signing hours later (Altman: "opportunistic and sloppy"). |

## Decision notes

- **Tag-pile titles are a routing problem, not a missing concept.** The tags always already have home pages. The hub earns its keep only if it poses the cross-cutting question the separate pages leave unasked (2×2 oversight frame; composite-quality equation; usage-policy-as-pricing).
- **Duplicate stubs on sibling slugs**: one becomes the hub, the other a lean alias. Never maintain two empty entry points to one cluster; never delete either (both carry inbound links).
- **Inbound count measures repair priority, not knowledge priority.** The military-governance stub had ~0 inbound yet got a full synthesis page because it joined two facts the wiki had reported separately. Use inbound links for broken navigation, keyword relevance for thin knowledge.
- **Git-history check ran on all 6 files first**: each had exactly one substantive commit (the 2026-08-15 bulk stub creation) — nothing richer to restore.
- **Link verification gate**: every `[[target]]` was `ls`-checked before committing; 4 broken targets caught and corrected in-session (directory-index slugs, unprefixed names, wrong directory).

## Backlinks added (hubs are not orphans)

- [[concepts/security-and-governance/ai-safety]] ← safety hub
- [[concepts/ai-alignment]] ← safety hub
- [[concepts/evaluation/evals-for-ai-agents]] ← eval/coding-agent hub
- [[concepts/memory-systems-bitter-lesson]] ← memory hub
- [[concepts/ai-military]] ← military governance index
- [[concepts/post-training/rlhf]] ← preference-optimization alias

## Index files touched

`wiki/index.md` (6 descriptions rewritten from mangled Title-Case tag-piles), `concepts/security-and-governance/_index.md` (3), `concepts/post-training/_index.md` (1).

## Next-run candidates

**Placement-bug cluster (fix + enrich together)** — person pages sitting under `concepts/` instead of `entities/`: `concepts/colin` (1.6 KB), `concepts/brendanh0gan` (2.8 KB), `concepts/bozavlado` (2.4 KB), `concepts/alex-hall` (1.7 KB), `concepts/jay-v` (1.6 KB), `concepts/person` (title literally "person"). These need a move, not just an enrichment — flag before relocating, since wikilinks reference the current paths.

Then: `concepts/proprietary-context-ai-era-governance-diamond-chart`, `concepts/javascript-runtimes-for-ai-agents`, `concepts/llm-inference-optimization-performance`, `concepts/token-pooling`, `concepts/olmo-open-language-model`, `concepts/sglang-structured-generation-language`.

Prior run: [[queries/2026-12-05-skeleton-enrich-stub-action]].
