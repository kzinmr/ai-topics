# Watchdog session 2026-12-22 — blog 503 recovery + header re-burial

## Alert
`pipeline-watchdog` (12:00 UTC, report 696ec6b0ecc7/2026-12-22_12-00-12.md):
- `blog chain broken: triage_ok_but_wiki_ingest_failed` — REAL this time (not the 12-02 self-recovery FP: no blog-wiki-ingest success output existed today).
- `JOB wiki_health: disabled` — expected (unified pipeline; wiki-health + wiki-health-plan paused by design). Report-only.
- `JOB active_crawl: error_status(error)` but last run 0.9h ago — transient/self-recovering. Report-only, no action.

## Root cause
`blog-wiki-ingest` (9a7d1e3c4b20) run 2026-12-22 10:40 UTC: `RuntimeError: HTTP 503: Local LLM server is busy` — one-off terminal 503 → watchdog APPLY path (Class per 11-13 reference). Triage checkpoint (`blog_ingest/triage_latest.json`, run 20261222T100053Z) had 20 decisions, `recommended_action` field (NOT `action`/`verdict` — Counter on those returns all '?').

## Applied (commit d438eb6cd)
1. **Claude 5.6 take** — already done by newsletter-wiki-ingest (72a95141c) → verified, skipped.
2. **Together×SkyPilot take** — new section in `entities/together-ai.md` (one-command kubeconfig hookup, network_tier:best, preemptible 50% discount, BYOC pooling) + backlink in `entities/skypilot.md` Related. Raw: `together.ai--blog-skypilot-gpu-clusters--9eca01a1.md`.
3. **Artificial Analysis quote take** — new "Independent benchmark" section in `concepts/claude/opus-5-6.md` (AA Index 65 #1, +3 vs Fable 5.2, +10 vs Opus 5.5, <½ Cost per Task; low-effort 59 > Opus 5.5 max 55) + raw added to sources.

## Live checks (all clean, no action)
- index.md: pipe/double-pipe/triple-bracket/quad-bracket/line-number = 0; `validate_index.py` exit 0 (3770 lines).
- Tags: only existing SCHEMA tags used; pre-commit tag validator passed 4 files.
- Graph issues: none touched — 2026-12-18 weekly adjudicated 0 genuine orphans/dupes; 98h age is normal weekly cadence (Fridays), NOT staleness.
- wiki_health: null in context = wiki-health job disabled; independently grepped instead.

## Pitfalls / notes
- `# Wiki Log` H1 was ALREADY buried at line 17 before my prepend (trending-topics re-buried it). Ran `fix_log_header_burial.py` LAST after my own prepend → restored, 308 entries, 1 header. Confirms the "fixer LAST" rule.
- Triage decisions use key `recommended_action`; older reference snippets checking `action`/`verdict` silently yield nothing — always dump `decisions[0]` first.
- `triage_latest.json` lives in `blog_ingest/` dir (no separate blog_triage checkpoint dir).
- Untracked junk in repo root (`README_mn.md`, `anom.md`, `anomco.json`, `brave.html`, …) from other jobs — NOT staged; scope-staging (`git add <explicit files>`) kept them out.
