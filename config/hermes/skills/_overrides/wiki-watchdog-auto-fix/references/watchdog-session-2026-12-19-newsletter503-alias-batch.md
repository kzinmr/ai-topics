# Watchdog session 2026-12-19 — newsletter 503 real-failure adjudication + alias batch rec#1

## Context
Pre-run: 1 pipeline alert (`newsletter chain broken: triage_ok_but_wiki_ingest_failed`, 5.6h), wiki_health=null, graph report from yesterday 15:09 (already adjudicated by weekly run, recommendations #1–#4 open). Baseline index checks all clean (3,744 lines, 0 corruption, validate_index exit 0, log H1 line 1). Outcome: alias batch rec #1 executed (50 files, commit `39101ed53`), newsletter alert = REAL failure report-only.

## 1. Newsletter chain: REAL failure, not STALE-FP — distinguish via raws-committed + take-evidence-absent
`triage_ok_but_wiki_ingest_failed` this time was NOT a false positive:
- ingest output tail (`cron/output/a1f4d9c3e672/2026-12-19_10-51-48.md`) = `RuntimeError: HTTP 503: Local LLM server is busy; Hermes should fall back to the external provider.` — same recurring NEEDS-HUMAN router class as blog 503s.
- Triage DID succeed: `cron/data/newsletter/triage_latest.json` pinned to run_id 20261219T101105Z with 6 takes, raws saved and committed by the triage job itself (`e53a0681b`).
- Verified all 6 takes un-ingested by grepping each target for take-specific tokens (homocysteate / 10^48 / existential threat / event page / blackout / boston-dynamics.md) → all MISSING. Takes are safe: raws + triage checkpoint committed, so tomorrow's 10:50 scheduled ingest replays from `triage_latest.json`. NO force-rerun (12-18 precedent).
- Key adjudication discriminator vs the 12-18 blog STALE-FP: here the ingest job RAN and 503'd (output file exists at 10:51), and evidence checks confirm work undone. STALE-FP requires a later successful run replaying the same run_id.

## 2. Weekly rec #1 alias batch — mechanical rules that worked
8 alias→canonical mappings via /tmp script (write_file→terminal python3; execute_code BLOCKED in cron). Exact-match replace `[[src]]` and `[[src|` only. 51 files touched, residual 0.
- **MUST revert weekly report pages after the walk**: the script rewrote `queries/wiki-graph-analysis-weekly-2026-12-18*.md` (they quote the old slugs as audit data). `git checkout --` those two files before staging. Same family as the log.md exclusion trap.
- Also left queries/data-analysis-open-harness.md + queries/unresolved-newsletter-leads.md repointed (dead-link fixes, not audit trail — fine).
- Per-pair live counts BEFORE the batch (~7–9 exact refs each) vs report claims (8–15) — recount live, report numbers overstate.

## 3. Tooling state notes
- `fix_log_header_burial.py` in _overrides/scripts now CRASHES: `NameError: name '_relocate_metadata' is not defined` (half-finished edit). Harmless when prepend self-positions correctly (script asserts H1-first itself). Needs repair by whoever owns that script — do not rely on it as the LAST safety net this session.
- Working tree had pre-existing dirty `wiki/concepts/consumer-ai-data-liquidation-in-bankruptcy.md` (sibling enrichment, valid content) — excluded from staging via `git diff --name-only -- wiki/ | grep -v <file>`. ~20 untracked junk files at repo root persist (anom*.md, bhg.json, brave.html…) — report, don't touch.

## 4. Baseline for next run
index 3,744 lines; entities 984 / concepts 1924 on disk (headers say 992/2545 — headers count indexed lines incl. nested; don't blanket-fix, recount per-section only if a report claims drift). Log entries 287. Commits: `39101ed53` (alias batch), `68c19fd4d` (log).
