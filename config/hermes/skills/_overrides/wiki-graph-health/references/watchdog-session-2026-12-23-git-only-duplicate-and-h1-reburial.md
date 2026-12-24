# Watchdog Session 2026-12-23 — Git-only phantom duplicate + log H1 re-burial

Two reusable learnings from the 17:35 UTC watchdog run (both kept out of SKILL.md due to the ~100K limit).

## 1. Git-only phantom duplicates (tracked file absent from working tree)

**Discovery**: `wiki/concepts/gram-recursive-reasoning` (extensionless, no `.md`) was tracked in git but had NO working-tree counterpart. `git ls-files` showed both it and `gram-recursive-reasoning.md` (both added in one bulk commit `a0d83c176`, byte-identical content per `diff <(git show HEAD:...)`); only the `.md` existed on disk. The extensionless twin was the source of the last residual `[[concepts/reasoning]]` broken-link hit in the weekly graph report.

**Detection recipe** (run in `~/ai-topics`):
```bash
# Tracked non-.md wiki files (extensionless artifacts):
git ls-files wiki/ | grep -vE '\.md$' | head
# target-specific:
git ls-files wiki/concepts/ | grep -x "wiki/concepts/<slug>"   # extensionless twin tracked
ls wiki/concepts/<slug>.md                                      # canonical exists
diff <(git show HEAD:wiki/concepts/<slug>) wiki/concepts/<slug>.md && echo IDENTICAL
```
Also watch for: `grep -rn` hits inside a "file" that `sed`/`read_file` can't read sanely — check `git ls-files` for a same-stem extensionless sibling.

**Fix — BOTH steps required, or it regrows**:
1. `git rm --cached wiki/concepts/<slug>` → `git commit -m "wiki: remove extensionless duplicate ..."` (pre-commit hooks pass — pure deletion).
2. After the commit the file **reappears on disk as untracked `??`** — immediately `rm wiki/concepts/<slug>` from disk too.
3. Verify doubly: `git status --porcelain | grep <slug>` → empty, AND `git ls-files | grep -x "wiki/concepts/<slug>"` → empty.

Pitfall observed: after step 1 + push, `ls wiki/concepts/gram*` still listed the file and `git status` showed `?? wiki/concepts/gram-recursive-reasoning`. A commit message saying "1 file changed, 64 deletions" is NOT sufficient proof — always re-check status AND ls-files after committing.

Also: `git commit -- <path>` after only `git rm --cached` fails with "no changes added to commit" (the removal is already staged; commit without the pathspec). This repo usually has a dirty tree from sibling pipelines — stage only intended paths, never `git add -A`.

## 2. log.md prepend header-burial recurred (3rd+ confirmed occurrence)

The standard cron-mode prepend (write_file → `/tmp/x.py` → `terminal python3`) wrote the new entry ABOVE the `# Wiki Log` H1, burying the header at line ~15 — exactly the class in `references/log-header-burial-fix-sequencing-2026-12-06.md`. The prepend script itself cannot avoid this (it prepends to the whole file). **Standing rule**: any run that prepends to log.md must run the H1 reorder LAST, before commit:

```python
import os
p = os.path.expanduser("~/ai-topics/wiki/log.md")
content = open(p).read()
sep = "## [YYYY-MM-DD] watchdog | <unique entry prefix>"
h1 = "# Wiki Log\n\n_Log of all wiki changes. Newest entries at top._\n"
assert content.count(sep) == 1 and content.count(h1) == 1
i, j = content.index(sep), content.index(h1)
assert i < j  # buried — reorder needed
entry = content[i:j]; rest = content[j+len(h1):]
open(p, "w").write(h1 + entry + rest)
```
Verify: `grep -n '^# Wiki Log' wiki/log.md` → line 1; `grep -c` → 1. Prepend + reorder can share one commit.

## 3. Pipeline-alert triage (confirms existing classes)

- `triage_ok_but_wiki_ingest_failed` (blog) = FP when log.md carries the matching `## [date] blog-wiki-ingest | run <id>` entry and takes are on disk (checkpoint status field stale). Verify: log.md entry + `ls -lt wiki/raw/articles/` + `grep 2026-12-<d>` on target pages.
- `ingest_ok_but_triage_failed` (newsletter) = known self-recovery FP (`watchdog-session-2026-12-02-newsletter-self-recovery-false-positive.md`): ingest rebuilds triage itself; artifact at `~/.hermes/cron/data/triage/newsletter-triage-<runid>.json`.
- Cron-mode security scan blocks `cat file | python3 -c` (tirith `pipe_to_interpreter` approval). Use `python3 -c "import json; json.load(open(...))"` directly instead.
