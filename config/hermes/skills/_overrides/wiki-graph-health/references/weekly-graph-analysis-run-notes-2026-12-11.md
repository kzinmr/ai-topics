# Weekly Graph Analysis — run notes 2026-12-11

Cron: `wiki-graph-analysis` (Fri 15:00 UTC). Report: `wiki/queries/wiki-graph-analysis-weekly-2026-12-11.md` (committed `887bc96a5`).

## What happened

1. `git pull --rebase` refused ("unstaged changes" — sibling-agent dirty `config/hermes/skills/` state). Proceeded without pulling; canonical path is `git stash -u && git pull --rebase && ... && git stash pop` when a fresh pull actually matters.
2. **Deviation:** ran `scripts/wiki_graph_analysis_weekly.py` (the SHALLOW one) instead of the canonical `scripts/_weekly_graph_report.py`. Output massively miscalibrated; wrote a full recursive resolver at `/tmp/graph_audit.py` (write_file + `terminal: python3 /tmp/graph_audit.py` — execute_code is cron-blocked, confirmed again this run).
3. Adjudicated everything, appended a `> Adjudication note` block + `## Adjudicated Findings` table + `## Action Queue` to the generated report (in-place patch rather than a separate `-annotations.md` companion — acceptable but the companion form remains preferred).
4. `tags: [wiki]` on the report passed pre-commit (per 2026-10-30 pitfall). index.md entry added under Queries, log.md prepended, committed only 3 explicit wiki paths, pushed clean.

## WoW row

| Metric | 11-13 | 11-27 | 12-11 (adjudicated) |
|---|---|---|---|
| L2 pages | 3,456 | 3,541 | 3,656 |
| Orphans (real) | 460 | 493 | 457 (405 content-rich) |
| Broken refs (real) | 2,581 raw | 3,574 raw | 3,534 (2,233 unique) |
| Dup groups (genuine forks) | 0 | 0 | 0 (19 flagged, all benign) |
| Stale >90d | 2,558 | 2,566 | 2,540 |
| Tag violations | 0 | 0 | 0 |

## Verified false positives from the shallow generator

- "6783 broken links": top targets `concepts/security-and-governance/ai-safety` (158), `concepts/coding-agents/coding-agents` (113), `concepts/harness-engineering/agent-harness` (78), `concepts/inference/sglang` (64), `concepts/post-training/grpo` (59), `concepts/claude/fable-5` (53), `concepts/local-llm/_index` (43) — **all exist** under subdirs. Resolution variants needed: `<path>`, `<path>/index`, `<path>/_index`, flat `dir/<base>`.
- "626 stale index entries": all 626 resolve via those variants. Perma-false-positive metric — never report as an action without resolver confirmation.
- "19 duplicate groups": 0 genuine. Benign verdicts: deliberatecoder/deliberate-coder = DIFFERENT PEOPLE (Steve Shogren vs Ben Ilegbodu — reconfirmed); eugeneyan, lilianweng, martin-fowler, samuelcolvin = redirect stubs (`samuelcolvin` uses a bare `redirect:` field, NOT `status:` — grep for both forms); anthropic/openai entity-vs-concept = redirect stubs; cline/qwen/omnara/nvidia-openshell = legit scope splits; deerflow + alphaproof-nexus already carry `redirect:` frontmatter; agent-harnesses & llm-integration-patterns concept-vs-comparison = cross-namespace, cross-link only. `giles-thomas`(11L)/`gilesthomas`(250L) — richer side flipped again vs older notes; always re-measure `wc -l` this session.

## Real findings (action queue carried forward)

- Creation queue (still uncreated since 12-04): ai-governance(15), enterprise-ai(14), ai-adoption(12), agent-architecture(11), inference-optimization(11), bitter-lesson(11), agent-framework(10), ai-coding(10), world-models(9); bare `agent-evaluation`(25); empty `[[]]`(68).
- Top orphans to hub-link: multi-objective-policy-distillation(24 out), conviction, ai-enabled-terrorism, meituan-longcat, vibethinker, axe-framework, coding-agents/qm-multiplayer-agent-harness, post-training/censorship-transfer-distillation, super-agent-platform-thesis, comparisons/codex-app-server-vs-claude-agent-sdk (1 outbound only).
- Archive candidate: `queries/2026-10-04-uncommitted-wip-snapshot-query` — 3,680 lines, `status: archived`, self-declared "safe to delete once committed". Verify WIP committed, then delete. Largest single orphan.
- Stale interpretation: >90d dominated by the 2026-04-09/10 blog-entity bulk import (hundreds of `entities/<handle>` stubs). Recommend a dedicated stale-skeleton review job, never per-page edits from the weekly run.
- Generator fix request (open since multiple runs): `wiki_graph_analysis_weekly.py` needs `os.walk` + redirect-awareness. If a future run has mandate, fix the script itself.

## Resolver script recipe

Recreate as `/tmp/graph_audit.py` (write_file + terminal; execute_code is cron-blocked): recursive os.walk slug set → resolve() tries `[t, dir/base, t/index, t/_index, dir/t]` → inbound map from resolved targets → orphans excl. index/redirect → true_broken Counter → stale via `updated:` regex vs a fixed date. ~40 lines, seconds over 3.6k pages.
