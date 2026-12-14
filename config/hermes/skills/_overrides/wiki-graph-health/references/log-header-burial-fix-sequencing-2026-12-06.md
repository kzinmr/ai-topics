# log.md Header Burial — Fix Sequencing Pitfall (confirmed 2026-12-06)

## The two-sided trap

1. **Any prepend buries the H1** (HEADER-BURIAL GUARANTEE 2026-11-14): after prepending a new `## [YYYY-MM-DD]` entry to log.md, `# Wiki Log` ends up below the new entry (observed at lines 18–20).
2. **The fixer itself gets re-buried** (2026-12-06): running `fix_log_header_burial.py` restores the H1 to line 1 — but any prepend done AFTER the fix re-buries it. The 2026-12-06 morning watchdog prepended its clean-run entry, burying the header that an earlier fix had restored.

## Correct end-of-run sequence (health-fix / watchdog jobs)

```
1. Do all content work.
2. Prepend YOUR log entry (write_file → /tmp/x.py → terminal python3 recipe).
3. Run the fixer LAST:
   python3 ~/ai-topics/config/hermes/skills/_overrides/wiki-graph-health/scripts/fix_log_header_burial.py
4. Verify: head -1 wiki/log.md   → must be "# Wiki Log"
          grep -c '^# Wiki Log' wiki/log.md  → must be 1
          grep -c '^## \[' wiki/log.md       → entry count preserved
5. Scope-stage ONLY wiki files you touched, commit, push.
```

If you fix early (step 0) and prepend later, the commit ships a buried header.

## Fixer behavior (verified 2026-12-06)

- Output: `Header buried at line N; restoring to line 1` then `OK — header restored, <count> entries preserved, 0 pipe corruption`.
- Idempotent: no-op when header already at line 1.
- Removes the mid-file duplicate `# Wiki Log` and the stray `_Log of all wiki changes...` italic line, re-emitting them cleanly at the top.
- Also collapses blank-line runs around the removed duplicate.

## Notes

- The fixer lives ONLY at `~/ai-topics/config/hermes/skills/_overrides/wiki-graph-health/scripts/fix_log_header_burial.py` — NOT in `~/.hermes/scripts/` and NOT in `~/ai-topics/scripts/`.
- log.md legitimately contains other historical `# ` headers deeper in the file (e.g. `# Wiki Operation Log`, `# Hot post log`, `# Skeleton enrichment run — ...`) — these are archived-era sections, NOT duplicates to remove. Only `# Wiki Log` matters.
- Pre-commit tag validator passes on log.md-only changes; no --no-verify needed.
- SKILL.md is at the ~100K char limit — net-growing edits there fail; put new detail in references/ like this file.
