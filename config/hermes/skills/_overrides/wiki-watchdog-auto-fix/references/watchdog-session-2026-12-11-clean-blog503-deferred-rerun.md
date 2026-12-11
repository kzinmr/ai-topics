# Watchdog session 2026-12-11 — clean run, blog 503 chain, cron-run deferral

## 1. Alert: `blog chain broken: ingest_ok_but_triage_failed` — real failure, transient class

- blog-triage `58c2f4a7e1bd` 10:20 UTC: `RuntimeError: HTTP 503: Local LLM server is busy` from
  `hermes-llm-serial-gate:8080` — **fallback provider hit the SAME 503** (both primary and
  fallback route through the serial gate; fallback is useless when the gate itself is busy).
  Confirmed in errors.log: provider=custom fail ×3, then provider=hermes-llm-serial-gate
  (Qwen3.8-Flash-Next) fail ×3.
- Cascade: blog-wiki-ingest `9a7d1e3c4b20` pre-run (blog_triage_checkpoint.py) correctly reported
  `ok:false, failed to parse JSON` (the 10-27 triage output has NO `## Response` section —
  extract_response_text returns "") — so this was NOT the parse-false-alarm class. Ingest then
  died with `Response truncated due to output length limit` while improvising around it.
- Class-2c APPLY-takes check: yesterday's triage_latest was 20261210T100009Z (consumed);
  today's 23 saved raws unprocessed, but tomorrow's scheduled triage will triage the SAME
  `blog_ingest/latest.json` (run_id persists until next ingest @10:00) → no permanent loss.

## 2. NEW: `hermes cron run` can silently NOT dispatch

`hermes cron run 58c2f4a7e1bd` returned "Triggered job … will run on the next scheduler tick"
and updated Next run to 17:37:45 — but 8+ minutes later no output file existed and agent.log had
no `cron_58c2f4a7e1bd_20261211_17` session. Scheduler was saturated with the 17:35 watchdog,
17:50 wiki-health-fix, 18:00-18:20 dreaming chain. **Lesson: after a cron-triggered rerun, verify
dispatch by checking `ls -t cron/output/<job>/` mtime, not just the CLI "Triggered" message.
During the 17:30-18:30 UTC window, prefer deferring to the job's normal schedule over reruns** —
the rerun likely won't dispatch, and even if it does it competes with nightly jobs for the
serial LLM gate (which is exactly what caused the 503).

## 3. Clean-run baseline (all zeros, no auto-fix)

index.md pipe/line-number/triple-bracket/double-pipe = 0; L2 `|- [[` entities+concepts = 0;
`validate_index.py` exit 0 (3,678 lines); `# Wiki Log` count = 1. Log prepend buried header at
line 9 → fixed with
`python3 config/hermes/skills/_overrides/wiki-graph-health/scripts/fix_log_header_burial.py`
("404 entries preserved, 0 pipe corruption") — run LAST, after your own prepend.
Commit `62677b409` (log.md only).

## 4. llm-wiki collision: recurrence, now with full job inventory

11 active cron jobs list `llm-wiki` in skills and log `Ambiguous skill name 'llm-wiki'` every
run: active-crawl, ai-topics-slack-hot-posts, blog-wiki-ingest, dreaming-wiki-ingest,
jp-to-en-translation, newsletter-wiki-ingest, tag-audit-weekly, trending-topics,
wiki-graph-analysis, wiki-health-fix, wiki-watchdog-fix. Enumerate with:
`hermes cron list | grep -B6 "llm-wiki" | grep "Name:" | sort -u`.
Verified per 2026-11-26 ref: both copies frontmatter-identical, override 35 KB (SCHEMA/taxonomy
content intact), upstream 20 KB, neither contains literal "TAG GATE" (grep the 2026-11-10 ref's
claim — it's stale; match SCHEMA/taxonomy instead). TAG GATE rule actually lives in
`_custom/wiki-ingestion-pipelines` (category: wiki, no collision). Still NEEDS-HUMAN.

## 5. Other observations

- Slack platform: `auth.test → account_inactive` reconnect loop every ~5 min in errors.log.
  Legacy; hot-posts deliver via Discord. Harmless but noisy — candidate for disabling the Slack
  platform in config (NEEDS-HUMAN).
- `git status`: ~100 dirty files under config/hermes/skills/_custom + _overrides persist across
  days (other jobs' skill updates). Watchdog scope-stages only wiki/ and never `git add -A`.
- pipeline_watchdog job `696ec6b0ecc7` writes reports to cron/output only (no data dir).
