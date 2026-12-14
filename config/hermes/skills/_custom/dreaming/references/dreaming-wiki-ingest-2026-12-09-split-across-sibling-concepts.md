# Split-across-sibling-concepts coverage pattern (validated 2026-12-09)

## The new finding (complement to dual-enrichment)

The documented **dual-enrichment pitfall** covers one article spanning an *entity* page + a *concept* page (company blog → both `entities/company.md` and `concepts/model.md`). This run surfaced the **complementary case for sibling CONCEPT pages**: a single article's full content can already be comprehensively documented in ONE concept page, while the **topically-nearer sibling concept page has ZERO coverage** — and the article is not split, it just *lives* entirely under the less-obvious page.

Concrete case (2026-12-09 dreaming cycle): the **OpenAI + Anthropic joint statement on recent advances in cryptography** was already fully folded into `concepts/nsa-post-quantum-migration-advisory.md` (a dedicated joint-statement section carrying all 4 concrete claims: independently-found weaknesses in unreleased models, "math already existed", H1-2027 migration timing, Goldwasser quote, plus its own raw source). The topically-nearer page `concepts/anthropic-lattice-cryptography-result.md` — the page a keyword guess would route to first — had **no joint-statement coverage at all**. Correct action: SKIP (already covered in the distant sibling), do NOT enrich the nearer page just because its name matches the topic, do NOT create a third page.

## Why the verifier catches it but a name-guess would not

The triage engine and a naive `grep "<topic keyword>"` route to the page whose NAME matches the subject. Neither detects that the article's substance landed under a page with a *different* framing (here: the joint statement is an NSA-migration-policy story, not a "lattice-cryptography-result" story). The **mandatory Deep-Sleep verification gate** (read each candidate page's full body) is what caught it.

## Detection recipe

1. Read the article body → list its specific claims / numbers / quotes.
2. Find ALL wiki pages a keyword sweep touches: `cd wiki && find concepts entities -iname '*kw1*' -o -iname '*kw2*'` (recursive — sibling pages live in subdirs like `ai-benchmarks/`, `security-and-governance/`).
3. Read BOTH the obvious-name page AND every adjacent sibling. Grep each for the article's **unique claim string**, not the topic keyword.
4. Classify per page: if any ONE page already carries ALL the specific claims → **skip** (log the ✅ line refs in the skipped page). If claims are split across two → enrich BOTH sides with per-side framing (the existing dual-enrichment guidance).
5. Do NOT mint a new page to host a claim that already exists verbatim elsewhere — that creates the duplicate the graph-health job later has to clean.

## Outcome this cycle (for calibration)

12 triage decisions, Takes=0 / Ref=4 / Skip=8. All 4 references were gaps the same-day watchdog independently flagged as un-recorded (Earshot→`cohere-transcribe-2`, dbshare.town→`at-protocol` stub→active, Datasette JSON-API→`datasette-agent`, Willison releases→`simon-willison`) — a useful cross-signal: when today's watchdog "un-recorded" list overlaps your Pattern-E candidates, those references are confirmed genuine. Commit `b74a92400`, both hooks green, 7 files via selective staging.
