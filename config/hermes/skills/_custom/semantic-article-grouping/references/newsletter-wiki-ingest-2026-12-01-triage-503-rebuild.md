# Ingest rebuilds triage after upstream 503 crash (2026-12-01)

## When this applies (DISTINCT from pre-run-parse-false-alarm)

The pre-run script reports:
```
{"ok": false, "error": "failed to parse JSON response from newsletter-triage output",
 "output_path": ".../cron/output/<triage-job>/<ts>.md"}
```
There are TWO failure modes behind that message — **diagnose which one before acting**:

| Mode | triage output file content | triage_latest.json | Correct action |
|------|----------------------------|--------------------|----------------|
| **A. False alarm** (already documented) | valid triage decisions present | valid & current | use checkpoint `triage_latest.json` directly |
| **B. GENUINE crash** (this ref) | only echoed raw candidates, **no `recommended_action`**; tail shows `RuntimeError: HTTP 503: Local LLM server is busy; Hermes should fall back to the external provider.` | STALE — previous day's `checkpoint_run_id` (already applied) | **ingest must REBUILD the triage itself** |

Detection recipe (cron-safe, no pipes):
```
grep -c "recommended_action" <triage-output.md>   # ~0 (or only from echoed INPUT candidates) = crash
grep -c '"decisions"'        <triage-output.md>   # crash => only input-side hits, no scored decisions
python3 -c "import json;d=json.load(open(TRIAGE_LATEST));print(d['checkpoint_run_id'])"  # compare vs latest.json run_id
python3 -c "import json;d=json.load(open(CHECKPOINT_LATEST));print(d['run_id'],[m['subject'] for m in d['processed_messages']])"
```
If triage_latest run_id ≠ checkpoint run_id AND the triage output has no real decisions → Mode B.

## Mode C (added 2026-12-07): triage VALID but wiki-ingest ITSELF died on 503 — "dormant valid triage"

This is the most dangerous case because the checkpoint looks healthy and a same-day `wiki: newsletter triage report <run_id>` commit exists, so it FEELS already-handled — but the **takes were never applied**. The 503 killed `newsletter-wiki-ingest` (the downstream stage), not triage. The same-day watchdog often did **report-only** triage and never re-dispatched, so the valid triage sits unapplied.

**Diagnostic (decide which of the 3 modes):**
1. `triage_latest.json` is VALID and current (`checkpoint_run_id` matches `latest.json`, `recommended_action` present) → NOT Mode B.
2. There is a `wiki: newsletter triage report <run_id>` commit BUT **no `wiki: newsletter-wiki-ingest ... takes applied` commit** for that run_id → this is Mode C. Compare against healthy prior days which DO have a "Takes applied (N):" commit/log entry.
3. **Do NOT trust the triage-report commit as proof of application** — that commit may have committed only `raw/inbox/newsletter-ingest/<run_id>.json` or the triage JSON. Verify with `git log --oneline --all | grep -i newsletter-wiki-ingest` and grep log.md for a `newsletter-wiki-ingest ... run <id> ... takes applied` line.
4. Today's `latest.json` may have 0 candidates (today's batch never ingested). Then the **prior day's valid triage is the backlog to apply**, not today's empty batch.

**Action:** skip the rebuild entirely — proceed straight to enrichment from the valid `triage_latest.json`, but run the Post-Recovery Verification on EVERY take (the triage ran yesterday; other pipelines — blog-ingest, active-crawl, trending-topics — may have consumed the same events since). See the KPBS/NVIDIA example below.

**Concrete run (20261206T101026Z, applied 2026-12-07):** triage valid, 3 takes / 5 refs. The 12-06 10:53 wiki-ingest died on 503, watchdog report-only, never re-run. All 3 takes had genuine 0-hit gaps (Claude Meetings, AWS on-prem Claude in `entities/anthropic.md`; Google personal knowledge agent in `concepts/ai-agents.md`). The 5 references split 3-apply / 1-skip / 1-defer on re-verification:
- **Reference → skip (already captured):** the KPBS "Huang tells Congress" reference pointed at `events/nvidia-ceo-transition-2026.md`, whose "Closed-door congressional testimony (December 1–2, 2026)" section ALREADY covered the closed-door House committees, "broke no laws", and the public Senate Banking appearance in full — the newsletter added only a corroborating source. grep the target section body for the reference's SPECIFIC claim, not just the section heading/date.
- **Reference → deferred:** a 0-hit topic (CellGemma) carried only a one-line intro in the newsletter with no primary fetched → log as a durable active-crawl lead, do NOT force a take with thin body.
- Body fetch: substack custom-domain curl (`aibyaakash.com`, `seroundtable.com`) + `<article>`/`<p>` extraction; a stale/malformed TechCrunch URL 404'd ("lost this page") — the newsletter's own summary line was sufficient corroboration for an EXISTING-page enrichment (no need to block on the dead secondary URL).

