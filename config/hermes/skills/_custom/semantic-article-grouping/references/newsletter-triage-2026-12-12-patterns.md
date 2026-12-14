# Substack canonical-domain full-body recovery (newsletter triage)

Validated 2026-12-12 (`newsletter-triage` run `20261212T101025Z`). Two of four newsletters in
the batch had **no usable link in the checkpoint at all** — every candidate was
`substack.com/redirect/2/eyJ...` (OAuth, unresolvable), `app-link/post?...submitLike/comments/share`
(UI chrome), `@handle` (author profile), or `redirect/<uuid>` (email-session auth). The only
recoverable content came from **constructing the canonical publication URL yourself**.

## The recipe (one curl, no web_extract)

From the surviving `app-link/post?publication_id=X&post_id=Y` (usually Link 2) you learn the
**publication slug** from the accompanying `open.substack.com/pub/{pub}/p/{slug}` link (Link 7/8/9
= restack-comment / read-in-app prompts, same path). Then curl the canonical domain directly —
never `open.substack.com`, which returns a redirect stub:

```
curl -sL -o /tmp/x.html -w "%{http_code} %{size_download} %{url_effective}" \
     --max-time 30 "https://www.<canonical-domain>/p/<slug>"
```

Canonical domains confirmed in this batch (all HTTP 200, full `<article>` body):

| publication_id | checkpoint `source_name` | canonical domain |
|---|---|---|
| 6349492 | SemiAnalysis (subject line = article title) | `newsletter.semianalysis.com` |
| 4379299 | Ben's Bites | `www.bensbites.com` |
| 48206 | "Advice for new people in ML" (Nathan Lambert) | `www.interconnects.ai` |

Two traps this table encodes:

1. **`source_name` is the article title for SemiAnalysis** (one email per article), and for
   Lambert's piece it was the *subject*, not "Interconnects". Publication identity must come from
   the domain. A naive reader would discard "Advice for new people in ML" as non-AI career fluff;
   the domain revealed Interconnects and it became a take.
2. **The Substack handle ≠ canonical domain.** Lambert's handle is `robotic`
   (`open.substack.com/pub/robotic/p/...`) but the live site is `interconnects.ai`. Never guess
   `{handle}.substack.com`. If the canonical domain is unknown, curl the
   `open.substack.com/pub/{handle}/p/{slug}` URL and read `%{url_effective}` from `curl -w` — the
   redirect chain lands on the custom domain. That is the cheapest form of the
   redirect-stub-title-discovery pattern already in SKILL.md's HTML Fallback section (no HTML parse).

## Body extraction, and the `isAccessibleForFree` red herring

Both pages had **no JSON-LD `headline` at all** (`headline`/`free`/`author`/`desc` all printed
`None`), so JSON-LD is not even a reliable *metadata* source here. Go straight to
`<article>` + `<p|h2|h3|blockquote>` regex with `html.unescape`, drop blocks under 30 chars, dedup.
Yields: SemiAnalysis 116 blocks / 43 KB, Interconnects 43 blocks / 13 KB.

**Paywall ≠ no content.** The SemiAnalysis piece is subscriber-only past the fold, yet the free
preview alone carried ~120 substantive paragraphs and every headline number. Do not mark a piece
unassessable because it is "paywalled" — count paragraphs first.

## Save the recovered body as an L1 raw from the TRIAGE job

Triage normally only writes the checkpoint JSON. But when triage is the only job that paid the
fetch cost (canonical-domain recovery, paywalled-preview extraction), write the body to
`~/wiki/raw/articles/{date}_{source}_{slug}.md` with frontmatter (`title`, `url`, `date`,
`collected`, `type: article`, `tags: [..., newsletter, raw]`) plus an HTML comment saying it was
extracted by newsletter-triage and where the paywall cut off. Rationale: `newsletter-wiki-ingest`
re-fetching a Cloudflare-fronted Substack is the step that fails and silently drops takes; a
committed raw makes the take durable. Commit raws in the same targeted `git add` as the digests
and archive (explicit paths, not `git add wiki/`).

## Coverage-gap grep style that decided the two takes

Grep the article's **unique numeric/lexical payload**, not its topic, and report the zero-hit
count as the take justification:

- SemiAnalysis: `510k`, `22.4k`, `149k`, `million-dollar electrician`, `Sterling Infrastructure`,
  `craft worker`, `electrician` → 0 wiki hits ⇒ greenfield
  `concepts/us-datacenter-labor-constraint.md`, positioned as the **missing third leg** beside
  existing `concepts/china-datacenter-buildout` (China side) and
  `concepts/data-center-local-backlash` (political side). Rich same-topic pages in the *other*
  geography did NOT count as coverage.
- Lambert: `never sends slop` → 0 hits repo-wide, `New in ML` → 0 hits, despite
  `entities/nathan-lambert.md` being a rich 443-line page. His career/hiring-criteria material is
  a distinct methodology angle from the post-training/open-model essays the page accumulates ⇒
  **existing-page enrichment, not a new page** (`candidate_wiki_path` = the entity page).

Downgrade rule that also fired: Ben's Bites "AI debates debunked" had a full readable body with
concrete numbers (sesame-seed of water per prompt, one toilet flush = 5,500 prompts, Anthropic
$9B→$81B, $901B commitments half due by 2030), but every figure is a **re-synthesis of numbers
already in `entities/anthropic` / `events/anthropic-nasdaq-debut-2026`** ⇒ reference tier, no new
page — and do NOT create an entity page for the curator merely because one is missing.

## Inbox `importance: critical` ≠ take (uid=994, same run)

The inbox pre-triage summary rates items from **subject-line plausibility only** and names
`suggested_targets` pages to create. It cannot know whether the body is reachable or verifiable.
When all beehiiv links 403 and no publication domain is identifiable, test before forcing a take:
can you name the **issuing body, the instrument/clause, the named models, and the technical
mechanism**? If none is verifiable, skip per the degraded-path guidance and hand follow-up to
active-crawl — do not build the suggested page from subject + inbox `relevance` prose. Observed:
"ID checks for Chinese open-weight AI downloads" (inbox critical → skipped; 0/6 sampled beehiiv
links resolved, all HTTP 403 with `<title>Just a moment...` and 0 paragraphs; adjacent coverage in
`open-weights-licensing-tightening`, `distillation-accusations-as-platform-control`,
`china-mofcom-announcement-48-export-controls`).

## Builder-script hygiene (reconfirmed)

CJK `reason_ja` / `summary_ja` / `body_excerpt` built via `write_file` → `/tmp/<unique>.py` →
`terminal python3`, gated with `python3 -c "import ast;ast.parse(...)"` first. No star glyphs in
literals (`"*" * stars`), no ASCII double quotes inside Japanese strings (bare text or 「」), no
heredocs. Verified: 4 decisions, all with `body_excerpt` + `reason_ja`, downstream parse clean.
