# Watchdog session — 2026-12-13 (17:35 UTC run)

Clean-ish run: 1 auto-fix (hub-link orphan), 1 report-only pipeline alert, 2 NEEDS-HUMAN.

## 1. Log prepend recipe: insert after H1, NOT at file top

The `write_file → /tmp/x.py → terminal python3` prepend pattern in the main skill does
`f.write(new_entry + content)` — that buries `# Wiki Log` if content starts with the H1.
Use the H1-aware insertion instead (worked first try):

```python
import os
log_path = os.path.expanduser("~/ai-topics/wiki/log.md")
content = open(log_path).read()
entry = "## [YYYY-MM-DD] watchdog | ...\n\n### Changes\n- ...\n\n---\n\n"
assert content.startswith('# Wiki Log')
idx = content.index('\n## [')          # first existing entry
content = content[:idx+1] + entry + content[idx+1:]
open(log_path,'w').write(content)
```

Verify: `head -6 wiki/log.md` shows H1, blank, then YOUR entry; `grep -c '^# Wiki Log'` = 1.

## 2. "Missing hub pages" from weekly graph report → check prior aliasing commits FIRST

The 12-11 weekly report listed 9 missing hub pages (`ai-governance`×15, `enterprise-ai`×14, …
≈110 refs) as the top MEDIUM fix, "still not created from last week". Before creating or
repointing anything:

```bash
git log --oneline --since="<report date - 3d>" -- wiki/ | grep -iE 'alias|hub'
```

Found `8e031853e wiki: watchdog alias 10 missing hub targets to canonical pages (~160 broken
refs cleared)` from 12-12 — the report predated the fix. **No action needed.** Report-only.
Same principle as "verify health-report claims with live grep": also verify them against
`git log`, since reports are generated days before the watchdog consumes them.

## 3. Blog chain `ingest_ok_but_triage_failed` — full triage path

Alert ⇒ 3-step diagnosis, all via terminal (hermes CLI not on PATH in cron:
`hermes: command not found` — read jobs state from JSON directly):

1. **Locate checkpoint dirs**: they are under `/opt/data/.hermes/cron/data/` — blog triage
   state lives at `blog_ingest/triage_latest.json` (there is NO `blog_triage/` dir; the
   stale `triage/` dir is newsletter, from July). Confirm via
   `ls -d /opt/data/.hermes/cron/data/*/`.
2. **Read job statuses** from `/opt/data/.hermes/cron/jobs.json`:
   `python3 -c "... jobs.json ..."` → per job: `last_status`, `last_run_at`, `schedule`.
   Get the job `id`, then read the LAST file in `~/.hermes/cron/output/<job-id>/` — the
   real failure is in the `## Error` block at the very tail (grep the file for
   `RuntimeError`, ignore the giant skill-prompt echo which contains tons of scary
   "error/403/blocked" prose from the triage skill — false-positive magnet).
3. **Classify**: today's chain = blog-triage `RuntimeError: HTTP 503: Local LLM server is
   busy` → blog-wiki-ingest cascade `Response truncated due to output length limit` on the
   unparseable triage output. Yesterday succeeded ⇒ one-off provider 503 ⇒ Class 2c
   report-only, no jobs.json edit (per 2026-11-13 pipeline-alert-triage reference).

**Data-loss check before declaring report-only**: `git log --oneline --since=yesterday --
wiki/` — blog-ingest had already directly recovered the 3 substantive articles
(`875d2c86c`), remaining 14/17 were low-value. If ingest had NOT recovered them, escalate
(recommend manual `hermes cron run` of the chain rather than silently reporting).

## 4. Orphan hub-link fix target may be `_index.md`, not main index.md

`concepts/multi-objective-policy-distillation` (24 out-links, top orphan) was already in
main index.md but still an orphan — it was missing from the `concepts/_index.md` topic hub.
Check BOTH: `grep -c '<slug>' wiki/index.md wiki/concepts/_index.md`. Fix: insert into the
matching `## <Category>` section of `_index.md` (used `## Fine-Tuning`, anchored on the
existing `- [[concepts/post-training/grpo-rl-training]]` line), bump the hub's `updated:`.
Assert `'multi-objective-policy-distillation' not in c` before inserting. Pre-commit tag
validator passes (hub tags unchanged).

## 5. Context script quirks observed

- `wiki_snapshot.entities_count/concepts_count` (984/1888) are flat top-level counts —
  exclude nested subdir pages. Don't compare against index section counts.
- Pre-run `pipeline_watchdog.file` path is relative to `~/.hermes/cron/data/pipeline_watchdog/`
  but that dir did not exist at run time — use the alerts array in the script output
  directly, don't chase the file.
