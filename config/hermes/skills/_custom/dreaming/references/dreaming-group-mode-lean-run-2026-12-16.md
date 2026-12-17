# Dreaming-group clean run — prior-archive duplicate probe + healthy-log prepend (validated 2026-12-16)

Two techniques that made a 46-article dreaming-group run lean and safe. Neither is in the core SKILL.md; surface them here.

## 1. Step 0 fast duplicate probe: is this article already decided by a PRIOR dreaming cycle?

The skill's Step 0 tells you to check adjacent scheduled jobs and log.md, but the single most
effort-saving dedup signal for a group run is the **per-cycle dreaming archive**: every prior
dreaming-group cycle writes dated `wiki/raw/archived/triage/dreaming/<date>_<runid>.json` files plus
the umbrella `wiki/raw/archived/triage/archive_index.json`. Re-triaging an article that a prior
cycle already archived as skip/reference is pure waste.

Probe (slug from the article URL, NOT the full URL — slug is grep-stable):

```bash
cd ~/ai-topics
for u in "thought-terminating-copes" "where-is-open-source-ai" "character-ai"; do
  printf "%-50s " "$u"; grep -rl "$u" wiki/raw/archived/triage/ 2>/dev/null | wc -l
done
```

Reading the result:
- `0` → never triaged by any dreaming cycle → genuine candidate, triage normally.
- `≥1` → already decided. `grep -rl "$u" wiki/raw/archived/triage/` lists which dated file + the
  umbrella index holds it (e.g. `dreaming/2026-12-12_*.json` + `archive_index.json`). Mark skip with
  reason "already decided in <date> dreaming archive" — do NOT re-read or re-judge the body.

2026-12-16 result: 46-article pool, this one grep loop retired **14 of them** in a single terminal
call (borretti, zitron, goedecke, anildash ×4, hillel, willison orjson/quote-posts, dbshare). The
two zero-hit slugs (`where-is-open-source-ai`, `character-ai`) were the only ones needing real
coverage checks — and `character-ai` was still a saturated skip via log.md. This is the cheapest
first gate before any body reading.

Run it as a batch loop in ONE terminal call over all candidate slugs; do not grep one-at-a-time.

## 2. Group-mode log prepend: scripts/repair_log_md_header.py is the WRONG tool on a healthy log

`config/hermes/skills/_custom/dreaming/scripts/repair_log_md_header.py` exists, but the skill itself
warns (2026-12-08 note) that it DELETES sibling entries sitting above a buried header. On a healthy
log.md (single `# Wiki Log` at L1, recent siblings below) that is destructive. Group mode (no wiki
content edits — only the archive JSON + your log entry) should use a minimal guarded prepend instead:
`scripts/dreaming_group_log_prepend.py` (this skill).

It encodes the four hardest-won prepend rules from SKILL.md pitfalls 14b in one reusable script:
- header count checked by **line-start** match (`l.strip() == "# Wiki Log"`), never substring `.count()`
  (pitfall: body prose mentions "# Wiki Log" → substring count is 18 while the real header is 1);
- assert exactly 1 header at L1, else ABORT — never auto-repair (that's the repair script's job, and
  only when a sibling buried it);
- anchor on the italic description line `_Log of all wiki changes. Newest entries at top._` + a single
  `\n` (tolerates a missing blank line, never abuts the next `## [` heading);
- **NO global blank-line collapse** — a `re.sub(r'\n{3,}', ...)` over the whole file strips thousands
  of legit blanks and blows the diff up (validated 2026-08-24, +157/-86 corruption).
- idempotency guard: a unique `## [<date>] dreaming group | run <run_id>` marker; re-run is a no-op.

Entry file must start with a leading blank line (write via `write_file`, then `python3` the script —
keeps all CJK out of the shell, sidesteps the heredoc/confusable scanners).

2026-12-16: prepended the `## [2026-12-16] dreaming group | run 20261216T180014Z` entry, commit
`87fbe4fee`, tag hook + language hook green, no `--no-verify`, blank-paragraph delta +6 (healthy —
a dozens+ jump would mean over-collapse).

## Staging on a wide sibling-dirty tree (reconfirmed)
`git status --short wiki/` showed only the 2 archive files (index + dated JSON). Staged them
explicitly + `wiki/log.md` across two commits, never `git add wiki/`. This is the
wide-sibling-dirty-tree discipline (other jobs' `config/hermes/skills/`, `jobs.json`, raw
newsletters left untouched). Both commits passed hooks cleanly.
