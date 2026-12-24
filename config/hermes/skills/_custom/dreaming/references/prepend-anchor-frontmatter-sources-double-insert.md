# Prepend anchor `## Sources` matches the FRONTMATTER key — silent double-insert

**Validated 2026-12-24 (dreaming-group, run 20261224T180037Z).**

## Symptom

`git diff --stat` shows a page gaining ~2× the expected lines, and the enriched section
appears twice in the file. In the 2026-12-24 run `wiki/entities/ed-zitron.md` grew **+80
lines instead of +42**, with the identical "2026 Hater's Guide" block present at both L1021
and L1056 (grep count 6 for "Hater" where 3 were expected; `Culper` 2×; the Source: line 2×).
The pre-commit hooks do NOT catch it — tag validation and the language check both pass, and
the duplicate is semantically valid markdown.

## Root cause

The documented heading-anchor fallback chain

```python
anchors = ['\n## Related', '\n## Related Pages', '\n## Sources', '\n## References', '\n## See also']
for a in anchors:
    if a in s:                      # <-- substring `in` over the WHOLE file
        i = s.index(a)              # <-- FIRST occurrence
        s = s[:i] + body + s[i:]    # <-- so it lands in the YAML frontmatter
```

breaks because **`sources:` is a YAML frontmatter key**. The frontmatter block renders as

```yaml
  - raw/articles/foo.md
  - raw/articles/bar.md
---
```

…so `'\n## Sources'` does not match, but a *first-match* search for `## Sources` / `## References`
can still hit earlier content, and more commonly: the file already contains a **sibling job's
section with the same heading** (another pipeline enriched the same page earlier the same day).
`if heading in s` returns False because the *section heading text* differs, but the *anchor*
matches an earlier `## References`, so the insert lands mid-page rather than at the tail —
and a second apply pass (after a crash/resume) then adds it again.

Second, sharper variant seen 2026-12-24: the anchor `## References` exists TWICE in
`ed-zitron.md` — once as a body section near the top and once as the real tail References list.
`s.index(a)` picked the FIRST one, inserting a 42-line section into the middle of the article
body, and the re-run picked up the tail copy too.

## Fix: last-occurrence, line-anchored insert + assert

```python
def insert_before(path, heading, section_file, anchor_regex, occurrence='last'):
    s = open(path).read()
    body = open(section_file).read().rstrip() + '\n\n'
    if heading in s:                       # idempotency guard on the SECTION HEADING,
        return 'already-has-section'       # not on the anchor
    lines = s.split('\n')
    idxs = [i for i, l in enumerate(lines) if re.match(anchor_regex, l)]
    assert idxs, 'anchor %r not found in %s' % (anchor_regex, path)
    i = idxs[0] if occurrence == 'first' else idxs[-1]   # LAST = the real tail section
    lines.insert(i, body.rstrip('\n') + '\n')
    open(path, 'w').write('\n'.join(lines))
    return 'inserted-before-line-%d' % (i + 1)

# anchors must be ^-anchored regexes, matched against individual LINES, never `in s`:
insert_before(p, 'year-end free edition (December 24, 2026)', sec, r'^## References\s*$', 'last')
insert_before(p, 'NVIDIA channel-stuffing charge',          sec, r'^## Related Concepts\s*$', 'last')
insert_before(p, '13-benchmark SII study',                  sec, r'^## Sources\s*$',          'last')
```

Three rules that make this safe:
1. **Match `^## …` against `split('\n')` lines, not `in s`** — a substring test can match
   frontmatter keys (`sources:`), inline prose, or a `### Sources` subheading.
2. **Use the LAST occurrence**, not `s.index()` — tail navigation sections (`## Related`,
   `## Sources`, `## References`) are what you want; earlier same-named headings are body content.
3. **Idempotency guard tests the section heading you are adding, not the anchor** — the anchor
   is present in every run by construction, so guarding on it always short-circuits to a no-op
   or never fires.

## Also: `sources:` list append needs the same scoping

The `add_source()` helper must scope its `re.search(r'(?m)^sources:\n((?:[ \t]*- .*\n?)+)')`
to `s.split('---\n', 2)[1]` (the frontmatter only). Searching the whole file lets the regex
latch onto a body-level "Sources" list, and the `if line in s` dedup pre-check silently
returns `source-exists` when the path appears only in the *body* (`Source: [[raw/articles/…]]`),
leaving the frontmatter list un-updated. Scope both the existence check and the regex to the
frontmatter block.

## Recovery

`git checkout -- wiki/entities/<page>.md` restores the committed version, then re-run the
corrected script. Cheap detection before `git add`:

```bash
git diff --stat wiki/                      # +80 where +42 expected = double-insert tell
grep -c "YourSectionHeading" wiki/entities/<page>.md   # must be 1
python3 -c "import re;s=open(P).read();print(len(re.findall(r'(?m)^sources:',s)))"  # must be 1
```

## Companion check: `git diff -U0 … | grep '^@@'`

The hunk headers name the *preceding* line, so `@@ -1020,0 +1021,78 @@ Source: [[…supermicro…]]`
tells you exactly where the block landed. If the named context line is mid-body rather than
just before your intended tail section, the anchor was wrong even though the diff "looks fine".
