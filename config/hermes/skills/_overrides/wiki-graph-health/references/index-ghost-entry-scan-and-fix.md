# Index Ghost-Entry Detection & Resolution (2026-11-24 recipe)

Used by the daily `wiki-health-fix` cron after all corruption greps come back clean.

## One-pass ghost scan

```python
import os, re
content = open('wiki/index.md').read()   # run from ~/ai-topics
slugs = set()
for m in re.finditer(r'\[\[((?:entities|concepts|comparisons|events|queries)/[^\|\]]+)', content):
    slugs.add(m.group(1))
missing = []
for s in sorted(slugs):
    if os.path.isdir('wiki/' + s):        # dir hub (subdir with _index.md) — valid
        continue
    if not os.path.exists('wiki/' + s + '.md'):
        # check the other namespace before judging
        ns, rest = s.split('/', 1)
        other = 'wiki/' + ('concepts' if ns == 'entities' else 'entities') + '/' + rest + '.md'
        missing.append((s, os.path.exists(other)))
print(len(slugs), 'entries checked,', len(missing), 'missing')
```

## Ghost sub-class: TRANSPOSED SLUGS — the name looks right, only a file test catches it (2026-11-27)

`[[concepts/mcp-spec-2026-07-28]]` was written into a new page while the real file is
`concepts/mcp-2026-07-28-spec.md` — the noun and the date were **swapped**. Every eyeball check passes
("isn't there an MCP spec page?"), substring greps over the wiki hit the real page, and the pre-commit
tag validator is silent because it never checks wikilink targets. Only a literal path test fails.

Detection stays mechanical, which is the point — never review wikilinks by reading them:

```bash
cd ~/ai-topics/wiki && for t in $(grep -o "\[\[[^]|]*" <new pages> | sed 's/.*\[\[//' | sort -u); do
  [ -f "$t.md" ] || echo "MISSING $t"; done
```

When a target misses, `find concepts entities -iname '*<2-3 core tokens>*'` and **compare token order**
before concluding the page is absent. Retarget to the real page (here `concepts/mcp-2026-07-28-spec`);
mint a stub only if the concept is genuinely new.

## Decision rules (verified 2026-11-24)

- **Missing file + no alternate** → check whether a *differently-pathed* line already indexes the real file: `grep -rn '<slug>' wiki/index.md` plus a wiki-wide grep excluding log.md. The dominant pattern is a short-path ghost (`concepts/x`) coexisting with the correctly-pathed entry (`concepts/<dir>/x` whose file exists). **Fix**: delete the short-path line with `patch`, and set the section header count to the recomputed value (`## Concepts (N pages)` → N-1).
- **Missing file + alternate-namespace exists** → namespace error: change the prefix in index.md (Section H1c), don't delete.
- **`|` display-text syntax** `[[slug|Text]]` — the slug is the target; strip display text before existence checks (regex above already stops at `|`).
- **Dir links** are valid when the directory exists — build the valid set from `os.path.isdir`, not just `_index`-bearing dirs.
- **Redirect-style** `[[a]] → [[b]]` entries are intentional (a is an alias) — do NOT delete.
- **`_archive/` entries** are archived, not ghosts.

## Post-fix checklist

1. Recompute the touched section header count from actual lines:
   `len(re.findall(r'^\|?- \[\[concepts/', content, re.MULTILINE))` — set the header to that exact number, don't increment blindly.
2. `python3 scripts/validate_index.py` must exit 0.
3. Prepend a log.md entry (see log-prepend reference — then run `fix_log_header_burial.py` LAST and confirm `grep -c '^# Wiki Log'` == 1, removing any mid-file duplicate H1 by patch).
4. Stage only touched files (`git add wiki/index.md wiki/log.md`), commit `wiki: auto-fix health issues ...`, push. Pre-commit gates (validate_index + tag validator) should pass.
