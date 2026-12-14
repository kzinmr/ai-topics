# Watchdog Auto-Fix 2026-12-10 — Dir-Hub Bare-Link Stub + Weekly-Report FP

Run: `wiki-watchdog-fix` @ 17:35 UTC. `wiki_health` report was null; `pipeline-watchdog`
reported 0 alerts. Committed `fac686378`, pushed; pre-commit hooks passed.

## Headline: the weekly report's #1 "HIGH" recommendation was a SCANNER FP

The 2026-12-04 weekly-graph report claimed:
> **~600 broken refs come from just 3 link-form bugs**: `entities/_index` (415),
> `concepts/context-engineering` (141, hub is `/index`), `concepts/local-llm/_index` (46).
> One path-normalization pass clears ~16% of all broken links, zero authoring.

**2 of the 3 are FALSE POSITIVES.** The `_index` links resolve because the `_index.md`
files exist:
```
[ -f wiki/entities/_index.md ]           → YES  (379 `[[entities/_index]]` refs, all valid)
[ -f wiki/concepts/local-llm/_index.md ] → YES  (65 refs, all valid)
```
The weekly scanner builds its `existing` set from `_index`-bearing *directories* but omits
the *dir-hub `_index` slug* form (`entities/_index`, `concepts/<dir>/_index`) — so every
link to a hub's `_index.md` is miscounted as broken. **Do NOT batch-normalize `_index`
links.** Always `[ -f <target>.md ]` before "fixing" any link the report flags.

## The one genuine bug: a bare wikilink to a DIRECTORY with no redirect stub

`concepts/context-engineering/` is a directory (hub = `_index.md`), but there was **no**
`concepts/context-engineering.md` stub. Obsidian wikilink resolution asymmetry for a
directory path:

| link form | resolves? | action |
|---|---|---|
| `[[concepts/foo\|Display Text]]` (pipe) | **YES** — falls back to the dir index note | LEAVE ALONE (152 here) |
| `[[concepts/foo]]` (exact bare, no pipe) | **NO** (no stub) | create redirect stub |
| `[[concepts/foo/_index]]` / `[[concepts/foo/index]]` | YES (explicit) | fine as-is |

**Correct fix = ONE redirect stub, not rewriting 42 links.** Modeled on the house
`concepts/claude.md`:
```markdown
---
title: "Context Engineering"
type: concept
created: 2026-12-10
updated: 2026-12-10
tags: [agent-harness, context-management, concept]   # all must be in SCHEMA.md
sources: []
status: redirect
---

# Context Engineering

> **Redirect**: canonical hub page is [[concepts/context-engineering/_index]].
<2-3 sentence summary + Related wikilinks>
```
Then register in index.md (alphabetical, sibling of `concepts/context-engineering/_index`)
and bump the Concepts header count via the per-section-slice recount formula.

## PITFALL that bit live: bulk regex leaked into queries/ and mid-file log.md

My first attempt used `os.walk(wiki)` skipping only `/raw`,`/transcripts`,`_archive`, and a
regex `\[\[concepts/context-engineering(\|[^\]]+)?\]\](?!/)` (the `(\|...)?` matched the
pipe form too). Result:
- Rewrote 152 **working** `[[slug|Display]]` pipe-links → `/_index|Display` (cosmetic churn).
- Leaked into `queries/2026-10-04-uncommitted-wip-snapshot-query.md`, three
  `wiki-graph-analysis-weekly-*.md` reports, and MID-FILE `log.md` historical entries
  (audit-trail corruption — the general "exclude log/raw/queries" rule).

**Recovery:** `git checkout --` on each leaked path (queries/*, log.md, and the entities/
concepts/comparisons/events trees). Final `git status --short -- wiki/` = exactly
`M index.md`, `M log.md`, `?? concepts/context-engineering.md`.

**Rules for any watchdog bulk wikilink fix:**
1. Scope the walk to `entities/ concepts/ comparisons/ events/` ONLY (NEVER `queries/`,
   `raw/`, `log.md`).
2. Scope the regex to the **exact** `[[target]]` — no `(\|...)?` pipe group.
3. Commit nothing until `git diff --stat` shows only intended files; assume revertible.
4. When the target is a *directory*, prefer a redirect stub over link rewriting.

## log.md H1 burial (recurred) — use the fixer script
The cron-safe `write_file /tmp/x.py + terminal python3` prepend buried `# Wiki Log` (my
entry landed above it). I re-implemented the restore inline, but the **dedicated fixer
already exists**: `~/ai-topics/config/hermes/skills/_overrides/wiki-graph-health/scripts/fix_log_header_burial.py`
(NOT `~/ai-topics/scripts/`). Run it LAST, after your own prepend. Verify `grep -c '^# Wiki Log'` == 1.

## Pipeline triage (all report-only, no action)
`newsletter-ingest`/`newsletter-triage` "error" (503 LLM busy) = self-recovery FP —
downstream `newsletter-wiki-ingest` rebuilt triage, ingested 4 newsletters, `ok=True` +
`recovered_by` present. `active-crawl` 503 retrying; `raw-backlog-ingest` paused since
08-19; `Weekly AI digest`/`jp-to-en-translation`/`llm-pricing-monitor` pre-weekly retries.
549 orphans + 6 same-namespace forks + ~55 topic-tree relocations + ~230 generic-CS stubs =
human-review scope, NOT watchdog auto-fix.
