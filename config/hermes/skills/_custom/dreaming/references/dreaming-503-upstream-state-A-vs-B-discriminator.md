# 503 upstream render-fail vs saved-triage: distinguishing signature (validated 2026-12-14)

## The decision that tripped the run, and how to make it fast

When the dreaming-group fails with `ok:false` and an `output_path`, TWO different upstream states look identical at the cron wrapper level but demand OPPOSITE next actions:

| State | triage_latest.json | Output file content | Correct action |
|-------|--------------------|---------------------|----------------|
| **A. Grouped, render-failed** (Pitfall #12) | FRESH (today, post-grouping) with a valid `decisions[]` | Large; **HAS `## Theme Clusters`** headings with representative articles / Actions / Already-Covered tables | Read triage JSON directly — **no re-triage**. Mine output tail only if JSON absent. |
| **B. 503 never-grouped** (this run) | STALE (yesterday, already consumed by prior wiki-ingest) | Prompt-echo + checkpoint dump; **NO `## Theme Clusters`**, tail is the injected checkpoint JSON | Build your OWN triage over the absence list (Pattern E). |

**One-command discriminator** (do this before deciding anything):
```bash
# 1. Is there a fresh triage with decisions?
python3 -c "import json,os; p='/opt/data/.hermes/cron/data/dreaming/triage_latest.json'; import datetime; print('mtime', datetime.date.fromtimestamp(os.path.getmtime(p))); d=json.load(open(p)); print('decisions', len(d.get('decisions',[])), 'run_id', d.get('checkpoint_run_id'))"
# 2. Did grouping actually run? grep for the cluster heading
grep -c '^## Theme Clusters' /opt/data/.hermes/cron/output/<job>/<file>.md
```
- Fresh-today triage + `decisions>0` → **State A**, consume it, skip re-triage.
- Stale triage (yesterday) + `grep -c '^## Theme Clusters'` returns **0** → **State B**, the 503 killed grouping; there are NO decisions to mine. Do NOT trust the stale triage (it's the prior cycle's consumed pool).

## Why the stale triage is a trap in State B
Pitfall #14 tells you to check whether the prior triage was consumed via `grep "dreaming.*wiki-ingest" wiki/log.md`. On 2026-12-14 the prior (12-13) triage HAD a same-lineage consumption entry, so it was safely overwritable — but its decisions described the *12-13 article pool*, not today's 46-article checkpoint. Re-using it would have triaged yesterday's inventory and silently dropped today's never-triaged sitemap batch. In State B the checkpoint (`latest.json` `p["payload"]`) + `check_archive_index_absence.py` are the only ground truth; the stale triage is at best a dedup baseline, never the decision set.

## Clean 503-recovery yield (reference for future calibration)
State B recovery on 2026-12-14: checkpoint 46 articles / 293 recent raw / 3594 pages; absence probe → 103 never-archived; same-day sibling dedup (active-crawl 4 topics + trending-topics + blog-triage 20261214T101435Z) collapsed most → **2 genuine enrichments** (Ergo CPU-only offline 16GB laptop run → `concepts/amazon-ergo.md`; Claude Ultra 20x→10x repricing → `entities/anthropic.md`), 7 skips, archived 10. Enrichments patched directly (≤5 targets, full article+page content in context — per the "binding constraint is content-in-context not count" rule). Commit `f48de9f7a`, 5-file selective staging (2 content + log.md + dated archive JSON + archive_index.json), both hooks green, no `--no-verify`.

## Coverage-verify shortcut for model-pricing / product-sku candidates
A claude.com/pricing-style "plan repriced" clipping looks like low-value marketing but is a genuine entity-page gap when the SPECIFIC numbers (multiplier, monthly price, bundled API credits) are absent from the entity page body. grep the entity page for the exact figures (e.g. `20x`/`10x`/`$200/month`); zero hits on the specific claim = take-as-existing-page-update, not skip. Same class as "keyword present, content absent" but for pricing tiers.

## log.md sibling-race note (State B specific)
A sibling (wiki-health-fix) prepended+committed its own entry mid-run, relocating the italic intro line and pushing my anchored-insert result to ~L228 instead of the head. The anchored-insert script (anchor on italic line, single leading-blank entry, integrity `assert exactly one line-start '# Wiki Log'`, idempotency guard on unique subject) still produced exactly ONE well-formed entry. After inserting, grep for your unique entry subject + `grep -c` for the `# Wiki Log` header (=1) — do NOT panic that the entry is "not at the very top"; siblings co-write the head.
