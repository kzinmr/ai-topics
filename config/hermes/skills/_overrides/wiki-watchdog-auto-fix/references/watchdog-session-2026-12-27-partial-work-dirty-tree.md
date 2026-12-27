# Watchdog 2026-12-27 — both chains `triage_ok_but_wiki_ingest_failed` = REAL 503 failures with PARTIAL WORK LEFT IN WORKING TREE

Session: wiki-watchdog-fix, 2026-12-27 17:35 UTC. 1 log.md commit (`dcfd82a9c`), 0 wiki content changes.

## Alerts triaged: both = REAL failures (12-26 recipe), NEW sub-pattern: partial work in dirty tree

Pre-run report `2026-12-27_12-00-10.md` (age 5.6h), both alerts `triage_ok_but_wiki_ingest_failed`:
- `blog-wiki-ingest` last_status=error, `RuntimeError: HTTP 503: Local LLM server is busy` (10:40). blog-triage ok (3 takes). No `blog-wiki-ingest` commit today.
- `newsletter-wiki-ingest` last_status=error (11:09, run 20261227T101057Z). newsletter-triage ok (7 takes, 7 refs). No ingest commit today, no `rebuilt_by`/`recovered_by`.

Per the 12-26 KEY RULE (FP only if `rebuilt_by`/`recovered_by` AND matching ingest commit exist) both are genuine failures. **BUT new wrinkle**: the crashed ingest runs had already written their take-work to the working tree — 13 dirty wiki files whose targets exactly matched the newsletter triage decision file (`wiki/raw/inbox/newsletter-ingest/<run_id>.json`), plus raws already committed by the script (`f22e91019`).

**Discrimination step added**: when a chain alert is REAL, run `git status --short -- wiki/` and cross-check dirty-file slugs against the triage decision targets (grep target paths out of the triage JSON). If they match and diffs are well-formed, the ingest died AFTER writing content but BEFORE committing.

**Watchdog decision**: do NOT commit or revert the sibling's content (out of scope — 13 files, content work, may be re-applied by tomorrow's scheduled retry; a commit would also make a retry see "already done" or duplicate). Only scope-stage your own log.md (`git add wiki/log.md`, never `git add wiki/` with a dirty tree from a sibling). Flag in report: manual `hermes cron run <ingest-job>` when local LLM is free, or let the next scheduled run (10:40/10:50 UTC) complete.

## Health
- index.md clean (0 corruption classes), `validate_index.py` exit 0 (3809 lines).
- log.md: H1 x1 at line 1, 0 orphan `###` lines. Prepend via write_file→terminal python3 (insert after H1+blanks).
- Weekly graph report (2026-12-25) adjudicated clean; HIGH items still deferred (>10-file judgment work).
- Note: `newsletter-wiki-ingest` last_error preview started with the `llm-wiki` skill-not-found notice — that notice alone is NOT the failure cause; the real error follows it. Don't misclassify skill-collision noise as the error.