## Rebuild workflow (ingest-side triage)

1. **Read checkpoint `latest.json`** → `processed_messages[]` (subject + raw_path per newsletter).
2. Check `wiki/log.md` for SAME-DAY processing of each subject (other pipelines may have grabbed it). Also confirm yesterday's batch is the stale triage — do not re-apply it. **Grep log.md for `deferred` while you're there: a prior run's "Reference → deferred" lead is a PENDING decision — if today's body fetch recovers the missing numbers, upgrade it (route to the right host page; see `wiki-ingestion-pipelines/references/newsletter-wiki-ingest-2026-12-08-mode-b-rebuild-and-deferred-lead-upgrade.md` §1-2 — no host concept page ⇒ author-entity subsection, keep the active-crawl lead alive).**
3. **Check inbox pre-triage summary** `~/wiki/raw/inbox/newsletter-ingest/` (sorted by mtime). May be absent for today → degraded path.
4. Raw newsletter files contain ONLY tracking/redirect URLs — resolve bodies:
   - **Substack**: custom-domain curl (`importai.substack.com`, `newsletter.semianalysis.com`,
     `www.lennysnewsletter.com`, `www.hugobowne.com`) + `<article>`/`<p>` extraction via a
     `write_file`→`terminal python3` script. If custom domain 404s (e.g. `natolambert.com`, `hugobowne.com`),
     fall back to `open.substack.com/pub/<handle>/p/<slug>` (the `robotic` handle served Interconnects' post).
   - **beehiiv**: sample link1 → if `<title>` = `Just a moment...` → Cloudflare → per-link kill switch
     (try 2-3 more; all challenged ⇒ topic-level assessment). No inbox summary ⇒ degraded skip via
     subject-line cross-reference against existing wiki pages (do NOT force a take).
5. Apply BODY-READING MANDATE (≥50 lines) before each decision.
6. Build triage JSON (takes first), save to `triage_latest.json`, run `archive_triage.py newsletter --keep-reference`, THEN execute enrichment (this is the ingest, not just triage).

## Enrichment gotchas hit this run

- **execute_code is BLOCKED in cron mode** even for simple `from hermes_tools import patch` loops
  ("runs arbitrary local Python ... cron jobs run without a user present to approve"). Do per-file `patch`
  tool calls (batch independent ones in ONE message block) — do not reach for execute_code.
- **New concept page wikilinks**: verify each target with `find concepts entities -iname` BEFORE commit.
  Two dangling links here (`ai-robotics-foundation-models`, `self-driving-labs`) → redirected to existing
  `concepts/robotics`, `concepts/autoscientist`. Hooks don't always catch these.
- **index.md**: insert alphabetically in the Concepts section (grep neighbors), bump the
  `## Concepts (NNNN pages)` count in the same commit.
- **log.md prepend**: anchor on `_Log of all wiki changes` line, NOT `# ` (no H1 title line).
- **Sibling parallel-pipeline files** (Dec-1 blog-ingest raws, warp/minimaxir entity edits) were already
  staged when I `git add wiki/`. Per skill guidance I committed them in with mine (leave in place) rather
  than risk stripping the parallel pipeline's work.
- **`git pull --rebase` failed** on unrelated unstaged sibling changes, but `git push` after a clean commit
  still succeeded (fast-forward). Don't treat the pull error as a push blocker — check `git push` output.

## Why this is the right home

`newsletter-wiki-ingest` consumes this triage JSON; when it's absent/corrupt the ingest is the only stage
that can rebuild it. The semantic-article-grouping skill owns the triage schema, body-fetch recipes, and
decision matrix the rebuild depends on — so the "ingest rebuilds a missing triage" procedure belongs here
as a dated reference, complementing the existing `ingest-pre-run-parse-false-alarm.md` (Mode A).
