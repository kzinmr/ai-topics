# Newsletter wiki-ingest recovery after newsletter-triage HTTP 503 crash (validated 2026-12-10)

## Detection (crash vs false alarm)
Pre-run script reports ok:false with "failed to parse JSON response from newsletter-triage output". Read the output file at HERMES_HOME/cron/output/<job-id>/<timestamp>.md:
- If it is a PROMPT ECHO (starts "# Cron Job: newsletter-triage (FAILED)", ends with an Error block like RuntimeError: HTTP 503: Local LLM server is busy), and grep for recommended_action finds only schema-template hits, the triage agent never produced output.
- Confirm triage_latest.json is STALE: its checkpoint_run_id differs from the current checkpoint run_id. (If they match, it is the prompt-echo-padded false alarm — read the checkpoint and proceed, never rebuild.)
- The checkpoint itself is fine: cron/data/newsletter/latest.json has ok:true with a processed_messages list (each item: message_id, subject, source_label uid=NNN, raw_path, articles[] with Link URLs). NOTE: in this pipeline shape the checkpoint dict has NO "candidates" key — the list is "processed_messages".

## Rebuild procedure (ingest performs the triage itself)
1. Cross-pipeline dedup FIRST: same-day wiki/log.md entries, yesterday's triage_latest.json decisions, blog-triage JSON timestamp.
2. Beehiiv batch decision: test ONE link.mail.beehiiv.com/v2/c/... link via curl (-o /dev/null -w "%{http_code} %{url_effective}"). 403 with no redirect chain = all links share the expired-token window; do NOT retry, drop to subject-line assessment. 200 = resolve normally.
3. Substack posts: probe open.substack.com/pub/{pub}/p/{slug} — 200 with ?triedRedirect=true reveals the canonical custom domain (validated: hugobowne.substack.com, newsletter.semianalysis.com, irrationalanalysis.substack.com). Fetch the canonical domain with curl + Chrome UA.
4. Body extraction: article tag, then ordered h2/h3/p regex, strip tags, drop fragments under 30-40 chars. SemiAnalysis 273-para / 142KB full body captured this way despite paywall reputation.
5. If a take body is worth keeping, SAVE it as a proper raw article in wiki/raw/articles/ with frontmatter (title/date/source/url/tags:[newsletter,raw]) — the raw/newsletters/ digest only holds tracking URLs.
6. Build triage JSON via write_file (never heredoc for CJK), verify via hardcoded-path python3 -c, save to cron/data/newsletter/triage_latest.json, run archive_triage.py newsletter --keep-reference, apply takes, update index.md (+section page count) and log.md, commit+push.

## Pitfalls hit this run
- "cat file | python3 -m json.tool" blocked by tirith:pipe_to_interpreter — use python3 -c with json.load(open(path)) directly.
- The skill's prior pointer references/newsletter-wiki-ingest-2026-12-01-triage-503-rebuild.md was DEAD (file absent) — this file replaces it.
- git pull --rebase fails when a sibling job left unstaged changes (skills files); if git push already succeeded, skip the pull — verify with git log --oneline -2.
- archive_triage.py re-invocation prints "message": "All items already archived (dedup)", "archived": 0 — the dedup-variant success path, not a failure.
