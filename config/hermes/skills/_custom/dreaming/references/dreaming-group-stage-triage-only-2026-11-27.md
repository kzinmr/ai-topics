# Dreaming-group (triage-only) recipe — validated 2026-11-27

Commit `a0dc0957d`: Pattern E saturation day, 11 decisions (0 takes, 1 reference, 10 skips), hooks green first try.

## Scope reminder

dreaming-group = triage + archive + log + commit ONLY. Never edit entity/concept pages — reference candidates are applied downstream by dreaming-wiki-ingest (18:20 UTC).

## Working call sequence (~12 calls)

1. **State probe**: checkpoint shape via `python3 -c` on `latest.json` → `p["payload"]` (`total_articles: 0` + `recent_raw_articles: 236` = Pattern E trigger). Also read prior `triage_latest.json` with `open()` (never `cat |` — blocked).
2. **Decisive probe**: `python3 config/hermes/skills/_custom/dreaming/scripts/check_archive_index_absence.py` → never-archived list (18 files, 3-day window).
3. **Read bodies** of the absence list in batched `head -c 600` / `sed` terminal calls.
4. **Coverage-verify survivors**: for each AI-relevant candidate, grep the REAL page (`grep -c "HLTH 2026" wiki/entities/sierra.md`). Key discovery: same-day blog-wiki-ingest/active-crawl entries in log.md identify already-covered items — their absence from `archive_index.json` means the upstream pipeline never archived them, not that they're untriaged. Classify as skip (recorded as "already-covered" skips so they don't re-appear).
5. **Build triage JSON** via `write_file` /tmp script (CJK in reason_ja is fine in write_file; `ast.parse` gate first), `source: "dreaming"`, run via terminal, verify Counter + field completeness inside the same script.
6. **Archive**: `python3 scripts/archive_triage.py dreaming --keep-reference > /tmp/out.txt 2>&1; tail /tmp/out.txt` — NEVER `| python3 -c` (pipe-to-interpreter block, observed again this run when trying to re-pretty-print).
7. **Log**: write entry to `/tmp/dreaming_log_group_<date>_<hhmm>.md` (leading blank line), prepend with a script that asserts 1 header + anchor at line <=5.
8. **Commit**: `git add wiki/log.md wiki/raw/archived/triage/dreaming/<date>_<runid>.json wiki/raw/archived/triage/archive_index.json` -> `git commit -m "dreaming: group triage ..."` -> `git push`.

## New traps this run

- **Prepend splice ate the anchor blank line**: script built `head_up_to_italic + entry + rest_of_lines`, which removed the existing blank line between `_Log of all wiki changes..._` and the first `## [` heading. Post-prepend gate: `sed -n '1,5p' wiki/log.md` must show a blank line between italic and heading. One-assert `str.replace` fix: `'_Log of all wiki changes. Newest entries at top._\n## [2026-11-27'` -> insert `\n`.
- **`python3 SCRIPT | python3 -c "pass"`** is blocked identically to `cat | python3` — redirect to a file, then `tail`.
