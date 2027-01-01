---
title: Weekly Wiki Graph Analysis
created: 2027-01-01
updated: 2027-01-01
type: query
tags: []
sources: []
---

# Weekly Wiki Graph Analysis

**Date**: 2027-01-01 15:02 UTC

## Summary

| Metric | Value |
|--------|-------|
| Total pages scanned | 3812 |
| Entities | 1000 |
| Concepts | 2622 |
| Comparisons | 35 |
| Queries | 91 |
| Events | 64 |
| Orphans (no inbound links) | 519 |
| Content-rich orphans | 509 |
| Broken wikilinks | 3518 |
| Fixable wikilinks | 180 |
| Duplicate groups | 19 |
| Oversized pages (>200 lines) | 350 |
| Missing sources | 1 (0%) |
| Tag violations | 1 |
| Stale pages (>90 days) | 2543 |
| Skeleton pages | 0 |
| Not indexed in index.md | 18 |
| Stale index entries | 29 |

## 1. Orphan Pages

519 pages have zero inbound links from other wiki pages.

### Content-Rich Orphans (top 15)

- **concepts/harness-engineering/system-architecture/claude-code-best-practices** — 385 lines, 19 outbound links
- **entities/ibrahim-diallo** — 244 lines, 10 outbound links
- **entities/openenv** — 234 lines, 6 outbound links
- **concepts/claude/system-card-milestones** — 231 lines, 6 outbound links
- **concepts/symphony** — 208 lines, 9 outbound links
- **comparisons/codex-app-server-vs-claude-agent-sdk** — 194 lines, 5 outbound links
- **concepts/ai-benchmarks/skillspector** — 188 lines, 13 outbound links
- **concepts/hegel-property-based-testing** — 187 lines, 14 outbound links
- **concepts/spine-swarm-agents** — 187 lines, 15 outbound links
- **queries/unresolved-newsletter-leads** — 186 lines, 17 outbound links
- **comparisons/openclaw-pi-hermes-state-management** — 183 lines, 8 outbound links
- **concepts/db9-filesystem-sql** — 179 lines, 3 outbound links
- **queries/saas-future-and-agent-developer-career** — 178 lines, 19 outbound links
- **queries/wiki-graph-analysis-weekly-2026-12-25** — 177 lines, 34 outbound links
- **concepts/sp500-ai-exclusion** — 176 lines, 7 outbound links

### All Orphans by Category
- content-rich: 509
- skeleton: 10

## 2. Broken Wikilinks

3518 total broken links.

| Issue Type | Count | Description |
|------------|-------|-------------|
| bare-wikilink-missing | 1977 | Bare name, target page does not exist |
| missing | 1361 | Namespaced link to a page that does not exist |
| bare-wikilink | 169 | Bare name without namespace prefix (auto-fixable) |
| cross-namespace | 11 | Entity ↔ concept namespace mismatch (auto-fixable) |

### Top Broken Targets (pages that need creating)

- [[]] — 87 references
- [[entities/swyx]] — 10 references
- [[concepts/autonomous-agents]] — 10 references
- [[reward-models]] — 10 references
- [[raw/articles/2025-06-10_rlancemartin_state-of-ai-agents-aie-2025]] — 9 references
- [[concepts/video-generation]] — 9 references
- [[entities/github-copilot]] — 9 references
- [[reasoning]] — 9 references
- [[entities/sourcegraph]] — 8 references
- [[concepts/long-context]] — 8 references
- [[entities/paraform]] — 7 references
- [[raw/articles/2026-06-03_solo-ai-agency-kimi-2-6]] — 7 references
- [[raw/articles/2026-06-19_omarsar0_from-prompting-agents-to-loop-engineering]] — 6 references
- [[concepts/agi]] — 6 references
- [[concepts/mythos-agent]] — 6 references

### Fixable Links (sample)

180 links can be auto-fixed (cross-namespace or bare → namespaced).

