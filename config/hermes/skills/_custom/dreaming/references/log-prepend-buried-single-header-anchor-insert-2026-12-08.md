# log.md prepend: buried-single-header is an ANCHOR-INSERT case, NOT a repair-script case (validated 2026-12-08, dreaming-group saturation run)

## Context

Standard header state: L1 `# Wiki Log`, L3 italic `_Log of all wiki changes..._`, entries below. A sibling prepend race can bury the header+italic block mid-file (observed L9 on 11-03, L22 on 12-08, L46 on 08-12) while leaving exactly ONE `# Wiki Log` line (`grep -n "^# Wiki Log"` looks healthy). In the 12-08 shape, ALL entries siblings prepended after the burial (watchdog, trending-topics) sit ABOVE the buried header.

## Failure mode of the repair script in this state

`scripts/repair_log_md_header.py` (in the skill dir) rebuilds the head as header->italic->entries-after-italic, stripping header/italic lines wherever they are. When entries exist ABOVE the buried header, the rebuild SILENTLY DELETES them. 12-08 concrete case: after running the rebuild, `git diff --stat wiki/log.md` showed `12 insertions, 16 deletions` — the deleted lines were the watchdog "blog chain recovery" and trending-topics entries that had been prepended at L1-L21.

## Correct procedure (12-08 validated, commit d6675033d)

1. **Back up first**: `cp wiki/log.md /tmp/log_backup_$(date +%s).md` before ANY prepend.
2. **Leave the buried header alone.** Do the pure anchor insert on the italic line:
   ```python
   anchor = "_Log of all wiki changes. Newest entries at top._\n"
   assert log.count(anchor) == 1
   new = log.replace(anchor, anchor + "\n" + entry + "\n", 1)   # entry = standalone file, keep Unicode out of script
   ```
   The watchdog (`wiki-watchdog-fix`) restores header position reactively; no pre-commit hook checks header position.
3. **Gate on the diff**: `git diff --stat wiki/log.md` must show `+N insertions(+)` with **ZERO deletions**. A single `-N` means you displaced sibling content -> `git checkout -- wiki/log.md` and re-run the anchored insert (from a clean worktree — the checkout restores the true HEAD, so your entry is gone and the "already present" assert must flip; see below).
4. Post-verify: `grep -c '^$' wiki/log.md` changes by only ~1-2 vs pre-run, your entry title appears exactly once, `grep -n "^# Wiki Log"` still returns 1 line (position doesn't matter for hooks).

## Assert-count polarity trap (cost two aborted runs on 12-08)

The idempotency guard's correct comparison DEPENDS on whether the entry is already in the file:
- Fresh prepend into a file WITHOUT your entry: `assert log.count("unique subject") == 0` ("not yet present"). Writing `== 1` here aborts the script immediately.
- The 12-08 sequence: the first rebuild script ran while the entry was absent — its `assert count <= 1` passed trivially; after `git checkout --` the second script asserted `== 1` (copied from the pre-checkout mental state) and correctly fired AssertionError because the checkout had removed the entry. Rule: re-derive the guard from the CURRENT on-disk state after any rollback, and prefer the `== 0` (not-present) pre-check + let the insert itself be the only mutation.

## When the repair script IS still right

Header buried with NO entries above it (entries all below the italic line), or duplicate `# Wiki Log` headers / duplicated same-date entries — states where the rebuild provably touches no entry lines. Always confirm with the insert-only `git diff --stat` gate before staging; the gate catches the wrong-tool choice regardless of which script you ran.

## Saturation-run closure (this run, for reference)

Takes=0 group cycle: 3-decision skip triage JSON (source: dreaming) -> `archive_triage.py dreaming --keep-reference` returned "All items already archived (dedup)", archived: 0 (all URLs already in umbrella archive_index.json, 3,658 URLs) -> single log.md entry -> selective `git add wiki/log.md` only (97-file sibling-dirty tree, ~90 concurrent skill files excluded) -> commit passed tag hook, pushed clean.
