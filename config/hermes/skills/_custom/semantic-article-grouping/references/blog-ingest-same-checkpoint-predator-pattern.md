# blog-ingest job as same-checkpoint triage predecessor (blog-triage, 2026-11-25 run 20261125T100016Z)

## The pattern

The `blog-ingest` cron job (workdir `/opt/data/ai-topics`) does NOT just save raws — when the batch is small/high-signal it also **ingests directly and writes its own verified skip list** into `wiki/log.md`. In this run, blog-ingest's log entry (top of log.md, same `checkpoint run 20261125T100016Z` as the checkpoint) listed:

- **Ingested (pages)** — every AI article in the batch mapped to its target page (simon-willison ×2, gary-marcus ×2, events/nvidia-ceo-transition-2026, concepts/recursive-self-improvement + entities/dwarkesh-patel)
- **Skipped (verified, no action)** — the 14 non-AI items listed by filename, with the parenthetical "All left to blog-triage archival."

So blog-triage's correct output for that batch is **0 takes / 0 references / N skips, pure archival**. Do not re-decide what the ingest job already decided and applied.

## How to verify (do NOT trust the log claim alone)

Per the `wiki-ingest-log-claim-vs-applied-content` rule, a log entry asserting coverage can be wrong. Before marking each already-ingested item as skip, verify the article-specific content is actually in the page body:

```bash
cd /opt/data/ai-topics/wiki
# 1. Does the raw hash appear in the target page (sources or body cite)?
grep -c "dwarkesh.com--p-rsiobjections" concepts/recursive-self-improvement.md
# 2. Does a SPECIFIC claim string from the article appear in a section?
grep -n "Jerry Han\|corsaren\|Max Farrens" concepts/recursive-self-improvement.md
# 3. Is updated: fresh?
grep -n "^updated:" <target-page>
```

All three green → genuine skip (already captured). Sources-only (grep hit only in frontmatter `sources:`) → it is still a real coverage gap; take as existing-page update.

## Efficiency notes

- Check `log.md` head (`sed -n '1,30p' wiki/log.md`) FIRST — the ingest entry for the same run_id sits at the top, newest-first. Grep for your `checkpoint_run_id` there.
- When log.md lists 14+ skips "left to blog-triage archival", build skip decisions with stars=1 for non-AI and stars=2 for already-covered, per decision (body_excerpt mandatory even for batch-adjacent skips).
- The batch-skip grouping optimization is unnecessary at ~18 decisions; individual rows kept the archive more useful for URL dedup.

## Commit hygiene for archive-only runs

The archive step's `git add` must be targeted — other pipelines (newsletter-ingest etc.) leave uncommitted raws in the same tree during the parallel window:

```bash
git add wiki/raw/archived/triage/archive_index.json \
        wiki/raw/archived/triage/blog/<date>_<run_id>.json
git commit -m "wiki: blog triage archive <run_id> (0 takes, N skips)"
```

The archive path printed by `archive_triage.py` may show `/opt/data/.hermes/home/ai-topics/...` — that is a symlink to the canonical repo; `readlink -f` confirms before worrying.
