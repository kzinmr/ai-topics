# Wiki Health-Fix Clean Run — 2026-12-22 (orphan-only baseline)

Cron `wiki-health-fix` run. Digest reported exactly ONE actionable issue (1 orphan);
everything else clean or out of auto-fix scope. Useful as a clean-run template for
minimal-diff health-fix sessions.

## What the digest said vs what was real

- index.md corruption: digest silent, but per skill rule (wiki_health.py --json does NOT
  include index_corruption reliably) verified LIVE with Python counts on
  `wiki/index.md`: pipe_prefix=0, line_number_prefix=0, triple_bracket=0,
  space_prefix=0. validate_index.py exit 0. → No Phase 1 action.
- Orphans: 1 — `concepts/data-mixing-superscaling`. Verified via `ls` + `head -30`:
  48 lines / 3 KB, frontmatter complete, `sources:` set, all 6 tags SCHEMA-valid
  (grep each `` `tag` `` against SCHEMA.md — note tags live on long comma-separated
  `- **Category**:` lines, so `grep "tag" SCHEMA.md` hits even when the tag is valid;
  check with backticks or read the category line). Real content → REGISTER, not delete.
- Stale 3,061 and unprocessed raw 8,047: report-only. Do NOT bulk-touch `updated:`
  (false freshness) — those are dreaming / raw-backlog pipeline territory.

## Registration mechanics (1-item, Approach A)

- Anchor: two adjacent index lines via `sed -n '2050,2053p' wiki/index.md` (NEVER
  read_file output in a patch anchor — `N|` trap).
- Inserted after `[[concepts/data-filtering-scaling-laws]]` (alphabetical).
- Header recount: `grep -c '^- \[\[concepts/' wiki/index.md` = 2566 → patched
  `## Concepts (2565 pages)` → 2566. Cross-checked ALL section headers in one shot:
  `grep -c '^\- \[\[<ns>/'` per namespace vs `grep -n '^## ' wiki/index.md`.
  Entities/Comparisons/Events/Queries all matched — only Concepts needed the fix.

## Pitfalls hit this run

1. **`git pull --rebase` fails with unstaged sibling changes.** The tree had
  modifications from sibling subagents (`config/hermes/skills/...`, strays like
  `anom.md`, `brave.html`). Do NOT stash/pull — sibling cron jobs may be mid-write.
  Scope-stage only your files (`git add wiki/index.md wiki/log.md`), commit, push.
  Pushing without pull succeeded (fast-forward). Report sibling-wip as info-only.

2. **log.md prepend header-count verification is content-dependent.** The
  write_file→/tmp/x.py→terminal recipe correctly inserted below the `_Log of all wiki
  changes..._` marker with H1 intact (`grep -c '^# Wiki Log'` = 1). BUT the
  verification print `content.count('# Wiki Log')` on the PREPEND string reported 24 —
  that counts body occurrences too; the authoritative check is
  `grep -c '^# Wiki Log' wiki/log.md` AFTER writing. Don't panic on the in-script count.

3. **/tmp script collision warning.** write_file warned that /tmp/log_prepend_*.py was
  touched by a sibling. Since we fully overwrite and immediately execute, it was safe —
  but prefer a date+job-unique filename (/tmp/log_prepend_YYYYMMDD_healthfix.py) to
  minimize collision with concurrent watchdog/dreaming jobs.

4. **SKILL.md ≈100K hard cap is BINDING on this skill.** Every net-growing patch fails
  with "100,0xx characters (limit: 100,000)". Fixes: (a) net-neutral or net-shrinking
  reword of an existing pointer line, (b) put detail in references/ and add only a
  short pointer. Count chars before patching — a 4-char net growth was rejected.

## Commit/push

`git add wiki/index.md wiki/log.md` → pre-commit ran validate_index.py + tag validator,
both passed → push OK. Commit msg: `wiki: auto-fix health issues — register orphan ...`.
