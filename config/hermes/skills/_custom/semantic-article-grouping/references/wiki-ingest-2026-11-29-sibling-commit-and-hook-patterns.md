# wiki-ingest patterns — 2026-11-29 (newsletter-wiki-ingest, run 20261129T101046Z)

Context: single-newsletter beehiiv batch (Superintel+ uid=949), all tracking URLs Cloudflare 403,
triage recovered free preview via Gmail IMAP. Downstream ingest applied 1 take + 3 entity
enrichments. Patterns below are ingest-side (not covered by the triage-side
`newsletter-triage-2026-11-29-patterns.md` ref).

## 1. Pre-run `ok:false` parse failure → checkpoint direct read (re-confirmed)

The pre-run script reported `{"ok": false, "error": "failed to parse JSON response from
newsletter-triage output", "output_path": .../cron/output/<job>/<ts>.md}`. The cron OUTPUT markdown
is a wrapper (prompt + response) and its JSON block may be malformed — but the pipeline checkpoint
`cron/data/newsletter/triage_latest.json` was fully valid (18 decisions, correct run_id).
**Always read `triage_latest.json` FIRST on any parse failure before considering re-triage.**
Verify run_id matches today's ingest checkpoint (`newsletter_<runid>.json` mtime) before trusting it.

## 2. `git pull --rebase` blocked by SIBLING dirty working tree → stash cycle

In the parallel 07:00–11:00 UTC window, sibling agents (blog-ingest, x-scan, curator) leave
modified tracked files (`wiki/queries/...`) and dozens of untracked `wiki/raw/articles/*.md` in the
SHARED repo. `git pull --rebase` then fails: `error: cannot pull with rebase: You have unstaged
changes.` These are NOT your changes — do not commit or discard them.

Working recipe (validated 2026-11-29):
```bash
git status --short -- wiki/ | head    # confirm the dirty files are siblings'
git stash
git pull --rebase                      # may say "Already up to date."
git stash pop
git add <only-your-files>
git commit -m 'wiki: ...'
git pull --rebase 2>&1 | tail -1       # may error again (sibling dirty) — harmless
git push                               # push works regardless; fast-forward if remote moved
```
Key insight: **push does not require pull --rebase to succeed** — if your commit is a descendant of
origin/main, `git push` fast-forwards. A failed pull --rebase after commit is a non-event; check
`git log --oneline -3` and just push.

## 3. archive_triage.py "already archived" — check the prior commit, don't re-run

`archive_triage.py newsletter --keep-reference` returned
`{"ok": true, "message": "All items already archived (dedup)", "archived": 0}`.
The upstream TRIAGE run had already archived skip/reference items AND committed the archive file
(git log line: `wiki: newsletter triage <runid> (1 take ...; raw article + archive)`, and
`git ls-files --error-unmatch <archive-file>` succeeds).

Verification before concluding "missing archive":
```bash
git ls-files --error-unmatch wiki/raw/archived/triage/<source>/<date>_<runid>.json  # tracked?
git log --oneline -3   # look for "triage <runid>" commit by the prior stage
```
If tracked, skip archiving entirely. Note: `git status --short` on the archive file shows NOTHING
when tracked+unmodified — that is not evidence of absence; use `git ls-files --error-unmatch`.

## 4. Sibling-modified-file warnings → targeted read before patch (fired 3×)

`patch` returned `_warning: <file> was modified by sibling subagent '<uuid>' but this agent never
read it` on `concepts/ai-consciousness-debate.md`, `entities/anthropic.md`, and
`entities/microsoft-ai-team.md`. Correct response that kept every patch safe:
1. Do NOT panic-reread the whole file. Run a targeted `terminal` probe: `grep -n "^## " <file>` for
   heading layout + `grep -c "<unique-new-string>"` to confirm your own prior edit landed once.
2. Re-patch with old_string anchored on content the probe just confirmed.
3. After the commit, a final per-page `grep -c` count for each new section string verifies nothing
   was swept away by a sibling's commit in between.

## 5. Self-inflicted dangling wikilink: `[[entities/..|Name]]`

While drafting the new concept section I wrote `[[entities/..|Anil Seth]]` as a placeholder for a
nonexistent entity page (anil-seth.md does not exist; only seth-karten.md does — a different person).
This is exactly the dangling link the pre-commit hooks do NOT catch (hooks miss dangling links per
`newsletter-wiki-ingest-2026-11-25-patterns.md`). Rule: when referencing a person with no entity
page, use plain text (optionally "(no entity page yet)"), never a dotted/placeholder wikilink.
Check `ls wiki/entities/ | grep -i <name>` BEFORE writing any `[[entities/...]]` link to a person.

## 6. Entity-page enrichment anchors (minor)

- Date-bounded subsection headings go stale silently: `### On AI Consciousness (2025)` needed
  widening to `(2025–2026)` when adding 2026 content — rename the heading, don't add a duplicate.
- `sed -i 's/^updated: YYYY-MM-DD$/updated: TODAY/'` is the fast frontmatter bump for pages
  untouched this session (re-grep the line after, per AGENTS.md).
- log.md prepend: anchor on the first line starting `## [` (NOT `# ` / `_Log` line) — validated
  again; header is 3 lines (`# Wiki Log`, blank, `_Log of all wiki changes..._`).

## Yield baseline (for future runs)

Single beehiiv newsletter, 18 links, all-CF-403 batch → 1 take (★★★★☆ existing concept page update)
+ 3 entity enrichments + 17 skips. IMAP-recovered free preview (intro + Short Version + Ch.01/07)
was sufficient for both triage AND ingest without re-fetching — do not chase the paywalled rest
when the free preview carries the specific numbers the gap-check found missing.
