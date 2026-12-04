---
title: Weekly Wiki Graph Analysis
created: 2026-12-04
updated: 2026-12-04
type: query
tags: []
sources: []
---

# Weekly Wiki Graph Analysis

**Date**: 2026-12-04 15:00 UTC (weekly Friday run)
**Method**: `/tmp/wiki_graph_analysis.py` — full wikilink graph pass over `entities/`, `concepts/`, `comparisons/`, `queries/`, `events/` (redirect/skeleton status read from frontmatter).

## Summary

| Metric | Value | Last week (11-27) | Δ |
|--------|-------|-------------------|---|
| Total pages scanned | 3587 | 3541 | +46 |
| Orphans (no inbound links) | 567 | 493 | +74 |
| ↳ redirect stubs (benign) | 18 | — | — |
| ↳ **genuine orphans** | **549** | 483 | ↑ |
| ↳ genuine, content-rich (≥30 lines) | 485 | — | — |
| Broken wikilink refs (total) | 3839 | 3574 | +265 |
| Broken targets (unique) | 2282 | — | — |
| Under-linked (<2 outbound) | 513 | — | — |
| Duplicate stem groups | 85 | 17 | see §3 |
| Duplicate title groups | 111 | — | see §3 |
| Stale (status stub/skeleton/redirect or updated<2026-06) | 1560 | 2566 (>90d) | n/a |

> Note: the duplicate-group count jumped vs last week because this run also matched pages living under `concepts/harness-engineering/**`, `concepts/post-training/**`, `concepts/local-llm/**` etc. against their top-level twins. Most of these are **intentional topic-tree relocations that were never cleaned up**, not true content forks — see §3.

## 1. Orphan Pages

567 pages have zero inbound links. After removing 18 `status: redirect` stubs (which are *meant* to be leaf nodes), **549 genuine orphans** remain — 485 of which are content-rich (≥30 lines) and therefore worth linking into the graph.

By directory: concepts 326, entities 180, queries 26, events 12, comparisons 5.

**Highest-value orphans to link first** (content-rich, recently ingested, 1+ outbound link already):
- `comparisons/codex-app-server-vs-claude-agent-sdk` — 185 lines, only 1 outbound link; belongs on `concepts/agent-harnesses` / `comparisons/agent-harnesses`.
- `comparisons/openclaw-pi-hermes-state-management` — 183 lines; cross-link from the OpenClaw hub.
- `concepts/multi-objective-policy-distillation`, `concepts/reasoning-trace-extraction-vulnerability`, `concepts/db9-filesystem-sql` — strong standalone concepts with no inbound edge.
- `entities/ibrahim-diallo`, `entities/openenv` — substantive entity pages nobody points at.
- 8 orphaned `concepts/ai-benchmarks/*` pages (ascendgym, skillspector, realtime-bench, senior-swe-bench, etc.) — should be linked from the benchmarks index/hub.

**Recommended fix**: add inbound links from the relevant `_index.md` / hub pages (`concepts/ai-benchmarks`, `concepts/harness-engineering`, `concepts/coding-agents`, `concepts/post-training`) rather than creating new pages. The `wiki-graph-health` / `wiki-maintenance` skills cover the hub-linking procedure.

## 2. Missing Cross-References / Broken Links

3839 broken wikilink references (2282 unique targets). The recurring high-fan-in targets are **missing hub pages that many pages already expect to exist**:

| Broken target | Refs | Suggested action |
|---------------|------|------------------|
| `entities/_index` | 415 | Index page exists as `_index.md` — links use wrong path form. Normalize link target. |
| `concepts/context-engineering` | 141 | Hub is `concepts/context-engineering/index` — fix link form. |
| `concepts/local-llm/_index` | 46 | Normalize to actual index filename. |
| `concepts/evaluation` | 22 | Create hub `concepts/evaluation/index` or repoint to existing. |
| `agent-evaluation` (bare) | 16 | Should be `concepts/agent-evaluation` — add page or fix target. |
| `concepts/ai-governance` | 15 | Create hub page (high demand). |
| `concepts/ai-adoption` / `post-training` / `training-infra/_index` | ~11 each | Add index/hub pages. |
| `concepts/agent-architecture` / `ai-coding` / `inference-optimization` | ~10 each | High-demand concept hubs worth creating. |
| `entities/google-deepmind` | 7 | Entity page missing — create. |
| `concepts/bitter-lesson`, `long-context`, `world-models`, `reasoning` | 7-8 each | Create or repoint to existing near-matches. |

