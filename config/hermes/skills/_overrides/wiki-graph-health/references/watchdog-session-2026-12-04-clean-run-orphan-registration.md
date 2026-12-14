# Watchdog Session 2026-12-04 — Clean Run, 1 Orphan Registration

## Outcome
Digest reported 1 orphan (`concepts/its-hard-to-eval-is-a-product-smell`), all index corruption
classes 0, skeleton 0. Registered it in index.md Concepts section, bumped header count
2450 → 2451 from actual section-line count, committed + pushed (`wiki: register orphan ...`).
validate_index.py and tag validator both passed.

## Techniques confirmed / refined this run

### 1. Alphabetical insertion via `sed -n` on index.md (cheap & safe)
Instead of `grep -n` + `read_file` round-trips to locate an insertion point:
```bash
grep -n '^- \[\[concepts/i' wiki/index.md | head -60   # see the neighborhood
sed -n '2447,2449p' wiki/index.md                        # get 3 clean anchor lines
```
Then a single `patch` with the 3-line anchor block (interpretability region was heavily
out-of-order — `iqm`, `ivan-yamshchikov` after `inverted-stack` — so insert near the
semantic neighbor `interpretability` rather than rigid string-sort position; the section
has documented drift and validate_index.py does not enforce ordering).

### 2. Header-count recount formula (per-section slice)
```python
sec = open('wiki/index.md').read().split('## Concepts')[1].split('\n## ')[0]
count = len([l for l in sec.split('\n') if l.startswith('- [[concepts/')])
```
Confirmed: header said 2450, actual was 2451 after insertion (pre-existing off-by-one
absorbed by the recount — do NOT increment blindly).

### 3. Orphan pre-flight validation (passed all gates)
- File exists, has frontmatter (`head -c 3` == `---`), real content (3.6 KB, not stub/redirect)
- ≥2 inbound body wikilinks (ai-scientist-role, benchmark-industrial-complex, hamel-husain,
  hugo-bowne-anderson) → worth registering, not deleting
- `grep -c` in index.md == 0 before insertion (dedup check)

### 4. git pull --rebase blocked by sibling dirty tree
`git pull --rebase` failed: "cannot pull with rebase: You have unstaged changes" — sibling
pipeline jobs leave skills/ modifications uncommitted. Proceeded without pull (scope-staged
only wiki/index.md + wiki/log.md, committed, pushed cleanly). Per
`references/log-entry-level-normalization-and-dirty-tree-commit-2026-11-22.md`:
dirty tree ⇒ skip pull, scope-stage, push. Do NOT stash sibling work.

### 5. Log prepend header-burial → fixer script (WORKED FIRST TRY)
write_file → /tmp/x.py → terminal python3 recipe prepended the entry; `# Wiki Log` buried
at line 8 as guaranteed. Fixer at
`~/ai-topics/config/hermes/skills/_overrides/wiki-graph-health/scripts/fix_log_header_burial.py`
(NOT `~/ai-topics/scripts/`) restored it: "Header buried at line 8; restoring to line 1 /
OK — header restored, 361 entries preserved, 0 pipe corruption". Ran with
`/opt/data/.hermes/venv/bin/python` (fallback python3 also fine — no PyYAML needed for this one).

## Baseline healthy-state snapshot (for future comparison)
- index.md: 3633 lines, all 4 corruption classes 0, validate_index.py exit 0
- Entities 988 / Concepts 2451 / Comparisons 35 / L2 total ~3480
- Unprocessed raw: 7634/12192 (62.6%) — xeiaso.net memory-safety CVE series + YouTube
  transcripts dominate the tail; backlog via `bin/hermes-lucy-raw-backlog`
- Stale pages 2977 (oldest 239d) — report-only, not auto-fix scope
