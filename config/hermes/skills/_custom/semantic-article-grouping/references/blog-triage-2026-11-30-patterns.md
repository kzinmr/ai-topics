# Blog Triage — 2026-11-30 (run 20261130T100930Z)

Result: 15 candidates + 3 unsaved_articles → 17 decisions (4 takes, 2 references, 11 skips).

## Stale-triage check
`triage_latest.json` had `triage_timestamp: 2026-11-29T10:20:00` (yesterday) and the only
same-day commit was `wiki: blog-ingest 2026-11-30 (15 raw articles)` = raw SAVING only, never
triage. Batch confirmed fresh per priority-order rule 0. `grep 2026-11-30 wiki/log.md` → 0 hits.

## Pattern: geohot.github.io filename slug reveals the essay's addressee
Hotz's `the singularity is nearer` series all share the same `<title>`, so title-based dedup
fails. The Jekyll URL slug carries the real subject: `.../2026-11-29/dario-amodei.html`.
Corroboration available the same morning: a beehiiv newsletter (uid=951) subject
"Jensen Huang Returns, Elon Musk Goes Orbital, **Dario Amodei Speaks Up**" — grep the
newsletter raws under `wiki/raw/newsletters/` for the slug keyword to date/contextualize the
target event. Note: entity page `entities/george-hotz.md` documents the series with per-essay
subsections; the novelty test is **last subsection heading vs new date** (Nov 23 slopcore was
the newest), not page size or `updated:`.

## Yield drivers in a low-AI batch
This batch was dominated by retrotech/math/security blogs (SGI Fuel refurb 87KB, Amiga piracy
memoir, block designs, ERH, TOTP family password, NaN puzzle). Take rate 4/18 ≈ 22%, driven by:
- an author-entity gap detected by grepping the SPECIFIC new item, not the topic
  (`grep -ic "ustore|ucall|uform|smashtable" entities/ash-vardanyan.md` → 0 even though the same
  page details NumKong/StringZilla/USearch — partial-coverage of a product family = genuine gap)
- a milestone announcement with no dedicated entity page (`grep -ril ladybird entities/ concepts/
  events/` → only 1 incidental mention in simon-willison.md)
Also: a same-day Simon Willison podcast-post was NOT dedup'd against the newsletter pipeline even
though a newsletter of the same date exists — check `candidates` in the newsletter checkpoint
before assuming the author page covers it; the page only had the April appearance + a Nov 25
Hugo-quoted excerpt.

## Contentless raw to skip outright
`troyhunt.com--weekly-update-532` (560B) had only the blog's boilerplate author bio — no body at
all. Title advertised "AI Breach Disclosure Analysis", so record a skip with a note to re-evaluate
on a re-scrape rather than treating the title as evidence.
