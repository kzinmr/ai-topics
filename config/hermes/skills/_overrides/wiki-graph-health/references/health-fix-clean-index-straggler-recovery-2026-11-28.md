# Health-fix run on a clean index: straggler recovery (2026-11-28)

Session: wiki-health-fix cron, 2026-11-28. Index.md fully clean (0 pipe/line-number/triple/space, validate_index.py exit 0), wiki_health.py --json 0 errors / 0 orphans / 1 slug-length warn. The real deliverable was NOT corruption fixing — it was recovering uncommitted output left behind by concurrent ingest pipelines.

## What was actually actionable

`git status --porcelain -- wiki/` showed 22 dirty/untracked files from earlier active-crawl / triage batches that had failed to commit their own output:

- 7 tracked-and-modified pages (openai, anthropic, kimi entity enrichments; notion-mcp, recursive-self-improvement, ai-assisted-self-hosting-renaissance, complexity-theory-ai-breakthrough-2026-11 concept enrichments; triage archive_index.json)
- 5 untracked new concept pages + 9 untracked raw articles (all already registered in index.md by the upstream job — the index entries existed while the files themselves were untracked; verify per-case)

## Recovery recipe

1. `git diff -- wiki/` — scan for corruption classes in the straggler edits:
   - frontmatter intact: `head -c 5 "$f"` starts with `---`
   - every NEW wikilink in added lines resolves: `git diff -- wiki/ | grep '^+' | grep -oP '\[\[[^\]|]+' | sed 's/\[\[//' | sort -u` then `[ -f wiki/$slug.md ]` per target
2. Untracked concept pages: check frontmatter + index registration per page:
   `grep -q "\[\[concepts/$s" wiki/index.md && echo indexed || echo NOT-indexed`
3. Scope-stage only wiki paths — never `git add -A`:
   `git add -- $(git diff --name-only -- wiki/)` then `git add -- wiki/` for untracked
4. Commit + push. Pre-commit tag validator passed normally (no `--no-verify` needed); all tags were already SCHEMA-clean since the upstream job authored the pages.
5. Verify `git status --porcelain -- wiki/ | wc -l` == 0.

## Other verified facts

- Triple-bracket (`[[[`) hits in `log.md` / `log-2026-*.md` are prose (backtick-quoted examples), not corruption. Exclude log files from corruption scans (already the rule for `|- [`; same applies to `[[[`).
- No-frontmatter scan across entities/concepts/comparisons/queries/events: 0 (baseline clean).
- `fix_log_header_burial.py` lives at `~/ai-topics/config/hermes/skills/_overrides/wiki-graph-health/scripts/` (NOT `~/.hermes/skills/...`). After any cron-mode log.md prepend, `grep -n '^# Wiki Log' wiki/log.md` — line >1 means buried, run the fixer LAST, then commit log.md separately.
- `wiki_health.py --json` exceeded the default 60s terminal timeout (exit 124). Re-ran with `timeout=320`, completed fine. The 0.28s figure applies only to the fast `--json` path under some conditions; budget 300s.
- The 17:35 watchdog-fix job had already repaired the day's index corruption before this 17:50 health-fix run — the report-claims vs live-grep discrepancy is expected; verify-then-act, log what was already fixed upstream.
