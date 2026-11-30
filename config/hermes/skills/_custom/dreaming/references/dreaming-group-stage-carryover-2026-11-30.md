# Dreaming-group: prior-cycle carry-over recipe (validated 2026-11-30)

Situation: the dreaming-group cron fires with a checkpoint whose `articles` pool is yesterday's RSS batch (e.g. `total_articles: 10`, all `date` = D-1, `newsletter_articles: 0`), and the **prior day's dreaming cycle already triaged + archived exactly those articles**. The dated archive file `wiki/raw/archived/triage/dreaming/<D-1>_<run>.json` lists the same titles in its `decisions` array.

## Steps

1. **Read the injected checkpoint** (or `/opt/data/.hermes/cron/data/dreaming/latest.json` → `p["payload"]`). Confirm the article pool's dates are D-1 and a non-AI tail is present (yak-shaving / theatre review / retro-computing posts ⇒ typical 10-article RSS day).
2. **Duplicate check**: read the prior dated archive JSON's `decisions` array (flat — `d['decisions'] if 'decisions' in d else d`) and print `recommended_action` + `title`. If today's titles appear there, the pool is already triaged. Also `grep -n "dreaming" wiki/log.md | head` — the prior cycle's `dreaming wiki-ingest` entry confirms consumption.
3. **Independent coverage verification** (do not trust the archive alone): for each AI-relevant article confirm the target page actually has the content:
   - `find wiki/raw/articles transcripts -iname "*<slug>*"` — raw/transcript saved?
   - `grep -n "^updated:" <target page>` — bumped to D-1/D-0?
   - `grep -ic "<topic-keyword>" <page>` — zero hits = genuine gap (e.g. `entities/gilesthomas.md` had 0 "yak" mentions while the 11-29 archive marked only the Goedecke/ZoomInfo/Workday trio as references).
4. **Score** each cluster with the weighted rubric; nothing from an already-archived pool normally clears 0.65. Keep any residual gap as a sub-threshold `reference` (note "optional, low-priority") rather than manufacturing a take.
5. **Persist** `grouped_themes_latest.json` (+ dated copy) in `${HERMES_HOME}/cron/data/dreaming/` with `source: "dreaming"`, `summary_ja`, `cluster_count`, `takes/references/skips`, `promotion_threshold_applied`, `duplicate_check` (name the consumed prior run_id + today's sibling commits), and per-cluster `already_covered_by` / `already_archived` fields. Write the builder via `write_file` → `terminal python3` (CJK in `summary_ja`); never heredoc.
6. **Do NOT run `archive_triage.py`** in this state — it would re-archive the same URLs and its `triage_latest.json` input still describes the consumed prior run. Archiving stays with `dreaming-wiki-ingest`.
7. **Log + commit** the triage-only entry (canonical repair script first; single `# Wiki Log` at L1; blank-line delta ≈ entry size; `git add wiki/log.md` only). This job has no wiki content edits, so no page files are in scope.

## Non-AI fast skips observed (reusable)

Pluralistic political-theory essays (only AI token = Doctorow's own book blurb), Nesbitt weekly package-management roundups (Hex.pm pre-auth `vnd.hex+erlang` struct-deserialization RCE, uv ZIP data-descriptor parser differential — supply-chain adjacent, not AI), Construction Physics reading lists (2/3 paywalled; Starmind/Anthropic-compute mentions already in `concepts/space-gpus.md`), theatre reviews, booter-PC-game history, Raspberry Pi sensor hobby posts.
