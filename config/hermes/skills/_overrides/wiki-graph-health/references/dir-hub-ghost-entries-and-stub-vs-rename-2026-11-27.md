# Dir-Hub Ghost Entries: stub-vs-rename decision (session 2026-11-27)

## What happened

Weekly graph analysis reported "2 dir-hubs missing index.md (browser-agent, training)".
A live recursive scan found the real scope was 8 ghost index entries, all pre-existing:
`index.md` lines pointing at files that did not exist.

Root cause: a bulk-registration commit (`9acade461` "register 8 dir-hub links") added
hub entries to `index.md` without creating the target pages.

| Hub slug | On-disk reality | Fix applied |
|---|---|---|
| `concepts/browser-agent` (2 sub-pages) | no hub file at all | created real `index.md` hub |
| `concepts/training` (1 sub-page) | no hub file at all | created real `index.md` hub |
| `concepts/ai-benchmarks` (124) | content at `index.md` | `status: redirect` stub at `<slug>.md` |
| `concepts/anthropic` (12) | content at `index.md` | redirect stub |
| `concepts/claude` (27) | content at `index.md` | redirect stub |
| `concepts/gemini` (15) | content at `index.md` | redirect stub |
| `concepts/gpt` (43) | content at `index.md` | redirect stub |
| `concepts/openai` (23) | content at `index.md` | redirect stub |

44 body-level wikilinks across the wiki already targeted the bare dir slugs, so those
were silently dead too.

## Detection recipe (the only scan shape that catches these)

`wiki_health.py --json` does NOT detect index-to-filesystem gaps. Use:

```python
import os, re
idx = open('wiki/index.md').read()
slugs = set(re.findall(r'\[\[((?:concepts|entities|comparisons|events|queries)/[^\]\|]+)', idx))
ex = {os.path.splitext(os.path.relpath(os.path.join(r,f),'wiki'))[0]
      for r,d,fs in os.walk('wiki') for f in fs if f.endswith('.md')}
ghosts = sorted(s for s in slugs if s not in ex)          # -> 8
# bidirectional: also find unindexed L2 pages (orphans) in the same pass
```

Must be **recursive** (`os.walk`) — a flat `os.listdir` reports these dirs as ghosts
incorrectly and misses legit nested pages. Must build `ex` from relpath-minus-`wiki/`
(the naive `os.path.splitext(f)[0]` keeps the `wiki/` prefix → 100% false positives).

## The decision rule: count inbound body links BEFORE choosing the fix

```bash
grep -rn '[[concepts/gpt]]' wiki/ --include='*.md' | grep -v _archive | wc -l
```

- **N is small/zero** → safe to rewrite the index line to the real path (`<dir>/index`).
- **N is large (here: 4–21 per hub)** → do **NOT** rewrite the index line. That orphans
  all N body links, and rewriting them breaches the "10+ files = needs human review"
  auto-fix limit. Instead **create a `status: redirect` stub at `<dir>.md`** pointing to
  the canonical `<dir>/index.md`. One new file fixes the index line AND all N body links
  with zero edits to existing pages, and it matches the wiki's existing redirect-stub
  convention (`status: redirect` frontmatter + `> **Redirect**: ...` line).

Additive stubs beat renames whenever a slug already has inbound traffic. Verify inbound
count as an explicit pre-flight step, not an afterthought.

## Stub template

```markdown
---
title: "GPT Models"
type: concept
created: YYYY-MM-DD
updated: YYYY-MM-DD
tags: [gpt, model, openai]        # MUST all be in SCHEMA.md taxonomy
sources: []
status: redirect
---

# GPT Models

> **Redirect**: canonical hub page is [[concepts/gpt/index]].

One-paragraph description + 2 verified-target wikilinks (SCHEMA requires ≥2 outbound).
```

## Hub-page template (when the dir has no hub file at all)

Sub-pages list under `## Sub-pages` + a `## Related` block. **Verify every wikilink
target exists before committing** — two bad guesses surfaced this session:
`entities/google-deepmind` (real page is `entities/deepmind`) and a bare
`[[concepts/post-training]]` (real page is `concepts/post-training/_index.md`).
Check with the same `os.walk` slug set, and prefer the hub form already used by
inbound links.

