# Triage self-archives and claims full processing while takes were never applied

Validated 2026-12-21, blog pipeline run `20261221T100355Z`.

## Symptom

blog-wiki-ingest cron starts with a pre-run script `ok:false` ("failed to parse JSON response from blog-triage output" — the markdown wrapper, known false alarm; `triage_latest.json` was valid). The triage job's own report claimed complete processing:

- 📦 Triage JSON saved + all fields verified
- 📦 Archive: 9 items → `wiki/raw/archived/triage/blog/2026-12-21_20261221T100355Z.json` (running total printed)
- 📦 Commit `db913dc1e` pushed
- "同日重複なし" assertion

But **none of the 4 takes had been applied to any wiki page**.

## Detection (do this before editing anything, ~3 commands)

1. `triage_latest.json` `checkpoint_run_id` matches the checkpoint batch → batch is fresh, triage ran.
2. `git show --stat <triage commit>` — if the diff contains ONLY `wiki/raw/archived/triage/.../....json`, the takes were never applied. This is the decisive check.
3. Per take, grep the raw-hash suffix (e.g. `464c6f9b`) in `candidate_wiki_path` — 0 hits = unapplied. Also check `updated:` frontmatter date and `## ` section headings for staleness (e.g. george-hotz's newest dated section was Dec 15 while the take was a Dec 20 post).

## Key lesson

This is the strongest variant yet of the "log/claim ≠ applied content" family:

- `wiki/log.md` had NO entry claiming the takes were applied (so the usual "check log first" heuristic gives no false positive, but also no detection — the absence of the ingest log entry combined with an archive-only triage commit IS the signal).
- The triage report's own processing-credentials section (commit hash + archive counts) is NOT evidence of page edits. A triage run that self-applies is possible in this codebase, so "did triage already apply my takes?" is a real question — answer it with `git show --stat` + raw-hash greps, never with the report text.

## Recovery execution notes (worked cleanly)

- Applied all 4 takes + 1 page-targeted reference via `read_file` → `patch` (never `write_file` on 40+ line pages), each with: dated `### / ## ` section, verbatim key quotes, continuity paragraph, raw-path source line, frontmatter `updated:` + sources entry.
- `updated:` dates bumped to run date on all touched pages; index.md one-line description refreshed for the enriched concept page.
- log.md prepend via `/tmp` script anchoring on the first `## [` line (log.md has no H1 title line — never anchor on `# `).
- Paywalled Substack post: curl returned only the free preview (13 `<p>`s, ends at the paywall boundary sentence) — confirmed genuine paywall, ingested the free-preview scorecard with a dated provenance caveat instead of dropping the take.
- Commit hygiene: sibling subagents had dirty `config/hermes/skills/` changes → `git stash push -- config/` before `git pull --rebase` (rebase refuses with unstaged changes), commit wiki/ only, push, `git stash pop`. Pre-commit hooks passed without --no-verify.
- Timeline-table insertion pitfall: inserting a new dated row before an existing row via a patch whose old_string re-quotes the existing row can accidentally corrupt that row (a dropped `"` broke a bold marker). Re-read the table after any row insertion; fix with a follow-up targeted patch.
- Post-verification: grep every raw-hash across its target pages (7/7 hits) before reporting.

## Pattern-class rule for ingest jobs

Treat triage "処理実績" claims as untrusted. The invariant to enforce per batch: **every non-skip decision's `candidate_wiki_path` must contain the raw-hash after your run** — verify by grep, not by reading the triage summary.
