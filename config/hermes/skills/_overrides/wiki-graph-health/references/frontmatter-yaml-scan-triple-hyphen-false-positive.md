# Frontmatter YAML scan — `---`-in-filename FALSE POSITIVE

## The trap
When independently scanning all L2 pages for YAML frontmatter validity (the documented `wiki_health.py` blind spot — it returns `{}` on YAML failure), a naive extraction like:

```python
c = open(p).read()
if not c.startswith('---'): ...
fm = c.split('---', 2)[1]      # WRONG
yaml.safe_load(fm)
```

produces **spurious** "found unexpected end of stream / while scanning a quoted scalar" errors on pages whose `sources:` list references raw articles whose **filename contains a literal `---`**.

## Why
Raw-article filenames use `---` as the slug-to-hash separator, e.g.:

```
raw/articles/filfre.net--2026-04-the-mystery-of-rennes-le-chateau-part-4-non-fiction---893d1378.md
```

`c.split('---', 2)` cuts the string at the **first** occurrence of the three-char sequence `---`. Because the frontmatter's `sources:` entries quote such paths, the split fires *inside* a quoted scalar, so `fm` is truncated mid-string and PyYAML reports an unterminated scalar. The file is NOT actually broken.

Observed 2026-12-13 health-fix run: flagged `concepts/representation-collapse.md` and `concepts/representation-collapse-moc.md` — both were false positives (real bytes valid, full file parses).

## Correct extraction (line-based, mirrors pre-commit validator)
```python
import yaml
c = open(p, encoding='utf-8').read()
lines = c.split('\n')
if lines[0].strip() != '---':
    record_no_frontmatter(p); continue
end = None
for i in range(1, len(lines)):
    if lines[i].strip() == '---':
        end = i; break
if end is None:
    record_no_closing_delim(p); continue
fm = '\n'.join(lines[1:end])
try:
    yaml.safe_load(fm)
except yaml.YAMLError as e:
    record_bad_yaml(p, str(e).splitlines()[0])
```

## Cross-check against the REAL commit gate
The pre-commit tag validator (`.githooks/pre-commit-tag-validator.py`) uses its OWN regex, not split:

```python
m = re.match(r'^---\s*\n(.*?)\n---', content, re.DOTALL)
```

This `.*?` is lazy and stops at the FIRST `\n---`. For these pages the `related:` wikilinks are `[[...]]`-bracketed and the `sources:` `---` is mid-line (not preceded by a newline), so the validator extracts correctly and commits pass. **Before "fixing" any page your scan flags as bad YAML, run the validator's own extraction** to confirm the page is genuinely corrupt. If line-based parse passes and the validator's tag extraction returns clean tags, it is a false positive — do NOT edit the file.

## Quick reproduction recipe
```python
import yaml
doc = '''sources:
  - "raw/articles/foo-non-fiction---893d1378.md"
'''
yaml.safe_load(doc)   # OK. Proves '---' inside a quoted scalar is NOT a yaml error
                      # in isolation; the error only appears via the broken split.
```

## Scope notes
- `wiki_health.py --json` does NOT validate frontmatter YAML at all, so a `0` from it means "not checked", not "clean". Always run your own independent line-based YAML scan as a separate check.
- Distinct from the L2 pipe-prefix and triple-bracket corruption classes (those are real defects). Triple-hyphen-in-filename is a scanner artifact, never a real defect — leave the page untouched.
