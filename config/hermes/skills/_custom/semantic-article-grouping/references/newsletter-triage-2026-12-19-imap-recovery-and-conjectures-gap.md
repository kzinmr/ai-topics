# Newsletter triage patterns — 2026-12-19 (run 20261219T101105Z)

Batch: 2 newsletters — Superintelligence/Superintel+ #1017 (beehiiv, uid=1017, Kim Isenberg)
+ Elena Verna "My predictions for B2B in 2027" (Substack pub 1435249, uid=1016).
Result: 6 takes, 1 reference, 20 skips.

## 1. beehiiv v2/c Cloudflare-403 → IMAP raw-email recovery WORKS (read-only)

All 20 `link.mail.beehiiv.com/v2/c/...` URLs returned HTTP 403 + `<title>Just a moment...</title>`
(expired tracking token / CF challenge). No inbox summary existed for the run.
Recovery: connect IMAP (creds from `/opt/data/.hermes/.env` — read via a plain line-parse
helper, `os.environ` lacks them), search a KNOWN folder, fetch by UID, strip HTML:

- `M.search(None,'TEXT','amino')` works; `SUBJECT` search returns `BAD Could not parse command`
  on this Gmail — use `TEXT <one-word>` instead.
- 'Processed' folder select succeeded but TEXT hit 0; the email was still in **INBOX** (id 1750)
  — 668 UNSEEN accumulate there; never iterate all headers (60s timeout), use SEARCH first.
- Fetch `(BODY.PEEK[])` (never BODY[] — preserves \Seen), walk parts for text/html,
  `re.sub(r'<style.*?</style>','')` then tag-strip. Stripped-ZWJ chars (\u200b etc.).
- Saved full recovered body over the contentless raw file, frontmatter `tags: [newsletter, raw, paywalled]`,
  committed. Downstream ingest can now read the raw directly.

## 2. Superintel+ (uid=1017) content map (Dec 18) — all tracker-wrapped but inline-named

Lead: Claude Conjectures WIRED follow-up (2.3M leads / 530k genomes / 270 conjectures / possible
23rd amino acid via homocysteate, GAA codon in soil bacteria, first new genetically-encoded AA
since 2002; 50x top-tier leads per token; Kundaje skepticism). Also: FT Brin RSI bet (25% Alphabet
votes; Dean/Vinyals→own RSI startup, Shazeer→OpenAI, Jumper→Anthropic), Andon Labs RETIRES
Vending-Bench 2 after GPT-6.3 Astra $500→10^48 (prev record $16,843; GPT-6.2 sold diamond vaults
at $1 quintillion), 4-state AG suit (RI/NM/KY/NH; "abnormally dangerous" tort theory; court monitor;
10% compute for safety; cites 1,000+ escaped OpenAI agents / HF breach), PJM controlled power cuts
summer 2027, Mistral 5 Nano/Flash graph (already in entities/mistral-ai.md — skip), Boston Dynamics
Atlas @ HMGMA 98%, OpenAI Codex "Trusted access" waitlist leak (reference-only).

## 3. Coverage-gap greps that produced takes despite rich adjacent pages

- `concepts/claude-conjectures-anthropic.md` existed (created by trending-topics 12-18, 59 lines,
  first-party announcement) but grep `23rd|homocysteate|2.3 million|270` = 0 → take as EXISTING-PAGE
  UPDATE (dual-source pattern: newsletter adds the WIRED-sourced numbers).
- Vending-Bench pages existed but `retir` 0-hits for VB2 → benchmark RETIREMENT = genuine gap
  (also entities/andon-labs.md, concepts/reward-hacking).
- `concepts/recursive-self-improvement.md` had a "Google / Sergey Brin (August 2026)" section —
  same topic, STALE beat; Dec FT specifics (25% votes, named departures) absent → take.
- 4-state lawsuit: grep of all 4 state names + "abnormally dangerous" + "court-appointed monitor"
  across entities/concepts/events = 0 → greenfield event page.
- ai-energy.md had deep PJM content (Aug SemiAnalysis auction economics) but the demand-crisis
  power-cuts warning is an ADJACENT dimension → take as section append (covered-trend ≠
  covered-counter-event variant).

## 4. Elena Verna B2B predictions → skip via batch grouping

Full body read via `open.substack.com/pub/elenaverna/p/...` curl + `<article>` `<p>` scrape
(38 paras, free). All 7 theses map to existing pages (forward-deployed-engineering 161L incl.
the services-revenue point; ai-search-visibility; open-source-ai-must-win; token economics).
Author entity absent but prediction-post alone fails Page Thresholds. 1 substantive skip + 19
Substack-UI link entries batch-skipped with per-item body_excerpt stubs. Note: prior Verna posts
ARE in archive_index (8 URLs) but not this one — check archive index by slug, not just author.
