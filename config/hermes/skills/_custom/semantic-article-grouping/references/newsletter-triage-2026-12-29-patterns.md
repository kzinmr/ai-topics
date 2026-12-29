# Newsletter triage 503-rebuild: dual-newsletter variant (validated 2026-12-29)

Same crash signature as `newsletter-wiki-ingest-2026-12-10-triage-503-rebuild.md` (prompt echo ending `RuntimeError: HTTP 503: Local LLM server is busy`, stale `triage_latest.json` run_id 20261227 vs checkpoint 20261229). New findings this run:

## IMAP re-fetch of the 403'd beehiiv email is usually NOT viable
- The reference in `newsletter-triage-2026-11-29-patterns.md` (read-only IMAP re-fetch) assumes the message is still reachable. Observed: Message-ID absent from INBOX (10 stale messages), `Processed` empty, `lucy-newsletters` (10 msgs) no match; the two Dec-28 messages had been moved/deleted by the ingest run itself before crashing at the LLM stage. A folder scan over all Gmail-labelled + lucy-*/nana-* folders TIMED OUT at 300s — do not attempt full-folder scans; check only INBOX + Processed + the lucy-newsletters/lucy-processed pair, then give up and go subject-level.
- `imaplib.IMAP4_SSL` + `BODY.PEEK[]` scripts via write_file→terminal work fine and do not mutate flags — safe to use for body recovery when the message IS still in INBOX (e.g., recovering a Substack email whose raw digest lost all links).

## Beehiiv v2/c/ 403 batch decision held
L1-L3 sampled, all 403 no redirect chain → batch decision, no retries (skill's "test ONE link" rule extended to 3 as confirmation).

## Lenny's How I AI = weekly TWO-episode roundup → potentially TWO takes from one email
Extraction: `open.substack.com/pub/lenny/p/{slug}` → 200 redirect stub reveals canonical `www.lennysnewsletter.com` → curl + `<article>/<p>` gives the FULL body (219KB) including per-episode key-takeaway bullets and chatprd.ai source links. The newsletter body itself is the transcript-quality content — no need to fetch chatprd.ai. Grade each episode independently: Dec 29 batch yielded 2 takes (Jacob Andreou/Microsoft Copilot EVP → `entities/jacob-andreou.md`; Loom 3-person Codex+Cursor Mac rebuild → `entities/loom.md`). Past How I AI episodes were skipped as "workflow podcast below threshold" — the threshold test is concreteness of claims (named people, numbers, workflows), not the podcast format.

## Tag gotchas (SCHEMA.md)
- `copilot` is NOT a tag → use `github-copilot`. `person` is a TYPE not a tag → use `entity`. `loom` as company tag → use `company` (+`atlassian` since acquired; `screen-recording` exists under Products).

## Dedup notes
- Same-day hot-post commits (`hot-post: ...` touching only `inbox/trending-reports/`) are NOT page coverage even when the subject matches a live news cluster — verify with `git show --stat`.
- `wiki/concepts/claude-desktop-telemetry-module.md` (HN-sourced) covered the same Claude spyware story the beehiiv newsletter covered — subject-level skip correct when 403 blocks the body; grep `-il "spyware" wiki/entities wiki/concepts wiki/events` finds the covering page fast.
