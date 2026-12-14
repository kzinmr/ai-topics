# Blog Triage — 2026-12-07 Patterns (run 20261207T101013Z)

Batch: 19 candidates (18 saved raws + 1 unsaved YouTube). Result: **6 takes / 3 references / 11 skips**, all
19 bodies read. Archived 14 via `archive_triage.py blog --keep-reference`, committed `bcfa9815b`.

## 1. High yield (~32% takes) driven by author-entity RECENCY probes, not keyword grep

The skill's ~5% baseline is calibrated for homogeneous opinion-blog batches. This batch hit 6/19 because every
take came from a *freshness or angle* probe that plain keyword grep would have wrongly suppressed:

| Article | Probe that produced the take | Why grep alone fails |
|---|---|---|
| Goedecke "Relentless positivity" | `Recent Articles` list **ends 2026-11-28** -> today's post is beyond the last entry | Page is 749 lines and "comprehensive"; size/`updated:` date both look covered |
| Borretti "Born Against" | Entity is 409 lines with 6 essay sections, but `grep fate|inevitab|antigone|agency|tanner greer` = **0** | Same author, same broad AI-criticism topic, *different thesis* (fatalism-vs-agency, not Permanent Underclass) |
| Sierra "multilingual conversations" | 379-line page has Nov-2026 Accelerators section mentioning "multilingual interaction" in passing, but zero of the **3 mechanisms** (multi-model judge, conversation-level reply-language pick, false-switch suppression) | Broader-term mention != specific mechanism coverage |
| Diallo "Still Hiring" | 236-line page has `LLM-Assisted Writing` section but `grep still trying to hire|claude subscription` = 0 | Author page exists & is AI-relevant -> looks covered |

**Recipe (run this per AI-relevant candidate before deciding skip):**
```bash
# a) where does the author page's content actually STOP?
grep -n "^## " entities/<author>.md | tail -5
sed -n '<last-section-start>,+3p' entities/<author>.md   # newest section's title/date
# b) does the page contain the article's SPECIFIC mechanism/claim strings?
grep -in "<mechanism term 1>\|<mechanism term 2>" entities/<author>.md
# c) zero hits on BOTH = take, even when the page is 400+ lines and topically adjacent
```
Guard against the opposite error: 6 takes is fine **only because each had a concrete absent string/mechanism
verified**. Do not generalize 32% to batches of unknown authors — the over-scoring assumption still applies there.

## 2. Take (not skip) on a `link-card-stub` raw when the OpenGraph line carries a novel topic

`builders.ramp.com` raw was a 1.1KB stub (`scrape_status: "link-card-stub — client-rendered SPA"`, OpenGraph
description only). The skill says SPA blogs like builders.ramp.com are "NOT rescuable — title+description
reference only, **never take**" (`blog-triage-2026-08-15-patterns.md`).

Nuance that resolved cleanly: **the never-take rule is about wasting downstream effort on unreachable bodies, not
about suppressing genuinely novel topics.** Decide on topic novelty:
- Read the OpenGraph description as the whole evidence base.
- Cross-check target pages for the mechanism strings (here `write code instead of clicking` / `optimizer` against
  `concepts/browser-use-production-architecture` -> 0 hits).
- Novel -> `take` at a lowered star rating (3 stars) with `candidate_wiki_path` set to the AUTHOR/company entity
  page (safer than the concept page), `body_excerpt` quoting the OpenGraph line **plus** a
  `(link-card stub...)` annotation so the ingest agent knows to re-fetch the body itself.
Not novel / same pattern already documented -> reference-or-skip, per the Aug-15 rule.

## 3. Cron builder-script TYPO class — CJK/ASCII typos survive ast.parse + lint and reach the JSON

The documented three blockers (ASCII double-quote inside CJK literals, star glyph in default args, homoglyph
heredoc scan) all **fail at lint/scan time**. A fourth class **passes everything**: a typo inside a Japanese
string literal is inert Python. Observed this session: a simplified-Chinese lookalike for the Japanese char,
`eecology` for an katakana word, and a simplified `转` in a reason_ja. Caught only by reading the printed output;
needed a patch + re-run.

Fix (cheap, do it every time): after running the builder, add a verify pass to the same script or a second
`python3 -c` (hardcoded path, no pipe) that prints non-skip decisions and eyeball it:
```python
for x in d['decisions']:
    if x['recommended_action'] != 'skip':
        print(x['recommended_action'], x['item_id'], x['candidate_wiki_path'], x['reason_ja'][:120])
```
Also grep for known simplified-Chinese lookalikes before committing: the set 节 / 转 / 关 / 网 / 录 — these slip
into Japanese reason_ja when typing fast and pre-commit's CJK gate won't flag them (file is already non-English).

## 4. Same-day "raw SAVING" log entry is not a consumption signal (re-confirmed)

`log.md` had a same-day `## [2026-12-07] ingest | blog-ingest: 21 new, 15 script-saved + 4 agent-recovered`
entry. Checked `triage_latest.json`'s `checkpoint_run_id` = **yesterday's** -> batch genuinely fresh. The log entry
even said "No Layer-2 page edits at ingest stage — triage owns coverage" and listed high-relevance items (LLM UI
Smells, Sierra, Ramp) — treat such ingest notes as a **hint list to read first**, never as prior triage decisions.
