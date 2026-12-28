# Watchdog session 2026-11-13 — pipeline alert triage (stale x-accounts, newsletter 503 chain)

Two pipeline-alert classes the watchdog handled that the SKILL.md watchdog section didn't cover.

## Class 1: `x_accounts: stale(Nh)` — REAL, not false positive. The `*/2` schedule trap.

The existing `watchdog-session-2026-09-28.md` note says `stale(Nh)` with an every-2-days schedule is a false positive **if `last_status: ok`**. That rule is incomplete: it assumes the schedule actually fires every 2 days.

**This run it was REAL**: last successful scan 2026-11-11 22:30 UTC, ~43h stale at report time (context said 26h, it had grown). Two compounding causes:
1. The job's cron expr was `30 22 */2 * *` — `*/2` in the **day-of-month** field means "days 1,3,5,...,31", which SKIPS runs at each month boundary (31→1 transition can land on an even day). It does NOT mean "every 2 days".
2. The 2026-11-13 22:30 window was missed outright (scheduler/skip behavior).

**Triage procedure** (follow before touching anything):
1. `cat ~/.hermes/cron/data/x_accounts_scan_state.json` → `updated_at` is the ground-truth last success. Compare with `date -u`.
2. Read the job's schedule + state from `~/.hermes/cron/jobs.json`:
   ```bash
   python3 -c "
   import json; d=json.load(open('/opt/data/.hermes/cron/jobs.json'))
   jobs=d if isinstance(d,list) else d.get('jobs',[])
   for j in jobs:
       if 'x-accounts' in j.get('name',''): print(j['id'], j['schedule']['expr'], j.get('state'), j.get('last_status'))"
   ```
3. Verify the data source is healthy: `xurl /2/users/me` (quick auth probe; a 200 response = credential/API fine, so staleness is scheduling, not auth).
4. If genuinely missed: change schedule to daily `30 22 * * *` — this also **aligns with the staleness detector's every-2-days expectation**, eliminating future ambiguity. Day-of-month `*/N` expressions should be treated as a latent bug, not the intended cadence.

**Safe jobs.json edit recipe** (cron jobs live OUTSIDE git — backup first):
```bash
cp ~/.hermes/cron/jobs.json ~/.hermes/cron/jobs.json.bak-watchdog-$(date +%F)
python3 - <<'EOF'
import json, os
p = os.path.expanduser('~/.hermes/cron/jobs.json')
d = json.load(open(p))
jobs = d if isinstance(d, list) else d.get('jobs', [])
for j in jobs:
    if j['id'] == '<job-id>':
        j['schedule']['expr'] = '30 22 * * *'
        j['schedule']['display'] = '30 22 * * *'
json.dump(d, open(p,'w'), indent=2, ensure_ascii=False)
EOF
```
Verify by re-reading expr + `state: scheduled`. (`hermes cron list` may output nothing useful — jobs.json is the authoritative source.)

## Class 2: newsletter chain `ingest_ok_but_triage_failed` — HTTP 503, fallback not engaging

**Signature**: `RuntimeError: HTTP 503: Local LLM server is busy; Hermes should fall back to the external provider.` at the bottom of `~/.hermes/cron/output/<job-id>/<date>.md` (under `## Error`). Repeats daily while `last_status: error`.

**Triage path**:
1. `cat ~/.hermes/cron/data/newsletter/latest.json` — if `ok: true` with fresh `collected_at`, ingest is healthy; only downstream stages are down. The chain-break alert is then accurate.
2. Read the 2–4 newest outputs in `~/.hermes/cron/output/<triage-id>/` and `<wiki-ingest-id>/` — check whether the 503 is a one-off or consecutive-day failure (this run: 4 consecutive days, both `newsletter-triage` AND `newsletter-wiki-ingest`).
3. Check model config in jobs.json: both jobs had `model: null, provider: null` (inherit defaults) — which is why the promised external-provider fallback never engaged.

