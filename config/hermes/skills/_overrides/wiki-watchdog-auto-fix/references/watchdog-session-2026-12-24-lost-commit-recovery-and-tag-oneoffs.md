# Watchdog session 2026-12-24 — lost-commit page recovery + tag one-offs + blog 503 defer

## Alert (pipeline-watchdog 12:00 UTC, report 2026-12-24_12-00-44.md)
Single alert: `` `blog` chain broken: ingest_ok_but_triage_failed`` — REAL (not the 12-02/12-09
self-recovery FP): `triage_latest.json` was still run 20261223T100017Z at 17:35 while
`blog_ingest/latest.json` was today's 20261224T100054Z.
Root cause: `blog-triage` (58c2f4a7e1bd, 10:29) AND `blog-wiki-ingest` (9a7d1e3c4b20, 10:42) both
died with `RuntimeError: HTTP 503: Local LLM server is busy`. blog-ingest itself was ok (66 new /
15 saved / 5 unsaved; 3 of the 5 unsaved already recovered upstream by 10:01 commit).
**Decision: DEFER, do not hand-replay.** Per 11-13 reference, a one-off terminal 503 is report-only;
the next scheduled run clears it. Contrast with 12-22 where the APPLY path was correct — there the
triage checkpoint had already succeeded and only ingest failed, so replaying was pure bookkeeping.
Here triage itself must re-run, which needs the LLM that 503'd — hand-replaying from an agent is a
different, riskier path than letting the cron retry.

## Biggest find: 7 wiki pages created today were never committed
`git ls-files --others --exclude-standard wiki/` returned 39 untracked files. 6 of them were real
Layer-2 pages + their hub sibling, all created 2026-12-24, all with `created: 2026-12-24`
frontmatter, zero index.md hits, zero log.md hits, and 12 untracked raw articles referenced from
their `sources`:
- concepts/{agent-sandbox-isolation-tradeoffs, anthropic-crypto-notes-audit,
  fermion-research-neutrino-2, guardrail-fatigue-dec-2026, hn-lab-sentiment-tracking}.md
- events/boris-cherny-software-singularity-dec-2026.md
- concepts/claude/structured-output-rollback-dec-2026.md  (nested → hub registration, NOT main index)

**Lesson: run `git ls-files --others --exclude-standard wiki/` every watchdog run.** The
`watchdog-session-2026-09-28.md` recipe ("orphan `??` in git ⇒ commit page+raw+index") is easy to
skip because these pages are invisible to every *content* check — frontmatter is valid, tags pass,
they're just absent from git AND from index.md AND from log.md simultaneously. A page that never got
committed is invisible to wiki_health, tag_audit, and wiki_graph alike.

## Index insertion: batch-append beats alphabetical here
Concepts section had drifted so far that the whole f/g/h region was missing between
`gemini-punctual-watch-idor` and `japan-smartphone-act-one-year-results` — computing 5 individual
alphabetical anchors against a drifted section is wasted effort. Used the skill's batch-append at
the section boundary (last `- [[concepts/` line before `## Comparisons`). Events section (63) is
still clean-alphabetical, so single insert was fine there.
Afterwards: recount headers from actual section line counts (2575→2580, 62→63), re-run
`validate_index.py` (exit 0, 3788 lines), and verify every section header appears exactly once.

## Tag audit: 10 one-offs, all count==1 → bulk delete (skill Phase 3.5)
`tag_audit.py` reported exactly 10 non-SCHEMA tags, each used once, 0 composite. All deleted, no
mappings needed, audit back to 0. Two gotchas worth keeping:
- **Delete from the `tags:` frontmatter field only**, never a whole-file `str.replace()` — the same
  strings appear in titles, `related:` wikilinks and body prose. E.g. `hn-lab-sentiment-tracking`
  is the page's own slug, and `gvisor` / `agent-identity-and-reputation` appear as `[[concepts/...]]`
  related links that must survive.
- Handle both formats in one pass: block (`  - tag`) and inline (`tags: [a, b]`). For inline,
  rebuild the bracketed list rather than regex-poking commas.
- The pages I deleted tags from were themselves untracked, so `git diff --stat -- wiki/` showed
  **nothing** for them. Don't conclude the edit failed — check `git status --short <path>` /
  `sed -n '1,12p'` instead.

## Log header re-burial (again)
`# Wiki Log` was already buried at line 32 on arrival (sibling prepends). Ran the fixer, then my own
prepend re-buried it to line 28, then ran the fixer a **second time** at end of run → line 1, 321
entries, 1 H1. The "fixer LAST" rule (ref 2026-12-06) means LAST *after your own prepend*, and a
run that both repairs and prepends needs two invocations.

## Clean classes (independently verified, zero action)
index corruption 0 across all 5 patterns; L2 `|- `/`||- ` bullets 0; empty wikilinks 0; missing
frontmatter 0; all 5 section header counts matched actual. `wiki_health: null` in cron context is
expected (wiki-health job paused by design) — grep independently, never treat null as healthy.
`wiki_graph_analysis` age 146h is normal Friday cadence, not staleness.

## Staging hygiene
Repo root carried scratch junk from other jobs (`README_mn.md`, `anom*.md`, `anomco.json`,
`bhg.json`, `brave.html`) plus an unrelated dirty `wiki/SCHEMA.md` and several skill-file edits.
Staged explicit paths only (never `git add wiki/` or `-A`) so the sibling's SCHEMA.md change stayed
out of this commit; pre-commit tag validator still passed.
