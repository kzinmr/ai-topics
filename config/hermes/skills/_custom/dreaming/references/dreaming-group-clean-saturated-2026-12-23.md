# Dreaming-group — clean saturated run + absence-list vs log.md discrimination (validated 2026-12-23)

Run 20261223T180016Z. Dreaming-group only (no enrichment — downstream `dreaming-wiki-ingest` patches pages).

## Checkpoint state
- `payload.total_articles: 0`, `rss_articles: 0`, `newsletter_articles: 0`, `recent_raw_articles: 236`, `existing_wiki_pages: 3671`, `truncated: false`.
- Injected cron summary **agreed** with the on-disk checkpoint this run (no lossy-shape disagreement). Still read `latest.json` → `p["payload"]` to confirm before trusting the injected brief.
- Pattern E trigger confirmed (0 collected + large on-disk backlog).

## THE KEY DISCRIMINATION: absence-list ≠ genuinely-untriaged
`config/hermes/skills/_custom/dreaming/scripts/check_archive_index_absence.py` returned **30 never-archived** raws. But the probe tests only archive-index membership — it CANNOT see that a sibling pipeline consumed a raw today without archiving it. So the 30 mixes:
- **Yesterday's raws already applied by a sibling** (blog-wiki-ingest / trending-topics / active-crawl / newsletter-wiki-ingest) — these are absent from the index but FULLY COVERED. → SKIP.
- **Today's genuinely-untouched sitemap raws** — the real gap pool.

**Decisive skip signal = `grep "$(date +%F)" wiki/log.md`** (and yesterday) for sibling entries naming the source/topic, NOT index membership. Concrete misses this run: two `garymarcus` raws + one `hillelwayne` raw appeared in the absence list but were same-day blog-ingest TAKES (log.md names them) → SKIP, not reference.

After log.md filtering, confirm each survivor against the TARGET PAGE BODY with `grep -ni <specific-claim-or-number-or-name> <page>`. A keyword hit or a URL in `sources:` is NOT coverage. 4 survived as references; 0 as takes (each was an increment on a rich existing page: `entities/fireworks-ai.md`, `entities/elevenlabs.md`, `entities/warp-terminal.md`).

## What the 4 genuine gaps added (for downstream enrichment)
- **Fireworks Flex / Spot** (pricing tier, not on the company page): Flex = 100% cache-hit SLA, deterministic cost, latency +10–20% vs standard on-demand, 1-hr minimum commitment + monthly minimum; Spot = interruptible spare capacity, up to 80% off; "4× more efficient per GB of GPU memory" (context-caching reuse). Separate cost-tier story from the Dec-18 price-drop page → new "Flex & Spot pricing tiers" subsection.
- **ElevenLabs OSS Fund Cycle 2**: $1.5M, 12 mo, 15 projects, 50+ contributors, 25 languages, MIT/Apache 2.0, 50% budget to teams outside the original project locale, 6-month public-availability clause (revocable for non-compliance), community-nominated projects (not open application), 3-week review, Sep–Dec timeline. Only the $1M Cycle 1 launch was in `entities/elevenlabs.md`.
- **Warp Shared Factory Components**: enterprise component library, share/reuse with org, install via Warp CLI + `#` references, agent context in code review, cross-platform. `entities/warp-terminal.md` only had Private Components (personal).
- **ElevenLabs code-switching scribe_v3**: mid-utterance language switching, 90+ languages, ASR for transcription + agent understanding. `entities/elevenlabs.md` Scribe section lacked it.

## Group-job boundaries (reminders)
- The GROUP does **not** patch reference pages — that is `dreaming-wiki-ingest`'s job. Write the log entry in **future tense**: "reference candidates for downstream: [[entities/x.md]] — what's missing". Do NOT write past-tense "Enriched:".
- Archive runs once after triage finalized: `python3 scripts/archive_triage.py dreaming --keep-reference` (idempotent). This run: 9 candidates, 9 new_archived, 0 dedup, total 3922→3930.
- Commit = 3 group artifacts only, explicit staging (never `git add wiki/` — wide sibling skill tree dirty): `git add wiki/log.md wiki/raw/archived/triage/dreaming/<date>_<runid>.json wiki/raw/archived/triage/archive_index.json`. No frontmatter in these → hooks no-op, no `--no-verify`. Then `git push` directly (skip `pull --rebase` on the dirty sibling tree). Commit `2685a99a6`.

## Build/commit hygiene that worked
- ASCII-only Python builder via `write_file` → `/tmp/build_dreaming_triage.py` → `terminal python3`. No CJK in the triage JSON (group output is English clusters). No star glyphs. `ast.parse` before running.
- log.md prepend: write entry to `/tmp/dreaming_log_<runid>.md`, small script anchors on the italic line `_Log of all wiki changes. Newest entries at top._\n`, asserts exactly one line matching `ln.strip()=='# Wiki Log'`. Verified: header L1, italic L3, entry L6, single header.
- SKILL.md is at the 100k cap (101,748 chars, cannot append) — dated variants go here in `references/`, not the body.
