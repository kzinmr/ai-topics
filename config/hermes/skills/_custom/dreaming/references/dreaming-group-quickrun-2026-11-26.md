# Dreaming-Group Quick-Saturation Run — validated recipe (2026-11-26)

> Durable pointer to this recipe lives in the title line of `references/dreaming-group-stage-triage-only-2026-11-19.md` (that file is the group-recipe entry point). SKILL.md itself is at the 100,000-char cap — see the SKILL.md cap workaround section below before attempting any SKILL.md patch.

Clean group-stage-only run (~15 tool calls, 1 commit `ee33f3352`, hooks green first try). Use when the dreaming-group cron fires with an EMPTY checkpoint pool but a large on-disk backlog.

## Session snapshot (2026-11-26, run_id 20261126T180047Z)

- Injected checkpoint: `total_articles: 0`, `recent_raw_articles: 240`, `articles: []` → Pattern E trigger per skill.
- Adjacent jobs ALREADY covered today's stories: trending-topics 12:00 UTC (complexity-theory, Cogentic, token-reseller, provenance), newsletter-wiki-ingest (SemiAnalysis GDPx), blog-triage (6 takes), manual ingest (Uber agent-skill fleet), hot-post (Warp factory). Verify with `git log --oneline -10` + `grep "$(date +%F)" wiki/log.md`.
- Prior dreaming triage (`triage_latest.json`, run 20261125T180015Z, 18 decisions) was CONSUMED yesterday (log.md L136 entry + commit `cdecfea63`) → safe to overwrite, per Pitfall #14.

## Steps that worked (in order)

1. **State probe (one batched block)**: `git log --oneline -10` + today's log.md grep + `ls -lt raw/articles/ | head -40`.
2. **Absence probe (decisive signal)**: `python3 config/hermes/skills/_custom/dreaming/scripts/check_archive_index_absence.py` — returned 32 never-archived files out of 103 recent. This, not the injected counts, is the candidate pool. (It prints `Recent files (3d): 103 / Archive index urls: 3433`.)
3. **Per-candidate grep gate** (batched into 2-3 terminal calls): for each plausible AI candidate, `grep -n -i "<specific-claim>" <target page>` + `grep -rn -i "<product-name>" concepts/ entities/ -l`. This is what separated 32 files into 1 take + 5 refs + batch skips:
   - "Hurdle" → 0 hits anywhere = TAKE (Together's open-sourced agent-eval npm lib).
   - Kimi→Qwen Lao distillation chrF++ numbers → absent from together-ai.md = reference.
   - Harvey force-majeure → grep found the claim ALREADY at entities/harvey.md L220 = SKIP with line reference. The `url` being absent from archive_index ≠ content absent from wiki — the page can get covered by a sibling ingest without the URL ever entering the dreaming archive.
   - Alderson "jevons" → 0 hits on his entity page despite him being THE Jevons advocate = genuine reference gap.
4. **Triage builder via write_file → terminal** (never heredoc): `write_file /tmp/build_dreaming_triage_<date>.py` with the full CJK `reason_ja`/`body_excerpt` payloads, then `terminal python3 /tmp/...`. Script does build → save to `/opt/data/.hermes/cron/data/dreaming/triage_latest.json` (hardcoded path, no expanduser) → re-read verify (counts + field-completeness asserts). ASCII-safe script body, CJK only in dict values → no tirith block.
5. **Archive**: `python3 scripts/archive_triage.py dreaming --keep-reference` — 5 new URLs, 0 dedup, total_archive_urls=3438. Prints path under `/opt/data/.hermes/home/ai-topics/...` symlink prefix — canonical, ignore.
6. **Log prepend via repair script as FIRST action**: write entry to `/tmp/dreaming_log_group_<date>_<hhmm>.md` (leading blank line included), then `python3 config/hermes/skills/_custom/dreaming/scripts/repair_log_md_header.py wiki/log.md <entry.md>`. Post-verify: `grep -c '^# Wiki Log'` == 1, italic at L3, entry at L6. The L136 match for the same title pattern is YESTERDAY's entry — 2 matches is normal, not a duplicate.
7. **Selective staging**: `git add wiki/log.md wiki/raw/archived/triage/dreaming/<date>_<runid>.json wiki/raw/archived/triage/archive_index.json` → commit → push. 3 files, tag hook green, no `--no-verify`.

## Pitfalls confirmed / added this session

- **Group job does NOT write pages** — the triage JSON is the deliverable; downstream dreaming-wiki-ingest does enrichment. Report format for group stage: take table + reference verification table with line refs + skip-batch reasons.
- **`head -60 file | grep -v "^$" | head -25`** is a cheap way to read past sitemap nav-chrome in Together/Harvey/ElevenLabs raws without full read_file.
- **"Sources-mentioned-but-body-absent" confirmed again** on Nesbitt: entity page lines 583/600 MENTION the Wednesday "This Week in Source Control" roundup exists but contain zero content from it → reference, not skip.
- **Batch-skip decisions still need body_excerpt** — use a short parenthetical describing the batch (e.g. `（バッチスキップ — 個別本文は frontmatter/title から非AI判定済み）`); archive script and downstream don't require real article text for skip entries.
- The `repair_log_md_header.py` invocation with a healthy log.md (header at L1) is a no-op-safe idempotent prepend — "header indices: [0] italic: 2 / OK" output means healthy file + successful prepend.
- SKILL.md pointer registration is blocked by the 100k cap (see below). The durable pointer to this recipe lives in the title line of `references/dreaming-group-stage-triage-only-2026-11-19.md` — that file is the entry point for all group-stage recipes; discover siblings via `ls references/ | grep dreaming-group`.

## SKILL.md cap workaround (validated 2026-11-26)

`skill_manage(action='patch')` on the dreaming SKILL.md fails with `SKILL.md content is 100,218 characters (limit: 100,000)` — the file is at the hard cap, so you CANNOT add new dated-recipe pointer sentences to it. Do not loop on patch attempts. Instead: (a) add the dated recipe as a `references/` file, (b) append the new pointer INTO the existing pointer paragraph only if you simultaneously shorten something else in that same patch (net-zero or net-negative char count), or (c) chain the pointer into an existing reference file's title/body (what this session did — the 11-19 recipe's title line now lists the 11-26 run). If even a same-length swap fails, the file needs an actual trim before any SKILL.md edit lands — defer to the curator and use (b)/(c).
