# Watchdog Session — 2026-12-02 (wiki-health-fix)

Digest claimed 2 orphan pages (`entities/noah-ziems`, `entities/souradip-chakraborty`) — both REAL (files existed, 5.4KB/3.4KB, created 2026-12-02, absent from index.md). Registered both alphabetically with one-line summaries; Entities header 985→987 recomputed from actual index lines (`grep -c '^- \[\[entities/'`). All index corruption classes 0; `validate_index.py` exit 0; tag validator passed; committed + pushed (1009583b2).

## New orphan-cause class: committed-but-unindexed

Upstream job (`x-accounts-scan`, commit 53315d60f) committed the entity pages WITHOUT index.md entries — so "orphan" ≠ uncommitted this time (files were already tracked in git). Check `git log --oneline -1 -- <path>` to tell the causes apart:
- No commit → upstream skipped commit entirely: commit page+raw+index together (`watchdog-session-2026-09-28.md`).
- Committed but unindexed → only index.md + log.md registration needed (this session).

## Sibling concurrency during cron run

index.md was concurrently modified by a trending-topics sibling mid-run (patch emitted a sibling-modified warning; content merged cleanly, no lost entries — verified by re-grepping both new lines + section headers).

The log prepend initially landed ABOVE the `# Wiki Log` header (expected), but the sibling had also prepended newer `## 2026-12-02 HH:MM UTC —` entries, so after header-burial fix the fresh entry sits BELOW the sibling's newer entries (line 31). This is acceptable — `fix_log_header_burial.py` at `config/hermes/skills/_overrides/wiki-graph-health/scripts/` restored the header, preserved 349 entries, 0 pipe corruption. Rule confirmed: run the header fixer LAST after all prepends, including after sibling jobs finish.

## Notes
- `skill_manage(action='patch')` on this skill failed repeatedly with "new_string is required for 'patch'" even though new_string was provided — likely parameter-marshalling issue with large multi-line content. Fallback: write session notes to `references/` via write_file (done).
- SKILL.md at 100,897 bytes — net-growing patches impossible per ~100K limit; use references/ files for session notes.
