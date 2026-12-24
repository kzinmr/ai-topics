# Cron wiki-health-fix — clean-run baseline (2026-12-19)

Follow-on to `cron-health-fix-clean-run-2026-12-18.md`. Digest: 991 entities / 2550 concepts / 35 comparisons / 3576 L2 / 0 skeletons / orphans=0.

## What was needed this run (all small)

1. **1 top-level orphan**: `queries/2026-12-16-skeleton-enrich-stub-action` (skeleton-enrich daily query page missed registration by upstream cron). Registered after the 2026-12-15 entry in the run block, not strict alphabetical (section has known drift — anchor next to siblings).
2. **Queries header decay again**: 82 → 84 (actual `- [[queries/` section-line count). Confirms the 12-18 lesson: ALWAYS recount headers, Queries is the chronic lagger. Recounted all 5 sections in one Python pass: entities 992, concepts 2545, comparisons 35, events 61 all OK; only Queries mismatched.
3. **Log header burial recurred** after my own prepend (as skill predicts) — ran `fix_log_header_burial.py` LAST: "Header buried at line 10; restoring to line 1, 288 entries preserved".
4. **Sibling uncommitted changes**: dirty tree had a legit sibling edit (`consumer-ai-data-liquidation-in-bankruptcy.md` +backfill) + orphaned newsletter raw file → scope-staged them together (no `git add -A`), pre-commit tag check passed naturally.

## Verified clean (no action)

pipe=0, double-pipe=0, triple-bracket=0, line-number=0, validate_index.py exit 0 (3744 lines). No ghost/orphan/FM issues beyond the one query page.

## Note

`grep -c '\[\[queries/'` whole-file count (84) vs header — count section lines, but for Queries the whole-file and section counts coincided here.

## Chronic pattern confirmed (3 consecutive days)

Queries header decayed 78→82 (12-18) → 82→84 (12-19). The upstream `skeleton-enrich-daily` cron registers query pages in index.md but never bumps the `## Queries (N pages)` header. **For any wiki-health-fix run: recount ALL section headers in one Python pass even when orphans=0 and corruption=0.** Entities/concepts/comparisons/events matched every run; Queries is the chronic lagger. Standard fix list for an otherwise-clean run: (1) register any unregistered top-level skeleton-enrich query page, (2) Queries header recount, (3) fix_log_header_burial.py LAST after your own log prepend, (4) scope-stage sibling dirty-tree wiki edits + orphaned raw/newsletters files into the same commit (never `git add -A`).

## SKILL.md size wall hit

SKILL.md sits at ~100K chars (limit 100,000) — net-growing patches fail. New-session lesson: this file is in net-shrink-only territory; put new knowledge in references/ and use minimal-pointer patches (brace-glob style like `cron-health-fix-clean-run-2026-12-{18,19}.md`) when adding ref pointers to SKILL.md.
