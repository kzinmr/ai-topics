# blog-ingest cron 2027-01-02 — New Year's batch (20/18/2, 8 pages, 2 commits)

Run `20270102T100043Z`. Commits: `223e917b8` (18 raw), `6829fb31d` (8 pages + index + log). Follows the budget-ordering rule from `blog-ingest-page-heavy-budget-ordering.md` (raw checkpoint first, ~8 calls reserved for final gate) — completed with room to spare (~20 calls total).

## What made this batch cheap

- **Existing pages beat new pages.** The year-in-review + hallucination + optimism + Musk-audit cluster all landed as dated sections appended to existing pages (agent-loop-orchestration Case Study, ai-hallucination-factuality new section, recursive-self-improvement synthesis section, entity Recent Notes / Recent Articles). 8 pages updated, 0 created, only 2 index.md description lines touched.
- **Anchor-before-Related trick**: for concept pages, `patch old_string="## Related Concepts"` (or `## Related Pages` / `## Sources` / `## References`) inserts a whole new section in one call. Verify the anchor is unique first (grep `^## ` once per page, cheap).
- **One read of the full raw article per priority item**, batched in parallel calls, then zero further page reads — all page anchors came from a single combined `grep -n "^## \|updated:"` sweep over all 8 target pages in one terminal call.

## Triage calls worth reusing

- **Scrape-quality check before ingesting**: leehanchung "Lessons from an AI Engineer" (a talks/ URL) captured only a Manning book advertisement, 15 lines. Checked `wc -l` + tail before deciding — skipped as raw-only instead of writing a content-free entity section. Same check justified skipping the two AI Engineer YouTube shorts (unsaved by script).
- **Dated-relic detection**: Butterick "Domination" is dated 23 June 2024 despite arriving in the 2027-01 feed (Daring Fireball relay). Check the byline date inside the raw, not the feed date; skip relays older than ~6 months unless they add a new angle, and note the relay source in the log line.
- **Curated-through-inclusion**: Godbolt's OoOpsie post (xania.org) had no entity page and weak standalone wiki value, but Willison curated it and it instantiates his "imagination-class / no more trivial problems" thesis — filed inside simon-willison's Jan 2027 Recent Notes with the Willison linkage rather than creating a new entity.
- **Same-week triangulation**: Willison year-in-review, Ronacher loop-hallucination, Goedecke optimism, Marcus Musk audit all published Jan 1-2; cross-linked them across four pages so the cluster reads as one discourse event (each page's section names the others).

## Bookkeeping

Log prepend via `/tmp` temp-file + `cat >>` + `grep -c` guard (no bare `&`) worked first try. Tree was dirty at start with sibling WIP (skills files, 3 wiki pages); pathspec staging kept the commit at exactly 10 files. Pushes were fast-forward both times, no pull needed.
