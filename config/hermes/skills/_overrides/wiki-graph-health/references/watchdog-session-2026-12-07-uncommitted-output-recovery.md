# Watchdog 2026-12-07 — uncommitted-output recovery + chronic truncation triage

Session: wiki-watchdog-fix, 2026-12-07 17:35 UTC. 3 auto-fixes: recovered uncommitted
upstream job output, index Queries header recount, log header burial repair.

## NEW alert class: job errored AFTER edits → uncommitted worktree

Alert was `blog chain broken: triage_ok_but_wiki_ingest_failed` (blog-wiki-ingest
9a7d1e3c4b20), but the actual dangling work came from a DIFFERENT job:
skeleton-enrich-daily (503ccbb7530e) hit its tool-iteration limit after completing all
file edits but before git add/commit/push — its own cron output documented this under a
"Incomplete: commit + push" heading. 14 modified concept pages + 1 query page + 17 raw
articles sat uncommitted.

Recovery recipe (watchdog MAY commit another job's finished-but-uncommitted work):
1. `git status --porcelain -- wiki/` — enumerate dangling files.
2. Cross-check against the errored job's last cron output
   (`~/.hermes/cron/output/<job-id>/$(ls -t | head -1)`) — its Files-touched /
   Index-log-updates section is ground truth for what belongs to that run.
3. Verify content GREW (skeleton-to-rich): `git diff --stat -- wiki/`, spot-check one
   enriched file's byte size + frontmatter.
4. Verify new query page already indexed: `grep -c 'queries/<slug>' wiki/index.md`.
5. `git add wiki/` ONLY — worktree carries unrelated config/hermes/skills edits from
   other agents; NEVER `git add -A`.
6. Commit + push; pre-commit hooks are the safety net.
7. Recount `## Queries (N pages)` header from actual `- [[queries/` lines (71→74 here).

Lesson: a job `error` in jobs.json does NOT mean disk writes were rolled back. Check
git status for the errored job's expected output before concluding it produced nothing.
Completing an errored job's commit step is in-scope watchdog auto-fix, not page creation.

## Chronic-failure detection for *_wiki_ingest_failed alerts

Before reporting a chain break as transient, count recurrence:
`cd ~/.hermes/cron/output/<job-id>; for f in $(ls -t | head -4); do echo "== $f"; grep -c 'RuntimeError: Response truncated' $f; done`
2026-12-07: Response-truncated error in 3 of last 4 blog-wiki-ingest runs (12-04/05/07)
= CHRONIC. Impact was low only because the top take was covered by active-crawl and
residual takes were marginal per triage summary_ja. Escalate NEEDS-HUMAN (per-run article
cap or max_tokens bump). Never recommend blind re-runs — a fixed output budget
re-truncates deterministically.

## Blog-chain triage JSON differs from newsletter-chain

`cron/data/blog_triage/triage_latest.json` was ABSENT — the 2026-12-02 ref's newsletter
paths do not apply. Blog triage decisions live at
`wiki/raw/archived/triage/blog/<date>_<runid>.json`, shape
`{archived_at, triage_run_id, source, summary_ja, decisions[]}`. The decision key is
**`recommended_action`** (take|reference|skip), NOT `take` — filtering on
`dec.get('take')` silently yields zero rows. Count with collections.Counter over
recommended_action, then cross-check unlanded takes against
`git log --oneline --since=<today> -- wiki/` (active-crawl/trending-topics may already
cover them → report-only close).

## Baseline confirmed clean this run (skip re-deriving if <7 days old)

- index.md: 0 pipe/line-number/triple-bracket/double-pipe; validate_index.py exit 0 (3,656 lines).
- L2 `|- [` in entities/+concepts/: 0. Empty-wikilink residual: 0.
- wiki_health.py --json: orphan_count 0, skeleton_entities 0, 2 pre-existing long-slug warnings only.
- log.md: 1 H1 after fixer. Fixer path:
  `~/ai-topics/config/hermes/skills/_overrides/wiki-graph-health/scripts/fix_log_header_burial.py`
  — run LAST after your own prepend (buried header L21 → restored, 381 entries preserved).
- `git config core.hooksPath` == `.githooks`. wiki_health.py --json ran in seconds
  (not the >60s worst case). Weekly graph report (12-04) items all 10+ file scale → report-only.

## SKILL.md 100K cap hit this session

A ~320-char pointer addition to the STALE-FP bullet pushed SKILL.md over 100,000 chars
(was 100,001). Pointer could NOT be added; fixer-path note was folded into the existing
header-burial bullet (net-neutral) instead. Future SKILL.md edits on this skill MUST be
net-shrinking or net-neutral — put all new detail in references/ files.
