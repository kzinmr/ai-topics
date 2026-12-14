# Trending batch run — 2026-12-14 (weekday noon, 12:00 UTC)

Outcome: 1 commit, 12 files, both pre-commit hooks green after ONE fix round,
7/8 primary fetches + 12/12 HN comment trees, index parity 2510/991 both headers,
single `# Wiki Log` header.

## New classes this run

### 1. `grep -cw`=1 does NOT protect a SHORT generic tag; and one passing pre-check does not clear the whole frontmatter set

`agent-capabilities` was rejected by the tag validator even though it reads like a plain
compound of two taxonomy words. The `agent-`-prefixed region is dense (`agent-safety`,
`agent-security`, `agent-governance`, `agent-identity`, `agent-observability` …) so
"obviously a category" judgement fails exactly like `licensing` / `emulation` / `readability`.

Cheapest recovery when the hook names ONE tag and a near-synonym already exists in SCHEMA:
`grep -cw <near-synonym> wiki/SCHEMA.md` then **SWAP** (`agent-capabilities` → `agent-security`,
`-cw`=1) instead of minting a synonym. Cost stayed at one `sed -i` + one `git add` + re-`git commit -m`;
the commit was never reverted.

The sharper lesson: **the batch script's tag pre-check passed 16/16 and the commit still blocked.**
Those 16 were the tags I *intended*; the page frontmatter contained a 17th (`agent-capabilities`)
that never made it into the script's `PLANNED` list. A pre-check built from your intentions is not a
pre-check.

Fix — derive the validated set FROM THE WRITTEN FILES:

```python
import re, os
def planned_tags(page_paths):
    tags = set()
    for pp in page_paths:
        t = open(pp).read()
        m = re.match(r'^---\s*\n(.*?)\n---', t, re.S)
        blk = re.search(r'^tags:\s*\n((?:\s+- .*\n?)+)', m.group(1), re.M)
        if blk:
            tags |= {l.strip('- ').strip().strip('"\'') for l in blk.group(1).splitlines()}
    return tags
bad = [t for t in planned_tags(new_pages + appended_pages) if t not in valid_schema_tags]
assert not bad, bad
```

Even cheaper one-liner before `git add`, since the hook is just a script:
`python3 .githooks/pre-commit-tag-validator.py` against the working tree
(note: it reads *staged* files, so `git add` first, then run it, then commit).

### 2. Self-authored Han leak in the JP report, again, but this time the gate list caught it only because the token was on the known list

The report script emitted `线程` (simplified 线, for スレッド) and `产品` (simplified 产, for 製品)
inside otherwise-clean JP prose — the documented `软件/银行/审查/哪个` family, two NEW members
(`线`→スレッド, `产`→製品). `hangul: 0` and `「」 26/26` printed green while both shipped.
Add to the eyeball list: `线`, `产`, plus the existing `软件/银行/审查/哪个`.

**Recovery trap**: `patch` could not fix `线程` because the tool compares old_string to new_string
*after* I re-typed the Han characters — I reproduced the identical simplified codepoint every time and
got `old_string and new_string are identical` four times in a row (exact-failure loop warning).
Do NOT try to type the correct kanji into a patch new_string for a simplified-Chinese leak.
Instead route the fix through a Python replace script written with **escaped codepoints** so no
ambiguous glyph ever has to be re-typed:

```python
t = t.replace('\u7ebf', '')                    # drop stray simplified 线
t = t.replace('\u7ebf\u7a0b\u304c', '\u30b9\u30ec\u30c3\u30c9\u304c')  # 线程が -> スレッドが
```

Same principle for any CJK typo class: express both sides as `\uXXXX` escapes or katakana, never as
raw lookalike Han.

## Positive confirmations (no action needed)

- `hn_algolia_supplement.py --days 2 --min-points 20` run backgrounded with
  `notify_on_complete=True` — read the output file after, never foreground (60s hard cap).
- The documented **points-only sweep + keyword sweep + front-page sweep** triad was jointly required:
  the keyword block caught HDCP/Kidscreen/OpenAI-revenue/Schanuel, the points sweep caught the
  Dropbear SSH timing leak and Google Fi stories the keyword terms missed.
- Heading-anchored append (`\n## Related` first hit) worked on `entities/superpowers.md` with zero
  mis-inserts; idempotency guard + `updated:` bump via `re.sub` scoped to the page only.
- `git commit -m` in cron, both hooks (index validator, tag validator, content regression, JP policy,
  filename policy) ran and passed with no `--no-verify`.
- Scoped `git add` (12 named files) kept ~26 concurrent `config/hermes/skills/` modifications and two
  unrelated untracked files (`inbox/hot-post-drafts/…`, `scripts/classify_stubs.py`) out of the commit.
- Index alphabetical insert used section-bounds + `_index`-skip as documented; both new concept lines
  landed in correct sorted position (verified with `grep -n` + neighbour read).
- Post-commit parity check is the only thing that catches header drift — 2510/991 matched here, so no
  reconciliation commit was needed.
- Sibling-job overlap was heavy again (active-crawl 11:00 had already taken sid.ai LLM-output
  crossover, AI Hulud worm, BT infohash, Seagate; hot-post 09:30 had OpenAI revenue). Marking those
  `✅ 済み` with **find-verified** paths rather than re-creating them was most of the run's value.
- `web` toolsets were not needed at all: direct urllib (Chrome UA + gzip sniff) got 7/8 primaries;
  the one 403 (fox40.com) was classified from the HN comment tree instead.
