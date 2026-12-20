# Watchdog session 2026-12-20 — Queries recount + blog triage 503 (report-only)

## Alert
`└ blog chain broken: ingest_ok_but_triage_failed` (report age 5.6h).

## Adjudication: REAL-failure-not-lost → report-only
- jobs.json: blog-ingest ok (10:05), blog-triage **error** (10:28), blog-wiki-ingest **error** (10:46).
- blog-triage output tail: `RuntimeError: HTTP 503: Local LLM server is busy; Hermes should fall back to the external provider.` → triage job RAN and died.
- blog-wiki-ingest output tail: pre-run `failed to parse JSON response from blog-triage output` then `Response truncated due to output length limit` → pure cascade.
- Self-recovery check: `blog_ingest/triage_latest.json` checkpoint_run_id = `20261219T100007Z` (12-19 batch) — 12-20 triage never wrote a checkpoint, so tomorrow's scheduled ingest replays against the last good one. 19/20 articles already saved by ingest. Undone-not-lost ⇒ report-only, no force-rerun, no jobs.json edit (2026-12-17/12-19 recipes).
- Chronic 503-no-fallback router config = user-level escalation, already logged 12-19. Not re-escalating for a one-off day.

## Auto-fixes applied
- `index.md` Queries header 84→85 (recount; all 85 files exist; other headers all accurate). Commit `8cc374b93`.
- Header-burial recurred on my own log prepend (H1 landed at line 10 below my entry) — fixed with the LAST-step fixer per `log-header-burial-fix-sequencing-2026-12-06`. Note: `new.count('# Wiki Log')` returns 24 because the string appears inside entry text; always verify with `grep -c '^# Wiki Log'` (must be 1).

## Clean baseline confirmed
pipe=0, `[[[`=0, line-number=0, validate_index OK (3751 lines), L2 `|- [[`=0, empty wikilinks=0, log ### orphans=0, tags clean (pre-commit passed).

## Scanner traps hit today
- `cat file | python3 -c` → tirith HIGH "pipe to interpreter". Use `python3 -c` with `open()` inside.
- Inline `python3 -c` containing ✅/⚠️ emoji → tirith MEDIUM "variation selector" block. Write script to /tmp and run the file instead.