**Quick wins**: the `entities/_index` (415) + `concepts/context-engineering` (141) + `concepts/local-llm/_index` (46) cluster = **~600 broken refs from 3 link-form bugs**. A single path-normalization pass would clear ~16% of all broken links without authoring new content.

## 3. Duplicate Entity Pages

Two duplicate signals — normalized filename stems (85 groups) and normalized titles (111 groups). Categorised by whether they are real problems:

**A. Intentional redirect pairs (NO action — by design):** the `-com`/hyphen naming convention produces `redirect:` stubs that point at a canonical page. Verified:
- `eugeneyan` → `eugene-yan`, `samuelcolvin` → `samuel-colvin`, `giles-thomas` → `gilesthomas`, `alex-imus` → `alex-imas`, `martin-fowler` → `martinfowler`. ✅ correct.

**B. Cross-namespace concept/entity twins (REVIEW — likely intentional split):**
- `entities/openai` vs `concepts/openai`, `entities/anthropic` vs `concepts/anthropic` — company-facts vs platform-concept split (documented pattern).
- `entities/cline` vs `concepts/cline`, `entities/qwen` vs `concepts/qwen`, `entities/omnara` vs `concepts/omnara`, `entities/nvidia-openshell` vs `concepts/nvidia-openshell`. — verify each has a `redirect:` or distinct scope; consolidate if both carry full content.

**C. Genuine same-namespace content forks (CONSOLIDATE — highest priority):** these have two real content pages for one topic:
- `concepts/alpha-proof-nexus` vs `concepts/alphaproof-nexus`
- `concepts/deer-flow` vs `concepts/deerflow`
- `concepts/dspy-rlm` vs `concepts/dspyrlm`
- `concepts/open-claw-ecosystem` vs `concepts/openclaw-ecosystem` (+ `concepts/openclaw/ecosystem-tools`)
- `entities/deliberate-coder` ("Deliberate Coder", 130L) vs `entities/deliberatecoder` ("Steve Shogren (Deliberate Software)", 139L) — **likely the same person, split during ingestion; merge.**
- `concepts/throw-away-draft-pattern` vs `concepts/throw-away-first-draft-pattern`

**D. Topic-tree relocations never cleaned up (~55 groups):** top-level `concepts/<x>.md` duplicated by `concepts/harness-engineering/**/<x>.md`, `concepts/post-training/<x>.md`, `concepts/local-llm/<x>.md`, `concepts/sandbox/<x>.md`, etc. (e.g. `vllm`, `llama-cpp`, `gguf`, `ollama`, `model-quantization`, `advanced-tool-use`, `subagents`, `vibe-coding`). For each, pick the canonical location, turn the other into a `redirect:` stub. This is the bulk of the count and the biggest cleanup opportunity.

## 4. Stale Concepts

1560 pages flagged: a mix of `status: stub/skeleton/redirect` and pages last `updated` before 2026-06.

- **~230 `status: stub` concepts** (largely the 2026-04-25 bulk-generated set: `python.md`, `rust.md`, `kubernetes.md`, `emacs.md`, `gdpr.md`, …) — these are generic CS topics, mostly tangential to the LLM/Agent mission. **Recommendation**: rather than enrich all of them, delete or `redirect:` stubs that have no inbound link and no LLM/agent relevance, to shrink the graph's dead weight.
- **Stale-date entities** (April–May 2026, ~150 pages): person/org pages that haven't been touched in ~6 months. Low urgency, but the actively-tracked X/blogger set should be refreshed on the next `skeleton-enrich-daily` / `wiki-entity-upgrade` pass.

## 5. Recommended Actions (prioritised)

1. **[HIGH] Path-normalization pass** on `[[entities/_index]]` (415), `[[concepts/context-engineering]]` (141), `[[concepts/local-llm/_index]]` (46) — clears ~600 broken links, no authoring needed.
2. **[HIGH] Consolidate category-C same-namespace forks** — 6 concrete merge targets, esp. `deliberate-coder`/`deliberatecoder`.
3. **[MEDIUM] Dedupe category-D topic-tree relocations** (~55 groups) — canonical location + redirect stub for the rest.
4. **[MEDIUM] Link the 485 content-rich orphans** from their hub `_index` pages; start with the comparisons and ai-benchmarks sets.
5. **[MEDIUM] Create high-demand hub pages** (`concepts/ai-governance`, `agent-architecture`, `inference-optimization`, `evaluation/index`) — each removes 10+ broken refs.
6. **[LOW] Prune tangential CS stubs** with no inbound links to reduce stale count.

## Related reports
- Prior week: [[queries/wiki-graph-analysis-weekly-2026-11-27]]
- [[queries/wiki-graph-analysis-weekly-2026-11-20]]
