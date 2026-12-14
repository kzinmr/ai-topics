# Entity-creation ingestion gotchas (blog-ingest 2026-11-28)

Four rules learned creating `entities/daniel-kokotajlo.md` + `entities/ege-erdil.md` and triaging
the 2026-11-28 blog-ingest batch. All four are decisions the agent has to make *before* writing,
not after the commit hook bounces.

## 1. The AI-relevance grep is a floor, not a verdict

Usual skip check for a saved raw:

```bash
grep -c -iE "openai|anthropic|claude|gpt|llm|agent" <raw>
```

Historically 0–4 hits ⇒ "no AI content, leave to blog-triage archival". **This false-fires on
essay-style link-posts that bury the AI thesis under history or analogy.**

Verified counter-example (2026-11-28): `pluralistic.net/2026/11/27/taylor-made` scored **2** on the
grep, yet the post is entirely about why bosses buy AI — Doctorow maps Frederick Winslow Taylor's
"scientific management" con onto the modern AI sales pitch, and the body contains the explicit
marker *"In case you have any doubt, yes, this is a post about AI."* Ingested as a Core Ideas
subsection on `entities/pluralistic-net.md`; a grep-based skip would have lost it.

**Rule:** a low grep count means **read the first ~40 body lines**, not skip. Look for:
- an explicit thesis marker ("this is a post about AI", "the AI pitch", ...);
- a named model/lab doing *argument* work, not appearing in passing;
- an AI-prediction or AI-adoption claim.

Skip only when AI terms are absent **and** the thesis is demonstrably elsewhere (computing history,
math puzzles, gadget reviews, foreign-language gov IT, kernel security bulletins). Record the
one-line reason in the log entry either way, per the 2026-11-25 practice.

## 2. New person entity from a single source: carry a confidence note

Common shape: an ingested episode/post features a guest who has no wiki page, and the only source
in hand is that one episode. Create the page — but do not let a plausibly-reconstructed bio table
harden into "fact" that a later run cites.

Pattern that worked (`entities/ege-erdil.md`, built from one Dwarkesh episode):

- frontmatter `confidence: medium`
- a blockquote **Confidence note** immediately after the infobox, splitting fields by provenance:
  > **Confidence note.** This page is built primarily from a single podcast appearance
  > (Dwarkesh Patel, Nov 27, 2026) plus widely reported public facts about *AI 2040*. The biography
  > table above and the co-author list are the parts most in need of primary-source verification;
  > treat the positions section as the well-sourced core.
- Record falsifiable predictions **with their scoring date** ("2027: AIs that beat any Steam video
  game — score in December 2027") so a later run can close them out.
- Add a "Reception and caveats" section naming the strongest objection to the subject's own claims,
  so the page isn't an uncured advocacy sheet.
- Cross-link the counterpart entity both ways (Kokotajlo ↔ Erdil), and give the *shared* substance
  on the concept page (`concepts/ai-rd-acceleration-doubling.md`), leaving the entity pages carrying
  only what is about the person.

Contrast: `entities/daniel-kokotajlo.md` had multiple independent public sources on top of the
episode, so it got no confidence note. The note is for single-source provenance, not for
"uncertain person".

## 3. Pre-commit tag taxonomy: swap the tag, never `--no-verify`

`.githooks/pre-commit` blocks any commit whose staged wiki pages carry a tag absent from
`wiki/SCHEMA.md`'s taxonomy (~1175 canonical tags). It prints the offending file + tag and lists
three fix options; the `--no-verify` line is labelled emergency-only — do not use it.

Known non-canonical near-misses:

| Rejected | Use instead |
|---|---|
| `open-weights` | `model`, `ai-economics` |
| forecaster-ish ad-hoc tags | `ai-forecasting`, `ai-risk`, `metr`, `economics` |

Fix by swapping the tag. Do not add a new SCHEMA.md tag to satisfy a single page — that's the tag-audit
job's territory, and an unnormalized tag survives to confuse later ingest runs.

A successful commit prints `✓ wiki/index.md clean (N lines)` and
`✅ Tag validation passed — N files, all tags in SCHEMA taxonomy`. Treat that output as proof the
hook ran; a silent commit means the hook did not fire.

## 4. Sibling-write `_warning` from `patch` on hot wiki files is routine

`patch` on `wiki/index.md`, `entities/simon-willison.md`, `entities/dwarkesh-patel.md`,
`concepts/ai-rd-acceleration-doubling.md` and other hot pages returns:

```
"_warning": "... was modified by sibling subagent '<uuid>' but this agent never read it.
              Read the file before writing to avoid overwriting the sibling's changes."
```

This fires on *"a sibling wrote it and I didn't read it **this session**"* — not on an actual
clobber. Parallel wiki cron jobs (dreaming, trending-topics, x-accounts-scan, active-crawl) touch
these files constantly.

**Do not** reflexively `read_file` a 1100-line page. Instead:

```bash
cd /opt/data/ai-topics && git diff --stat <file>
```

Confirm a **pure insertion** (N insertions, 0 deletions). Proceed. Investigate only if deletions
appear — that's the case where a sibling's content was actually dropped.

## Index placement for new person entities

Alphabetical by file slug within the `## Entities` section. Find the neighbourhood with
`grep -n "entities/<prefix>" index.md` and insert after the closest preceding slug
(`daniel-kokotajlo` after `daniel-miessler`, `ege-erdil` after `eli-thegreenplace-net`). Keep the
one-line summary dense enough to be a triage target later — a bare name wastes the index row.
