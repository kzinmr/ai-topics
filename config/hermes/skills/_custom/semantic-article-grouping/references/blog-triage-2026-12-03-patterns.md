# Blog-triage patterns — 2026-12-03 (run 20261203T100030Z)

19 candidates + 1 unsaved → 3 takes, 3 references, 7 skips (13 decisions). No user
interaction (cron). Builder gated with `ast.parse`, CJK script via `write_file`→`terminal`
(no heredoc, no execute_code). archive_triage.py → 3553 total URLs, 2 targeted commits
(triage report + archive_index.json — archive_index.json shows as `M` in git status and
needs its OWN add/commit, the report commit only picks up the new date-stamped file).

## Key probe: raw file already in a rich page's `sources:` but body lacks the content

The recurring "sources listed ≠ content captured" rule bit three ways this session. The
concrete, reusable probes:

- **Modal Cyber Defense Program** (`modal.com`): `entities/modal-labs.md` already had the
  raw hash in its frontmatter `sources` AND a complete 20-line body section (benchmark
  table, HF incident, open-weights-vs-refusal thesis). → genuine SKIP (fully applied by a
  prior run). Confirm by reading the section body, not just grepping the hash.
- **Jensen Huang cluster** (3 raws: HF Committee Takeaways, Gary Marcus Enron-vibes, PBS
  prepared statement): `events/nvidia-ceo-transition-2026.md` had ALL THREE raw hashes in
  its Sources list and a detailed "Closed-door congressional testimony (Dec 1-2)" section.
  BUT the section only synthesized the **committee-side** Takeaways + Marcus op-ed — the
  **Huang-side prepared statement** (his own remarks: "did not think Alice Huang was a
  spy", "never received a defensive intelligence briefing", "never provided sensitive info
  to Alice Huang") was a real gap. So: 2 of 3 = skip (committee+Marcus captured 1:1),
  1 = take as existing-page update (the prepared statement fills the page's own gaps
  bullet "whether the recorded transcript is released... what it reveals").
  → LESSON: when one EVENT has multiple source raws, the page may have captured the
  OPPOSING side's framing while omitting the SUBJECT's own words. Grep each raw's unique
  claim (not just the shared topic) in the body before skipping.

## Greenfield-take confirmations (grep-before-take)

- **Dwarkesh "no internal-external gap" essay (24KB)**: pacing topic already has
  `concepts/ai-pacing-framework.md` (173 lines, RSI Pace Letter / licensing / RSP centric)
  and `entities/dwarkesh-patel.md` (essays log). Grep'd the SPECIFIC new claims —
  "internal/external gap", "14-day", "Situational Awareness", "Mythos", "Fable", "waiting
  period" — ZERO hits in both. Stub-adjacent-but-absent = greenfield take (★★★★★) into the
  existing pacing concept page, NOT a new page. The test was claim-level grep, not topic
  grep (the topic "pacing" obviously already exists).
- **Matthew Prince post-quantum quote (753B)**: tiny quote-post, but the EVENT (8-company
  joint statement Amazon/Anthropic/Apple/Cloudflare/Google/Microsoft/OpenAI/Oracle on PQC,
  "post-quantum = post-AI") had NO dedicated wiki page (`find *quantum*` → only
  iqm-quantum-computers.md + incidental mentions). The size guideline held again: 753B
  quote-post with real news value. Routed to enrich the adjacent
  `concepts/anthropic-lattice-cryptography-result.md` (and cryptanalysisbench / mythos)
  rather than create a page.

## Same-day blog-ingest is a FALSE consumption signal (reconfirmed)

log.md had a same-day `[2026-12-03 10:00] blog-ingest | 19 saved / 3 ingested` line at the
exact run start. `triage_latest.json` still carried YESTERDAY's `checkpoint_run_id`
(20261202...). Per the scheduling-race rule #0: a same-day `blog-ingest ... N raw articles`
commit is raw SAVING only, never triage — the batch was FRESH, triaged it. The "3 ingested"
in that line are the pipeline's own enrichments, not this triage's takes.

## Batch-skip groups that worked
- johndcook.com ×3 (math/crypto non-AI) → one batch row.
- 5 mixed non-AI (evanhahn Java/JS, nesbitt source-control, oldnewthing ×2, pluralistic
  book-review, dfarq retro console) → one batch row. body_excerpt = a parenthetical naming
  the batched domains (per the batch-skip-grouping pattern).
- unsaved_articles (Nolan/Caine tribute) → skip, body_excerpt "（unsaved_articles — 抽出不可）".
