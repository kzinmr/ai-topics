# Watchdog session — 2026-11-24 17:35 UTC

Commit: `f0131c53c` ("watchdog: commit orphaned scaffold-vs-rl-debate enrichment + skill session refs + log entry"). Clean run otherwise — index.md 3,556 lines validate pass, 0 pipe/line-number/triple-bracket corruption, 0 tag violations, graph flat WoW (orphans 462 / broken 2,627 / dups 17, 0 merges).

## New discovery class: sibling-session orphaned working-tree edits

`git status --short` at watchdog start showed `M wiki/concepts/scaffold-vs-rl-debate.md` — a full stub→rich enrichment (25→106 lines, tags/aliases/sources added, `updated: 2026-11-23`) left UNCOMMITTED by a sibling pipeline session two days earlier. This is a different class from the known "digest orphan `??` in git ⇒ upstream skipped commit" case: here the file was tracked and MODIFIED, not untracked.

**Action taken**: committed it (with watchdog log entry) before any reset/checkpoint job could clobber it. A `git checkout -- .` or a checkpoint-driven reset in any later job would have silently destroyed two days of enrichment work.

**Standing rule for watchdog runs**: run `git status --short wiki/` early. For any `M wiki/**.md`:
1. `git diff` it — if it's a substantive enrichment (not corruption), commit it with a log entry noting it was a sibling-session orphan.
2. Never blanket `git add wiki/` — untracked `wiki/raw/articles/*` and `wiki/raw/newsletters/*` are today's in-flight pipeline raw material owned by downstream ingest jobs. Scope-stage exactly: `git add wiki/<page>.md wiki/log.md config/hermes/skills/`.

## Untracked skill reference files are committable

15 files under `config/hermes/skills/_custom/**/references/*.md` and `_overrides/wiki-graph-health/references/*.md` from 11-22→11-24 runs were untracked. Only these are gitignored: `config/hermes/skills/.curator_backups/`, `.hub/`, `.usage.json.lock`, `.curator_state`. Everything else under skills/ is tracked content — verify with `git check-ignore -v <path>` then commit.

## 503 no-fallback: 3-day escalation threshold

`blog-wiki-ingest` (job 9a7d1e3c4b20) failed today 10:40 UTC with `RuntimeError: HTTP 503: Local LLM server is busy; Hermes should fall back to the external provider.` Same error on 11-23 twice, and other jobs showed 503 + output-truncation errors across ≥3 days. Single-day 503 = transient, self-heals next tick, report-only. **≥3 consecutive days across multiple jobs = escalate to NEEDS-HUMAN with concrete human action: check local LLM server health/load and its provider-fallback configuration.** Still do NOT force-rerun (re-hits the busy server). Pending blog-triage takes/refs stay queued until the job next succeeds — no manual ingestion needed.

Diagnosis path: `cron/data/*/latest.json` for chain state, then `hermes cron list | grep -iE <name>` for last_status, then read the tail of the newest `~/.hermes/cron/output/<job-id>/*.md` — the `## Error` section carries the RuntimeError string.

## Log prepend header-burial (recurring, expected)

Prepending via python3 heredoc (`terminal`, not execute_code which is cron-blocked) always buries `# Wiki Log`. Fixed by re-inserting `'# Wiki Log\n\n' + content` after the prepend; verify `grep -c '^# Wiki Log' wiki/log.md` == 1 and `head -1` shows the header.

## hermes binary path

`hermes` is NOT on PATH in cron sessions. Use `/opt/hermes/bin/hermes` (e.g. `/opt/hermes/bin/hermes cron list`).
