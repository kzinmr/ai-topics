# Blog Triage — 2026-12-10 patterns (run 20261210T100009Z)

Outcome: 20 candidates -> 6 takes (all pre-applied by a sibling same-day run, verified not
re-created), 2 references applied here, 12 skips. Archive 14 items, total_archive_urls=3695.
Commit `2f1c4e5d8`, both pre-commit hooks passed, no `--no-verify`.

## 1. A same-day `wiki: daily scan ...` commit can mean "batch already triaged AND ingested"

The strongest false-positive consumption signal this session was the *opposite* of the known one.
Normally a same-day `wiki: blog-ingest ... N raw articles` commit means raw SAVING only, never
triage. But a commit titled:

    wiki: daily scan 2026-12-10 - Sierra x Harvey Full-Stack AI report, anildash gacha-game essay,
    Willison datasette-llama-server + Claude Model 4 Gaberil quote

...looked like a scan/raw-save commit from its "daily scan" prefix. It was in fact a FULL
triage+ingest of this very checkpoint, committed at 10:09 UTC - 9 minutes AFTER the checkpoint's
10:00 timestamp. Reading only the checkpoint would have produced 6 duplicate takes.

**Discriminators (cheapest first):**
1. **Commit subject enumerates article topics, not counts.** "daily scan ... Sierra x Harvey
   report, anildash essay" = editorial synthesis -> already ingested. A raw-save subject reads
   "N raw articles" with no topic names.
2. **`wiki/log.md` grep on today's date.** It contained a
   `## [2026-12-10] blog-ingest triage | 20 saved raw (4 AI-relevant ingested)` entry naming the
   exact takes AND the blanket-skip list. This is authoritative - always read it before analysis.
3. **`git show --stat <commit>`** - confirms whether `entities/`/`concepts/` pages are in the diff
   (ingest happened) or only `raw/articles/` (save only).

Then apply the standard per-page content grep (URLs in `sources:` alone is NOT coverage) before
deciding takes are done. Here all four AI clusters verified genuinely applied.

## 2. Size is INVERTED vs value when a prior run blanket-skips a batch

The prior run swept 13 "math/retro/local-life noise" articles into one skip line. Two of them were
genuine gaps that only body reads could expose, and their file sizes pointed the wrong way:

| raw file | size | AI-term grep | real value |
|---|---|---|---|
| `blog.jim-nielsen.com--2026-becoming--*.md` | **1.4 KB** | 4 hits | **take-grade reference** - fully LLM-themed essay |
| `shkspr.mobi--...openbadges--*.md` | **8.6 KB** | 0 hits | skip - decentralized-ID spec, no AI |
| `simonwillison.net--2026-dec-7-datasette-release-notes--*.md` | 922 B | 0 hits | skip - tooling note |

Inverse of `reference-list-only-entity-pages.md` (which warns that a *large* entity page may hold no
content). Here a *small raw file* held the substance. **Never size-filter candidates when
re-auditing another run's blanket skip.** Cheap triage for the survivor set:

```bash
for f in <suspects>.md; do printf "%s " "$f"; wc -c "$f"; grep -ic "llm\|ai agent\|machine learning\|prompt\|model\b" "$f"; done
```

Use word-boundary `model\b` and read the actual hits in context before deciding - the grep count is
a filter, not a verdict.

## 3. Coverage test that produced the 2 gap-fills: same-AUTHOR different-SERIES

`entities/andrew-nesbitt.md` (667 lines) documents his *This Week in Package Management* digests in
exhaustive per-item detail (Nov 7/14/21/28) and mentions *This Week in Source Control* only as a
routing note ("version-control news goes to the Wednesday roundup"). The Dec 9 **Source Control**
edition was absent entirely - same author, same weekly-digest format, **different series**.

Generalized test beyond the skill's existing "methodology angle" variant: for an author with a
recurring digest column, enumerate the DISTINCT SERIES names in the entity page's section headings
and check whether today's article's series is among them. A comprehensive page for series A does not
cover series B, even though both are "weekly digests by the same person."

Also: the LLM-PR-spam item was correctly filed as a **reference on the author's entity page**, not a
new concept page - `concepts/agent-slop.md` exists but frames slop as a detection problem; this item
is the governance/sanction layer. Cross-wikilinked rather than duplicated. Check sibling concept
pages' *framing*, not just topic-keyword existence, before creating a page.

## 4. `git status --short -- wiki/` path trap

Running `git status --short -- wiki/` **from inside** `/opt/data/ai-topics` emits
`warning: could not open directory 'wiki/wiki/': No such file or directory` and appears to return
nothing. Repo-relative pathspecs are relative to CWD. Use `git status --short | grep ...`, or `cd`
to the repo root and pass paths without the redundant prefix. Cost one wasted round-trip confirming
whether sibling edits had landed.

## 5. Sibling-edit `_warning` on patch - verify, keep going

Both `patch` calls returned `"was modified by sibling subagent ... but this agent never read it"`.
Per the skill's sibling rule, re-read via grep line-counts + targeted `grep -c` for the sections
being added (`Becoming`, `A(I)rt-Directed` intact) instead of aborting. Both patches were additive
and clean; commit diff confirmed +228/-3 with no sibling content destroyed. Do not treat this warning
as a blocker for append-only section insertions.

## 6. Anchored log prepend (English-safe builder)

`wiki/log.md` body starts with `# Wiki Log`, then an italic `_Log of all wiki changes..._` line, then
entries. Anchor a prepend script on `ln.startswith("_Log of all wiki changes")` and insert at
`idx+2`. Anchoring on `"# "` matches the H1 and buries the previous entry heading. Gate the builder
with `python3 -c "import ast;ast.parse(...)"` via terminal before execution (CJK payload ->
`write_file` to `/tmp/`, never heredoc).

## 7. `git pull --rebase` blocked by sibling unstaged files - plain push still worked

Pre-run left sibling newsletter raws + skill files unstaged, so `git pull --rebase` failed with
"cannot pull with rebase: You have unstaged changes". Since this profile is the sole writer and the
local tip was a fast-forward of `origin/main`, plain `git push` succeeded
(`eb167b6fc..2f1c4e5d8`). Do NOT stash or commit sibling files to make rebase happy. See
`references/pre-commit-new-page-tags-workflow.md` for the git-push-when-pull-rebase-fails flow.
