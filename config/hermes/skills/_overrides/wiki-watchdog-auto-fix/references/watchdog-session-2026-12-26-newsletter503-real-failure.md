# Watchdog 2026-12-26 — newsletter chain alert = GENUINE 503 failure (NOT self-recovery FP)

Session: wiki-watchdog-fix, 2026-12-26 17:40 UTC. 1 log.md commit (`2bcffd0a9`), 0 wiki content changes.

## Alert triaged: `newsletter chain broken: ingest_ok_but_triage_failed` — REAL failure

Pre-run report `2026-12-26_12-00-10.md` (age 5.6h). This looked like the recurring self-recovery FP (refs `watchdog-session-2026-12-05-both-chains-self-recovery-fp.md`, 12-02) but was NOT. Discrimination recipe:

1. `newsletter-triage` job `last_status=error`, `newsletter-wiki-ingest` `last_status=error`, error = `RuntimeError: HTTP 503: Local LLM server is busy`.
2. **Self-recovery test**: in the FP cases, `newsletter-wiki-ingest` crashes but later REBUILDS `triage_latest.json` with a `rebuilt_by`/`recovered_by` key and writes an ingest commit. HERE: triage output `wiki/raw/inbox/newsletter-ingest/<run_id>-triage.json` mtime == the triage run (10:14), NOT rewritten by ingest; NO ingest commit today (`git log --since=today | grep newsletter-wiki-ingest` empty); no recovered_by/rebuilt_by key anywhere.
3. `git log` for the run's ingest commit is the authoritative "did work land" check. Absent ⇒ work did NOT land ⇒ genuine failure, NOT an FP.

**Decision: NO force-rerun.** The job's daily window is 10:50 UTC; it was 17:40 (6.8h past). Local LLM was busy (same 503 likely recurs), and the tree had 3 dirty entity files from an active sibling writer — a concurrent ingest commit is unsafe that late. Correct action = let the next 10:50 UTC scheduled run retry, OR manual `hermes cron run newsletter-wiki-ingest` when the local LLM is free. Logged a watchdog entry so the alert is NOT dismissed as a stale FP tomorrow.

**KEY RULE (generalizes the 12-05 rule of thumb):** a chain alert is a self-recovery FP **only if** the ingest checkpoint carries `rebuilt_by`/`recovered_by` AND a matching ingest commit exists in `git log`. If BOTH are absent, it is a genuine unlanded-work failure — flag it, don't report-only. The 503-cause alone is NOT sufficient to call it transient.

## triage output location (corrected)
The newsletter triage decision JSON lives at `wiki/raw/inbox/newsletter-ingest/<run_id>-triage.json` (committed to the repo), NOT `~/.hermes/cron/data/newsletter-triage/latest.json` (that file is a stale May-11 artifact, ignored). The ingest *input* checkpoint is `~/.hermes/cron/data/newsletter/latest.json` (`run_id` = `20261226T101058Z` today, matches the triage run_id — confirms ingest consumed it but crashed mid-work).

## Wiki health (all clean, verified live)
- index.md: 0 pipe / 0 line-number / 0 triple-bracket corruption.
- Weekly graph report 2026-12-25 adjudicated clean (0 genuine orphans, 0 dup forks, 0 tag violations). Its HIGH items (link-form normalization ~600 refs, 6 same-namespace forks, 485 orphan hub-linking) are >10-file judgment work → out of watchdog auto-fix scope.
- log.md header intact (1x `# Wiki Log` line 1) before prepend; prepend via write_file→python3, insert after H1 + leading blank lines.

## Note
`wiki_health` was null in pre-run context (script returned no JSON) — used independent grep checks instead, consistent with `wiki_health.py --json` blind spots.
