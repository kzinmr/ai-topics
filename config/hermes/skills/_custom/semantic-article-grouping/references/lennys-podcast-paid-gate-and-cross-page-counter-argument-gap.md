# Lenny's Podcast: paid-gate depth cap + cross-page counter-argument coverage gap

Validated 2026-12-14 (newsletter-triage, run `20261214T101811Z`, uid=997,
" A grounding conversation on what AI is not changing | Jeff Patton",
publication_id=10845, post_id=227884920).

## Pattern 1: pure-podcast Substack with a PAID gate — body depth cap

`references/pure-podcast-substack-patterns.md` covers Lenny's Podcast as "skip
immediately, all links are audio UI". That is right for SKIP decisions but is
incomplete: the canonical post page DOES yield 30+ paragraphs of substantive
text via curl + `<article>`/`<p>` extraction (323 KB page, 34 clean paragraphs
here). The catch is that **Lenny's Podcast episodes are Substack Paid past the
takeaways list** — the free preview reliably contains:

- guest bio paragraph ("Jeff Patton is the author of User Story Mapping…")
- the bulleted takeaway list (the episode's actual theses, in the host's words)
- the full **show notes / "Further Reading"** link list
- podcast production footer

So the maximum verifiable body depth for a paid episode is the takeaways list +
show notes. Practical consequence for triage:

- A paid PM/career episode can legitimately be a **reference** (quote the
  takeaways, cite `canonical_url`), but it almost never supports a `take` —
  the argumentative body needed for page-worthy substance is gated.
- **Never mint a `take` whose substance comes only from takeaway bullets.**
  If a `take` looks tempting from a takeaway line, downgrade to reference or
  require the claim be independently verifiable.
- The **show-notes link list is the real curated-link map** for pure-podcast
  episodes (there is no body). Grep it for AI-tool / arXiv / GitHub links; here
  exactly one qualified (`jpattonassociates.com/story-mapping-claude-plugin`,
  a guest-authored Claude plugin → kept at ★★☆☆☆ reference, no new page).
  Everything else in such lists is books/Amazon/IMDb/LinkedIn/prior-episode
  self-promo → filter.
- Canonical-domain fetch works for Lenny's: `www.lennysnewsletter.com/p/{slug}`
  returned HTTP 200 with full chrome-free body. Same custom-domain pattern as
  `references/substack-custom-domain-bypass.md`.

## Pattern 2: counter-argument gap — keyword grep is not a coverage test

The inbox pre-triage summary correctly rated the episode `low` / "no existing
entity/concept page" and recommended full skip. The wiki actually held a
near-topic concept page — `concepts/ai-adoption-failures-and-enterprise-psychosis.md`
(131 lines, sections Origin / Key Dynamics / Structural Analysis / Historical
Parallels) — which the episode's thesis (AI doesn't change fundamentals; AI
just makes teams do dumb things faster; "dancing bearware" = automation that
merely looks impressive; The Slow Software Movement) would have **extended as a
counter-argument side**, not duplicated.

Two distinct false-negative sources to check before concluding "no coverage":

1. **Inbox summary's "no wiki page" claim** only reflects its own topic
   estimate. It cannot see pages filed under a different label. Treat
   "no corresponding page" from the inbox as *unverified*, not as evidence.
2. **`grep -ril "<article keywords>" concepts/` returns 0** when the existing
   page is organized around a *related* concept rather than the article's own
   vocabulary (searching "bearware" / "slow software" / "user story mapping" hit
   nothing, yet the AI-adoption-failure page was the right landing spot).

Reliable check when the article is an **opinion/stance** piece: grep the
article's **subject** (the thing being opined about — here `ai hype`,
`ai adoption`, `ai skeptic`) across `concepts/`, not the article's coined terms.
`grep -ril "AI hype\|ai adoption\|skeptic" wiki/concepts` surfaces the cluster
page. If a cluster page exists, the right action is usually a dated
counter-argument/nuance subsection + `sources:` addition, not a new page and not
a full skip.

Corollary of the existing "mentioned ≠ covered" family: **absence of the
article's coined term in the wiki ≠ absence of the topic in the wiki.** Also
**a topic page existing under an adjacent name ≠ the article's stance being
recorded on it** — check whether the page carries the article's *side* of the
debate, especially for skeptic/critique pieces where the page may hold only the
opposing framing.

## Pattern 3: PM-figure guest filter (fast reject)

Product-management guests (Jeff Patton, Marty Cagan, Teresa Torres, Sherif
Mansour et al.) are outside this wiki's person-tracking scope (LLM/agent
researchers, developers, tool authors) unless the episode is substantively about
a model, agent, eval, or dev tool. For these: no entity page, `take` never
fires, at most a reference attached to an existing AI-critique/adoption concept
page. Batch-skip the whole episode otherwise. This matches the inbox summary's
own recommendation to auto-pass Lenny's PM-focused episodes on a `low` buffer.

## Tags confirmed canonical (SCHEMA.md, for the downstream reference edit)

`ai-hype`, `hype-cycle`, `ai-skepticism`, `ai-skeptic`, `ai-critic`,
`technology-criticism`, `techno-pessimism`, `ai-adoption`, `ai-organization`,
`ai-commentary`, `product-management`, `ai-product`, `automation-paradox`,
`anti-pattern`, `podcast`, `failure-modes`, `software-quality`, `tech-debt` —
all present in the canonical taxonomy, so downstream reference edits on this
class of page need no SCHEMA.md additions.
