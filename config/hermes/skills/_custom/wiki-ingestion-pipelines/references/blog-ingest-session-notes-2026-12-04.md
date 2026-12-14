# Blog-ingest agent session notes — 2026-12-04 (run 20261204T100002Z)

- 27 scanned / 20 deduped new; script saved 16, agent recovered 4/4 unsaved (no wiki Layer-2 edits at this stage — left to blog-triage).
- All 4 unsaved URLs (3x `openai.com/index|business/*` + 1 LWN) returned HTTP 200 with a browser UA this time — direct `curl -o` fetch worked; no RSS fallback needed. Note: `blog_ingest.py` uses `Mozilla/5.0 (compatible; HermesBot/1.0)` and gets 200 too, but readability apparently dropped these; recovery route was plain readability via a `/tmp/*.py` file (never `curl | python3` — tirith blocks pipes to interpreters, including `sed | python3`).
- LWN article pages render a tiny (~5KB) page whose full text is already complete for short briefs — readability collapsed it to 56 chars; regex-strip fallback recovered the full one-paragraph brief. Fine for short items; long LWN articles are paywalled separately.
- Checkpoint `latest.json` + archive updated in place with `recovered_by_agent: true` (20 saved / 0 unsaved). Scan report: `inbox/scan-reports/blog-ingest-2026-12-04.md`.
- Commit scoped to 4 raw files + scan report (tree had ~30 unrelated dirty skill files from concurrent jobs — explicit path add only).
