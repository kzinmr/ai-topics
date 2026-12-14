# Watchdog Session 2026-11-28 — index text-splice class + dir-hub grep false hits

Two durable learnings from the 2026-11-28 17:35 UTC watchdog run.

## 1. Text-splice corruption in index.md (NEW corruption class, self-inflicted by watchdog)

**Symptom**: an index.md entry's description fuses a fragment from an unrelated older entry:

```
- [[concepts/training/index]] — Training cluster hub — training-methodology
  sub-pages (TRL), distinct from concepts/training-infrareach a study that
  confirms them, 11% have no study anywhere (Oct 2026)
```

The tail (`reach a study that confirms them...`) belonged to the 2026-10-30
trending-topics zombie-statistics entry. The `concepts/training-infra` text
and the foreign fragment were spliced mid-word, destroying both.

**Detectors that MISS this class**: `validate_index.py` (clean, exit 0),
pipe/triple-bracket/line-number scans, tag validator. Only eyeball review of
descriptions catches it.

**Root-cause trace recipe**:
```bash
git log --oneline -S '<unique splice fragment>' -- wiki/index.md
# → 1dfe15ae9  (the PREVIOUS day's watchdog dir-hub ghost fix)
git show 1dfe15ae9:wiki/index.md | grep -n '<fragment>'   # confirm introduced there
```

**Fix**: rewrite the entry description cleanly with a proper wikilink target
(`distinct from [[concepts/training-infra/_index]]`), re-run
`validate_index.py`, commit.

**Lesson for future watchdog runs**: when a dir-hub ghost fix patches index
lines adjacent to drifted/unalphabetical entries, a mis-anchored patch can
splice neighboring content. After any multi-line index patch, `grep -n` the
touched lines and read the FULL rendered entry text — structural validators
don't check semantics. If index.md entries look garbled, suspect recent
watchdog/ghost-fix commits via `git log -S` before assuming pipeline drift.

## 2. Stale graph-report dir-hub claims + bare-slug grep false hits

The 11-27 weekly graph report recommended creating dir-hub registrations for
`concepts/browser-agent/` and `concepts/training/`. By the 11-28 watchdog run
both were ALREADY fixed (by `1dfe15ae9`, same commit above): `index.md` hubs
exist on disk and are registered in main index.md.

**Grep pitfall**: verifying registration with a bare-slug grep is wrong.

```bash
grep -c '\[\[concepts/training\]\]' wiki/index.md   # → 0 (FALSE alarm!)
grep -n '\[\[concepts/training' wiki/index.md        # hits are
# [[concepts/training/index]] AND [[concepts/training-infra/_index]] — the
# former doesn't match, hits all belong to the DIFFERENT training-infra hub
```

Hubs are registered as `[[<dir>/index]]` (or `[[<dir>/_index]]`), so a
link-pattern grep for the bare slug misses them, and a prefix grep conflates
`<dir>` with `<dir>-infra` / `<dir>-*` sibling hubs.

**Correct verification** — check exact registration strings:
```bash
grep -F '[[concepts/training/index]]' wiki/index.md
grep -F '[[concepts/training]]' wiki/index.md
grep -F '[[concepts/training/_index]]' wiki/index.md
```
Any one hit => registered, skip. Also always re-verify last week's report
claims live before acting — a sibling watchdog/health-fix run may have closed
them (observed twice now: 2026-05-11 pipe corruption, 2026-11-28 hubs).

## 3. Pipeline triage dispositions (context, not new rules)

- `blog-triage` 503 "Local LLM server is busy; Hermes should fall back to the
  external provider" with NO fallback = NEEDS-HUMAN (same class as
  2026-11-13 `x-accounts` 503 no-fallback). Do not force-rerun.
- `blog-wiki-ingest` chained failure ("failed to parse JSON response from
  blog-triage output") is a cascade — self-heals when triage succeeds.
- Two jobs now share `Response truncated due to output length limit`
  (blog-wiki-ingest, skeleton-enrich-daily) => recurring class; if a third job
  hits it, escalate to the user for output-budget/payload trimming.
- Uncommitted wiki files from a still-running sibling job (trending-topics /
  active-crawl WIP, verified via its log.md entry): leave for the owning job
  to commit; scope-stage only your own files.
