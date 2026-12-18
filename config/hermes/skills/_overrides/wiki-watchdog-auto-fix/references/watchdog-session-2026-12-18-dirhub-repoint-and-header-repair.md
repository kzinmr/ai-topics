# Watchdog session 2026-12-18 — dir-hub repoint batch + pre-existing header burial repair

## Context
Pre-run: 1 pipeline alert (`blog ingest_ok_but_triage_failed`, 5.6h), wiki_health=null, graph report from TODAY 15:09 (fresh, already adjudicated by weekly run). Outcome: 19 broken link refs fixed in 9 files, 0 needs-human, committed `d15bffcb9`.

## 1. Blog 503 STALE-FP closed in 2 cheap checks (3rd confirmation of this class)
`jobs.json` read (blog-triage error 10:27) + failed output tail → `RuntimeError: HTTP 503: Local LLM server is busy`. `triage_latest.json` still pinned to 12-16 batch (NOT self-recovered like the 12-17 case — no later batch fired). Verdict still report-only: tomorrow's 07:30 blog-triage runs against the current `blog_ingest/latest.json` run_id (20261218T100028Z, ok:True, 17 saved_articles all committed as `952465956`). Do NOT force-rerun. Key check that makes this safe: ingest checkpoint `ok: True` + raws committed ⇒ takes are not lost, just deferred.

## 2. Weekly report recs #3 (dir-hub subpage refs) — adjudicate "create subpage" as REPPOINT when a twin exists
Report recommended creating `concepts/gpt/openai-preparedness-framework` and `concepts/claude/design` subpages. Live twin check found BOTH had existing canonical pages elsewhere — no page creation needed (watchdog rule: don't create pages):
- `[[concepts/claude/design]]` (5 refs) → `[[concepts/claude-design]]` (flat page, already in index.md:1815, 5 inbound). Note `concepts/claude/design-entity.md` is a DIFFERENT page — don't conflate; index.md indexes both.
- `[[concepts/gpt/openai-preparedness-framework]]` (6 refs, all in gpt/*/system-card pages) → `[[concepts/gpt/gpt-deployment-safety-hub]]` (the in-repo OpenAI safety-docs anchor). No `preparedness-framework` page or twin existed anywhere (grep -il across concepts/).
- Bonus found by reading git-diff context (NOT in the report): bare `[[gpt-models]]` (2 refs, multimodal.md + speech.md) → `[[concepts/gpt/index]]` (indexed cluster hub, index.md:1182, title "GPT Models"). Recipe: after any mechanical link fix, eyeball `git diff` context lines for other obviously-dead neighbors on the same lines.

## 3. Log.md header was pre-buried (line 8) BEFORE this run
A sibling pipeline prepended its trending-topics entry without repositioning, burying `# Wiki Log`. My prepend script (write_file → /tmp, run via terminal) included the reposition step INLINE per the 12-14 lesson (split at header, rebuild header + blank + entry + rest; strip leading blanks) — self-healed this run. Assert `first line == '# Wiki Log'` AND `count == 1`; an H1-count-only assertion misses misplacement.

## 4. Staging discipline
Working tree had ~30 untracked junk files at repo root (brave.html, ddg*.html, gh_*.json, anom*.md — leftover search artifacts from another pipeline) + 2 modified skill files. Scoped staging via `git diff --name-only -- wiki/ | xargs git add --` kept the commit at exactly 10 wiki files; pre-commit tag validator passed without --no-verify. Report the junk to user; do not commit or delete it (not watchdog's scope).

## 5. Baseline numbers for next run
index.md 3,734 lines, validate_index exit 0, all 5 corruption counts 0; L2 pipe-prefix 0; empty wikilinks 0; tags 0 violations; hooksPath .githooks; entities 984 / concepts 1918. `wiki_health.py --json` exceeded 60s terminal timeout again — skip it, use the watchdog-healthy-baseline grep checks instead.