- `entities/alloomi-ai`: [[context-engineering]] → [[concepts/context-engineering]]
- `entities/bill-gates`: [[ai-employment-displacement]] → [[concepts/ai-employment-displacement]]
- `entities/cohere`: [[tools/wiz]] → [[entities/wiz]]
- `entities/dqwen3-5`: [[diffusion-language-models]] → [[concepts/diffusion-language-models]]
- `entities/dqwen3-5`: [[ssm-mamba]] → [[concepts/ssm-mamba]]
- `entities/dqwen3-5`: [[transformer-architecture]] → [[concepts/transformer-architecture]]
- `entities/dqwen3-5`: [[diffusion-language-models]] → [[concepts/diffusion-language-models]]
- `entities/dqwen3-5`: [[qwen]] → [[entities/qwen]]
- `entities/dqwen3-5`: [[ssm-mamba]] → [[concepts/ssm-mamba]]
- `entities/fei-fei-li`: [[world-labs]] → [[entities/world-labs]]
- ... and 170 more

## 3. Duplicate / Similar Pages

19 potential duplicate groups detected by normalized name matching.

- `index`: entities/_index, concepts/_index
- `anthropic`: entities/anthropic, concepts/anthropic
- `cline`: entities/cline, concepts/cline
- `deliberatecoder`: entities/deliberate-coder, entities/deliberatecoder
- `eugeneyan`: entities/eugene-yan, entities/eugeneyan
- `gilesthomas`: entities/giles-thomas, entities/gilesthomas
- `lilianweng`: entities/lilian-weng, entities/lilianweng
- `martinfowler`: entities/martin-fowler, entities/martinfowler
- `nvidiaopenshell`: entities/nvidia-openshell, concepts/nvidia-openshell
- `omnara`: entities/omnara, concepts/omnara
- `openai`: entities/openai, concepts/openai
- `qwen`: entities/qwen, concepts/qwen
- `samuelcolvin`: entities/samuel-colvin, entities/samuelcolvin
- `agentharnesses`: concepts/agent-harnesses, comparisons/agent-harnesses
- `alphaproofnexus`: concepts/alpha-proof-nexus, concepts/alphaproof-nexus
- `deerflow`: concepts/deer-flow, concepts/deerflow
- `dspyrlm`: concepts/dspy-rlm, concepts/dspyrlm
- `llmintegrationpatterns`: concepts/llm-integration-patterns, comparisons/llm-integration-patterns
- `openclawecosystem`: concepts/open-claw-ecosystem, concepts/openclaw-ecosystem

## 4. Index Reconciliation

- **18 pages** are on disk but not listed in index.md
- **29 index entries** reference files that no longer exist

### Not-Indexed by Category

- concepts: 18

## 5. Oversized Pages (>200 lines)

350 pages exceed the 200-line threshold.

- **concepts/agentic-search** — 1212 lines
- **entities/harvey** — 1211 lines
- **entities/simon-willison** — 1180 lines
- **entities/anthropic** — 1130 lines
- **entities/ed-zitron** — 1071 lines
- **entities/fireworks-ai** — 865 lines
- **entities/openai** — 838 lines
- **entities/andrew-nesbitt** — 779 lines
- **entities/seangoedecke-com** — 753 lines
- **concepts/rlm-recursive-language-models** — 743 lines
- ... and 340 more

## 6. Stale Pages (>90 days since update)

2543 pages have not been updated in over 90 days.

## 7. Tag Violations

1 pages use non-canonical tags.

## 8. Recommended Actions

- [MEDIUM] Fix 180 cross-namespace / bare wikilinks
- [MEDIUM] Add inbound links to 509 content-rich orphan pages
- [HIGH] Review and consolidate 19 potential duplicate groups
- [LOW] Consider splitting 350 oversized pages (>200 lines)
- [HIGH] Fix 1 pages with non-canonical tags
- [MEDIUM] Remove 29 stale index entries (files missing)
- [LOW] 2543 pages stale >90 days - review needed

---
*Generated by `scripts/_weekly_graph_report.py`*
