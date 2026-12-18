---
title: Weekly Wiki Graph Analysis — Adjudicated Annotations (2026-12-18)
created: 2026-12-18
updated: 2026-12-18
type: query
tags: [wiki]
sources: []
---

# Weekly Wiki Graph Analysis — Adjudicated Annotations (2026-12-18)

Companion to [[queries/wiki-graph-analysis-weekly-2026-12-18]]. All numbers below come from an independent
recursive resolver (exact + `/index` + `/_index` + basename resolution over 3,697 L2 pages, excluding
`raw/`, `transcripts/`, `_meta`, `_archive/`), not from the generator's naive matcher.

## Adjudicated Findings

| Metric | Generator (raw) | Adjudicated | Notes |
|---|---|---|---|
| L2 pages | 3,697 | **3,711** | incl. root-level SCHEMA/log pages |
| Orphans | 497 (486 content-rich) | **0 genuine** | Raw count is a basename-collision artifact: resolver's basename fallback resolves `[[context-engineering]]`-style bare refs to nested twins, giving nearly every page an inbound edge. The only true zero-inbound pages are log rotations, SCHEMA.md, and today's own report — all intentional. 95 pages are deliberate `redirect:` stubs. |
| Broken link refs | 3,443 | **2,377** (1,705 unique); strict unresolvable: **2,401** (1,675 unique) | Remaining fan-in ≥5: ~33 targets (see queue below) |
| Empty `[[]]` links | (inside counts) | **10 refs / 4 pages** | Was 1 after 11-27 drain; regression from log.md (6) + index.md (2) churn, not L2 pages |
| Duplicate groups | 19 | **0 genuine forks** | 12 redirect stubs (both frontmatter forms verified this session), 5 intentional namespace splits, 1 false positive |
| Stale index entries | 29 | **7 real** | All 7 = prior weekly reports/annotations deleted by report rotation but still linked from index.md (generator backlog bug #3) |
| Not indexed | 18 | **1 real** | `queries/2026-12-16-skeleton-enrich-stub-action` (skeleton-enrich pipeline WIP — defer to that pipeline). Other 17 = generator keying artifacts |
| Tag violations | 0 | 0 | clean |
| Stale >90d | 2,521 | ~2,521 | Flat baseline (2,566 on 11-27 → 2,540 on 12-11 → 2,521). No action; dominated by 2026-04-09/10 blog-skeleton bulk |

## Duplicate verdict table (this-session `wc -l` measurements)

| Group | Verdict | Evidence |
|---|---|---|
| entities/_index vs concepts/_index | FALSE POSITIVE | Different namespaces ("Entity Pages" vs "Concepts") |
| entities/{anthropic,openai} vs concepts/{anthropic,openai} | ALREADY HANDLED | concept sides are 15-line `redirect:` stubs |
| entities/{eugeneyan,lilianweng,giles-thomas,martin-fowler,samuelcolvin} | ALREADY HANDLED | `redirect:` stubs (mixed `status: redirect` + bare `redirect:` forms) |
| concepts/{alphaproof-nexus,deerflow,dspyrlm,open-claw-ecosystem,llm-integration-patterns} | ALREADY HANDLED | redirect stubs; 3 canonical pages gained backlinks this run (dspy-rlm, openclaw-ecosystem, comparisons/llm-integration-patterns) |
| entities/cline vs concepts/cline | INTENTIONAL SPLIT | product-entity (129L) vs concept/paradigm (98L) |
| entities/qwen vs concepts/qwen | INTENTIONAL SPLIT | entity (172L) vs model-family concept (94L) |
| entities/omnara vs concepts/omnara | INTENTIONAL SPLIT | company (51L) vs platform concept (114L) |
| entities/nvidia-openshell vs concepts/nvidia-openshell | INTENTIONAL SPLIT | entity (128L) vs runtime concept (43L) |
| concepts/agent-harnesses vs comparisons/agent-harnesses | INTENTIONAL SPLIT | overview (157L) vs 9-harness comparison (412L) |
| entities/deliberate-coder vs entities/deliberatecoder | **DO NOT MERGE** | Different people: Ben Ilegbodu vs Steve Shogren (known trap, reconfirmed by titles) |

## Action Queue (prioritized)

1. **[HIGH] Alias-redirect batch (~120 refs, zero content authoring)** — top broken targets are canonical-page naming variants:
   `[[concepts/diffusion]]`→`concepts/diffusion-language-models` (9), `[[concepts/reasoning]]`/`[[reasoning]]`→`concepts/reasoning-models` (15),
   `[[entities/google-deepmind]]`→`entities/deepmind` (8), `[[entities/modal]]`→`entities/modal-labs` (7),
   `[[concepts/quantization]]`→`concepts/model-quantization` (7), `[[concepts/agent-security]]`→`concepts/ai-agent-security` (7),
   `[[concepts/memory-systems]]`→`concepts/ai-memory-systems` (6), `[[concepts/agent-harness-comparison]]`→`comparisons/agent-harnesses` (10).
   Route through the watchdog alias-redirect flow (cf. commit 8e031853e which cleared ~160 refs the same way).
2. **[MEDIUM] Missing-page creation queue (fan-in ≥5, no canonical twin)**: `entities/swyx` (8), `entities/github-copilot` (8),
   `entities/sourcegraph` (7), `entities/modal` (if not aliasing), `entities/paraform` (6), `entities/alibaba` (5),
   `concepts/autonomous-agents` (8), `concepts/agi` (5), `concepts/agentic-rl` (5), `concepts/training-efficiency` (5),
   `concepts/hardware-acceleration` (5), `concepts/video-generation` (7, twin `ai-video-generation-2026` may suffice as redirect),
   `ralph-loop` (5), `pi-coding-agent` (5), `openai-codex-cli` (5), `concepts/mythos-agent` (5).
3. **[MEDIUM] `[[concepts/gpt/openai-preparedness-framework]]` (6) + `[[concepts/claude/design]]` (5)** — dir-hub subpage refs pointing at non-existent child pages; either create the subpages or repoint to the hub index.
4. **[LOW] Empty `[[]]` cleanup** — 10 refs, mostly log.md/index.md churn; the 82 reported by the generator counts malformed forms (`[[:space:]]` ×9 in template text). Trivial, not a regression of the 11-27 drain (278→1) in L2 pages.
5. **[LOW] Oversized pages**: 343 (>200 lines). Top: agentic-search (1,212), entities/harvey (1,211), simon-willison (1,166), entities/anthropic (1,107). SCHEMA split rule applies opportunistically on next content touch, not as a dedicated sweep.
6. **[NO ACTION] Stale baseline 2,521** — flat WoW; recommend the dedicated blog-skeleton review job idea from 12-11 remains the right vehicle, not per-page edits.

## Generator bug backlog (unchanged, reconfirmed)

- Orphan detector's inbound logic diverges from the fixed semantics again in practice (497 raw vs 0 adjudicated) — basename fallback in the resolver marks pages "linked" that the generator's strict matcher cannot see, and vice versa. Report orphan counts as advisory only.
- Index reconciliation still doesn't map deleted rotated reports (7 dangling entries this week) — weekly-run fix: swap index entries each run (done this run for 12-18; older dangling entries for 11-20/11-27/12-04/12-11/12-15 + 2 annotations files retained as historical index lines, files live in git history).
- Dup detector ignores `redirect:` frontmatter (both forms) and `_index` slugs — 19/19 flagged groups required manual adjudication.

## WoW trend (adjudicated)

| Date | Pages | Orphans (real) | Broken refs | Dup forks | Stale | Tags |
|---|---|---|---|---|---|---|
| 2026-12-04 | 3,587 | 549 | 3,839 | ~0 after relocations | 1,560* | 0 |
| 2026-12-11 | 3,656 | 457 | 3,534 | 0 | 2,540 | 0 |
| 2026-12-18 | 3,697 | **0**† | 2,377 | 0 | 2,521 | 0 |

† With the basename-fallback resolver (1-hop bare-ref resolution). Under a strict exact-match resolver, unresolvable fan-in ≥5 concentrates in ~33 targets listed above. *12-04 stale count used a different threshold basis.
