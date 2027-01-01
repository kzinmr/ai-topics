---
title: Weekly Graph Analysis — Adjudicated Annotations (2027-01-01)
created: 2027-01-01
updated: 2027-01-01
type: query
tags: [wiki]
sources: []
---

# Weekly Wiki Graph Analysis — Adjudicated Annotations

**Date**: 2027-01-01 (companion to `queries/wiki-graph-analysis-weekly-2027-01-01`)
**Resolver**: `/tmp/wga_20270101.py` (date-stamped, recursive, basename-fallback + redirect-stripping)
**Ground-truth disk pages**: 3,833 L2 (excl. raw/transcripts/_meta)

The raw auto-report overstates every metric. This artifact gives the adjudicated verdicts.

## WoW trend (vs 2026-12-25)

| Metric (adjudicated) | 2026-12-25 | 2027-01-01 | Δ | Note |
|---|---|---|---|---|
| Disk L2 pages | 3,768 | 3,833 | +65 | steady pipeline growth |
| Genuine orphans | 1 (fixed) | 1 | 0 | the 1 is sibling WIP `cache-aware-compaction` |
| Genuine dup forks | 0 | 0 | 0 | 86 stem-groups all benign |
| Real broken refs | 3,282 | 3,217 | −65 | stable ~3.2k baseline |
| Unique broken targets | ~2,233 | 2,230 | flat | ~15% resolvable via alias/nested |
| Stale >90d | 2,534 | 2,542 | +8 | flat baseline (bulk-import `updated`) |
| Tag violations | 0 | 1 | +1 | `agent-harnesses` on sibling WIP file |
| Real index gaps | 1 | 0 | −1 | 2 report misses both benign |

## 1. Orphans — raw 519 → 1 genuine

After basename-fallback inbound edges + stripping `redirect:` stubs, the only genuine 0-inbound
page is **`concepts/cache-aware-compaction` (100L)** — created TODAY (2026-12-29/2027-01-01) by a
sibling newsletter pipeline, still **untracked** in git. It is well-formed (4 outbound links).
**Action: DEFER** — the owning pipeline will index + link it. No action from this job.

The other 518 raw orphans = basename-collision false positives (e.g. nested `concepts/foo/bar`
referenced bare as `[[bar]]`), redirect stubs, hub/log/schema pages. No action.

## 2. Broken links — raw 3,518 → 3,217 real refs / 2,230 unique targets

Report categorization: 1,977 bare-missing + 1,361 missing-namespaced. Resolver adds **284
basename-nested + 63 ambiguous** resolvable-via-subdir links the naive scanner undercounts, and
discards `[[wikilinks]]` (13) + `[[:space:]]` (11) template-text artifacts.

### Missing-page creation queue (≥8 refs, NO resolvable target anywhere)
These are the genuine authoring backlog — unchanged from prior weeks:
1. **`entities/swyx`** (11 refs) — high-profile AI podcaster/investor, no page yet
2. **`concepts/autonomous-agents`** (11 refs) — generic concept page missing
3. **`entities/sourcegraph`** (9 refs) — company page missing
4. **`entities/paraform`** (8 refs) — company page missing
5. **`concepts/mythos-agent`** (7 refs) — Anthropic Mythos agent-family concept
6. **`concepts/training-efficiency`** (5 refs) — training-efficiency concept

### Alias-redirect queue (high-fan-in refs → existing page, route via watchdog alias flow)
- `[[reasoning]]` → `concepts/reasoning-models` (10 refs)
- `[[reward-models]]` → `concepts/evaluation/process-reward-models-agent-eval` (11 refs)
- `[[concepts/agi]]` → `concepts/agi-economics` (7 refs)
- `[[concepts/video-generation]]` → `concepts/ai-video-generation-2026` (10 refs)
- `[[concepts/github-copilot]]` → `concepts/github-copilot-agent-platform` (10 refs)
- `[[concepts/long-context]]` → `concepts/embedding-long-context-degradation` / `coding-agents/long-context-coding-agents` (9 refs, ambiguous — pick canonical)
- `[[concepts/lora]]` → `concepts/peft-lora-and-qlora` (5 refs)

### Mechanical link-form bugs (~16% of broken refs, zero content authoring)
Stable recurring class — one path-normalization pass clears them:
- `[[entities/_index]]` (→ `_index.md` exists, wrong link form)
- `[[concepts/context-engineering]]` (→ `concepts/context-engineering/index`)
- `[[concepts/local-llm/_index]]` (→ wrong index filename)

## 3. Duplicates — report 19 → resolver 86 stem-groups → 0 genuine forks

