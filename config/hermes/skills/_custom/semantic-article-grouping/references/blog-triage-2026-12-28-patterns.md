# Blog-triage dated patterns — 2026-12-28 (run 20261228T101249Z)

Batch: 12 candidates + 3 unsaved_articles → 3 takes, 2 references, 10 skips. No same-day
triage had run (checkpoint committed by blog-ingest at 10:13, triage invoked immediately).

## 1. `git fetch` + `git show origin/master:wiki/log.md` = the authoritative same-day-dedup check

The skill says "check `wiki/log.md` for today's date FIRST". A plain `grep "2026-12-28" wiki/log.md`
against the working tree can be **stale or dirty** (sibling pipelines hold uncommitted edits, the
local checkout may lag origin). Verdict recipe used here:

```bash
cd ~/ai-topics && git fetch -q origin
git show origin/master:wiki/log.md | grep -c "2026-12-28"   # 0 ⇒ nothing consumed today
git log --oneline origin/master -5                          # see what ran since
```

Distinguishing **raw SAVING** from **triage consumption** in that log: a commit titled
`blog-ingest: <date> — N raw articles` is only raw saving (never a consumption signal); a
`wiki: blog triage report <run_id>` commit IS. Cross-check the triage JSON's
`checkpoint_run_id` vs the current run_id — different ⇒ batch is FRESH even with a same-day
blog-ingest commit. Both checks agreed here (yesterday's `triage_latest.json`, run_id
`20261227T100023Z`, 7 decisions ⇒ today's 12 candidates untouched).

## 2. Entity-page NOVELTY probe for a rich single-author page (grep the last DATED section heading)

For a prolific author with a 400-line+ entity page, filename grep proves existence, not coverage.
The decisive probe: list the dated section headings and compare the NEWEST against today's article.

```bash
grep -c '' entities/armin-ronacher.md                  # 402 lines — "comprehensive"
grep -n "^## \|^### \|2026" entities/armin-ronacher.md | tail -40
# newest dated entry = "Bob's Company (Nov 28, 2026)" → Dec 27 essay is a genuine gap → take
```

Same probe run on `entities/simon-willison.md` (1175 lines): `## Recent Notes (December 2026)`
section's last entry was Dec 26 ⇒ a Dec 27 Willison link-blog post = reference-tier append, not
skip. Applies identically to `entities/gary-marcus.md` (640 lines, newest dated = Dec 20 2027
predictions / TAPM ⇒ used to confirm the thin Dec post added nothing).

This is the same "last dated section heading vs today's title" rule as
`author-entity-recency-and-twin-event-gap.md`, here validated a third time on Ronacher
(Nov 28 → Dec 27), Willison (Dec 26 → Dec 27), Marcus (Dec 20).

## 3. Thin Substack raw ≈ tweet-embed ⇒ skip, even for a tracked skeptic author

`garymarcus.substack.com--p-breaking-anthropic-has-already-fallen--b81b3376.md` was **902 bytes**:
the raw body is the embedded tweet text ("Anthropic weighing near-$1tn round; ARR $1B Jan 2025 →
$30B Apr 2026") with no Marcus commentary — RSS extraction captured only the embed. Three
independent skip signals stacked:

1. Body depth: no argument, no data beyond the quoted tweet (BODY-READING MANDATE not satisfied
   by an embed).
2. Facts already covered: `entities/anthropic.md` has a full ARR inconsistency table with the
   2026-04-06 "$30B" row, $44B/$45B, and the contested Q3 $16.96B datapoint.
3. Author page current: Marcus entity goes to Dec 20, so no persona gap either.

Rule of thumb: **any Substack raw under ~1KB that is only a tweet/X embed + a lede sentence is a
reference at best and a skip at worst** — verify the underlying facts against the event/company
page rather than forcing a take because the headline is spicy. (Matches the 436B
`recovered_by_agent` release-link → reference precedent from 12-26.)

## 4. "Company blog is a documented company" ≠ "this post's content is covered" — greenfield via author/org zero-hits

Two Anyscale posts were takes despite `entities/anyscale.md` (136 lines, updated 3 days earlier)
and `concepts/ray.md` existing:
- "Made With ML joins Anyscale" → `find entities concepts -iname "*made-with-ml*" -o -iname "*terry-tang*"`
  plus content grep returned **zero hits wiki-wide** ⇒ greenfield subsection on a live page.
- "End-to-end LLM Workflows Guide" (42KB, 1464 lines) → `concepts/ray.md` documents Ray's
  distributed API / RL substrate / serving, but the fine-tune→eval→serving **operational
  cookbook** is absent. The test used: does the page enumerate the specific workflow items the
  article teaches? No ⇒ take (existing-page update, ★★★★☆), not "company already covered ⇒ skip".

## 5. Unsaved-article classification (2 Shorts + 1 unextracted post)

All three marked skip with `body_excerpt: "（unsaved_articles — 抽出不可）"` per the skill: the two
AI Engineer YouTube Shorts name a theme, not a novel mechanism (PR-review-at-scale; one-bash-tool
replacing agent tool stacks — both saturated in existing agent-tool-design / code-review pages),
and the simonwillison.net post had no raw. No curl rescue attempted for the Willison post because
it is a static-site-generator publishing how-to, off-scope — rescue effort should be spent only
when the title implies content that would fill a real gap.

## Builder notes (clean run, no new pitfalls)

- `write_file` → `/tmp/blog_triage_<runid>.py` + `terminal` + `python3 -c "import ast;ast.parse(...)"`
  gate: passed first try. CJK literals used 「」 for Japanese quoting and `*` * stars via an assert
  (no `★`, no ASCII quotes inside CJK).
- `archive_triage.py blog --keep-reference`: 12 candidates, 12 archived, dedup 0, total 4070. It
  printed the nested-looking `/opt/data/.hermes/home/ai-topics/...` path — `readlink -f` confirmed
  the symlink to the canonical repo, so no move performed (existing pitfall ref, applied).
- Commit was scope-staged (`git add` only the two archive paths) — the dirty tree had sibling
  sitemap-monitor Glean raws that were left untouched. Push clean, no pre-commit hook friction
  (triage JSON CJK lives outside `wiki/`, archive JSON is under `raw/` so the CJK gate doesn't fire).
