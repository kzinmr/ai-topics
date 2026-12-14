# Trending-topics clean run — 2026-12-09 (weekday noon, Discord delivery)

Outcome: 7 new concept pages + 6 appends + 13 raws (6 primaries + 7 HN comment trees) + 1 SCHEMA mint (`lean4`), 2 commits pushed (29-file wiki commit + JP report). BOTH pre-commit hooks green after ONE tag-fix round. 7/8 source fetches (LessWrong 403 → HN-tree reconstruct). 10/10 HN comment trees mined. Index parity 2478/991. No compaction, no index re-run.

## NEW CLASS (the one thing to carry forward): `grep -cw` FALSE-PASSED a whole-word SHORT tag on a compound token

`grep -cw "eu" wiki/SCHEMA.md` returned **1** (I had verified it in a 20-tag `grep -cw` loop) — yet the pre-commit tag validator BLOCKED the commit with `eu-chat-control.md: eu`. `-cw` false-passed because the only SCHEMA hit is the SUBSTRING inside `eu-ai-act`, and `-w` treats the trailing hyphen of `eu-ai-act` as a word char so the `eu` prefix of the compound matches the word boundary. Same fire this run: `programming` (→ SCHEMA has `competitive-programming`/`hobby-programming`/`weight-space-programming`), `sovereignty` (→ `digital-sovereignty`). All three had a real canonical sibling, so the fix was MAP-not-mint.

**The sharpened rule:** `grep -cw <tag>` is NOT sufficient even for a SHORT tag with no hyphen of its own — the hyphens of the LONGER compound tokens it lives inside make the shorter token pass whole-word. The validator (`.githooks/pre-commit-tag-validator.py`) is the ONLY reliable gate; every `grep` form (substring, `-cw`) is a pre-check that can false-pass. Cheapest correct pre-check is the sibling frontmatter, not SCHEMA-grep: `grep -A6 'tags:' <same-topic-sibling>.md | grep -o '<candidate-tag>'` and adopt what a real page actually uses (`europe` not `eu`, `software-development` not `programming`, `digital-sovereignty` not `sovereignty`).

**Prevention (cheapest, removes the round-trip entirely):** for every planned subject tag that is a short plain English noun, check the same-topic sibling's actual frontmatter tags BEFORE authoring the page, not at commit time. When you DO grep SCHEMA, on a `-cw` hit of 1 ALWAYS run `grep -o '[a-z0-9-]*<tag>[a-z0-9-]*' SCHEMA.md | sort -u` to see whether the only hits are strictly-longer compounds — if so, that token is NOT in the taxonomy despite the `-cw` count of 1.

This is the 14th+ instance of the page-name≠tag / substring-false-pass family and the FIRST where the token (`eu`) had a passing `-cw` count yet still got rejected — i.e. it defeats the "necessary-not-sufficient" framing's implied `-cw` safety. Region singletons (`eu`) and technology common nouns (`programming`) are the highest-risk tag shapes: they are real words, plausibly tagged, but exist only inside hyphenated compounds in SCHEMA.

## Positive validations (no action, reconfirms the documented clean-run skeleton)
- `hn_algolia_supplement.py` (backgrounded) + points-only sweep (`search?tags=story&numericFilters=created_at_i%3E{yesterday12:00},points%3E120`) + Chrome-UA gzip fetcher (7/8) + mine_comments.py (10/10) — all worked first try. `cp` of the skill script to /tmp done as its OWN terminal call then `ls`-verified (the 12-06 chained-cp pitfall avoided).
- One idempotent batch script (SCHEMA mint → staged page copies from /tmp → heading-anchored appends Related→Sources→See-also→Open-questions fallback → alphabetical index insert with `_index`-skip + section-bounds → log prepend with strip()-based `# Wiki Log` dedupe) + scoped `git add` (29 files; ~70 concurrent skill-file changes from sibling jobs excluded from the commit).
- Index Concepts header was stale (2470 vs 2478 lines) after inserts — the documented post-commit two-step caught it; reconciled with a one-line `sed`. Entities 991/991 clean. Log H1 exactly 1.
- JP report gates all green: `grep -P` Hangul 0, `「」` 21/21 balanced, han-eyeball all legitimate JP kanji compounds, katakana+latin romanization hit was a FALSE POSITIVE (`スキャニング` scanning — legit katakana reading of "scanning", not mojibake). No typos, no sed round-trip needed.
- Sibling-exclusion discipline paid off: OpenAI NemesIIS/Daybreak, Modal Rubin, Sierra fleming-1, Ed Zitron were ALREADY ingested by the morning newsletter/blog-wiki-ingest + RSS scan jobs — report marked them covered and these HN leads were the genuine gaps.

## Tag fixes this run (all MAP, zero mint beyond lean4)
- `eu` → `europe` (Meta line; the only SCHEMA hit was `eu-ai-act`)
- `programming` → `software-development` (Engineering line; SCHEMA only had compound `*-programming`)
- `sovereignty` → `digital-sovereignty` (Meta line)
- `lean4` MINTED on the Engineering line next to `rust` (genuine first carrier; `lean` and `lean-startup` already existed but neither is the proof-assistant-for-software token).
