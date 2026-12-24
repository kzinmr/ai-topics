# log.md prepend: placement + dedup rules the no-collapse fix leaves open (validated 2026-12-18)

The Pitfall #14b "NEVER global-collapse blank lines" rule stops the catastrophic `re.sub(r'\n{3,}',...)` corruption, but two placement/dedup failure modes survive it. Both were hit in the 2026-12-18 dreaming-group run.

## Rule 1 — Anchor on `# Wiki Log` at line-START, never on the italic intro line

The italic `_Log of all wiki changes. Newest entries at top._` line is NOT reliably at L3. Sibling prepend runs (active-crawl, health-fix, trending-topics) push it deep mid-file — in the 2026-12-18 run it sat at **L39** while a fresh `## [2026-12-18] health-fix` entry occupied L3. An italic-line anchor therefore splices your entry into the *middle* of the log, and the usual integrity greps (`grep -c "^# Wiki Log"` == 1, `grep -c "<your title>"` == 1) still pass on the misplaced entry.

Robust insert routine (cron-safe, no CJK in the script body):
```python
lines = log.split("\n")
hdr_idx = [i for i,l in enumerate(lines) if l.strip() == "# Wiki Log"]
assert len(hdr_idx) == 1, hdr_idx          # line-START, stripped compare
ins = hdr_idx[0] + 1
while ins < len(lines) and (lines[ins].strip() == ""
                            or lines[ins].startswith("_Log of all wiki changes")):
    ins += 1                                # skip blanks + italic intro
new = "\n".join(lines[:ins]) + "\n\n" + entry.strip() + "\n" + "\n".join(lines[ins:])
```
Gate the file before you trust the anchor: `grep -n "^_Log of all wiki changes" wiki/log.md` — if the line number is >5, the header block has been pushed down and only the `# Wiki Log` anchor is safe.

## Rule 2 — "Newest-first" = YOUR entry is the FIRST `## [` after the header

A splice that lands after an already-present entry leaves you in 2nd place. Integrity greps won't flag it. After inserting, run `head -6 wiki/log.md` and confirm YOUR `## [<today>]` heading is the first entry line.

## The trap: do NOT fix placement by re-inserting with any global normalize

Cutting the block out and re-inserting it with a `\n{3,}`/`re.sub`-style cleanup over the whole file IS the global-collapse failure mode returning via the back door. Real 2026-12-18: a relocate pass collapsed blank lines at several sibling entry seams, producing a **+22/−7** diff instead of the correct **+20/−0**, and deleted blank separators above sibling `## [` headings.

Recovery path that worked:
1. `git checkout -- wiki/log.md` (discard the botched relocate).
2. Re-run the Rule-1 single-anchor, no-collapse insert (`git diff --stat` → ~N insertions / 0 deletions).
3. If the ONLY remaining defect is a double blank line after `# Wiki Log`, fix it with ONE targeted `patch` on the boundary:
   `# Wiki Log\n\n\n## [<date>]` → `# Wiki Log\n\n## [<date>]`
   (Expect a `modified by sibling subagent` warning on that patch — re-read the top of the file first; the unique-header boundary makes the patch content-safe regardless.)

## Closing integrity gate (cheap, do all four)
- `grep -c "^# Wiki Log" wiki/log.md` == 1
- `grep -c "^## \[<today>\] dreaming group" wiki/log.md` == 1
- `grep -c '^$' wiki/log.md` moved by only ~1 vs pre-edit (a jump of dozens = over-collapse)
- `git diff --stat wiki/log.md` shows insertions-only for a pure prepend

## Then commit with selective staging
Sibling cron jobs leave unrelated `M` files under `wiki/` (observed 2026-12-18: `entities/simon-willison.md`, `concepts/consumer-ai-data-liquidation-in-bankruptcy.md`). Stage ONLY your own outputs:
`git add wiki/log.md wiki/raw/archived/triage/dreaming/<date>_<runid>.json wiki/raw/archived/triage/archive_index.json`
Never `git add wiki/` on a dirty sibling tree. The tag-validation pre-commit hook passed green on 3 files (commit `f760a7746`); `git push` succeeded directly without a pull.
