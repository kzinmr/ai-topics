# Watchdog 2026-12-05 — both chain alerts closed (self-recovery FPs); graph HIGH items deferred

Session: wiki-watchdog-fix, 2026-12-05 17:35 UTC. Clean run, 0 wiki content changes.

## Alerts triaged closed (no action)

Pre-run context carried two alerts from `2026-12-05_12-00-23.md` (age 5.6h):

1. **`newsletter` chain broken: ingest_ok_but_triage_failed`** — STALE FALSE POSITIVE
   (exact repeat of the 2026-12-02 pattern). `newsletter-triage` crashed on HTTP 503
   (local LLM busy), but `newsletter-wiki-ingest` self-recovered:
   `triage_latest.json` has `rebuilt_by: "newsletter-wiki-ingest (upstream ... 503 ...
   rebuilt from checkpoint)"`, `triage_timestamp: 2026-12-05T11:00Z`, 12 decisions,
   `checkpoint_run_id` = `20261205T101056Z` = latest ingest run. Commit `1921e06e8`
   ("newsletter ingest 20261205T101056Z — gpu-smuggling page, minimax-m4/qwen/...")
   proves the work landed. Note: today's field is `rebuilt_by` (2026-12-02 ref says
   `recovered_by`) — either key signals self-recovery.

2. **`blog` chain broken: triage_ok_but_wiki_ingest_failed`** — also stale. Blog triage
   ran 10:20 UTC (13 decisions, summary populated) and commit `b20fc47c2`
   ("blog-wiki-ingest 2026-12-05 (4 takes + 1 ref)") + `1921e06e8` show the ingest's
   take work landed after the alert was generated. Transient failure, work complete.

**Rule of thumb**: chain alerts are computed from JOB failure state, not from whether
the work actually landed. Before any rerun, check (a) `triage_latest.json` freshness +
`rebuilt_by`/`recovered_by` + decisions count vs latest `latest.json` run_id, and
(b) `git log --since=today` for the corresponding ingest commit. Both green ⇒ report-only.

**Generalization (2026-12-09)**: a single local-LLM 503 / output-truncation can cascade to
**several independent jobs at once** (blog-triage + blog-wiki-ingest + active-crawl +
skeleton-enrich all erroring the same minute). Triage each via: (1) its `## Error` tail —
503/truncation = transient, not a logic bug; (2) `last_run_at` vs the job's schedule — a
"16.9h stale" daily job scheduled 19:00 UTC at 17:35 simply hasn't fired, NOT a failure;
(3) sibling coverage before any rerun. All report-only, no force-rerun. Full recipe + commit
hashes: `references/watchdog-session-2026-12-09-blog-503-sibling-recovery.md`.

## Wiki health

- index.md: 0 pipe/line-number/triple-bracket corruption; `validate_index.py` clean (3639 lines).
- `wiki_health` null in pre-run context (script returned no JSON) — independent grep checks used instead, all clean.
- log.md header at line 1, no burial, no orphan `###` lines checked (clean head).

## Deferred to human (from 2026-12-04 weekly graph report)

The weekly report's top actions are all >10-file judgment work — OUT OF watchdog auto-fix scope:
1. [HIGH] Path-normalization pass on 3 broken link-forms (`entities/_index` 415,
   `concepts/context-engineering` hub-is-/index 141, `concepts/local-llm/_index` 46) → ~600 refs.
2. [HIGH] Merge 6 same-namespace forks (deliberate-coder/deliberatecoder etc.).
3. [MED] Link 485 content-rich orphans via hub `_index` pages; create high-demand hubs
   (ai-governance, evaluation/index, agent-architecture, ai-coding, inference-optimization).

No changes made ⇒ no commit, no log entry.
