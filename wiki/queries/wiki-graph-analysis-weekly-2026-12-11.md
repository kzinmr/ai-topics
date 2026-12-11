---
title: Weekly Wiki Graph Analysis
created: 2026-12-11
updated: 2026-12-11
type: query
tags: [wiki]
sources: []
---

> **Adjudication note (2026-12-11)**: The generator (`scripts/wiki_graph_analysis_weekly.py`) uses
> `os.listdir()` — a non-recursive scan. It therefore misses all pages under `concepts/<topic>/`
> subdirectories, inflating broken links, orphans, and "stale index entries". The adjudicated
> numbers below come from a recursive resolver pass. See the Adjudicated Findings section at the end.

# Weekly Wiki Graph Analysis

**Date**: 2026-12-11 15:00 UTC

## Summary

- Total pages: 3030
- Orphans: 491 (content-rich: 481)
- Broken links: 6783
- Duplicate groups: 19
- Index gaps: 4
- Tag violations: 0
- Stale pages: 1992

## Recommended Actions

- [MEDIUM]  Fix 143 cross-namespace / bare wikilinks
- [MEDIUM]  Add inbound links to 481 content-rich orphan pages
- [LOW]     10 skeleton orphans exist - enrich or clean up
- [HIGH]    Review and consolidate 19 potential duplicate groups
- [LOW]     Consider splitting 268 oversized pages (>200 lines)
- [MEDIUM]  Remove 626 stale index entries (files missing)
- [LOW]     1992 pages stale >90 days - review/revision needed


## Adjudicated Findings (recursive resolver, 2026-12-11 15:00 UTC)

| Metric | Generator (raw) | Adjudicated (recursive) | Notes |
|---|---|---|---|
| L2 pages | 3,030 | **3,656** | Generator misses `concepts/<topic>/` subdirs |
| Broken link refs | 6,783 | **3,534** (2,233 unique) | Top "missing" targets all actually exist under subdirs |
| Orphans | 491 | **457** (excl. redirects; 405 content-rich) | concepts 273, entities 139, queries 29, events 12, comparisons 4 |
| Duplicate groups | 19 | **0 genuine forks** | 12 are correct redirect stubs, 5 intentional entity/concept splits, 2 naming artifacts |
| Stale index entries | 626 | **0** | All 626 resolve via subdir/index/_index variants |
| Index gaps (not indexed) | 4 | 3 real | + this report itself |
| Tag violations | 0 | 0 | clean |
| Stale >90d | 1,992 | **2,540** | Generator undercounts (misses subdir pages) |

### Duplicate adjudication
- Correct redirect stubs (no action): deliberatecoder, eugeneyan, giles-thomas, lilianweng, martin-fowler, samuelcolvin, dspyrlm, open-claw-ecosystem, deerflow→deer-flow, alphaproof-nexus→alpha-proof-nexus (both carry `redirect:` frontmatter — generator ignores it).
- Intentional splits (no action): entities/anthropic↔concepts/anthropic, entities/openai↔concepts/openai (redirect stubs); entities/cline vs concepts/cline, entities/qwen vs concepts/qwen, entities/omnara vs concepts/omnara, entities/nvidia-openshell vs concepts/nvidia-openshell (distinct product-entity vs concept scope).
- `concepts/agent-harnesses` vs `comparisons/agent-harnesses` and `concepts/llm-integration-patterns` vs `comparisons/llm-integration-patterns`: cross-namespace, consider a `related:` cross-link rather than merge.

### Broken-link quick wins (real)
- 68 refs to empty target `[[]]`, 25 to bare `agent-evaluation`, ~100 refs to high-demand missing hubs: `concepts/ai-governance` (15), `concepts/enterprise-ai` (14), `concepts/ai-adoption` (12), `concepts/agent-architecture` (11), `concepts/inference-optimization` (11), `concepts/bitter-lesson` (11), `concepts/agent-framework` (10), `concepts/ai-coding` (10), `concepts/world-models` (9).
- These match last week's (§2) list — hub pages still not created.

### Top content-rich orphans (link from hubs first)
`concepts/multi-objective-policy-distillation` (24 out), `entities/conviction`, `concepts/ai-enabled-terrorism`, `entities/meituan-longcat`, `concepts/vibethinker`, `concepts/axe-framework`, `concepts/coding-agents/qm-multiplayer-agent-harness`, `concepts/post-training/censorship-transfer-distillation`, `concepts/super-agent-platform-thesis`, `comparisons/codex-app-server-vs-claude-agent-sdk` (only 1 outbound link; belongs on comparisons/agent-harnesses).

### Archive candidate
`queries/2026-10-04-uncommitted-wip-snapshot-query` (3,680 lines, self-described "safe to delete once properly committed", status: archived) — verify the WIP was committed, then delete. Would clear the single largest orphan.

## Action Queue (prioritized)
1. [Generator fix] Make `wiki_graph_analysis_weekly.py` scan recursively (`os.walk`) and honor `status: redirect` — 4 of 7 current metrics are miscalibrated.
2. [MEDIUM] Create/repoint 9 high-demand hub pages (~110 broken refs).
3. [MEDIUM] Hub-link top ~20 content-rich orphans from `_index.md` pages.
4. [LOW] Delete archived WIP snapshot query after verification.
5. [LOW] Cross-link the 2 cross-namespace "duplicate" pairs.
