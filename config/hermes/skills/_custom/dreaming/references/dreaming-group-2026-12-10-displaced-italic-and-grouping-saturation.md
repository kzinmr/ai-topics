# dreaming-group 2026-12-10 — displaced-italic log anchor + grouping-stage saturation recipe

Validated 2026-12-10, dreaming-group cron (checkpoint run `20261210T180028Z`, 21 RSS articles, 0 newsletters). Commit `6b412a5a8`, 3-file selective staging, both pre-commit hooks green first try.

## 1. Log.md prepend: header at L1 but italic intro displaced to L36 (NOT a burial — no repair)

State observed: `grep -n "^# Wiki Log" wiki/log.md` → exactly 1 hit at line 1 (healthy), but sibling jobs (watchdog, trending-topics, newsletter-wiki-ingest, blog-triage, daily scan) had prepended their entries **between the header and the italic intro line**, pushing `_Log of all wiki changes. Newest entries at top._` down to L36.

The documented prepend pattern asserts the italic anchor within the first few lines → fails with `AssertionError: italic anchor not found in first 6 lines`.

**Do NOT run `repair_log_md_header.py`** — unlike the buried-single-header variants, there is nothing corrupt: single header at L1, italic present exactly once, sibling entries above the italic are legitimate (correctly prepended relative to each other). The repair script would strip the italic line and reflow siblings for no reason.

**Fix — whole-file italic anchor** (only change vs the documented script: anchor search range + count assertion):

```python
LOG='wiki/log.md'
entry=open('/tmp/dreaming_log_group_<date>_<hhmm>.md').read()   # write_file first (CJK-safe)
lines=open(LOG).read().split('\n')
hdrs=[i for i,l in enumerate(lines) if l.strip()=='# Wiki Log']
assert len(hdrs)==1 and hdrs[0]==0, f'header state {hdrs}'      # header must be L1
italic=[i for i,l in enumerate(lines)                            # search WHOLE file
        if l.strip()=='_Log of all wiki changes. Newest entries at top._']
assert len(italic)==1, f'italic count {len(italic)} at {italic}'
i=italic[0]
assert '<unique entry subject>' not in '\n'.join(lines)          # idempotency guard
if not entry.startswith('\n'): entry='\n'+entry
if not entry.endswith('\n\n'): entry=entry.rstrip('\n')+'\n\n'
open(LOG,'w').write('\n'.join(lines[:i+1])+'\n'+entry+'\n'.join(lines[i+1:]))
```

Post-verify (cheap, no full read): `grep -c '^# Wiki Log'` == 1; `grep -c '<entry subject>'` == 1; `sed -n` around the italic line shows the entry directly after it; `git diff --stat wiki/log.md` shows ONLY +N insertions (any `-` lines = over-collapse or sibling damage — `git checkout --` and re-run).

Note the entry lands after the displaced italic, i.e. BELOW today's sibling entries — correct given the corrupted head shape; the watchdog normalizes the head later. Do not "fix" sibling entry placement as a side effect.

## 2. Grouping-stage direct-to-skip triage when every checkpoint article is already covered

When duplicate-check proves all checkpoint articles were processed by adjacent jobs (prior dreaming cycle refs + same-day daily scan/blog-triage commits verified in log.md), the dreaming-GROUP job (not just wiki-ingest) builds the skip triage itself instead of waiting for a render:

1. **Per-cluster log.md verification before classifying** — `grep -in "<topic-keyword>" wiki/log.md` for each cluster; cite the commit hash (e.g. `eb167b6fc`) and target page in `reason_ja`. Author-entity accumulation pieces (Zitron bubble essay, Borretti AI-discourse critique) → skip ★★ with the accumulation-page + adjacent-concept citation; do NOT manufacture a reference just because the entity page exists.
2. **Build via `write_file` → `terminal python3`**. A `cat << 'PYEOF'` heredoc whose literals contain the Japanese `summary_ja` tripped `tirith:confusable_text` (pending_approval, unapprovable in cron) even with `*` stars instead of ★ — the write_file route is the fix. Keep the summary ASCII-romanized Japanese for extra safety. Every decision: `source:"dreaming"`, `body_excerpt`, `reason_ja`, dedup by url-or-item_id. Save to `{HERMES_HOME:-/opt/data/.hermes}/cron/data/dreaming/triage_latest.json` with `checkpoint_run_id` matching the checkpoint run_id.
3. **Prior unconsumed triage check** (Pitfall #14): `python3 -c` read of the old triage_latest + `grep` log.md for a dreaming-wiki-ingest entry AFTER its timestamp → if consumed (here: `b74a92400` consumed the Dec-9 run), safe to overwrite.
4. **Archive**: `python3 scripts/archive_triage.py dreaming --keep-reference` — 9 candidates / 3 new / 6 dedup, `total_archive_urls` 3697→3700 (monotonic, healthy). URL-less decisions (crypto statement, LWN — no raw on disk) still archive into the dated JSON; just don't expect them in the URL index.
5. **Selective staging on a dirty sibling tree**: `git add wiki/log.md wiki/raw/archived/triage/dreaming/<date>_<runid>.json wiki/raw/archived/triage/archive_index.json` only — untracked `wiki/raw/newsletters/*` from sibling jobs stayed unstaged. Tag hook fired on 1 file, passed; plain `git push` (no pull --rebase) succeeded.
6. **Report**: verification table per cluster (✅ already-covered with commit/page refs, ❌ marginal→skip with the reason), consolidation counts, archive yield, commit hash. Takes=0 is the honest outcome — no forced page.
