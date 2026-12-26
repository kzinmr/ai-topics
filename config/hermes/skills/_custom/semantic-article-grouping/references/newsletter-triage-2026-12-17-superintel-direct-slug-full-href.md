# newsletter-triage 2026-12-17 — Superintelligence (uid=1010) full-href recovery

## Situation
Single beehiiv newsletter, subject "World leaders warn an AI catastrophe could be months away"
(Superintelligence / getsuperintel.site, Kim "Chubby" Isenberg), 20 link-digest candidates, NO titles.

All recovery layers failed in order:
1. All `link.mail.beehiiv.com/v2/c/...` → **HTTP 403 + Cloudflare "Just a moment..."** (~6KB, 0 paras). Per-link kill-switch → no retry.
2. No inbox pre-triage summary for Dec 16/17 (newest was Dec 14).
3. IMAP re-fetch → `NOT FOUND` (message already consumed by newsletter-ingest; `os.environ` empty, read `/opt/data/.hermes/home/.hermes/.env` manually — but message gone anyway).
4. The cron checkpoint `processed_messages[0].articles[]` had only `{title:"Link N", url}` — NO body, NO titles.

## What worked (read.getsuperintel.com direct-slug)
`https://read.getsuperintel.com/p/{slug}` where slug = subject slugified. Returns ~756KB Framer page
(`isAccessibleForFree: true`) with:
- JSON-LD `headline` + `description` (= trustworthy lead dek).
- **ALL curated external `<a href>` + anchor text embedded in the page.** This is the key:
  filter out beehiiv/getsuperintel/substack/social domains → the survivors ARE the newsletter's
  curated sources (18 anchors recovered). Anchor text carries the curator's one-line summary.
This fully substituted for the paywalled lead body. NOTE: visible `<p>` blocks are only nav +
sponsor ad text (4 blocks) — the lead article body is NOT in the Framer page; rely on the anchors
+ curl the primary sources directly (whitehouse.gov, politico, businessinsider, nvidia dev blog,
wired, arxiv all curl fine; politico/regjeringen/gov.uk may be CF-blocked or need slug fix).

## Coverage-gap shortcuts that decided the triage
- G20 AI-catastrophe cluster (Doral Declaration + Politico "world leaders warn…": Stubb predicts AI
  catastrophe within 6 months, UK PM Andy Burnham weeks, Merz/Pearl-Harbor "spiral out of control",
  Finland+Norway frontier-AI-control call, Trump AI guardrails China-only, Xi-Trump dinner) →
  `grep -ril doral/stubb/burnham/regjeringen/xi-trump` ALL 0 hits = greenfield **take** (new concept).
- **Discovery Loop $22B valuation (Business Insider)** — rich `entities/discovery-loop.md` (95 lines)
  exists BUT its "Funding" section only records the Aug 2026 Wired round with "valuation undisclosed".
  The Dec 2026 $22B raise (Dean floated $50B in Sept, AI-thermal cooling pulled it down) is a genuine
  same-entity numeric gap → **take** (existing-page update), not skip. Classic "rich-but-section-stale".
- **NVIDIA Nemotron 3.5 Decision (8B decision-agent model, 18ms)** — grep the exact variant string
  "nemotron-3-5-decision"; only incidental checkpoint-name mentions existed → greenfield **take**.
  (Model-release cluster rule: grep the VARIANT/RELEASE suffix, not the family name "Nemotron".)
- Murati/METR/Pew/arXiv-Crohn → reference (covered or too thin). Sponsor ads (Aligned/Remote utm=beehiiv)
  + secondary Burnham politics → batch skip.

## Ops
- Builder gated with `ast.parse`; CJK via `write_file`→`terminal`; ASCII `*` stars in `d()` helper; no glyph, no ASCII double-quotes inside Japanese literals.
- Candidate path used FLAT `concepts/nvidia-nemotron-3-5-decision.md` (no `concepts/nvidia/` subdir exists; all nemotron pages are flat under `concepts/`). Verify subdir before assigning a nested candidate_wiki_path.
- `archive_triage.py newsletter --keep-reference` → archived, running total 3815; targeted `git add` of only the archive file; committed b8767384b.

## Takeaway
For Superintelligence/getsuperintel beehiiv runs with 403+CF and no inbox summary, do NOT degrade to
subject-line guessing. The direct-slug page's embedded anchor map recovers the FULL curated link set,
and curling the primary sources satisfies BODY-READING MANDATE — this turn yielded 3 real takes.
