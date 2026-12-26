# newsletter-triage 2026-12-18 — Substack-paid custom-domain recovery + teaser-vs-full accumulation gap

Run `20261218T101018Z` (5 newsletters / 120 raw links, mostly substack redirect + beehiiv wrapper noise).
Yield: 1 take, 2 reference, 2 skip. Two techniques worth keeping.

## 1. Substack PAID lead body: curl the CUSTOM domain, not the redirect/app-link URL

The checkpoint/raw candidates for a paid Substack item are all `substack.com/redirect/2/eyJ...` (OAuth,
skip immediately) and `substack.com/app-link/post?publication_id=...` (no body). The raw digest file has
**no titles, no body** — only "Link N" + URL. To read the body, build the canonical custom-domain post URL
from the inbox summary's `canonical_url` (or from `app-link`'s publication slug + post slug) and curl it
directly:

```
curl -sL -A "<desktop UA>" https://<pub>.substack.com/p/<slug>
```

This returns the full HTML (e.g. 113KB) even for a `Paid` post — BUT a genuinely hard-gated lead body may
still surface only the first 1-2 `<p>` blocks (greeting + hook) before the paywall. Distinguish:
- **Hard-gated** (e.g. `aiweekly.substack.com/p/on-gemini-neon-after-2-weeks-of-using` -> only 2 paras:
  "Hey Cool Supporter ..." + "Here's what you should know about Gemini Neon for coding:"). Treat as
  paywalled; do NOT fabricate the comparison from the subject line. Downgrade a `critical` inbox item to
  **reference** when an existing concept page already covers the topic (`concepts/gemini/gemini-4-neon.md`,
  92 lines).
- **Soft-gated** (>=20 `<p>` blocks of substance despite `isAccessibleForFree:false` flag) -> treat as free
  (existing JSON-LD-flag caveat).
- **Completely free** (e.g. `hugobowne.substack.com/p/we-gave-27-people-and-23-ai-agents` -> 70 paras).
- `<title>` is often `NONE` (JS-hydrated); rely on the `<article>`/`<p>` extraction, not the title.

## 2. Accumulation-page TEASER != full installment (new take signal)

`entities/<author>.md` for accumulating authors (Hugo Bowne-Anderson, simon-willison, seangoedecke,
george-hotz) sometimes contains a dated **TEASER** of an event — sourced from a DIFFERENT raw article
(a third-party recap) — that summarizes the very event the newsletter candidate covers in full. The teaser
looks like coverage (dated section, correct topic) but lacks the concrete claims of the full first-person
piece.

Concrete case: `entities/hugo-bowne-anderson.md` (507 lines) had a Dec-15 teaser of the AI Engineer Sydney
workshop (sourced from `raw/articles/2026-12-15_vanishinggradients_everyone-can-talk-to-the-company.md`)
that named "a model scoring 74% beat five models that scored 100%" and the UBIK extension. The Dec-18
newsletter post is Hugo's OWN full account of the SAME experiment (27 SWEs + 23 agents, 10 tools, first
agent introduced itself before the first human, N=2 to N~30 scale, verification-driven development, Matt
Honnibal Kubernetes observation). Teaser had 2-3 of these; the full article had the rest.

Test (extends the existing last-`###`-heading recency probe in
`author-entity-recency-and-twin-event-gap.md` section 1): grep the candidate's SPECIFIC numeric/structural
claims into the author page. If the page only carries a teaser (2-3 of ~6 concrete facts) sourced from a
third-party recap, the candidate's unique claims are a genuine gap -> **take as existing-page update**
(patch the dated section, do NOT create a sibling). "Source listed in the section + correct topic" != "all
of the author's own first-person claims captured."

## 3. beehiiv all-Cloudflare kill-switch (re-confirmed, NOT new)
All 20 `link.mail.beehiiv.com/v2/c/...` links for the "Meta finally delivers the AI video Sora promised"
beehiiv newsletter returned Cloudflare "Just a moment..." (HTTP 200, 6-7KB, 0 paras) on 5 sampled links
(L1/L2/L5/L8/L12). Per-link kill-switch -> no retry. Inbox rated it `high` but body unreachable -> do NOT
write any model-release claim from subject line -> **reference** anchored to existing
`concepts/ai-video-generation-2026.md`, note active-crawl/trending may pick the primary later.

## Ops (all clean, no new pitfalls)
- Builder gated with `ast.parse`; CJK via `write_file`->`terminal` (no heredoc); `R(stars,txt)` helper
  building rating with ASCII `"*"*stars`; no star glyph / no ASCII double-quotes inside Japanese literals.
- Dedup by `item_id`; sort take->reference->skip; assert body_excerpt+reason_ja present on every decision
  before save. `candidate_wiki_path` for skips = `None` (Python, not null).
- `archive_triage.py newsletter --keep-reference` -> running total 3819; targeted `git add` of the archive
  file + `archive_index.json` + the 5 raw newsletter files (newsletter-triage owns raw/newsletters, unlike
  blog-triage which must NOT sweep raw/articles). Committed 379951c20, pushed.