**Watchdog decision rule**: this is NEEDS-HUMAN, not auto-fix.
- Do NOT force-rerun the chain (the failure is provider infra; a rerun at the same time just 503s again).
- Do NOT auto-set `provider`/`model` on jobs — cron model config is a config-safety boundary (see `cron-job-management`).
- The checkpoint (`latest.json`) is NOT consumed until wiki-ingest succeeds → **no data loss**, backlog self-heals on recovery. Report the accumulated unprocessed `processed_count` so the human sees the backlog size.
- Suggest the human either fix local LLM health at the job's scheduled hour (10:30–10:55 UTC here) or set explicit external provider/model on the two jobs.

## Class 2b: newsletter chain `triage_ok_but_wiki_ingest_failed` — ONE-OFF 503 at the terminal wiki-ingest stage (report-only)

Session 2026-12-06. Distinct from Class 2 (`ingest_ok_but_triage_failed`, chronic 4-day 503) and from `watchdog-session-2026-12-02-newsletter-self-recovery-false-positive.md` (wiki-ingest self-recovered a crashed triage, `recovered_by` set). Here the **first two stages (ingest + triage) both ran ok today**, and only the terminal `newsletter-wiki-ingest` stage 503'd once.

**Distinguishing it (do these before deciding):**
1. Confirm the latest run is a real one-off, not chronic:
   ```bash
   for f in $(ls -t ~/.hermes/cron/output/<wiki-ingest-id>/*.md | head -4); do
     echo "=== $(basename $f) ==="; grep -A2 '## Error' "$f" | grep -iE 'error|503'; done
   ```
   If the prior 3 days succeeded and only today errored → one-off transient. (Class 2's "rerun just 503s again" caution is about *chronic* failure; a one-off clears itself next schedule regardless.)
2. Confirm it's NOT the 12-02 self-recovery FP: `triage_latest.json` (in `cron/data/newsletter/`, NOT `cron/data/newsletter-triage/`) should have `checkpoint_run_id` == today's run, `recovered_by` **absent**, `recommended_action`-tagged `decisions[]` populated. Fresh + no `recovered_by` = genuine one-off, not a recovery artifact.
3. **Prove no-data-loss before skipping the rerun** — the decisive check. `scripts/newsletter_triage_checkpoint.py` (the wiki-ingest pre-run script) re-emits `triage_latest.json` from the *latest* triage output file on EVERY run and has **no consumption/marker logic** — there is no "already processed" state, so an unprocessed checkpoint is re-fed to tomorrow's wiki-ingest automatically. Confirm:
   ```bash
   grep -niE 'process|consum|mark|state|done|run_id|skip' scripts/newsletter_triage_checkpoint.py
   ```
   If the only matches are JSON-parse plumbing (no marker write), the reprocess is guaranteed.

**Decision: report-only, 0 content fixes.** Do NOT force-rerun a one-off 503 at the terminal stage — it reprocesses tomorrow via the idempotent checkpoint, and a same-hour rerun risks the same 503. Do NOT auto-set model/provider (config-safety boundary). Report the unprocessed `takes` (titles + `candidate_wiki_path`) so the human sees what's pending. If it recurs next day → escalate to Class 2 chronic path.

## Class 2c: BLOG chain `ingest_ok_but_triage_failed` — one-off 503 + stale-unapplied triage → watchdog applies the takes itself

Session 2026-12-08. The blog analogue of Class 2/2b, with a twist that makes it **actionable rather than report-only**: `blog-triage` 503'd once, and downstream `blog-wiki-ingest` then died on `RuntimeError: Response truncated due to output length limit` while echoing the malformed upstream output (output files ~100KB, near-identical sizes two days running — fail-slow, not fail-fast).

**The decisive difference from newsletter Class 2b**: `triage_latest.json` was STALE (yesterday's run) with a fully-populated valid `decisions[]` (6 take / 3 reference / 10 skip) that the crashed wiki-ingest **never applied**. So there IS stranded work sitting in the checkpoint — the watchdog should apply it, not just report it. Note: blog's `triage_latest.json` lives in `cron/data/blog_ingest/` (SAME dir as the ingest checkpoints), unlike newsletter's split dirs.

**Procedure:**
1. Confirm one-off: read last 3–4 outputs in `cron/output/<triage-id>/` and `<wiki-ingest-id>/` (tail the `## Error` block); check `last_error` per job in jobs.json (triage = 503, wiki-ingest = truncation → this class).
2. Read `cron/data/blog_ingest/triage_latest.json`: compare `checkpoint_run_id` against `latest.json`'s `run_id`. Stale run_id + valid `decisions[]` = unapplied backlog.
3. **Per-take coverage check before applying** — siblings routinely grabbed the takes in the meantime (active-crawl/trending/dreaming). For each `take`: grep `wiki/entities/ wiki/concepts/` for the raw file's hash suffix (the `--<8hex>` in the raw filename — most reliable) AND the article title. Covered → skip. Not covered → apply watchdog-side: patch the target entity/concept page (dated Timeline row or dated `###` subsection + `Source: [[raw/...]]` line + frontmatter `sources:` append + `updated:` bump). This is within watchdog auto-fix scope (existing-page appends, <10 files, no new pages, no index change when pages already indexed).
4. Also commit any `??` untracked raws (newsletters / dreaming triage archives) the crashed runs left behind — scope-stage explicitly with `git add <paths>`, never `git add -A` (the tree usually has sibling dirty skill files).

**Title-collision trap hit this run**: two DIFFERENT "Born Against" essays (Fernando Borretti vs Michael Fogus) — a title grep matched the wrong page and nearly produced a false "already covered" verdict. Disambiguate by raw-file hash suffix or URL domain, not title alone; add a NOTE cross-link when titles collide.

**Class 2c variant (2026-12-28 re-run of this class)**: blog-wiki-ingest `last_error` was `RuntimeError: Response truncated due to output length limit` (NOT a 503) — likely the agent echoing a 42KB raw (anyscale end-to-end LLM workflows guide) into context. The APPLY decision path is identical (fresh triage_latest.json, no recovery markers, 0 coverage by hash-suffix grep → watchdog applies takes). Report-only for the failure mode itself: flag to the human that a max-raw-size guard / chunked ingest in the job prompt would prevent recurrence; do NOT edit job config watchdog-side.

**Transient grep false negatives**: immediately after `patch` succeeded, a follow-up `grep -c` on the same file returned 0 for the just-written string (a sibling subagent was writing the same file — the patch tool's `_warning` names it). Re-run the grep a few seconds later; if the content appears, the edit landed. Don't re-apply on the first zero — you'd duplicate.

**503 fallback still not engaging (re-confirmed)**: a second same-day 503 (newsletter-triage 10:10 + blog-triage 10:20) with the error text promising external-provider fallback that never fires. Two classes of evidence now; keep flagging to the human as NEEDS-HUMAN (provider health or explicit model/provider on the jobs) rather than fixing watchdog-side.

## Misc verified this run
- When `wiki_health` context is `null` and live grep confirms index clean (pipe/line-number/triple = 0, `validate_index.py` exit 0), there are no lint auto-fixes due — report and move on; don't invent work.
- The 2.5h-old weekly graph report (460 orphans tracking new pages 1:1, 0 actionable dups, 149 bare→namespaced links) needed no watchdog action — the weekly run already routed those to its own queue. Check the report's own "actions/routing" section before duplicating fixes.
- log.md prepend via `python3 - <<'EOF'` heredoc through terminal worked cleanly (execute_code blocked in cron mode; the heredoc has no backticks in content, so no bash substitution risk — keep backticks out of heredoc payloads or use write_file + python3 /tmp/script.py).
- 2026-12-06 watchdog spot-check of the weekly 🔴 "merge" rec `deliberate-coder` vs `deliberatecoder`: both rich (130/139 lines) with DIFFERENT titles ("Deliberate Coder" vs "Steve Shogren (Deliberate Software)") → merge needs human judgment, leave for review per 10+files/judgment-edit stop rule. Before acting on a weekly-report merge rec, `grep -iE 'title:|status:|redirect'` BOTH pages — rich+distinct-title = defer, not auto-merge.
