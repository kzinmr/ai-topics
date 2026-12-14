# log.md prepend → header-burial repair (verified 2026-11-30)

## Context

In cron mode, the canonical log.md prepend recipe is: write a python script to
`/tmp/x.py` via write_file, then `terminal("python3 /tmp/x.py")` (execute_code
is blocked in cron mode). The prepend ALWAYS buries the `# Wiki Log` H1 below
the new entry (the new entry lands at line 1). The existing
`fix_log_header_burial.py` moves the header back to line 1 but is NAIVE and
introduces two follow-on artifacts:

1. **Stranded subtitle**: the original top of file is
   `# Wiki Log\n\n_Log of all wiki changes. Newest entries at top._\n\n## [...]`.
   The naive fixer moves only the H1, so the italic subtitle stays stranded
   below the first entry (below the `---` separator).
2. **Doubled separator**: after relocating the header, the entry's closing
   `---` ends up adjacent to the old subtitle-block's `---`, producing
   `---\n\n---`.

## Correct repair (3 steps, in this order)

First capture the canonical top from git:

```bash
cd ~/ai-topics && git show HEAD:wiki/log.md | head -6
# → "# Wiki Log" / blank / "_Log of all wiki changes. Newest entries at top._" / blank / first entry
```

Then, in one python script (write to /tmp, run via terminal):

```python
path = "wiki/log.md"
with open(path) as f: content = f.read()
# 1. Ensure header + subtitle at very top (adjust anchors to actual state)
content = content.replace("# Wiki Log\n\n## [",
    "# Wiki Log\n\n_Log of all wiki changes. Newest entries at top._\n\n## [", 1)
# 2. Delete the now-duplicated stray subtitle occurrence further down
idx = content.find("_Log of all wiki changes. Newest entries at top._", 200)
if idx > 0:
    start = content.rfind("\n", 0, idx); end = content.find("\n", idx)
    content = content[:start] + content[end:]
# 3. Collapse doubled separator left by the move
content = content.replace("---\n\n---\n", "---\n", 1)
with open(path, "w") as f: f.write(content)
```

## Verification (must all hold before commit)

```bash
head -4 wiki/log.md          # line 1 = "# Wiki Log", line 3 = italic subtitle
grep -n '^# Wiki Log' wiki/log.md          # exactly one hit, at line 1
grep -c '_Log of all wiki changes' wiki/log.md  # exactly 1
```

Then `git add wiki/log.md && git commit` (pre-commit tag validator +
validate_index.py run automatically) and push.

## Health-fix no-op pass notes (2026-11-30)

- An upstream watchdog commit minutes earlier had already fixed the escalation
  queue — always check `git log --oneline -3` before acting on digest claims.
- Independent verification set that proved all-clean: python regex corruption
  scan on index.md (pipe/line-number/triple-bracket/space-prefix all 0),
  recursive ghost-entry scan (wikilink targets vs files OR dirs, skipping
  raw//queries/ prefixes), top-level-only not-indexed scan, `validate_index.py`.
- Unstaged changes under `config/hermes/skills/` from sibling jobs blocked
  `git pull --rebase` — proceeded without pull (dirty tree, scope-staged only
  `wiki/log.md`) per the dirty-tree commit recipe; push succeeded.
