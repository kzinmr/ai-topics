# Cron wiki-health-fix — clean-run baseline & recipes (2026-12-18)

## What a "clean run" looks like (use as expected-value baseline)

Digest claimed: 991 entities / 2543 concepts / 35 comparisons / 3569 L2 / 0 skeletons / 0 orphans.
Live verification all confirmed clean:

| Check | Command | Clean value |
|---|---|---|
| pipe prefix | `grep -c '^\|- \[\[' wiki/index.md` | 0 |
| line-number | `grep -cP '^\s*\d+\|' wiki/index.md` | 0 |
| triple bracket | `python3 -c "print(open('wiki/index.md').read().count('[[['))"` | 0 |
| space prefix | `grep -cP '^ - \[\[' wiki/index.md` | 0 |
| structure | `python3 scripts/validate_index.py` | exit 0 |
| ghosts | recursive wikilink-vs-filesystem scan | 0 |
| L2 pipe bullets | `grep -rn '\|- \[' wiki/entities/ wiki/concepts/` | 0 |
| empty wikilinks | `grep -rn '^-  — \|^- — ' ...` | 0 |
| no-frontmatter | os.walk readline().startswith('---') scan | 0 |

`wiki_health.py --json` completed in well under timeout; keys = `date, overview, page_name_policy, orphan_count, orphans` (no index_corruption — verify independently, as documented).

## The ONLY fix needed: header count decay (Queries 78→82)

Section-line recount (count `^\|?- [[ns/` per section slice, NOT whole file, NOT filesystem):
- Entities 991 ✓, Concepts 2538 ✓, Comparisons 35 ✓, Events 61 ✓, **Queries header 78 vs actual 82 ✗** → patch header.

Lesson: even when orphans=0 and no corruption, ALWAYS recount every section header — the Queries header lagged 4 entries while everything else matched. Do the recount as a single Python pass over index.md lines (cheap, ~3.7K lines).

## Log prepend sequencing (recurred exactly as skill predicted)

1. `write_file /tmp/log_prepend_YYYYMMDD.py` + `terminal("python3 ...")` — worked.
2. Prepend **buried the `# Wiki Log` H1** (header ended up at line ~9, after the new entry). This happens on essentially every prepend.
3. Fix LAST (after own prepend): strip one mid-file `\n# Wiki Log\n\n` occurrence, re-prepend `# Wiki Log\n\n` at top. Verify `grep -c '^# Wiki Log'` == 1 AND `grep -n '^# Wiki Log'` == line 1.

## Pitfall — /tmp script name collision

Wrote `/tmp/log_prepend_20261218.py` (date-stamped) to avoid the documented collision risk with fixed names like `/tmp/log_prepend.py` that sibling sessions leave behind. Keep doing this — always date-stamp temp scripts on this shared box.

## Commit hygiene that worked

- Stage ONLY the two touched files (`git add wiki/index.md wiki/log.md`) — repo had many unrelated dirty/untracked files from sibling agents; never `git add -A`.
- Pre-commit hooks (validate_index + tag validator) passed normally; no --no-verify needed on clean runs.

## Residuals to leave for manual/weekly handling (do not auto-fix)

- page_name_policy warns (slug word-count >8) — judgment calls, skip.
- Unprocessed raw backlog (~62%) — raw-backlog cron is paused; only manual `bin/hermes-lucy-raw-backlog` runs drain it.
- Stale ~3,000 pages at flat baseline — informational, not a fix target.
