# Health-fix session notes — 2026-11-29 (clean-index straggler recovery, tag-blocked commit)

Run: `wiki-health-fix` cron, digest showed index clean / orphans 0 / skeletons 0. Run was still NOT a no-op.

## What actually needed doing

1. **Straggler recovery**: `git status --porcelain -- wiki/` showed sibling-pipeline modified/untracked files (4 modified L2 pages + raw articles + skill references) uncommitted. Recovered via scoped `git add wiki/` + commit (pattern already in `health-fix-clean-index-straggler-recovery-2026-11-28.md`).
2. **`git pull --rebase` failed** with "You have unstaged changes" — expected when stragglers exist. Order: check `git status --porcelain` FIRST, recover stragglers, then pull/push. Do not fight the rebase error.
3. **Commit blocked by a stale SIBLING page's non-SCHEMA tag**: `wiki/concepts/consumer-ai-data-liquidation-in-bankruptcy.md` (created by a sibling ingestion pipeline, not touched this session) carried tag `personality` — not in SCHEMA's 1185 canonical tags. This blocked the whole recovery commit even though the file wasn't "mine".

## Triage recipe for tag-blocked commits (when commit output is truncated)

The commit output tail may only show the generic fix-options block without the offending file. Run the validator directly against the index:

```bash
cd ~/ai-topics && git add wiki/ && python3 .githooks/pre-commit-tag-validator.py
```

(It reads staged files, so stage first. `git stash; <validator>; git stash pop` also works if you want to test against a clean tree.)

## Tag choice: map to synonym, don't add noise tags

`personality` → `psychology` (exists under `- **Domain Concepts**` in SCHEMA.md). Rule from A3b Case 1/2 still applies: only add to SCHEMA.md when it's a genuinely new class; for one-off near-synonyms of an existing canonical tag, rewrite the tag.

Quick SCHEMA lookup: `grep -n '<candidate>' wiki/SCHEMA.md` — the Meta (line ~39) and Domain Concepts (line ~40) lines are huge comma-separated lists; grep finds the category.

## log.md prepend → header burial is deterministic

After the write_file+`python3 /tmp/x.py` prepend recipe, `grep -n '^# Wiki Log' wiki/log.md` returned line 12 (buried under the new entry). Ran the fixer LAST:

```bash
cd ~/ai-topics && python3 config/hermes/skills/_overrides/wiki-graph-health/scripts/fix_log_header_burial.py
# OK — header restored, 330 entries preserved, 0 pipe corruption
```

Fixer location: `~/ai-topics/config/hermes/skills/_overrides/wiki-graph-health/scripts/fix_log_header_burial.py` — NOT `~/ai-topics/scripts/` (locate with `find . -name fix_log_header_burial.py` if it moves). Commit the log fix as a second commit after the content commit, then push both.

## Final state verified

- `python3 scripts/validate_index.py` → clean (3593 lines)
- index corruption grep battery (pipe/linenum/triple/space) → all 0
- `git status --porcelain -- wiki/` → 0 after commits
- Two commits pushed: content recovery + log entry
