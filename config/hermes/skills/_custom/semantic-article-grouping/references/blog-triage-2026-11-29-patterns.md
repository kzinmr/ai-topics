# Blog triage patterns — 2026-11-29 (run 20261129T100002Z)

Batch: 20 candidates, 0 unsaved. Yield 5 take / 2 reference / 13 skip (25% take — high because
two AI Engineer YouTube talks arrived as FULL transcripts, not unsaved_articles).

## 1. AI Engineer "YouTube" candidates are NOT always unsaved_articles

The checkpoint's `unsaved_articles` array was empty, yet two `source_name: "AI Engineer"`
candidates had `raw_path` files on `youtube.com--watch-...` with `format: youtube_transcript`
and 10-11 KB of full transcript text. So the "skip AI Engineer YouTube talks" rule from
`unsaved_articles` DOES NOT apply when a raw transcript file exists — read it and triage on
merits. Check `wc -c` on the raw first; do not batch-skip by `source_name == "AI Engineer"`.

Transcript talks carry the highest quantitative density of any blog source in this pipeline
(65% judge accuracy, 500-step offline eval, 37,000 shadow-mode decisions, 623 vs 294 detection,
1,081-run reproduction, 10x/40x cost-speed). Rate them as event-grade primary sources.

## 2. Jev / System One concept cluster is saturated — check before creating

`grep -l "Jev" concepts/*.md` returned 10+ files; the canonical page is
`concepts/system-one-models.md` (tags include `jev`, 9 sources). New Jev-adjacent talks should
first be assessed as updates to that page (Workday UI→DB talk = take-as-update).
Exception found: an article whose *subject is the failure of the LLM judge itself* (Quantitative
judge audit: judge accepted 118 steps it should have sent back; judge preferred the agent's
"story" over tool "receipts") is a distinct concept even though Jev appears as the solution.
Zero hits in `concepts/system-one-models.md` and `concepts/llm-trace-judge.md` for that audit
data → new page `concepts/llm-judge-failure-modes.md`.

## 3. Opposing-thesis pair across pages: Goedecke vs the System One page

`entities/seangoedecke-com.md` had 14 Nov/Oct/Aug essay sections but `grep "smarter model"` /
"smartest model" / "model selection" = 0. His "Just pick the smarter model" (pay per-token not
per-solution; 5x price at 1/10 tokens = 2x cheaper; intelligence is a quality not quantity
difference) directly contradicts the "use cheap System One for trivial steps" thesis recorded in
`concepts/system-one-models.md`. Same author can hold both — record as contested pair with
cross-wikilinks, not as a correction.

## 4. Domain-migration duplicate raws (justine.lol → jart.dev)

Justine Tunney's corpus moved to `jart.dev`, so blog-ingest re-fetched 2023-2024 evergreen essays
(`matmul` = "LLaMA Now Goes Faster on CPUs", Mar 31 2024) as if new. `entities/justine-tunney.md`
already lists `raw/articles/justine.lol--matmul--95d4772b.md` in sources and has a dedicated
"CPU Matrix Multiplication (84 Kernels)" section. Detection: read the DATE line in the body (raw
frontmatter `fetched_at` is always today). Same for `mutex`/`lex`. Only `jart.dev/history/`
("AI Training Shouldn't Erase Authorship", Aug 2024) was a genuine gap — the entity page is
pure-engineering (Overview/Key Projects/Key Technical Contributions) with ZERO record of her
AI-licensing/authorship stance (Claude cannot name his code; Presidio scrubs git metadata as PII).
Lesson: for systems-programmer entities, an opinion essay is greenfield even when the technical
page is rich.

## 5. Non-AI batch composition (13 skips in one batch entry)

johndcook.com x4 (pure math: elliptic-curve "ETH" refutation ≠ crypto, graph robustness,
equiangular lines, "Cryptography in the Age of AI" with no concrete data), nesbitt.io package-mgmt
weekly (Hex.pm CVE-2026-129514 pre-auth decoder RCE — security but zero AI), construction-physics
reading list, Doctorow pluralistic (arbitration clauses, no AI), shkspr theatre review, dfarq
booter games, berthub RPi temperature. Collapse into one batch-skip row with a collective
body_excerpt to keep the decisions array compact (9 rows for 20 candidates).

## 6. Same-day dedup check outcome

`grep 2026-11-29 wiki/log.md` → empty (blog-wiki-ingest had not run). `triage_latest.json` carried
`checkpoint_run_id: 20261127T100017Z` (2 days stale) → not a valid dedup source. Note log.md line 27
mentions Willison "datasette-charts" skip on the 28th, but `grep datasette-charts-pie` = 0 in both
log.md and `entities/simon-willison.md` → the pie plugin is a real (if tiny) gap → reference, not skip.
