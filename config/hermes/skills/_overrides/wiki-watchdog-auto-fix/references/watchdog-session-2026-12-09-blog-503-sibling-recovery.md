# Watchdog 2026-12-09 — blog-chain 503 recovered-by-siblings; report-only (0 wiki content changes)

Session: wiki-watchdog-fix, 2026-12-09 17:35 UTC. Clean structural run; only change = log entry (+ H1 de-burial). Commit `ea83ccdeb`.

## Pre-run alerts (pipeline-watchdog 12:00 UTC, age 5.6h)

Full alert body (job 696ec6b0ecc7, `cron/output/696ec6b0ecc7/2026-12-09_12-00-32.md`):
`blog` chain broken `ingest_ok_but_triage_failed`; `active_crawl` error; `skeleton_enrich` error; `wiki_health` disabled.

## Triage — ALL closed, no action (one-off local-LLM 503, same class as 2026-12-08 newsletter 503)

Read each job's `## Error` tail:

1. **blog chain** — blog-triage `58c2f4a7e1bd` + blog-wiki-ingest `9a7d1e3c4b20` both died on `RuntimeError: HTTP 503: Local LLM server is busy`. blog-ingest `1bf4c6492c1e` SUCCEEDED (run 20261209T100033Z, 20 scanned / 27 saved, ok=True). **Work landed via sibling jobs** (NOT a blog-wiki-ingest rerun): 58 raws hit disk today; trending-topics `3ccb58a6a` minted nano-banana-3 / copilot-fusion / knuth-and-claude / open-weights-local-llm (+6 appends); daily-RSS-scan `dc43ae41d` recovered 4 unsaved + 7 supplemental. Cohere Transcribe 2 already on entities/simon-willison. Residuals dbshare.town / datasette 1.0a48 / datasette JSON-API / Earshot = low-priority Willison dev-tooling notes → deferred to next scheduled blog-wiki-ingest. **Rule confirmed**: one-off terminal 503 = report-only; do NOT force-rerun the 503'd downstream job while siblings already covered the day.
2. **active-crawl** `14599191cbf6` — `0 11 * * *` daily, same 503, 1.0h ago (last run 11:01). First consecutive failure → report-only, self-heals tomorrow.
3. **skeleton-enrich-daily** `503ccbb7530e` — `19:00 UTC` daily, last errored 2026-12-08 "Response truncated due to output length limit"; 16.9h stale = today's 19:00 run simply not yet due at 17:35. Report-only.
4. **wiki_health disabled** — expected (unified into wiki-health-fix job, see main skill).

## Wiki structural health (live grep, not report claims)

index.md: 0 pipe / 0 triple-bracket / 0 line-number corruption; `validate_index.py` clean (3665 lines). entities 984 / concepts 1866.

## 2026-12-04 weekly graph report (122h old) — deferred to human

All top-3 actions are >10-file judgment work, OUT of watchdog auto-fix scope:
(1) path-normalization pass ~600 refs across 3 link-forms (`entities/_index` 415, `concepts/context-engineering` hub-is-/index 141, `concepts/local-llm/_index` 46);
(2) merge 6 same-namespace forks (deliberate-coder/deliberatecoder etc.);
(3) link 485 content-rich orphans via hub `_index` pages + create high-demand hubs (ai-governance, evaluation/index, agent-architecture, ai-coding, inference-optimization).

## Header-burial recurrence (log.md prepend)

Prepending the watchdog entry via write_file→python3 (correct cron recipe) re-buried the `# Wiki Log` H1 to line 67 (prepended content above it). Fix sequence: strip buried H1 with patch (old_string = the sibling's last entry line + `# Wiki Log` + blank + tagline; new_string = same WITHOUT H1), then re-emit `# Wiki Log\n\n` at file top via python3 prepend. Verify `grep -c '^# Wiki Log'` == 1 and `head -1` is the H1. This is the documented 2026-11-14/12-06 "fixer LAST after your own prepend" sequencing — the H1 de-burial must run AFTER your prepend, as done here.
