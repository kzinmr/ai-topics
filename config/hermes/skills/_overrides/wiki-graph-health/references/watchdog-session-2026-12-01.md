# Watchdog session 2026-12-01 — orphan query pages + 0-inbound pitfall + temp-script collision

Clean-ish run: index structurally clean (0 pipe/triple-bracket/line-number, `validate_index.py` exit 0), L2 pipe 0, empty-wikilinks 0, no-FM 0, missing-`sources`-field 0, log H1 1× / 0 orphan `###`. pipeline_watchdog no alerts. Committed+pushed one batch (3 files, both pre-commit hooks passed).

## 1. REAL gap found: un-indexed weekly graph query pages (11-20 pair)
`queries/wiki-graph-analysis-weekly-2026-11-20.md` (+ `-annotations`) existed on disk with valid frontmatter but were ABSENT from index.md, while the 11-27 pair WAS indexed. The weekly graph report only indexes the newest week and the prior week silently drops out.

**Detection recipe (top-level queries orphan scan):**
```python
import os
idx=open('wiki/index.md').read()
for f in sorted(os.listdir('wiki/queries')):
    if not f.endswith('.md') or f.startswith('_'): continue
    if 'queries/'+f[:-3] not in idx: print('MISSING:', 'queries/'+f[:-3])
```
Also cross-check `ls wiki/queries/*.md | wc -l` (71) vs `len(re.findall(r'^\|?- \[\[queries/',c,re.M))` — a mismatch means either un-indexed files or a stale header count. Fixed header `66 → 71` recomputed from actual section lines.

## 2. PITFALL — registering an orphan with 0 inbound links re-flags it next week
The two newly-indexed query pages had **zero inbound wikilinks** anywhere in the wiki (grep across queries/concepts/entities found nothing). If you only add them to index.md, the next graph run reports them as orphans again.
**Fix**: add an inbound link from a living sibling page. Here: appended a `## Related reports` section to the *current* (11-27) graph report pointing at the prior-week pair. When registering orphan query/report pages, always grep `grep -rn '<slug>' wiki/...` first; if 0 inbound, add a `## See Also` / `## Related` link from the nearest topical living page in the same batch.

## 3. PITFALL — temp scripts in /tmp get clobbered by sibling subagents
`write_file` to `/tmp/log_prepend.py` and `/tmp/fix_log_header.py` each returned `_warning: ... was modified by sibling subagent '<uuid>' but this agent never read it`. Multiple cron jobs run concurrently in the same container and reuse `/tmp`.
**Mitigation**: prefix temp scripts with the job name + date (`/tmp/watchdog_20261201_log_prepend.py`), and re-`cat` the file right before `python3` runs it so you execute YOUR bytes, not a sibling's. The `cat ... && python3 ...` chain in one terminal() call is the cheap guard.

## 4. log.md prepend → header burial recurred (as guaranteed) and was fixed
After the canonical open()+write prepend, `# Wiki Log` slid to line 22. The ready-made fixer is at `~/ai-topics/config/hermes/skills/_overrides/wiki-graph-health/scripts/fix_log_header_burial.py` — **NOT in `~/ai-topics/scripts/`**. `ls scripts/ | grep -i log` finds nothing → do NOT conclude the fixer is missing; check the _overrides path. This run I hand-rolled (delete the buried header line + trailing blank, re-prepend `# Wiki Log\n\n`) which worked and left 344 entries intact — but the packaged fixer is idempotent and safer, so prefer it and run it LAST before commit.

## 5. Out-of-scope residual (report, don't fix)
752 pages carry `sources: []` (empty list — field PRESENT, just empty). This is NOT the Section L 'missing sources field' class (that scan returned 0). Empty-list `sources` means provenance was never recorded; fixing needs per-page raw-article matching → too large for watchdog, report only.
