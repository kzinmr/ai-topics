# dreaming-group — batch-skip `member_urls` + 0-take Pattern E saturation (validated 2026-12-22)

Clean run, commit `9d08fa011`. Checkpoint `collected=0 / recent_raw=264` → Pattern E. `check_archive_index_absence.py` surfaced 31 never-archived; all but one verified already-covered or non-AI. Outcome: **0 takes, 1 reference (Fireworks governance settings), 5 skip batches**.

## 1. Batch-skip triage rows that still archive by URL (`member_urls`)

The canonical ASCII builder (`scripts/build_triage_ascii.py`, mirrored in `config/hermes/skills/_custom/dreaming/scripts/`) emits one decision per article, each with a single `url`. For a saturation run that is a lot of near-duplicate skip rows (31 never-archived → ~24 individual skips). Collapse them into **batch skip rows**:

- `url` = the batch's representative/first URL (so the row is non-empty and dedups itself).
- `raw_path` = `None` (the row has no single raw file).
- `body_excerpt` = `"(batch skip; see reason)"` (still non-empty → passes the field-completeness gate).
- `member_urls` = `[<every dismissed URL in the batch>]` — the field that keeps cross-cycle dedup honest.

This matters because `archive_triage.py` dedups against `archive_index.json` by each decision's URL. A batch row with a single `url` would index only one URL and the other dismissed articles would re-surface next cycle (the documented URL-less-decisions pitfall). The `member_urls` array is the intended carrier; keep it populated with the full frontmatter `url:` of every raw you dismissed in that batch. (If a future archive run is found NOT to index `member_urls` entries, fall back to one decision per URL for skip rows — the per-article builder is the safe default.)

Verified this run: 6 decisions → archive `candidates: 6, new_archived: 5, dedup_skipped: 1, total_archive_urls 3908 → 3913` (+5). The single dedup was the reference row's URL already known; batch members archived cleanly.

Builder helper sketch (ASCII-only code, Japanese only in dict string values; gate with `python3 -c "import ast;ast.parse(...)"` before running via `terminal`):

```python
def batch(item_id, source_name, title, urls, reason):
    return {"item_id": item_id, "source": "dreaming", "source_name": source_name,
            "title": title, "url": urls[0] if urls else "", "raw_path": None,
            "recommended_action": "skip", "reason_ja": "* " + reason,
            "candidate_wiki_path": None, "body_excerpt": "(batch skip; see reason)",
            "member_urls": urls}
```

Then dedup `decisions` by `url or item_id` before saving (batch rows keyed by item_id survive; reference rows keyed by url survive).

## 2. 0-take Pattern E saturation — the coverage-classify table that closed this run

When the absence-list is large but the day's real stories were consumed by morning/afternoon siblings, classify each never-archived candidate into one of four buckets and skip 3 of 4:

| Bucket | Signal | Action |
|--------|--------|--------|
| Already-applied-today | `grep "$(date +%F)" wiki/log.md` shows the topic created by trending-topics / watchdog / newsletter-wiki-ingest / blog-wiki-ingest | skip "applied by <job> <run-id>" |
| Already-applied-prior-day | blog-wiki-ingest / active-crawl / prior dreaming log entry names the page | skip "covered by <run>" |
| Non-AI | johndcook (pure math), dfarq (retro-PC), nesbitt (npm link roundup), theverge consumer hands-on | batch skip "non-AI" |
| Sitemap marketing chrome | Cohere DE summit essay, Glean FR RAG-vs-FT guide + partner award, ElevenLabs Academy course launch — heavy nav chrome in first 50 lines, no technical claims | batch skip "marketing/no-body" |
| GENUINE gap | entity page has ADJACENT-but-not-THIS sections | **reference** |

The one genuine gap here: `entities/fireworks-ai.md` already had "Zero Data Retention Policy (Dec 2026)" and "IP Allowlists + WIF (Dec 17)" sections, but NOT the Dec 18 **two account-wide governance settings** (Data Retention Controls + Inference/Dedicated Training Location). Read the FULL page body (grep section headings) — a rich page full of nearby sections is NOT coverage of the article's specific new feature. Hand to downstream `dreaming-wiki-ingest`; do not manufacture a take, do not hand-roll `shutil.move` archive.

## 3. Sibling-dirty-tree staging (re-confirmed, cheap)

`git status --short` showed ~70 dirty `config/hermes/skills/**` + stray `/repo-root` scratch files from other jobs. Stage ONLY the three owned files:
```
git add wiki/log.md wiki/raw/archived/triage/dreaming/<date>_<runid>.json wiki/raw/archived/triage/archive_index.json
```
Commit passed index-validator + tag-validation with no `--no-verify`; push succeeded. No `git pull --rebase` needed (branch ahead, no divergence) — if push ever rejects, use `--autostash`, never stage sibling files to satisfy a rebase.
