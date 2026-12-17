# Graph Generator Fix + Report Over/Under-Count Verification (2026-12-15 watchdog)

Session: wiki-watchdog-fix cron, 2026-12-15 17:35 UTC. The 2026-12-11 weekly graph report
was adjudicated as 4/7 metrics miscalibrated. Recommendation #1 was "fix the generator".
This session implemented it and verified with an A/B run.

## 1. Generator fix — `scripts/wiki_graph_analysis_weekly.py` (commit f952dfeca)

Four edits (applied via a Python patch script in /tmp, asserted-unique anchors, then
`python3 -m py_compile` + full run):

1. **L2 page scan (section 2)**: `os.listdir(dir_path)` → `os.walk(dir_path)`; slug =
   `os.path.relpath(path, dir_path)[:-3]` so subdir pages get keys like
   `concepts/ai-benchmarks/skillspector`. Re-indent the loop body +4 spaces when nesting.
2. **Duplicate scan (section 7)**: same `os.walk` conversion, normalize on the relpath slug.
3. **Broken-link resolver (section 5)**: build `dir_paths` = all dirs under the 5 L2
   namespaces, `os.path.relpath(..., wiki)`. Define
   ```python
   def resolves(target):
       if target in all_slugs or target in dir_paths: return True
       return any(target + s in all_slugs for s in ('/_index', '/index'))
   ```
   Use `resolves()` in place of `in all_slugs` for the primary check, the cross-namespace
   branch, and the bare-wikilink candidate loop. `continue` on pages whose frontmatter
   `status: redirect` (stub pointer links are intentional).
4. **Index reconciliation (section 6)**: strip `/_index` and `/index` suffixes on both
   sides before set-difference, and filter `not_on_disk` through `resolves()`.

Orphan scan: also skip `/index`-suffixed keys and `status: redirect` stubs.

### A/B verification recipe (do this before committing any generator change)
```bash
git stash -q && python3 scripts/wiki_graph_analysis_weekly.py > /tmp/wga_old.txt 2>&1
git stash pop -q
python3 scripts/wiki_graph_analysis_weekly.py > /tmp/wga_new.txt 2>&1
grep -E "Total pages scanned|Total orphans|Total broken|not on disk" /tmp/wga_old.txt /tmp/wga_new.txt
```
Compare against the adjudicated truth in the latest `wiki/queries/wiki-graph-analysis-weekly-*.md`.
Observed this run: pages 3,054→3,685 (adjudicated 3,656 ✅), stale-index-entries 630→0 ✅,
broken links 6,160→3,407 (adjudicated 3,534 ✅ — within noise from redirect-stub skipping).
⚠️ There may be pre-existing `git stash` entries from sibling jobs — use `git stash -q` /
`git stash pop -q` (pop takes the most recent) and check `git stash list` after.

### Post-fix residuals (report, don't auto-fix)
- ~3,400 broken refs / ~2,300 unique genuinely-missing targets persist (`entities/swyx`,
  `entities/sourcegraph`, `entities/google-deepmind`, `concepts/quantization`,
  `concepts/reasoning`, `concepts/diffusion`, `entities/github-copilot` — verified no flat
  file, no case variant, no subdir file). These need hub-aliasing
  (`missing-target-hub-aliasing.md`) or deliberate page creation → human.
- ~470 orphans, ~2,520 stale >90d — unchanged by the generator fix (correctly).

## 2. Watchdog report claims can be OVER-counted (new class beyond undercounting)

The 12-11 report's "9 missing hub pages ≈110 refs, best ROI fix" claim verified as **0 live
refs**. Verification command (run from `wiki/`):
```bash
for s in ai-governance enterprise-ai ...; do
  grep -rl "\[\[$s\]\]\|\[\[entities/$s\]\]\|\[\[concepts/$s\]\]" \
    entities/ concepts/ comparisons/ queries/ events/ --include='*.md' | wc -l
done
```
Zero live refs ⇒ don't create the hub (also blocked by the watchdog no-new-pages rule);
note it as a phantom backlog in the report. Rule of thumb: a weekly-report "create X"
recommendation is actionable only after a live exact-grep shows real dangling refs.

## 3. `[[[[` quadruple-bracket scanner pitfall

Quick scan written as `re.findall(r'\[{4,}([^\]|]+?)', c)` **massively overcounts** — each
opening `[` beyond the threshold starts a new match (reported 76 refs of `[[[[]]]]` that
were 3 real occurrences total). Authoritative count: `c.count('[[[')` per file (see H1b —
also use Python or `grep -cP`, never BRE `grep -c '\[\[\['`). Exclude `log-2026-*` archives
and `raw/`: hits there are usually the corruption being *quoted* in log entries, not live
corruption. This run: only 3 hits, both files log archives ⇒ no action.

## 4. Session outcome (baseline for next watchdog)
Upstream pipeline had already resolved all other open 12-11 items (empty `[[]]` refs → 0,
bare `agent-evaluation` → 0, 3,680-line WIP snapshot query deleted in b8d4778b5, `###`
orphan log lines → 0, single `# Wiki Log` header). index.md clean at 3,706 lines,
validate_index exit 0, orphan_count 0, tag violations 0. Untracked raw articles in
`git status` are normal mid-pipeline state — leave unstaged (sibling jobs own them).