All benign, 4 families:
1. **Redirect stubs** (already handled, 0 action): `anthropic`(concepts 16L→entities), `openai`(16L→entities),
   `eugene-yan`(12L→`eugeneyan` 397L), `giles-thomas`(12L→`gilesthomas` 251L), `lilian-weng`(12L→`lilianweng` 200L),
   `martin-fowler`(18L→`martinfowler` 172L), `samuelcolvin`(15L→`samuel-colvin` 256L),
   `alpha-proof-nexus`, `deer-flow`/`deerflow`, `dspyrlm`(19L→`dspy-rlm` 700L), `open-claw-ecosystem`(19L→`openclaw-ecosystem` 140L),
   plus relocation stubs (vllm, llama-cpp, ollama, whisper, gguf, fsdp-qlora, pytorch-fsdp, fine-tuning, context-engineering, llm-integration-patterns).
2. **Entity↔concept namespace splits** (legit, do NOT merge; verify cross-links): `cline`, `omnara`, `qwen`, `nvidia-openshell`, `anthropic`, `openai`.
3. **Concept↔comparison splits** (legit): `agent-harnesses` (concepts 157L ↔ comparisons 412L), `llm-integration-patterns`, `agent-orchestration-frameworks`, `agent-sandboxing`.
4. **Topic-tree relocations** (move-leftover top-level twin under subdir): `vibe-coding`(21L→harness-engineering 287L), `agentic-engineering`, `model-quantization`, `managed-agents`, `agent-skills`, `symphony`, `context-window-management`, `subagents`, `deep-research`, `cognitive-debt`, + ~25 more.

### ⚠️ Person trap reconfirmed — DO NOT MERGE
`entities/deliberate-coder` = **Ben Ilegbodu** (benmvp, "deliberation-first coding") vs
`entities/deliberatecoder` = **Steve Shogren** ("Deliberate Software"). **Different people.**
Report normalized-name match has no idea who the subject is. Both 130–140L, both look "rich" —
size does not prove same-subject.

### Relocations worth a cross-link (not a merge)
`concepts/agentic-engineering` (388L) and `concepts/harness-engineering/agentic-engineering`
(237L) cross-reference each other **0 times** (verified this session) — add a See-Also.
All other rich relocation twins (symphony 10/11, agent-skills 10, managed-agents 5,
model-quantization 2) already cross-link.

## 4. Index reconciliation — report 29 stale / 18 unindexed → 0 / 1 real

- **Not-on-disk (report 29 → real 0 actionable)**: resolver found 2 — `concepts/gpt/_archive/2026-04-24-news-aggregation` (correctly excluded archive) + `_meta/rss-scans/2026-10-13` (_meta out of index scope). Generator's 29 = rotated weekly reports + dir-hub keying false positives.
- **Not-indexed (report 18 → real 1)**: `concepts/cache-aware-compaction` — sibling WIP, DEFER.

### Index gap fix applied this run
Prior-week reports `wiki-graph-analysis-weekly-2026-12-25{,-annotations}` were absent from `index.md`
(generator rotation deleted files, then `git checkout -- wiki/queries/` restored them but the index
entries were never written). **Added both + today's report + annotations.**

## 5. Tag violations — 1 real, DEFERRED

`agent-harnesses` (plural) as a frontmatter tag on `concepts/cache-aware-compaction.md`. Canonical
is `agent-harness` (singular, SCHEMA AI Agents). The file is **untracked sibling-pipeline WIP** →
defer the tag correction to that pipeline's commit. 0 pre-existing violations in tracked content.
(tag_audit.py authoritative: "TAGS NOT IN SCHEMA TAXONOMY: 1".)

## Action queue (priority)

| Pri | Action | Owner |
|---|---|---|
| MED | Create 6 missing pages: `entities/swyx`, `entities/sourcegraph`, `entities/paraform`, `concepts/autonomous-agents`, `concepts/mythos-agent`, `concepts/training-efficiency` | this job / enrichment cron |
| MED | Route alias-redirect queue (`reasoning`, `reward-models`, `agi`, `video-generation`, `github-copilot`, `lora`) | watchdog alias flow |
| LOW | Path-normalization pass: `entities/_index`, `concepts/context-engineering`→/index, `concepts/local-llm/_index` (~16% broken) | watchdog fix |
| LOW | Add See-Also cross-link `concepts/agentic-engineering` ↔ `harness-engineering/agentic-engineering` | this job candidate |
| DEFER | `cache-aware-compaction` orphan + `agent-harnesses` tag | owning newsletter pipeline |

**No destructive actions taken this run** — 0 merges, 0 index deletions, 0 page removals. All
"consolidate N duplicates" / "remove N stale index entries" report lines were adjudicated to
false positives per the standing runbook.
