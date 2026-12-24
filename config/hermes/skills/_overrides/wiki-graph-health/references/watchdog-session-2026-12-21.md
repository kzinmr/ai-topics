# Watchdog session notes — 2026-12-21 (1 ghost, header recount, log re-burial)

## Run summary
- Digest reported 992 entities; live index Entities header said 993 → recount to 992 (section-line count matched 992 after ghost removal).
- 1 REAL ghost entry: `[[entities/muse-video-2]]` in index.md (no `entities/muse-video-2.md`). Canonical page exists at `concepts/muse-video-2.md` and is already indexed under Concepts. Fix = delete the entities line, NOT create a stub. Grep both namespaces for the slug before deciding — a same-slug page in the other namespace is the usual explanation for fresh ghosts (pipeline wrote a concept page, index agent guessed the wrong namespace).
- Ghost scan recipe that produced zero false positives (dir hubs + `index.md` + `_index.md` + `[[slug|display]]` handled):
  ```python
  indexed = set(re.findall(r'\[\[((?:entities|concepts|comparisons|events|queries)/[^\|\]]+)', idx))
  for s in indexed:
      if os.path.exists(f'wiki/{s}.md'): ok
      elif os.path.isdir(f'wiki/{s}') and (os.path.exists(f'wiki/{s}/_index.md')
             or os.path.exists(f'wiki/{s}/index.md')): ok  # dir hub
      else: ghost
  ```
- Top-level orphan scan (filter `'/' not in relpath`, skip `_index`) → 0 across all 5 namespaces.
- All index corruption classes 0; validate_index.py clean; no-frontmatter scan 0.

## Log.md header re-burial (recurred despite known skill guidance)
- After the cron-mode prepend (`write_file /tmp/logprep.py` + `terminal python3 /tmp/logprep.py`), the new entry landed ABOVE the `# Wiki Log` H1 — the H1 got buried at line 15. Confirms the skill's rule: **header-burial fixer must run AFTER your own prepend** (`references/log-header-burial-fix-sequencing-2026-12-06.md`).
- Fix recipe (this run, worked): read lines, find `idx` of the buried `# Wiki Log` line, `del lines[idx]`, collapse following blanks, then prepend `# Wiki Log\n\n_Log of all wiki changes. Newest entries at top._\n\n` + rest. Verify `grep -c '^# Wiki Log'` == 1 and `head -6`.
- Do NOT `assert content.count("# Wiki Log") == 1` before the fix — during the buried state the count IS 1 but at the wrong position; assert POSITION via `grep -n '^# Wiki Log'` (must be line 1).

## Pitfall: write_file + heredoc wrapper
- Writing a shell heredoc (`cat > /tmp/x.py <<'PYEOF' ...`) through `write_file` produced a .py file where the heredoc wrapper/echo lines became Python source → `NameError: name 'os' is not defined` (missing `import os`, junk lines). With `write_file`, write PURE PYTHON ONLY (no `cat`, no heredoc delimiters, no trailing `echo`); run it via a separate `terminal("python3 /tmp/x.py")`. If you want a one-shot heredoc, use `terminal` with the heredoc directly instead.

## Staging hygiene
- Repo root had untracked junk (`README_mn.md`, `anom*.md/json`, `bhg.json`, `brave.html`) from other pipelines. Scoped staging (`git add wiki/index.md wiki/log.md`) avoided committing them; reported as needs-manual-cleanup instead of deleting (out of scope).
