# Uncommitted working-tree preemption (blog triage)

**Validated:** 2026-12-16, blog-triage run `20261216T100039Z` (17 candidates + 3 unsaved).

## The failure mode

A sibling pipeline (wiki-health-fix, active-crawl, raw-backlog, a manual enrichment run, or an
ingest job that edited pages but crashed before committing) can leave wiki edits sitting in the
working tree **uncommitted AND with no `log.md` entry**.

Every dedup check this skill prescribes is log.md- or git-history-based:

- `grep "$(date +%F)" wiki/log.md` → **zero hits**
- `git log --oneline --since=...` → nothing relevant
- `search_files` / `grep` on the committed page → **stale content**, article absent

So all the normal signals say "greenfield gap, take it." The content is already on disk, in full
detail, in an uncommitted diff.

In the validated session, `git status --short -- wiki/` showed **12 modified files / 140 added
lines**, plus an untracked brand-new `concepts/agentic-attack-platforms.md` (65 lines) created the
same day with the candidate's raw file already registered in its `sources:` frontmatter. That one
file captured the entire KrebsOnSecurity ARTEX article — CVE-2026-142748, the 81 US gov servers,
Censys 1.5M, Hunt Intelligence 12,000 addresses, Huntress 270 commands/hour, the White House
Dec 11 directive. Without the `git diff` check it would have been a duplicate ★★★★★ take.

8 of 17 candidates were already captured. Final: 2 takes / 3 references / 14 skips.

## The check (run it BEFORE rating anything)

```bash
cd /opt/data/ai-topics

# 1. Are there uncommitted wiki edits at all?
git status --short -- wiki/ | head -40

# 2. What did they add? (fastest per-page coverage probe — added lines only)
git diff -- wiki/entities/<candidate-page>.md | grep "^+" | head -30

# 3. Untracked NEW pages (the strongest preemption signal — new concept pages)
git status --short -- wiki/ | grep '^??'

# 4. Frontmatter sources: is this candidate's raw file already registered?
head -20 wiki/concepts/<page>.md | grep -A8 "sources:"
```

Then **read the added lines** for the candidate's specific claims (numbers, named tools, CVE ids,
quotes). If present → `skip`, reason cites "already captured in the uncommitted working tree by a
parallel pipeline".

## Distinguishing the three preemption states

| State | How to tell | Action |
|---|---|---|
| Committed + logged | `log.md` grep hits | skip (normal dedup) |
| Committed, NOT logged | `git log -p` shows it, log.md silent | skip; flag the missing log entry in your report |
| **Uncommitted, NOT logged** | `git status` shows `M`/`??`, `git diff` carries it | skip; **flag for the next ingest/watchdog job to commit + log** |
| Untracked new page, `sources:` has your raw file | `git status` `??` + frontmatter grep | skip — the page was created *from* this candidate |

## Commit hygiene — the trap this creates

Because the working tree is dirty with someone else's work, **never** run:

```bash
git add wiki/ && git commit ...   # WRONG — sweeps the sibling's 12 pages into your commit
```

Stage only your own outputs:

```bash
git add wiki/raw/archived/triage/blog/<date>_<run_id>.json \
        wiki/raw/archived/triage/archive_index.json
git commit -m "wiki: blog triage report <run_id> (N takes, M refs, K skips; archive)"
git push
```

Then `git status --short -- wiki/ | wc -l` to confirm the sibling's files are still uncommitted
(that is the *correct* outcome — they belong to their own job), and report the leftover count to
the user so the next watchdog/ingest run picks them up.

## Why the ARTEX case is the canonical example

`concepts/agentic-attack-platforms.md` had `created: 2026-12-16` and
`updated: 2026-12-16` in its frontmatter — but `grep -n "2026-12-16" wiki/log.md` returned
**nothing**, and `head -30 wiki/log.md` showed the newest entry was `[2026-12-15]`. A page created
*today*, absent from the log, invisible to every documented dedup step. Only `git status`
revealed it (as `?? wiki/concepts/agentic-attack-platforms.md`).

Corollary: **a page whose `updated:` is today but which has no today `log.md` entry is itself a
red flag** that a pipeline died between editing and committing. Worth mentioning in the triage
report even when all its candidates end up as skips.
