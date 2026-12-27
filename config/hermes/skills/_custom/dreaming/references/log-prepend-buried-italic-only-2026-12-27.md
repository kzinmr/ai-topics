# Dreaming log.md prepend — buried-italic-only variant (validated 2026-12-27)

## Failure mode

log.md corruption can present as: `# Wiki Log` correctly at L1, but the `_Log of all wiki changes. Newest entries at top._` italic line buried mid-file (observed L101, stranded under a sibling's entry block).

A prepend script anchoring on the italic line then inserts your entry at the BURIED location (after L101) instead of the top. The script reports success; `head wiki/log.md` shows your entry missing and `entry count: 0` if you grep-verify.

## Detection

```bash
grep -n "_Log of all wiki changes" wiki/log.md   # expect line ~3; 101+ = buried-italic corruption
grep -c "^# Wiki Log" wiki/log.md                 # 1 here (unlike the buried-HEADER variant)
```

The header-count check passes on this state — only the italic line number reveals it.

## Fix (repair-script pattern, same as buried-header rebuild)

```python
import subprocess
head = subprocess.run(["git", "-C", "/opt/data/ai-topics", "show", "HEAD:wiki/log.md"],
                      capture_output=True, text=True).stdout
lines = head.split("\n")
kept = [l for l in lines if l.strip() not in ("# Wiki Log", "_Log of all wiki changes. Newest entries at top._")]
while kept and kept[0].strip() == "":
    kept.pop(0)
entry = open(ENTRY).read().strip("\n")   # entry authored via write_file, Unicode stays out of the script
new = "# Wiki Log\n\n_Log of all wiki changes. Newest entries at top._\n\n" + entry + "\n\n" + "\n".join(kept)
open(LOG, "w").write(new)
```

Key points:
- Rebuild from `git show HEAD:wiki/log.md`, NOT the corrupted worktree copy (the worktree already contains your mis-inserted entry mid-file — rebuilding from HEAD drops it, and the entry file re-supplies it at the top).
- Strip ALL header + italic lines wherever they sit, then rebuild the head canonically.
- Do NOT global-collapse blank lines (see NEVER-global-collapse pitfall).

## Post-verify (all four)

```
headers == 1, header at L1
italic at line 3
your entry heading at line 5
entry-title occurrence count == 1
git diff --stat wiki/log.md shows only ~+N/-1 (the -1 is the relocated italic/blank seam)
```

## Note on the dreaming-group role (2026-12-27 confirmed)

This profile's dreaming-group cron DOES run the full Pattern E absence-list triage + archive + log + commit itself (it is the dreaming-wiki-ingest equivalent). The log entry title format that passed hooks: `## [YYYY-MM-DD] dreaming group | Pattern E absence-list triage — Takes=0, N references, M skips (K decisions archived)`. Commit: stage ONLY `wiki/log.md` + dated archive JSON + `wiki/raw/archived/triage/archive_index.json`; sibling dirty tree (skills/, AGENTS.md) stays unstaged; hooks pass, no `--no-verify`.
