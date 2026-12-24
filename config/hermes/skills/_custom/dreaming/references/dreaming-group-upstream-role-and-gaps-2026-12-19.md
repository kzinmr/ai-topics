# Dreaming-GROUP upstream: role boundaries + gap-detection recipes (validated 2026-12-19)

Context: dreaming-collect (18:00) → dreaming-group (18:10, THIS stage) → dreaming-wiki-ingest (18:20). Most dreaming skill guidance is written for the DOWNSTREAM ingest stage. This file captures what the GROUP stage specifically must do and the gap-detection discriminators that paid off on 2026-12-19.

## 1. Output-path separation (GROUP vs INGEST)

- The GROUP stage's canonical output is `${HERMES_HOME}/cron/data/dreaming/grouped_themes_latest.json` with `checkpoint_run_id` matching the pre-run checkpoint's `run_id`.
- Do NOT write or overwrite `triage_latest.json` in the group stage — the downstream dreaming-wiki-ingest owns that file (it builds its own `source:"dreaming"` triage over the absence list). A stale `triage_latest.json` from yesterday's consumed run (verify via `triage_timestamp` + a same-or-later dreaming entry in log.md) is a dedup BASELINE only.
- Builder: `write_file` → `/tmp/dreaming_group_<runid>.py` → `terminal python3` (cron blocks execute_code; keep CJK out of the command string).

## 2. The 3-article checkpoint is routinely empty-of-substance

Typical injected pool on a saturated day:
- 2× AI Engineer YouTube talks → skip per the `unsaved_articles` rule (no extractable body; youtube-content skill handles separately).
- 1× Simon Willison quote-post (e.g. "Sign in with Bluesky for Datasette", Advent series) → already covered by `concepts/at-protocol.md` / `entities/simon-willison.md`; prior dreaming log entries confirm repeat coverage. Batch-skip Advent-calendar Datasette posts wholesale after one check.

So the REAL work is Pattern E: `python3 config/hermes/skills/_custom/dreaming/scripts/check_archive_index_absence.py` (3,840 indexed URLs by 12-19) over the 06:00 sitemap batch + 10:00 blog raws.

## 3. Per-candidate gap gate — grep the unique phrase, not the entity name

When the triage names a `candidate_wiki_path`, the decisive test is whether the ARTICLE's specific claim is in the page BODY:

```
grep -c "<distinctive phrase from the article>" <candidate_wiki_path>.md   # 0 = genuine gap
```

This beat "entity page exists → skip" heuristics 3-for-three on 12-19:
- `warp-terminal.md` (348 lines, rich) — zero coverage of the eval-your-coding-agents methodology → genuine reference.
- `hamel-husain.md` (211 lines) — zero "fable debt" / AI-fable section → genuine reference.
- `harvey.md` (1,210 lines) — Command Center analytics agent covered, but security/liability + Compliance-Agent article content absent → genuine reference on the GAP section, skip the covered part.
Conversely a page can look thin in sources frontmatter yet be fully covered — always grep the body phrase, not the raw basename.

## 4. Trending-topics same-day false positives (archive-absent ≠ untriaged)

`check_archive_index_absence.py` lists raws whose URL is absent from `archive_index.json` — but trending-topics (12:00 UTC) creates wiki pages DIRECTLY (no triage/archive step), so its raws show as "never triaged" while coverage already exists.

Gate before any take: `grep -i "<topic keyword>" wiki/log.md` for today's date + `git log --oneline` for a trending-topics/active-crawl commit naming the topic. On 12-19 this caught "Claude Conjectures" and "Mathocalypse Tracker" — both pages created that morning by trending-topics; the absence probe flagged both raws. Mark ✅ skip with the log line reference.

## 5. Reporting

Present the group output as clusters (max ~200 chars each) with a Verification table (✅ already covered w/ log/page evidence, ❌ genuine gap w/ the grep-0 evidence, non-AI/YouTube skips). The downstream ingest consumes the cluster JSON; the report is for the human channel.
