# blog-wiki-ingest 2026-11-27 patterns (run 20261127T100017Z)

Validated during blog-wiki-ingest cron run, 2026-11-27.

## 1. Pre-run `ok:false` parse failure → checkpoint recovery (confirms existing fallback)

Script output was `{"ok": false, "error": "failed to parse JSON response from blog-triage output", "output_path": ".../cron/output/<job>/<ts>.md"}`. Per the existing Fallback section, reading `${HERMES_HOME}/cron/data/blog_ingest/triage_latest.json` directly worked: valid JSON, fresh `checkpoint_run_id` matching today's blog_ingest batch (`20261127T100017Z`), 20 decisions. **Do not re-triage — proceed straight to post-verification of takes.**

## 2. Archive may already be done by the TRIAGE run — check before running archive_triage.py

`python3 scripts/archive_triage.py blog --keep-reference` returned:

```json
{"ok": true, "message": "All items already archived (dedup)", "archived": 0}
```

The date-stamped archive file `wiki/raw/archived/triage/blog/2026-11-27_20261127T100017Z.json` already existed AND was already git-committed (the prior run's commit line `wiki: blog triage report <run_id>` appeared in `git log --oneline -3`).

**Shortcut recipe**: before archiving at ingest time, check `git log --oneline -3` for a `wiki: blog triage report <current_run_id>` commit and `ls wiki/raw/archived/triage/{blog,newsletter}/ | grep $(date +%F)`. If the run_id's archive file is committed, skip the archive step entirely — the "already archived (dedup)" output with 0 archived is the confirmation, not an error. Do NOT attempt an empty follow-up commit for it.

## 3. `git pull --rebase` blocked by sibling unstaged changes → push directly if no divergence

`git pull --rebase` failed with "cannot pull with rebase: You have unstaged changes" — the unstaged files were sibling subagents' / other pipelines' uncommitted files (raw articles, skill files), NOT mine. `git push` in the same invocation still succeeded (`main -> main` pushed), because local and remote had not diverged.

**Recipe**: when pull-rebase is blocked by unstaged changes that belong to other jobs, check `git status` to confirm none are YOURS, then `git push` directly. A non-fast-forward rejection is the signal that actual divergence exists — only then stash/rebase. Do not stash other jobs' in-flight files.

## 4. Take-verification final check (one-liner, cron-safe)

After enrichment + commit, verify every take's `candidate_wiki_path` exists on disk:

```bash
python3 -c "import json,os; d=json.load(open('/opt/data/.hermes/cron/data/blog_ingest/triage_latest.json')); [print('OK',x['item_id'],os.path.exists(os.path.join('/opt/data/ai-topics/wiki',(x.get('candidate_wiki_path') or '').replace('wiki/','')))) for x in d['decisions'] if x['recommended_action']=='take']"
```

## 5. Session composition reference point

20 decisions from 17 candidates + 3 unsaved: 3 takes (Goedecke entity section, Neumann concept-case + NEW concept page `ai-research-automation`, Sierra healthcare section), 1 reference (simon-willison quote post), 16 batch-skips. Sibling-modification warnings on `index.md` / entity pages fired repeatedly (parallel sibling cron jobs) — the re-read-then-patch discipline held with zero lost writes; all patches used unique anchor strings.

## 6. Frontmatter sources-list append via patch: count occurrences first

When appending a raw filename to a single-line YAML `sources: [...]` list (e.g. simon-willison.md), the naive anchor `raw/articles/...c0ca8642.md]` matched TWICE (frontmatter list + a body wikilink). A `/tmp` helper asserting `count==1` caught it; the fix was to extend the anchor with the following line (`\ntags: [person, blogger]`) for uniqueness. General rule: always include a trailing context line in the anchor when appending to dense single-line frontmatter lists.
