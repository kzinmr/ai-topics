# Newsletter Triage Patterns — 2026-11-26 (run 20261126T101133Z)

> **INDEX POINTER** (SKILL.md is at the 100k cap — glob this filename from the dated-refs line): mixed-source batch where the beehiiv newsletter is 403-dead but Substack newsletters in the SAME run are fully resolvable — scan every newsletter independently; direct-domain curl recovery; SemiAnalysis Paid-post full body via `newsletter.semianalysis.com`; GDPx canonical page = `concepts/semianalysis-gdpx.md` (NOT ai-benchmarks/, distinct from gdpval); app-link → canonical via `curl -w %{url_effective}`; archive-then-raws two-commit push.

Batch: 3 newsletters / 36 candidates → 1 take, 1 reference, 5 skip rows (incl. batch-skip rows).

## Pattern A: Mixed-source batch — beehiiv 403 ≠ whole run dead

The batch contained one beehiiv newsletter (uid=942, 20 `link.mail.beehiiv.com/v2/c/` links) and two
Substack newsletters. ALL 20 beehiiv links returned HTTP 403 (batch sent ~15h before run — expired
tracking token pattern; verified with `curl -sIL` on all links, cheap HEAD requests).

**Lesson**: after concluding the beehiiv batch is dead, DO NOT let the 403 mood bleed into the other
newsletters. The two Substack items resolved fine via direct domains:
- `https://newsletter.semianalysis.com/p/evaluating-recent-model-releases` → 200, 266 KB, full 44-paragraph body
  (Paid post — the `Paid` flag did not gate the body; same as the known SemiAnalysis intermittently-accessible pattern)
- `https://open.substack.com/pub/aiweekly/p/the-lambda-gpu-credits-for-buyers` → 200, 124 KB, `<article>` had only 2 paragraphs
  (genuinely a 2-paragraph promo email — depth check confirmed skip, not extraction failure)

The `open.substack.com/pub/aiweekly/p/...` page had **no `<title>` at all** — title-based stub detection
doesn't apply; go straight to `<article>` paragraph extraction.

## Pattern B: Substack app-link → canonical domain via curl -w url_effective

To discover the canonical URL for a `substack.com/app-link/post?publication_id=X&post_id=Y` link:

```bash
curl -sL -o /dev/null -w "%{url_effective}" "https://substack.com/app-link/post?publication_id=6349492&post_id=226576253"
# → https://newsletter.semianalysis.com/p/evaluating-recent-model-releases?...&triedRedirect=true
```

The `triedRedirect=true` suffix confirms the redirect-stub resolution worked. Use this instead of guessing subdomains.

## Pattern C: Body-extraction script (cron-safe, write_file → terminal)

Reusable `/tmp/` script shape: curl the page to a file, regex `<article>...</article>`, strip tags with
`re.sub(r'<[^>]+>', '', p)`, `html.unescape`, keep paragraphs > 60 chars, and parse the JSON-LD block for
`headline`/`isAccessibleForFree`/`datePublished`. Run via `python3 /tmp/script.py` from terminal — no pipes,
no subprocess-in-execute_code. Two pages per script invocation, labeled output. Fastest way to satisfy
BODY-READING MANDATE for 2-3 Substack posts in one call.

## Pattern D: Coverage-gap verification for a paid-benchmark follow-up article

Existing `concepts/semianalysis-gdpx.md` (created 2026-11-10) only carried the single "Opus 5.5 scored 12%"
headline from a third-party mention. The SemiAnalysis official follow-up carried the full formal leaderboard
(6.2 Astra 19.3% #1, Fable 5.2 16.4%, Gemini 4 Carbon 10.9%, Neon 10.1%), methodology (14 data partners,
206 tasks, deliberate domain exclusions), cost-per-task numbers ($88/task Fable 5.2, $15,286 Neon run), and
domain-level splits. Classic "page exists but headline-only" gap → take as existing-page update (four stars),
with a downstream list of sibling pages to update (openai-astra, gemini-4-neon, fable-5, qwen-4-max, kimi-k3,
semianalysis entity).

**GDPx page routing**: SemiAnalysis GDPx lives at `concepts/semianalysis-gdpx.md`, NOT under
`concepts/ai-benchmarks/` — do not "correct" it into ai-benchmarks/ even though AGENTS.md says benchmarks go
there; GDPx is currently treated as a SemiAnalysis-product concept page. `concepts/ai-benchmarks/gdpval.md`
is a DIFFERENT benchmark (OpenAI GDPval) — do not merge them.

## Pattern E: Skip-reason quality for 403-dead beehiiv batches

When the inbox summary provides topic classification but no article bodies:
1. Cross-reference the topic against existing pages (log.md grep + concept page read) — if a same-week
   concept page covers the storyline (here: `concepts/openai-math-preprint-race.md`, created 11-25, covering
   OpenAI's math preprint wave), cite it in `reason_ja` and skip at two stars.
2. Individual skip rows for the first 3 links + ONE batch-skip row for links 4-20 keeps the decisions array
   compact (7 rows for 36 candidates).
3. Explicitly write "body unreachable / do-not-take" in the reason so downstream ingest does not resurrect it.

## Pattern F: archive + raws in two commits

`archive_triage.py newsletter --keep-reference` writes the archive file AND mutates `archive_index.json`.
If the raw newsletter digests are still untracked, the first commit (archive only, targeted `git add` of
the 2 archive paths) succeeds, `git pull --rebase` then fails with "Please commit or stash them" — harmless,
push already went out. Second commit adds the `raw/newsletters/` files. Order: archive commit + push, then
raws commit + push. Do not blanket-add `wiki/` (would sweep other pipelines' files).
