# Clean-run notes — trending-topics 2026-12-12

Weekday-noon trending-topics run (Sat date but full AI news day). ~30 calls, 1 commit (13 files), BOTH pre-commit hooks green after ONE fix, push clean, index parity 2497/991. Lead: TRACE Act open-weight KYC fight (HN 2002p).

## Gate class #0 refinement: `grep -cw` == 1 is NOT a green light (the headline lesson)

I pre-checked the planned tag `encryption` on `concepts/stop-csam-act.md` with
`grep -cw "encryption" wiki/SCHEMA.md` → returned **1**. Trusted it, shipped the tag, and the pre-commit tag validator **BLOCKED** the commit (`wiki/concepts/stop-csam-act.md: encryption`).

Why the false pass: the lone whole-word hit came from prose / a non-hyphen substring, while the ONLY real taxonomy token containing the word is the compound `homomorphic-encryption`. A `-cw` count of 1 does not mean your tag is in the taxonomy.

This reconfirms and **generalizes** the 12-09 clean-run FALSE-PASS note (`eu`→ only inside `eu-ai-act`; `programming`→ inside `*-programming`; `sovereignty`→ `digital-sovereignty` all had `-cw`=1 yet BLOCKED). The prior body text frames compound-blind-spot as a `-cw`=0 problem and otherwise treats `-cw`=1 as the one-shot-green enabler — that framing is the trap.

**Rules that actually hold:**
1. A `-cw` count of **0 OR 1** is UNTRUSTED. On either, run
   `grep -o '[a-z0-9-]*<tag>[a-z0-9-]*' wiki/SCHEMA.md | sort -u`
   and require your EXACT token to appear verbatim. If only longer compounds come back → FAIL.
2. On a FAIL, **MAP to a same-topic sibling's real tag** (cheapest, never false-passes): `grep -A12 tags: wiki/<sibling>.md`. This run swapped `encryption` → existing `cryptography` + `privacy`. Mint only when the page is genuinely the first carrier.
3. The sibling-frontmatter grep is the ONE gate that can never false-pass because it reads actual page usage, not SCHEMA prose. Prefer it over any `-cw` reading for descriptive/subject tags.

## Other clean-run confirmations (no new action, positive validation)

- **points-only sweep + keyword pass both needed.** Front-page block had only 2-day-old leftovers (front_page decay); the day's leads — TRACE Act 2002p, GPT-6.3 Astra 1504p, STOP CSAM 784p, MSNightmare 595p, Claude DRM 458p, Gaberil 526p, crypto statement 460p, Grafana 350p — surfaced from the keyword block and the unfiltered `search?tags=story&numericFilters=created_at_i%3E{cutoff},points%3E100` sweep. Ran both, deduped by objectID.
- **hn_supp.py run backgrounded** (foreground hard-cap 60s). `cp` from `_custom/daily-rss-triage/scripts/` as its OWN terminal call, `ls` to confirm, THEN background the python run. Worked first try.
- **fetch 5/6, mine 14/14.** Chrome-UA + gzip-sniff fetcher got impidev/neilmacintyre/cryptographyengineering/trustmebro/nginx; grafana.com press URL 404'd (classify from comment tree instead — did NOT stall). mine_comments.py (`read(3_000_000)`, depth<=2, cap 12, min-len 90) produced report-grade author quotes for all 14.
- **Sibling pre-coverage respected.** blog-ingest already saved GPT-6.3 Astra raw + open-weight-bill-push page existed; active-crawl already made ES post-training + search-smuggling + OpenFace + TensorFlow pages. Grep'd index first, marked Astra/evolution-strategies/search-smuggling done, created only the 3 genuinely-new pages (trace-act, stop-csam-act, claude/gaberil-language-decode).
- **Treat the lobbying-motive claim as contested, not established** (TRACE/Amodei/Anthropic): split the verifiable public-record facts (PAC donations $45,750, Jack Clark Jun-2025 testimony, $40M-funded advocacy group) from the causal "capture play" motive (contested) in both the page and report — same single-source-confidence-split pattern as the Cohere vendor-report pitfall.
- **JP report gates**: hangul 0, brackets 20/20 balanced, han-list all legit kanji compounds, katakana+latin SUSPECT hits were legit (open-weight-AI, Astra). Eyeballed, shipped clean.
- **index insert anchors**: trace-act before `[[concepts/triggerdev-...]]`, gaberil before `[[concepts/theta-...]]`, stop-csam after `[[concepts/systemic-software-breakdown]]` — short stable wikilink anchors, not full summary strings. Count bumped +3, post-commit parity clean.
- **SCHEMA sibling-warning noise**: SCHEMA.md patch returned a "modified by sibling subagent ... never read" warning — content-correct because the anchor string was unique. Re-grep anchor before positional edits when a sibling may have touched it.
