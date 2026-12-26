# Triage builder: shared `d()` helper, argument-order bugs, and the mandatory post-save audit

Validated: newsletter-triage `20261224T101040Z` (Dec 24 2026, 3 newsletters / 60 candidates / 58 decisions).

## The bug family: positional helpers + `None` placeholders

Triage builders usually route a CJK payload through `write_file` → `terminal python3` (heredocs are
blocked by `tirith:confusable_text`). Once you have a shared positional helper like:

```python
def d(item, src_pub, title, url, raw, action, stars, reason, path, excerpt, msg): ...
```

…every call site with an optional field becomes a landmine. Three distinct failures fired in ONE run,
all at the same call site (a loop generating beehiiv batch members):

| Attempt | Symptom | Root cause |
|---|---|---|
| `..., reason, None, M_B)` | field shift | `None` consumed `path`, `M_B` consumed `excerpt`, `msg` dropped |
| `..., 3, EX_B, reason, why, None, M_B)` after refactoring the loop | `NameError: name 'why' is not defined` | loop variable removed but the old positional tail left in place |
| `..., 3, EX_B, reason, None, M_B)` (intending `path=None`) | `candidate_wiki_path` contains a **full Japanese sentence**; `body_excerpt` empty | `EX_B` (an excerpt) was passed into the `reason` slot, `reason` into `path`, `None` into `excerpt` |

**None of these are caught by `ast.parse`.** The lint gate in `cron-builder-script-cjk-pitfalls.md` only
proves the file parses. A builder can pass lint, run clean, print `saved …`, and emit 26 decisions with
Japanese prose in the path field and empty excerpts — which the downstream ingest then acts on.

## The fix: keyword args + in-helper normalization

1. **Call the helper with keyword arguments for every optional field** (`path=`, `excerpt=`, `stars=`).
   Argument order stops mattering; `None` misassignment becomes impossible.
2. **Normalize inside the helper, not at the call site**:
   `"candidate_wiki_path": path if path else None` — never hand-pass `None` positionally.
3. For generated/batch members, define a small **named sub-helper** that hardcodes the shared
   `reason`/`excerpt`/`path` (e.g. `make_bee(item, title)`) instead of threading them through the loop.
   The loop then varies exactly one thing: the link number.
4. Never build a loop over `(n, why)` tuples and then delete `why` from the tuple list while the body
   still references it — refactor the body in the same patch.

## Mandatory post-save audit (extends "Post-Triage Verification")

The documented one-liner only counts take/ref/skip. That is NOT sufficient — it passed while the JSON
was corrupt. Always add these three probes against the saved file (hardcoded path, no pipes):

```bash
python3 -c "
import json
d=json.load(open('/opt/data/.hermes/cron/data/newsletter/triage_latest.json')); ds=d['decisions']
print(len(ds), 'T',sum(1 for x in ds if x['recommended_action']=='take'),
      'R',sum(1 for x in ds if x['recommended_action']=='reference'),
      'S',sum(1 for x in ds if x['recommended_action']=='skip'))
print('missing:',[x['item_id'] for x in ds if not x.get('body_excerpt') or not x.get('reason_ja')])
print('bad paths:',[x['item_id'] for x in ds if x['candidate_wiki_path'] and '/' not in str(x['candidate_wiki_path'])])
ids=[x['item_id'] for x in ds]; print('dupe ids:',len(ids)-len(set(ids)))
"
```

- **`bad paths` probe is the killer.** Every real `candidate_wiki_path` is `namespace/slug` — a value
  with no `/` is proof of field corruption (in this run: two beehiiv Japanese reason strings surfaced
  as paths). Catches the bug the star-count check misses.
- Also print the per-`message_id` counts and confirm they sum to the checkpoint's candidate count
  (here 20 + 20 + 18 = 58 vs 60 candidates, the 2 missing being the dedup'd duplicate-URL variants).
- Run this audit **before** `archive_triage.py` — archiving a corrupted decisions array poisons
  `archive_index.json` with junk URLs (running the archiver twice is safe: second run reports
  `All items already archived (dedup)`, which also doubles as an idempotency check).

## `archive_triage.py` splits archive file + index across two commits

`archive_triage.py` writes BOTH `wiki/raw/archived/triage/{source}/{date}_{run}.json` and
`wiki/raw/archived/triage/archive_index.json`. A targeted `git add` of only the dated file leaves the
index dirty — it then rides along in the *next* session's commit. Add both in the same commit, or make
a follow-up commit in the same run:

```bash
git add wiki/raw/archived/triage/newsletter/<date>_<run>.json \
        wiki/raw/archived/triage/archive_index.json
```

Note the index lives at `triage/archive_index.json` (one level ABOVE the per-source dir), not inside it —
`git add wiki/raw/archived/triage/newsletter/archive_index.json` silently matches nothing.