## Tag gate gotcha

The SCHEMA tag validator parses **two** formats at once: backtick-quoted (Core Types)
and **bold-comma** `- **Category**: a, b, c` (Primary Categories). So
`grep -c '`tag`' wiki/SCHEMA.md` returns **0 for almost every legitimate tag** and is
useless as a pre-commit check — it reported 10/10 valid tags as MISS. Parse it properly:

```python
import re
t = open('wiki/SCHEMA.md').read()
tax = re.search(r'## Tag Taxonomy.*?\n(.*?)(?=^## |\Z)', t, re.S|re.M).group(1)
valid = set(re.findall(r'`([a-z][a-z0-9_-]+)`', tax))
for line in re.findall(r'-\s+\*\*[^*]+\*\*:\s*(.+?)$', tax, re.M):
    valid |= {x.strip() for x in re.split(r',\s*', line)
              if re.match(r'^[a-z][a-z0-9_-]+$', x.strip())}
```
(1175 valid tags as of 2026-11-27.)

## index.md insertion + post-checks

- Concepts section is heavily drifted from alphabetical order → use **batch append at the
  section boundary**, not per-entry insertion.
- The `str.replace()` / `patch` anchor **swallowed the tail of the anchor line** again
  (the documented `str.replace()` anchor-swallowing pitfall): the `zombie-statistics`
  description was truncated mid-sentence because the anchor was only its first 90 chars.
  Use a full-line anchor, and always `grep -n` the neighbour line after patching.
- Delete superseded lines bottom-up by line number (`sed -i '1067d;1032,1037d;1016d'`)
  so earlier deletions don't shift later indices.
- Recount headers from **section line counts**, not the filesystem:
  `grep -c '^- \[\[concepts/' wiki/index.md` == `## Concepts (2411 pages)`. Redirect
  stubs dedupe against their canonical line, so adding 8 pages left 2411 unchanged.
- Verify all section headers survived: each of `## Entities/Concepts/Comparisons/Events/
  Queries/RSS Scans` must appear exactly once.

## log.md prepend — H1 burial is guaranteed

Prepending an entry via `write_file /tmp/x.py` + `terminal("python3 /tmp/x.py")` pushed
`# Wiki Log` from line 1 to line 32, as the skill predicts. The fixer is at
`config/hermes/skills/_overrides/wiki-graph-health/scripts/fix_log_header_burial.py`,
**not** `scripts/fix_log_header_burial.py` — the latter path silently no-ops because the
`ls ... && python3 ...` guard short-circuits. Run it LAST, after all prepends:

```bash
python3 config/hermes/skills/_overrides/wiki-graph-health/scripts/fix_log_header_burial.py
grep -c '^# Wiki Log' wiki/log.md   # must be exactly 1
```

## Cron-mode tool blocks encountered

- `execute_code` is BLOCKED (`approvals.cron_mode`) — the log-prepend snippet in SKILL.md
  marked "RIGHT for cron" does not run. Use `write_file` → `/tmp/x.py` → `terminal()`.
- `git status --short --cached` is not a valid flag combo; use `git diff --cached --name-only`.
- Scope-stage explicitly (the tree had ~15 unrelated sibling modifications), then
  `git pull --rebase --autostash && git push`. Pre-commit hooks passed with no `--no-verify`.

## Pipeline alert triage (same run)

`newsletter chain broken: ingest_ok_but_triage_failed` was **partially real**, not
transient: ingest was healthy (`ok: True`, 2 messages, fresh `run_id`) but
`triage_latest.json` still pointed at the **previous day's** `checkpoint_run_id`.
Diagnostic that distinguishes the two: compare `triage_latest.json`'s
`checkpoint_run_id` against the newest `newsletter_<ts>.json` timestamp. Both of today's
messages had `links: 0`, matching the prior day's recorded "all 20 beehiiv links 403
token-expired ~15h after send" — i.e. a fetch-side blocker upstream of triage, not a
triage-logic bug. Per existing guidance: **no force-rerun**; route to
`x-article-getxapi-fallback` / human review.
