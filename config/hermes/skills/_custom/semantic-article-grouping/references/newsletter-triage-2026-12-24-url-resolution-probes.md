# Newsletter URL-resolution probe matrix (Substack canonical domain + beehiiv dual-symptom)

Validated: newsletter-triage `20261224T101040Z` (Dec 24 2026), 11 resolutions across 3 publications.

## Reusable resolver script pattern

Write once to `/tmp/<pipeline>_<runid>/resolve.py` (unique dir per run — sibling cron jobs collide on
`/tmp/` names), then `terminal python3 resolve.py jobs.json out.json`. Per URL it should capture
BOTH metadata and body in one pass so a single fetch answers "is this resolvable AND is it substantive":

- `curl -sL --max-time 25` with a real Chrome UA (the default UA gets you the Cloudflare wall more often)
- `<title>`, `len(html)`, JSON-LD (`headline` / `isAccessibleForFree` / `description` / `author` / `datePublished`)
- `<article>` → `<p|h2|h3|li|blockquote>` extraction, tags stripped, entities unescaped, `len > 60` filter, cap ~60 paragraphs
- Print `TITLE / HEADLINE / FREE / NPARA` per job, dump full paragraphs to the JSON for the deep read

**`NPARA` is the resolvability verdict, not the HTTP code.** A 200 with `NPARA: 0` and
`TITLE: Just a moment...` is dead; a 200 with `NPARA: 60` and no JSON-LD block is fully readable
(JSON-LD absent ≠ paywalled — see the `isAccessibleForFree` caveat in SKILL.md).

**Cost discipline:** sample ~4 beehiiv links max per newsletter, never 20. Batch the Substack canonical
URLs for ALL newsletters in ONE jobs file first (2 URLs here → both 200, 60 paras each) — that's where
the content is, and it's what the triage decisions actually need.

## Substack: which domain to probe

| Probe | Result | Notes |
|---|---|---|
| `open.substack.com/pub/{pub}/p/{slug}` | 200, 60 paras | Works for SemiAnalysis AND a small personal pub (hugobowne). Reliable FIRST choice — do not degrade to subject-line triage before trying it. |
| `newsletter.{pub}.com/p/{slug}` (SemiAnalysis) | 200, 60 paras | Confirms the `newsletter.` subdomain bypass. Both variants return the same body — record one as the take's `url`, the other as a reference duplicate. |
| `{pub}.substack.com/p/{slug}` | works (documented earlier, The Signal) | Custom-domain fallback when `open.substack.com` is CF-challenged. |
| `www.{custom-domain}.com/p/{slug}` | `curl rc=6` (NXDOMAIN) | The inbox summary's guessed canonical domain is NOT authoritative. **rc=6 = DNS failure, distinct from a block** — try the next variant, don't mark the article unreachable. |

Inbox `canonical_url` field was correct here (`open.substack.com/...`) even though every checkpoint URL
was a `redirect/2/eyJ...` or `redirect/<uuid>` token. Trust the inbox for the canonical URL, verify with
a fetch before trusting it for content.

## Beehiiv: the 403 and the Cloudflare-200 are the SAME event

Probe the same tracking URL two ways and you get two different-looking failures:

| Probe | Symptom |
|---|---|
| `curl -sL -w "%{http_code} %{url_effective}"` | `403`, `url_effective` stays on `link.mail.beehiiv.com` — **no redirect chain at all** |
| fetch with bot UA via the resolver | HTTP 200, `<title>Just a moment...</title>`, `len(html)` ~ 6436 bytes, `NPARA: 0` |

Both = expired/unsolvable token. Do not retry, do not treat the 6.4KB 200 as content. **Sampled 4 of 20
links, all dead → decide the whole batch** (per-link kill-switch still applies when only Link 1 fails).

**Publication-identification fallbacks, and their signatures** (use these to tell "token expired" apart
from "wrong publication guess"):
- `hp.beehiiv.com/<slug>` → 249KB, `TITLE: Terms of Use - beehiiv` → boilerplate, per SKILL.md
- `www.beehiiv.com/t/{slug}` → 47KB, `TITLE: Page Not Found - beehiiv` → slug guess wrong
- unknown-slug host → `len(html) == 13`, empty title → host doesn't exist

All three are cheap (~1 request each) and worth firing once so the triage reason can honestly say
"publication could not be identified from any URL" — that's what licenses the topic-level assessment
when the inbox summary is thin.

## Coverage-gap probes that beat keyword grep (this run's two greenfield takes)

Both greenfield calls came from **structural** probes, not from grepping the topic name:

1. **Rich author page ≠ current.** `entities/hugo-bowne-anderson.md` is 527 lines and looks done. The
   novelty test is the **last dated `## ` section heading** (`grep -n "^## " ... | tail`) vs today's title —
   newest was Dec 18, the article is Dec 24. Page length and `updated:` date both lie; section headings don't.
2. **One-line mention in the right page = absent.** `MATCH` appeared in `entities/china-ai-industry.md` as a
   single bullet about an *April* version, and `RASA/MATCH` as one line in `entities/semianalysis.md`.
   A page that exists and even names the instrument can still have zero coverage of the *December enactment*.
   Grep the **version/release/step suffix** (bill number `S. 6088`, vote counts, `Super RASA`), not the
   family keyword (`export control`) — the family keyword always hits something.
3. **Same benchmark, different vintage.** `concepts/semianalysis-gdpx.md` existed (Nov 26) but the article
   cited entirely different numbers (Opus 5.6 61.0% chip-design vs the page's Nov 26 leaderboard). A
   same-named concept page is a **cross-link opportunity**, not a skip signal — check whether it enumerates
   the specific figures the article reports.
4. **Coined-term double-grep.** `attention surface` / `decision inbox` → 0 hits across `entities/ concepts/
   events/` AND across `raw/articles/` (only one 2024 file). Zero in both layers = greenfield new page.

## Downstream handoff note for the ingest

When one Substack post yields both a new concept page AND an author-entity enrichment, emit them as
**separate take decisions pointing at different `candidate_wiki_path`s** (here: the new concept page, and
`entities/hugo-bowne-anderson`), and list the *adjacent* pages (malleable-software, ink-switch,
eleanor-berger, the Anthropic scaling page) inside the enrichment take's `reason_ja` so the ingest batches
them. The raw digest file is only a URL dump — tell the ingest to re-fetch the canonical URL for the body
(the raw has no content; the resolver output is what carried the 60 paragraphs).
