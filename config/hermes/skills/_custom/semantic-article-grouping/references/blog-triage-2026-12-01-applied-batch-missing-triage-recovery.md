# Blog-triage duplicate-invocation recovery — batch already ingested, triage JSON missing (Dec 2026)

## Situation
Blog-triage cron ran for run_id `20261201T100027Z`. Before triage executed, the
**same run_id had already been consumed by blog-wiki-ingest** (log.md entry
`## [2026-12-01 10:00 UTC] blog-wiki-ingest | run 20261201T100027Z — 6 takes...`,
git commit `915ce6343` at 10:14 UTC touching all take pages). The prior run saved
`raw/articles/` + applied takes, but `triage_latest.json` was stale (yesterday's
run) and the archive file `2026-12-01_20261201T100027Z.json` did NOT exist —
skip/reference items had never been archived.

This is a **third recovery variant**, distinct from the two in SKILL.md:
1. Same-day same-batch triage already complete → use existing triage JSON (`blog-triage-duplicate-invocation-recovery.md`).
2. Full-batch dup invocation → covered.
3. **NEW: batch fully applied by ingest, but triage JSON lost/stale AND skips never archived** → reconstruct the decisions array yourself and archive.

## Recovery recipe (validated 2026-12-01)
1. **Detect saturation first** (cheap and conclusive):
   - `grep "$(date +%F)" wiki/log.md | head -30` — look for a `blog-wiki-ingest | run <today's run_id>` line. A same-run_id ingest entry is a stronger signal than keyword greps.
   - `git log --oneline -5` — a `wiki: blog-wiki-ingest <date> (...)` commit whose message enumerates the exact take titles confirms application.
   - `git show --stat <that commit>` — every non-skip `candidate_wiki_path` should appear in the diff.
   - Check `ls -t wiki/raw/archived/triage/blog/ | head -3` for a `{date}_{run_id}.json` file. **In this session it was absent even though takes were applied** — archive completeness must be checked independently of application.
2. **Read every candidate body anyway** (BODY-READING MANDATE still applies): the reconstruction needs real `body_excerpt`s, and you must confirm the log's claims match article content. Batch `read_file` calls in parallel.
3. **Reconstruct the triage JSON** in the standard shape (takes first, then skips; `body_excerpt` + `reason_ja` on every item). In `reason_ja` for takes, explicitly state "already applied today by blog-wiki-ingest run X, commit Y" so the downstream ingest downgrades to verify-only instead of re-editing pages.
4. **Save to `triage_latest.json`** (write_file → /tmp + terminal, cron-mode CJK rules; gate with `ast.parse`).
5. **Run `archive_triage.py blog --keep-reference`** — it wrote the missing 13-item archive file; a second invocation correctly reported "All items already archived (dedup)". Commit archive files with targeted `git add` (archive_index.json lives under `wiki/raw/archived/triage/`).
6. Report as a confirmation triage, not a fresh analysis.

## Key takeaways
- **log.md ingest claim + git commit are the authoritative dedup signal for blog triage**, stronger than triage JSON timestamps — the ingest may run BEFORE triage persists its checkpoint (`latest.json` is rewritten by blog_ingest at 10:00, while `triage_latest.json` is only written by the triage agent).
- **Triage JSON surviving ≠ skips archived.** `archive_triage.py` is idempotent (URL-dedup via archive_index.json), so it is always safe to re-run on a reconstructed JSON — do it even when you believe the prior run archived everything.
- **`archive_index.json` structure gotcha**: it is a dict `{version, archives: [...]}` and the `archives` list can be nearly empty (one entry) even while `archive_triage.py` reports `total_archive_urls: 3522` — do not verify per-URL coverage by parsing archive_index.json; check the dated per-run archive FILE under `wiki/raw/archived/triage/blog/` instead.
- Downstream-side reminder (already partly in Post-Recovery Verification): when ingest sees a triage file whose takes it applied hours earlier, verify each page's BODY content before touching it.

## Scheduling note
This variant arises when blog-ingest's pre-run script and a stale/duplicate blog-wiki-ingest invocation collide in the same 10:00 UTC window. If it recurs, consider making blog-triage's FIRST step a `git log` check for a same-run_id ingest commit (currently it greps log.md for keywords).
