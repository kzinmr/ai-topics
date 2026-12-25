# SCHEMA mint pitfalls in the batch script (VERIFIED 2026-12-25, trending-topics run)

Clean run: 11-file commit, both pre-commit hooks green after ONE fix, 2 new pages + 3 appends +
2 raws + 3 SCHEMA mints. The single round-trip was a SCHEMA-mint formatting bug — catalogued here
because the failure is silent until commit time.

## Class 1: `rstrip()` + append fuses the new tag with the line's last token

Batch-script mint pattern that broke:

```python
pat = re.compile(r"^(- \*\*" + label + r"\*\*: .*)$", re.M)
body = m.group(1)
new = body.rstrip() + " " + ", ".join(add)   # <-- BUG
```

The Models / Domain Concepts category lines end WITHOUT a trailing comma, so this yields:

```
... tokenizer, training-data-commons capability-withdrawal, music
... scientific-freedom, dumpclaude-cancel-claude-campaign data-integrity
```

The validator (`.githooks/pre-commit-tag-validator.py`) parses a category line with
`re.split(r',\s*', line)` after `- **Category**:\s*(.+?)$`. The fused run is one "tag" —
`"training-data-commons capability-withdrawal"` — which matches neither the new tag nor the
pre-existing one. Result: the hook blocks with TWO violations, one of which is a tag that was
valid before your edit (`data-integrity` fire came from the same cause on a different line).

**Why your own pre-check misses it**: the standard in-script verification uses a word-boundary
search like

```python
re.search(r"(?<![a-z0-9-])" + re.escape(t) + r"(?![a-z0-9-])", schema_text)
```

A preceding SPACE satisfies `(?<![a-z0-9-])`, so a fused token passes. The validator is
comma-delimited; your check is character-delimited. They are not equivalent.

**Correct mint**:

```python
new = body.rstrip().rstrip(",") + ", " + ", ".join(add)
# then verify the way the validator does:
assert re.search(r"(?:^|, )" + re.escape(t) + r"(?:,|$)", new_line_after_category_prefix)
```

or simply append into the token list rather than the raw line: `tokens = [x.strip() for x in
body.split(":",1)[1].split(",")]`; `tokens += add`; `"- **%s**: %s" % (label, ", ".join(tokens))`.

**Recovery (2 steps, no rework)**:
```bash
sed -i 's/training-data-commons capability-withdrawal, music/training-data-commons, capability-withdrawal, music/; s/dumpclaude-cancel-claude-campaign data-integrity/dumpclaude-cancel-claude-campaign, data-integrity/' wiki/SCHEMA.md
git add wiki/SCHEMA.md && git commit -m "wiki: ..."   # original commit message preserved, nothing staged was lost
```

## Class 2: pre-flight the hook directly instead of re-implementing it

Do not hand-roll a tag validator when the real one is in the repo:

```bash
cd ~/ai-topics && python3 .githooks/pre-commit-tag-validator.py
# ✅ Tag validation passed — 8 files, all tags in SCHEMA taxonomy
# ❌ TAGS NOT IN SCHEMA.md TAXONOMY (2): ...
```

Run it after `git add`, before `git commit`. It reads staged files the same way the hook does, so
it reproduces the exact verdict without burning a commit attempt. Cheapest guard for any run that
mints tags: SCHEMA patch → `git add` → this script → commit.

## Class 3: a page's tag list in the batch script ≠ the page's frontmatter (this run's second near-miss)

`plans = {page: [tags]}` hardcoded in the batch script is a THIRD copy of the tag list (frontmatter,
staged file). When the tag-fire post-mortem says "drop tag X", fixing only the staged page leaves
the script re-asserting X on re-run — the `TAG FAIL` guard fired on the stale script, not on the
file. On any tag swap/drop: edit the staged page AND the script's `plans` dict (and re-run the
script — it is idempotent, so re-running after the fix is free).

## Class 4: JP report Han-grep found four leaks the documented Hangul+bracket gates passed clean

`hangul: 0` and `「」 35/35` printed green while the report shipped: 有价值 (for 価値ある), 卖出す (for
売る), 客观的 (for 客観的), and a word-order corruption 作自作曲 (from editing 自作の曲 after a
mid-run edit). The first three are simplified-Chinese-only forms — caught by the documented
`re.findall(r'[\u4e00-\u9fff]{2,}', report)` EYEBALL gate, which is why the gate is a print and not
an assert (JP legitimately uses kanji). The fourth is a corrupted JP compound made of legitimate
kanji that NO codepoint gate can catch: the 2+ Han runs list had to be read. Practical rule: when a
JP sentence has been edited after drafting (especially deletions), re-read that sentence
character-by-character — word-order corruption clusters at edit boundaries.

Also: `SUSPECT-ROMANIZATION` fired once on `オープンソースAI` (katakana stem + bare latin `AI`) —
that one is a legitimate product term, so read the hits, never suppress the gate.

## Index splice-boundary (re-confirmed from 2026-12-21 rule, no incident)

`start = idx.index("\n", m.start()) + 1` after matching `^## Concepts \(\d+ pages\)` (never
`m.end()` of a `\s*$` pattern) — the `_index` hub line survived, and post-commit parity held
first-try: concepts 2584/2584, entities 993/993, both new slugs `grep -c` == 1.
