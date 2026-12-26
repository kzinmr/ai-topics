# Newsletter triage patterns — 2026-12-22 (run 20261222T101106Z)

Batch: 3 newsletters / 60 candidates → **4 takes, 4 references, 52 skips**. Sources: beehiiv
uid=1023 ("The next Claude won't help outsiders build AI like Claude", 20 `/v2/c/` wrappers),
Lenny's How I AI (pub 10845, "Opus 5.6 & Sonnet 5.6 review"), Vanishing Gradients
(pub 2632531, "The Industrial Benchmark Complex and Data Science for AI").

---

## 1. Model-generation gap probe: grep the GENERATION SUFFIX, not the product name

The batch's highest-value take came from a probe the keyword-coverage section doesn't describe.
`concepts/claude/` contained a rich family tree (`opus-5.md` 107 lines, `sonnet-5.md` 143 lines,
plus `opus-4-6/4-7/4-8`, `sonnet-4-6`, `sonnet-5`) — all the right *filenames*, so a
family-name grep says "well covered." But **no page mentioned "5.6"**, and `log.md` had no
release notes for it either (only an incidental TestingCatalog route observation).

Probe that found the gap:

```bash
grep -rl "Opus 5.6" --include=*.md .   # only raws + 2 entity pages, zero Layer-2 pages
grep -rl "Sonnet 5.6" --include=*.md .
grep -n "5\.6" wiki/log.md | head      # no release entry → never ingested
```

**Rule:** for a new version of an existing model family, grep the *generation string*
("5.6", not "Opus") across `entities/ concepts/ events/ log.md`, and confirm the ancestor
pages have zero mentions. Rich ancestor pages are not coverage of the child generation.
(Related: `blog-triage-2026-11-18-patterns.md` GPT-6.2 Astra/Sol greenfield case.)

## 2. Same-coined-term second episode = EXISTING-page update, not a new page

