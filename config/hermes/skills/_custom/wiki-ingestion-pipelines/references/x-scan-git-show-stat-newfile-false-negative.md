# x-accounts-scan runbook 2026-12-14: `git show --stat HEAD -- <raw-path>` false-negatives for newly-added raw files

## Symptom

Verifying that newly-created `wiki/raw/articles/*.md` files landed in the HEAD commit:

```bash
git show --stat HEAD -- wiki/raw/articles/<new-file>.md | grep -q "<new-file>" && echo IN_COMMIT || echo NOT_IN
```

returned **NOT_IN** for both brand-new raw files, while the same command against modified
entity files (`entities/eugene-yan.md` etc.) returned IN_COMMIT. This looks like the raw files
were silently dropped by `git add wiki/`.

## Reality

They were NOT dropped. `git show --stat HEAD --name-only | grep raw` listed both raw files, and the
original commit output printed `create mode 100644` for each. The raw files were committed fine.

The `-- <path>` pathspec + `--stat` combo does not render a per-file stat line for a path that was
**newly added** in HEAD the same way it does for a modified file, so `grep <path>` over
`git show --stat HEAD -- <new-raw-path>` can come up empty even though the file is in the commit.

## Fix / reliable verification

Do NOT trust the `git show --stat HEAD -- <new-file> | grep` shape for added files. Use either:

- `git show --stat HEAD --name-only | grep <path>` (full commit file list, no pathspec), or
- `git ls-tree -r HEAD --name-only | grep <path>` (definitive: is it in the committed tree?), or
- `git cat-file -e HEAD:<path> && echo PRESENT` (exit 0 == file exists in HEAD).

`grep -c "<content marker>" <working-tree file>` only proves the file exists on disk, not that it
was committed — pair it with one of the `git ls-tree`/`git cat-file` checks above before reporting
"committed and pushed".

## Confirmed this run (2026-12-14)

Commit `b5e133456` (pushed to kzinmr/ai-topics main) carried all 6 intended files: 2 new raw +
3 modified entities + log.md. The 2 raw files reported NOT_IN by the pathspec-stat grep but
PRESENT via `git show --stat HEAD --name-only | grep raw`.
