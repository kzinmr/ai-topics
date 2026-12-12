---
title: Weekly Wiki Graph Analysis
created: 2026-11-20
updated: 2026-11-20
type: query
tags: []
sources: []
---

# Weekly Wiki Graph Analysis

**Date**: 2026-11-20 15:01 UTC

## Summary

| Metric | Value |
|--------|-------|
| Total pages scanned | 3495 |
| Entities | 972 |
| Concepts | 2370 |
| Comparisons | 35 |
| Queries | 62 |
| Events | 56 |
| Orphans (no inbound links) | 491 |
| Content-rich orphans | 481 |
| Broken wikilinks | 3527 |
| Fixable wikilinks | 150 |
| Duplicate groups | 17 |
| Oversized pages (>200 lines) | 335 |
| Missing sources | 0 (0%) |
| Tag violations | 1 |
| Stale pages (>90 days) | 2563 |
| Skeleton pages | 0 |
| Not indexed in index.md | 18 |
| Stale index entries | 29 |

## 1. Orphan Pages

491 pages have zero inbound links from other wiki pages.

### Content-Rich Orphans (top 15)

- **queries/2026-10-04-uncommitted-wip-snapshot-query** — 3680 lines, 1297 outbound links
- **concepts/harness-engineering/system-architecture/claude-code-best-practices** — 385 lines, 19 outbound links
- **concepts/multi-objective-policy-distillation** — 279 lines, 24 outbound links
- **entities/ibrahim-diallo** — 237 lines, 9 outbound links
- **entities/openenv** — 234 lines, 6 outbound links
- **concepts/claude/system-card-milestones** — 231 lines, 6 outbound links
- **concepts/symphony** — 208 lines, 9 outbound links
- **concepts/ai-benchmarks/skillspector** — 188 lines, 13 outbound links
- **concepts/hegel-property-based-testing** — 187 lines, 14 outbound links
- **concepts/spine-swarm-agents** — 187 lines, 15 outbound links
- **comparisons/codex-app-server-vs-claude-agent-sdk** — 185 lines, 1 outbound links
- **comparisons/openclaw-pi-hermes-state-management** — 183 lines, 8 outbound links
- **concepts/reasoning-trace-extraction-vulnerability** — 181 lines, 8 outbound links
- **concepts/db9-filesystem-sql** — 179 lines, 3 outbound links
- **queries/saas-future-and-agent-developer-career** — 178 lines, 19 outbound links

### All Orphans by Category
- content-rich: 481
- skeleton: 10

## 2. Broken Wikilinks

3527 total broken links.

| Issue Type | Count | Description |
|------------|-------|-------------|
| bare-wikilink-missing | 1808 | Bare name, target page does not exist |
| missing | 1569 | Namespaced link to a page that does not exist |
| bare-wikilink | 140 | Bare name without namespace prefix (auto-fixable) |
| cross-namespace | 10 | Entity ↔ concept namespace mismatch (auto-fixable) |

### Top Broken Targets (pages that need creating)

- [[]] — 53 references
- [[concepts/evaluation/agent-evaluation-methodology]] — 24 references
- [[entities/cursor]] — 14 references
- [[concepts/enterprise-ai-operating-model]] — 13 references
- [[concepts/security-and-governance]] — 13 references
- [[concepts/ai-adoption-org-design]] — 11 references
- [[concepts/ai-agent-architecture]] — 10 references
- [[concepts/llm-inference-optimization-performance]] — 10 references
- [[concepts/rich-suttons-bitter-lesson]] — 10 references
- [[entities/huggingface]] — 10 references
- [[concepts/claude-opus-4-7]] — 10 references
- [[concepts/agent-harnesses]] — 9 references
- [[concepts/coding-agents]] — 9 references
- [[entities/ben-clavie]] — 9 references
- [[concepts/security-and-governance]] — 9 references

### Fixable Links (sample)

150 links can be auto-fixed (cross-namespace or bare → namespaced).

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
- ... and 140 more

## 3. Duplicate / Similar Pages

17 potential duplicate groups detected by normalized name matching.

- `index`: entities/_index, concepts/_index
- `cline`: entities/cline, concepts/cline
- `deliberatecoder`: entities/deliberate-coder, entities/deliberatecoder
- `eugeneyan`: entities/eugene-yan, entities/eugeneyan
- `gilesthomas`: entities/giles-thomas, entities/gilesthomas
- `lilianweng`: entities/lilian-weng, entities/lilianweng
- `martinfowler`: entities/martin-fowler, entities/martinfowler
- `nvidiaopenshell`: entities/nvidia-openshell, concepts/nvidia-openshell
- `omnara`: entities/omnara, concepts/omnara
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

- concepts: 17
- queries: 1

## 5. Oversized Pages (>200 lines)

335 pages exceed the 200-line threshold.

- **queries/2026-10-04-uncommitted-wip-snapshot-query** — 3680 lines
- **concepts/agentic-search** — 1212 lines
- **entities/harvey** — 1133 lines
- **entities/simon-willison** — 1121 lines
- **entities/anthropic** — 982 lines
- **entities/ed-zitron** — 918 lines
- **entities/fireworks-ai** — 786 lines
- **entities/openai** — 760 lines
- **concepts/rlm-recursive-language-models** — 742 lines
- **concepts/dspy-rlm** — 698 lines
- ... and 325 more

## 6. Stale Pages (>90 days since update)

2563 pages have not been updated in over 90 days.

## 7. Tag Violations

1 pages use non-canonical tags.

## 8. Recommended Actions

- [MEDIUM] Fix 150 cross-namespace / bare wikilinks
- [MEDIUM] Add inbound links to 481 content-rich orphan pages
- [HIGH] Review and consolidate 17 potential duplicate groups
- [LOW] Consider splitting 335 oversized pages (>200 lines)
- [HIGH] Fix 1 pages with non-canonical tags
- [MEDIUM] Remove 29 stale index entries (files missing)
- [LOW] 2563 pages stale >90 days - review needed

---
*Generated by `scripts/_weekly_graph_report.py`*
