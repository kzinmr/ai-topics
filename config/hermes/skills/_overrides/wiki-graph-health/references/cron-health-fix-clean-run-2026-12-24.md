# Wiki Health-Fix Clean Run — 2026-12-24 (0 corruption fixes; orphan FP + sibling-WIP commit)

Cron `wiki-health-fix` run. Zero Phase 1/2 fixes needed. Baseline reference.

## Verified clean (live checks, per skill protocol)

- index.md corruption (Python counts on raw file): pipe_prefix=0, line_number_prefix=0,
  triple_bracket=0, space_prefix=0. `validate_index.py` exit 0 (3788 lines).
- Section headers vs index-line counts: Entities 993/993, Concepts 2580/2580,
  Comparisons 35/35. Digest's Concepts=2586 is the flat-filesystem number (nested dirs);
  index lines are authoritative for header counts. No drift.

## Orphan FP: nested hub-registered page

Digest flagged 1 orphan: `concepts/claude/structured-output-rollback-dec-2026`.
FALSE POSITIVE — page (6.8 KB, created today) is registered in its hub
`concepts/claude/index.md` (line 60); log.md line 18 records upstream deliberately
registering it there, NOT in main index.md. Per skill: nested subdirectory pages are
served by `_index.md`/`index.md` hubs, never main index.md. No action.

## Sibling-WIP dirty tree (Class 2c apply-takes)

Tree had unstaged tracked changes from sibling jobs: wiki/SCHEMA.md (+14 new Models tags:
constrained-decoding, api-billing, json-schema, api-design, etc. — matching new page tags)
and 12 skill/reference files. `git pull --rebase` blocked. Per dirty-tree recipe
(`log-entry-level-normalization-and-dirty-tree-commit-2026-11-22.md`): scope-staged ALL
tracked modified files EXCEPT scripts/hierarchy_report.json, verified tag targets in
SCHEMA, committed with pre-commit hook PASSING (no --no-verify), then committed
hierarchy_report.json separately, pushed. Untracked junk (anom.md, bhg.json, brave.html,
README_mn.md) and new raw articles left for their owning pipelines.

No log.md prepend this run → no H1-burial repair needed (verified H1 line 1, count=1).