`concepts/benchmark-industrial-complex.md` (35 lines, `updated: 2026-12-03`) carried only the
Dec 2 episode's Husain teardown (broken graders / test memorisation / weighting-dependent
rankings). The Dec 22 episode reuses the *same coined term* but adds ~9 concrete facts absent
from the body (Wikipedia 300+ language task evals, agent silently truncating at word 300,
trace triage via tool-call/turn/latency counts, sort-by-private-score, "Hell no, I'm not
sharing my traces", confusion-matrix threshold design, avoid-user-simulation, analytics-after-AGI).

The inbox summary pushed this toward a brand-new page (it suggested
`concepts/industrial-benchmark-complex.md`). **The coinage match should have routed it to the
existing page as a dated subsection first.** Only genuinely orthogonal methodology (agent-trace
triage as a standalone practice) justified a new `concepts/agentic-eval-engineering.md`.

**Rule:** when a newsletter's thesis reuses a term already coined/owned by a wiki page, grep the
exact term, read the whole existing page, and prefer a dated "## 2026-12-22 episode" subsection.
Create a new page only when the article's *mechanism* (not its label) is uncovered elsewhere.
Also: 35-line `status`-less pages behave like stubs — treat as ★★★★☆ update targets.

## 3. Beehiiv `/v2/c/` Cloudflare wall — 3-link sample then stop (uid=1023)

All 20 links were `link.mail.beehiiv.com/v2/c/...`. Sampled Links 1, 2, 3: **every one HTTP 403
with `<title>Just a moment...</title>`** (6.3–7.4 KB challenge bodies). Per the per-LINK rule,
testing 2–3 distinct links is enough to conclude the whole newsletter is walled; do not burn the
remaining budget on links 4-20.

Then the **downgrade-to-already-captured-reference** move (see §4) is the correct output — NOT a
skip and NOT a take off the subject line.

## 4. Unreachable body, verifiable subject → check today's sibling raws, then reference the
##    existing page that already covers the event

Subject "The next Claude won't help outsiders build AI like Claude" was unverifiable from beehiiv,
but the same event was already a first-party raw on disk from the blog pipeline:
`raw/articles/simonwillison.net--2026-dec-21-claude-5-6--43fee926.md` (McCandlish's
"we'll block research on LLM pretraining … compute multipliers" quote, MITNC-1.0 license).

```bash
ls -lt raw/articles/ | head -20      # same-day first-party coverage of the same event
grep -ril "pretraining block" concepts/ | head
# → concepts/anthropic-ai-rd-safeguards-pretraining-blocks.md (detailed, 12-21 trending-topics)
# → concepts/mitnc-no-claude-license.md, concepts/model-distillation.md
```

Decision: `reference`, `candidate_wiki_path = concepts/anthropic-ai-rd-safeguards-pretraining-blocks.md`,
`body_excerpt` = a parenthesised note stating the body was unreachable + which raw confirmed the
subject claim. The inbox had rated this "high" with 4 suggested pages including a NEW
distillation-policy concept — that would have duplicated three existing pages from an unread body.
**Pattern: inbox "importance: high" + unreachable body + same-day first-party raw ⇒ reference
targeting the existing page, never a subject-line take.**

## 5. Custom-domain canonical fetch beats open.substack.com (both pubs, HTTP 200)

Both Substack posts fetched full bodies via direct custom domain + `<article>`/`<p>` regex, no
redirect-stub step needed:
- `https://www.lennysnewsletter.com/p/how-i-ai-opus-56-and-sonnet-56-review` → 13 substantive paras
- `https://hugobowne.substack.com/p/the-industrial-benchmark-complex` → 26 paras (full transcript
  recap with per-quote bullets — the recap bullets are the richest triage payload)

Script pattern (cron-safe: `write_file` → `terminal python3`, never `curl | python3`): UA string,
`re.search(r'<article.*?</article>')` with whole-HTML fallback, strip tags on
`p|h2|h3|li|blockquote`, keep paras > 60 chars, also parse JSON-LD for `headline` /
`isAccessibleForFree` / `datePublished`. External-link filter must include the publication's own
domains so only true curated links survive.

## 6. Sponsor links are never takes

`exa.ai/howiai`, `givedirectly.org/howiai` (How I AI sponsors) and `maven.com/parlance-labs/evals?promoCode=hugo-2026`
(course upsell) are promo/commerce — skip ★☆☆☆☆ even though the inbox listed the sponsors. Podcast
network chrome (YouTube / Spotify / Apple Podcasts episode links) is likewise noise; the episode
URL is not a wiki source when a written recap exists.

## 7. Housekeeping that went clean (reuse as the happy path)

- Checked `raw/inbox/newsletter-ingest/<run_id>-triage.json` FIRST — same `run_id` as the
  checkpoint, so publication ids and canonical URLs came free.
- Builder gated with `python3 -c "import ast;ast.parse(open(p).read())"` before execution, written
  via `write_file` to `/tmp/nl_triage_20261222.py` (CJK-safe, no heredoc). Helper took
  `stars` as int and built the rating with `"*" * stars` — no `★` glyph in literals.
- Deduped on `item_id` (not `url`) — URL dedup would have collapsed the 52 noise items and the
  same-newsletter takes.
- `archive_triage.py newsletter --keep-reference` printed an apparently-nested
  `/opt/data/.hermes/home/ai-topics/...` path — that is the **symlink**, not a bug; did not move it.
  `dedup_skipped: 50` of 56 was expected (prior runs archived the same UI-noise URLs).
- Targeted `git add` of the 3 raws + inbox summary → commit → archive commit → `archive_index.json`
  commit → push. Three commits, working tree clean.

## Yield baseline for a 3-newsletter batch
4 takes / 4 references / 52 skips. Takes came almost entirely from the two resolvable Substacks;
the walled beehiiv contributed 1 reference + 19 skips. When 1 of 3 sources is Cloudflare-walled,
expect ~1/3 of the usual take yield, not zero.
