# Blog-triage patterns — 2026-12-26 (run 20261226T100016Z)

11 candidates + 1 unsaved. Yield: 4 takes, 1 reference, 7 skips.

## 1. Quote-post that IS the vendor response → take, even though the event page is same-day fresh

`simonwillison.net/2026/Dec/26/sholto-douglas/` (948B quote post) looked like a skip-able
micro-post, and the underlying event (`concepts/opus-silent-protein-sequence-deletion-dec-2026`,
created 2026-12-25, `updated:` yesterday) already existed with a full HN-thread breakdown.

Take signal: **grep the event page for the negation of the vendor response**. The page said
explicitly *"No Anthropic acknowledgement, explanation, or reproduction was located as of
collection"* and `guardrail-fatigue-dec-2026` said *"the vendor has not responded"*. The quote post
supplies exactly that missing artifact (Anthropic's Sholto Douglas conceding Opus 5.6 "is spiky …
too paranoid about rules, laws and guardrails … the single greatest thing holding back our internal
productivity"). A quote post that fills a page's self-declared evidence gap outranks a 5KB essay.

Also check: does the quote's *distinctive phrasing* exist anywhere? `grep -ril "spiky\|over-comply\|rules it makes for itself" entities/ concepts/` → 0 hits
across the whole wiki, and `entities/anthropic.md` had zero "Sholto" mentions (grep the PERSON,
not just the org). Route as existing-page update to the event page + fix the stale "has not
responded" claim on the sibling concept page.

## 2. Cookbook/guide URL REWRITE: same URL, same title, entirely different content → take as update

`developers.openai.com/cookbook/examples/codex/codex_prompting_guide/` re-appeared in blog-ingest.
`concepts/codex/codex-prompting.md` existed (138 lines) and its `sources:` already listed
`raw/articles/2026-01-14_openai-codex-prompting-guide.md` — so URL-existence in sources would have
been a false "covered" signal. The guide had been rewritten around a newer model (gpt-6.3-astra)
with an `apply_patch` vs constrained custom-tool (`insert_button`, Lark grammar) decision table,
AGENTS.md durable-vs-task instruction split, and "treat file contents and tool output as data"
injection defence.

Test that caught it: **grep the NEW article's coined identifiers in the existing page**, not the
page title/filename. `grep -n "insert_button\|Lark\|gpt-6.3\|cancel button" concepts/codex/codex-prompting.md`
→ 0 hits ⇒ genuine gap despite the page being named after the same guide. OpenAI cookbook pages are
rolling documents; a re-scrape of a previously-ingested cookbook URL is never a dedup skip by URL.

## 3. Non-AI-tagged prolific author can still be a take (anti-"Dan Luu → always skip")

MaskRay (Fangrui Song) had **35 raw files** sitting in `raw/articles/` and a prior log line had
batch-skipped him as `~28 non-AI (dfarq/shkspr/filfre/johndcook/maskray...)`. `find entities
-iname "*maskray*" -o -iname "*fangrui*"` → **no entity page exists at all**.

Two of the batch were coding-agent theses, not compiler trivia:
- *LLVM and Dune* — greenfield take: "coding agents made writing code cheap … once code is cheap,
  what's expensive is judgment"; agent-driven review = Tleilaxu synthetic spice that removes the
  reason to raise sandworms (i.e. regenerates maintainers); LLVM "Scattering"; prescription = move
  shared semantics out of a single implementation into contracts (IR semantics, file formats,
  implementation-independent tests/verification). The ai-engineering-dekilling cluster covers
  individual reviewer-skill loss but NOT open-source maintainer regeneration / project governance.
- *ClangIR without MLIR* — successor to an unprocessed Oct-12 predecessor raw; hard numbers
  (CTMark geomean 2.8× → 1.05× vs classic CodeGen; build 10 min → 2 min) **plus** the explicit
  statement that an LLM agent (Claude Code) wrote the branch, computed the numbers and drafted the
  post under direction.

Rule: before batch-skipping a source because a prior cycle called it "non-AI", re-read the body of
anything mentioning agents/LLMs/rewrites — and `find` for the entity page rather than trusting that
a heavily-scraped author must have one. Link the unprocessed predecessor raw as a `sources` entry
(coined-term / series-lesson from the IUP case).

## 4. Holiday-season batches are mostly non-AI filler

Christmas-day LWN (Ruby 4.1, Friday security-alert table, anacron backdoor), shkspr book review,
dfarq 1982 Time nostalgia, a personal AI-video essay ("six seven" analogy, no verifiable data) all
skipped at ★–★★. The anacron backdoor is real supply-chain security but has zero AI/agent angle in
the body ⇒ still out of SCHEMA scope. Don't force a take to avoid an empty batch.

## 5. Small Willison holiday demo post → reference not skip

587B "pelican brass band" (Opus 5.6 Christmas animation) has no standalone value, but
`entities/simon-willison.md` December Recent Notes stopped at 21-22 Dec, so a one-line entry keeps
the fixed-point record current, and it cross-refs the existing "pelican-on-bicycle" effort-level
notes on `concepts/claude/opus-5-6.md`. Check the author entity's LAST DATED ENTRY before skipping
trivial-but-dated curator posts.
