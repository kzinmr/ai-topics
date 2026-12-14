# Blog-triage dated patterns — 2026-12-05 (run 20261205T100049Z)

Yield: 13 candidates + 7 unsaved → 4 take / 1 reference / 8 skip. No URL resolution needed (blog batch).

## 1. Same-day unsaved-article recovery is a FIRST-CLASS skip signal

The `unsaved_articles` array in a blog checkpoint can be recovered by a **separate same-day
job** that ran minutes BEFORE triage. In this run, a `blog-ingest | unsaved-article recovery`
log entry (10:01–10:03 UTC, this checkpoint generated 10:01) had already:
- saved the recovered raws into `wiki/raw/articles/` (visible via `ls -lt | head`)
- enriched `entities/openai.md`, `entities/sierra.md`, `entities/lcamtuf.md`,
  `entities/construction-physics-com.md`

So 4 of 7 `unsaved_articles` must be skipped as "already captured by today's recovery".
**Procedure**: before assessing `unsaved_articles`, run `ls -lt wiki/raw/articles | head -25`
and read today's `log.md` entry for the word "unsaved-article recovery". If the recovery ran,
those items are already decided — batch-skip them with the log entry as evidence. This is a
different dedup axis from the existing "unsaved rescue exception" (curl-recoverable plain blogs):
rescue applies when NO prior job touched them.

## 2. "Promised post" follow-up = high-value take; grep the PROMISE text, not the new title

Giles Thomas published "The GradScaler implosion" — the post he had *teased* in the November
"yak-shaving" post. `entities/gilesthomas.md` had a dated section explicitly parked as
"observation with an **unpublished** explanation, not an established AMP failure mode".
When the promised post lands, that caveat section is a guaranteed gap and the take is an
existing-page update (★★★★☆).

Detection recipe: grep the author entity page for promise verbs against today's titles —
`grep -inE "plans? to write|will write|promised|upcoming|in a later post" entities/<author>.md`.
Then compare the promise text's subject to today's article title. Match → take, and instruct
downstream ingest to REPLACE the "unpublished observation" caveat with the published mechanism.

## 3. Tiny X-clip raws (693B, 2 lines) can still be TAKES on an actively-tracked event

`x.com--acyn-status-...md` (693 bytes, "Warner: … Huang: I did not.") came via Daring Fireball.
Small size is NOT a disqualifier when:
- the underlying event already has a rich page (`events/nvidia-ceo-transition-2026.md`, 201 lines),
- AND the clip is a direct on-the-record Q&A exchange,
- AND **grep the specific participant name in the event page** — `Warner` had 0 hits there and
  0 in `entities/jensen-huang.md` even though the page already covered Trump's NVDA trading and
  Lutnick's testimony.

The deciding test is per-claim grep of the *person/quote* inside the existing section, not whether
the broad topic area is covered. Downstream instruction: a dated one-paragraph subsection quoting
the exchange is enough — do not create a page for a 2-line clip.

## 4. Quote-posts below the take bar: reference tier, not skip

Simon Willison's Lawrence Lessig quote-post (1,047B, body = the quote only, no original article
text). Topic (AI-shaming double standard vs staff-written speeches) greps **zero** in wiki —
greenfield topic — but the raw carries no article body, so BODY-READING MANDATE isn't satisfied
for a new concept page. Correct call: `reference`, with a dated one-line entry in
`entities/simon-willison.md` Recent Notes, flagged as seed material if an AI-disclosure/stigma
concept page is ever created. Generalizes the existing author-quote dedup rule to the case where
the topic is NOT covered: absence + thin raw = reference, not take and not skip.

## 5. Vendor case studies = takes on the PLATFORM entity page, labelled vendor-run

Modal's Kepler case study is marketing content, but the numbers are first-of-kind for the wiki
(fine-tuned classifier 94% vs frontier 38–46%, $0.0014/document vs $185 frontier, 250k tok/s on
one H100, FP8 TensorRT-LLM cold start 32s→8s). `entities/modal-labs.md` (298 lines, multiple
prior case studies) had 0 Kepler mentions → take as existing-page update. Rule: judge company-blog
case studies on whether the platform entity page already has sibling case studies; if yes, a new
one is a normal ★★★★☆ update — and always tag figures as vendor-reported.

## 6. Stale `triage_latest.json` check (reconfirmed)

`checkpoint_run_id` in `triage_latest.json` was `20261203T100030Z` (2 days old) while the
checkpoint run_id was `20261205T100049Z` → batch genuinely fresh. Always compare run_ids rather
than trusting a same-day `wiki: blog-ingest … N raw articles` commit — that commit is raw SAVING
only, never triage (see `blog-triage-2026-12-01-applied-batch-missing-triage-recovery.md`).

## 7. Hygiene (no new failures, all pre-existing guidance worked)

- CJK builder: `write_file` → `/tmp/blog_triage_<date>.py` → `ast.parse` gate → `terminal`.
  Built the star rating with `"★" * stars` inside a helper and it passed lint + ast — the ban is
  on heredocs, not on the glyph in a written file. Embedded ASCII double quotes inside CJK
  literals were avoided by using full-width 「」 — still the safe default.
- `archive_triage.py blog --keep-reference` printed `/opt/data/.hermes/home/ai-topics/...`
  (symlink, not a nested path) — correct output, do not "fix".
- Targeted `git add` of the archive JSON + index only; untracked newsletter raws left untouched.

## Coverage-check notes worth remembering
- Duplicate entity filenames can exist as redirect stubs: `giles-thomas.md` (11 lines,
  `status: redirect`) vs the real `gilesthomas.md` (240 lines). `ls entities | grep -i name`
  surfacing 2 files → read the frontmatter `redirect:` field before choosing the write target.
- `Concepts` grep for `mixed-precision` returns many false positives
  (`mixed-precision-mixed-accelerator-rl`, `nano-banana-2`, …). Grep the exact mechanism token
  (`GradScaler`) across the whole wiki instead — 1 hit (the raw itself) = genuine gap.
