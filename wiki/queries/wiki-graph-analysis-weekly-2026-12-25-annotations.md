---
title: Weekly Wiki Graph Analysis — Adjudicated Annotations
created: 2026-12-25
updated: 2026-12-25
type: query
tags: [wiki]
sources:
  - queries/wiki-graph-analysis-weekly-2026-12-25.md
---

# Weekly Wiki Graph Analysis — Adjudicated Annotations (2026-12-25)

Companion to `queries/wiki-graph-analysis-weekly-2026-12-25.md`. Raw report is noisy
(known generator keying quirks); every consequential claim below was re-checked with an
independent recursive resolver (`/tmp/wga_20261225.py`) before any recommendation.

## Adjudicated Findings

| Metric (raw report) | Raw | Adjudicated | Verdict |
|---|---|---|---|
| Pages scanned | 3,756 | 3,768 | consistent (resolver includes dir-hubs) |
| Orphans | 512 | **1 genuine** (after dedup+basename+redirect) | 99.8% false positive |
| Content-rich orphans | 502 | 0 genuine (the 1 real is content-rich) | basename-collision artifacts |
| Broken wikilinks | 3,450 | ~3,282 refs / 2,325 unique | mostly bare-alias + nested-path |
| Duplicate groups | 19 | **0 genuine forks** | redirect stubs + namespace splits + tree relocations |
| Stale index entries | 29 | 7 (all rotated weekly reports, restored) | false positive |
| Not indexed | 20 | 1 real (`entities/physical-intelligence`, sibling WIP) | deferred to sibling pipeline |
| Tag violations | 0 | 0 | clean |
| Stale >90d | 2,534 | ~flat (bulk 2026-04-09/10 baseline) | no action |

## 1. Orphan Pages — adjudicated to 1 genuine

Raw 512 collapses via three known filters (see skill weekly-graph-analysis.md §Orphan
semantics, §False-positive patterns 4):
- **basename-collision refs**: nested pages like `concepts/harness-engineering/.../context-engineering`
  receive inbound edges from bare `[[context-engineering]]` links the naive scanner misses.
- **redirect stubs**: intentional `status: redirect` / bare `redirect:` leaf pages.
- **hub/log/schema pages**: `index`, `_index`, `log-*`, `SCHEMA` are out of scope.

**Only genuine orphan fixed this run:** `entities/runwayml` (52 lines, real content, referenced
in prose by `entities/elevenlabs.md` line 202 but never as a wikilink). Added a reciprocal
`[[entities/runwayml]]` link to elevenlabs' Related section → now has an inbound edge.

## 2. Duplicate Groups — 0 genuine forks

The report's 19 (resolver's basename grouping found 74 groups) are **all benign**, three families:
1. **Redirect stubs** (already handled, zero action): `concepts/llama-cpp`→local-llm,
   `concepts/openai`→entities/openai, `concepts/local-llm/vllm` (status: redirect),
   `concepts/linear-walkthroughs` (stub).
2. **Entity↔concept namespace splits** (legit, verify cross-link): `openai`, `cline`, `omnara`.
   These are intentional product-vs-tool splits — not merges.
3. **Topic-tree relocations** (the recurring spike driver, skill §2026-12-04 pattern #4): top-level
   `concepts/<x>.md` vs a copy relocated under `harness-engineering/**`, `inference/`, `local-llm/`,
   `post-training/`, `sandbox/`, `browser-agent/`, `anthropic/`, `speech/` — e.g. `vllm`,
   `llama-cpp`, `managed-agents`, `cognitive-debt`, `deep-research`, `agentic-engineering`,
   `model-quantization`. These are move-leftovers, not content forks; canonicalize + redirect,
   but they need a dedicated relocation-cleanup pass, not a weekly-run merge.

**Action queue (low, batch):** for each relocation pair pick canonical, `status: redirect` the
thinner. Note richer/thinner flips between runs (vllm: `inference/` 127L richest; managed-agents:
`anthropic/` 298L richest) — always re-measure `wc -l` in the session doing the merge.

## 3. Broken Wikilinks — creation queue (genuine)

After nested resolution (`find` pass), these top targets genuinely have **no page** and are the
real creation queue:
- `entities/swyx` (8 refs) — high-profile AI figure, missing
- `entities/sourcegraph` (7) — coding-agent company
- `entities/paraform` (7) — agent startup
- `concepts/mythos-agent` (6), `concepts/autonomous-agents` (8), `concepts/training-efficiency` (5)

Resolved-not-missing (report false positives): `github-copilot`→`concepts/github-copilot-agent-platform`,
`video-generation`→`concepts/ai-video-generation-2026`, `reward-models`→`process-reward-models-agent-eval`,
`agi`→`concepts/agi-economics`, `agent-runtime`→`harness-engineering/agent-runtime`.

**Alias-redirect queue (HIGH, recurring):** bare/alias refs to non-existent pages that map to an
existing page — route via watchdog alias flow: `[[concepts/autonomous-agents]]`, `[[reward-models]]`,
`[[reasoning]]` (→ reasoning-models family), `[[entities/swyx]]`. Plus 10 empty `[[]]` links (count
artifact, not a regression) and `[[wikilinks]]`/`[[:space:]]` template-text false positives.

**Mechanical HIGH-value fix (stable):** normalize the 3 recurring link-form bugs — `[[entities/_index]]`,
`[[concepts/context-engineering]]` (hub is `/index`), `[[concepts/local-llm/_index]]` — one path pass
clears ~16% of broken refs with zero authoring.

## 4. Index Reconciliation

- **Stale index entries (29→7 real):** all 7 are prior weekly reports the generator rotated out but
  left linked from index.md. **Restored** the deleted report files via `git checkout -- wiki/queries/`.
- **Not indexed (20→1 real):** `entities/physical-intelligence` — created today by a sibling pipeline
  (64 lines, well-formed frontmatter). **Deferred** to that pipeline's own index commit, per sibling-WIP rule.

## WoW Trend

| Metric | 12-18 | 12-25 | Δ |
|---|---|---|---|
| Pages (L2) | 3,697 | 3,768 | +71 |
| Genuine orphans | 0 | 1→0 (fixed runwayml) | stable |
| Genuine dup forks | 0 | 0 | stable |
| Broken refs (real) | 2,377 | 3,282 | +905 (sibling WIP churn — monitor) |
| Tag violations | 0 | 0 | — |
| Stale >90d | 2,521 | 2,534 | +13 (flat baseline) |

## Health Fixes Applied This Run
- `entities/elevenlabs.md` Related: added `[[entities/runwayml]]` — resolves the sole genuine orphan via a real competitor relationship.
- Restored 9 rotated prior-week report files (historical, index-linked artifacts).

## Generator Bug Backlog (unchanged, in `_weekly_graph_report.py`)
1. Index reconciliation should resolve `foo/_index.md`→`foo` and skip `_archive/`.
2. Dup detector should skip `redirect:`-frontmatter and `index`/`_index` slugs (would drop 19→~4).
3. Report rotation deletes prior reports but leaves index.md entries dangling — keep dated reports or auto-replace entry.
