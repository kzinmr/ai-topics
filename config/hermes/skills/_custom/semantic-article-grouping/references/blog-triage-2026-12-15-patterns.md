# Blog triage patterns — 2026-12-15 (run 20261215T100055Z)

17 candidates + 3 unsaved_articles. Yield: 1 take, 10 reference, 2 batch-skip entries.

## Pattern 1: batch pre-applied by a SIBLING pipeline (not blog-wiki-ingest)

Symptom: 6 of 10 references had their raw file already listed in the target page's
`sources:` frontmatter, a substantive same-day section in the body, and
`updated: 2026-12-15` — while `wiki/log.md` showed **no** `blog-wiki-ingest` entry for
today and `triage_latest.json` held yesterday's consumed run.

Cause: another pipeline (newsletter-wiki-ingest / x-accounts-scan / active-crawl /
manual enrichment) had already ingested the same article via a different surface, and
`blog-ingest` (which runs at 10:00) had merely *saved* the raws minutes before triage.

Detection that actually works (fast, decisive):
```bash
cd ~/ai-topics/wiki
for p in concepts/x.md entities/y.md; do
  grep -n "updated:" $p; grep -n "<raw-filename-hash>" $p
done
```
If `updated:` == today AND the raw hash is in `sources:` AND the body has a dated
section → the item is already captured. Record as `reference` (not skip) so the
downstream sees an explicit confirmed decision, and say "同日更新済みページに収録済み"
in `reason_ja`. Do NOT re-rate these as takes just because the checkpoint is fresh —
the `checkpoint_run_id` freshness test (skill §Priority order 0) tells you the *batch*
is untriaged, not that the *content* is uncaptured.

## Pattern 2: "official release + 2 commentaries" cluster → all reference, none take

Apple 27.3 shipped as Apple Newsroom PR (10.9KB) + Daring Fireball commentary +
Six Colors review, all three already folded into one 176-line `concepts/siri-ai.md`
section by the sibling run. Check the concept page's `sources:` list for ALL three raw
hashes before considering a take; residual unique value (here: Gruber's
"Look again" permission-prompt failure log) is reference-tier only.

## Pattern 3: genuine take found by "stub sibling + stale author page"

Steve Blank "What We Learned at the Lean Educator Conference" → take ★★★★☆.
Signals: `entities/steve-blank.md` = 267 lines but `updated: 2026-11-16` and grep for
the article's COINED TERM ("Initial Untested Product" / "IUP") = 0 hits repo-wide;
`concepts/lean-startup.md` = `status: stub`, 25 lines. Coined-term 0-hits + stub
umbrella page + stale author page together outweigh "author entity page is
comprehensive". (This inverts the usual coined-term rule — see
blog-triage-2026-12-02-patterns.md, where 0-hits on a coined term in a *short* post
kept it at reference. The decider is whether the coined term carries the article's
whole thesis and whether the umbrella concept page is a stub.)

## Pattern 4: builder-script CJK pitfall hit again (see cron-builder-script-cjk-pitfalls.md)

`ref_x = make(...))` — an extra trailing `)` after a single-item helper call raises
`SyntaxError: unmatched ')'` at lint time. `write_file` lint catches it before
execution, so always read the lint block. Also: never let an English word inside a
Japanese literal be concatenated with CJK without a space (`にchanged`, `はcapture`
read as scanner-homoglyph noise and are just wrong Japanese) — put a space or
rephrase.

## Pattern 5: dedup probe script prints nothing when candidates list is empty-safe

A `/tmp/` probe that walks `raw/archived/triage/blog` and prints per-candidate
`new`/`DUP` printed only the "scanned archived urls: 1588" header on the first run —
because the loop body never ran (the checkpoint dict key was fine but the earlier heredoc
silently swallowed output). Re-run as a `write_file` + `terminal python3` script and
confirm the row count; do not interpret "no output" as "no duplicates". Archive dedup
still reported `dedup_skipped: 0` independently, which is the authoritative signal.

## Verified state after run
- triage: `/opt/data/.hermes/cron/data/blog_ingest/triage_latest.json`
  (checkpoint_run_id 20261215T100055Z, 13 decisions: 1 take / 10 ref / 2 batch skip)
- archive: `wiki/raw/archived/triage/blog/2026-12-15_20261215T100055Z.json`
  (12 candidates, 12 new, 0 dedup-skipped, running total 3,780 URLs)
- commit `f5a06d95f` (targeted `git add` of archive + index only — the pre-existing
  sibling-pipeline edits to 9 wiki pages were deliberately left uncommitted).
