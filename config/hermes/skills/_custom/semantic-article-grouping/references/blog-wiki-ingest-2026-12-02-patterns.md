# blog-wiki-ingest — 2026-12-02 patterns

Run `20261202T100002Z`, 13 decisions (3 take / 4 reference / 6 skip), pre-run reported
`{"ok": false, "error": "failed to parse JSON response from blog-triage output"}`.

## 1. Pre-run parse false alarm → read the checkpoint (re-confirmed)

The markdown wrapper at `cron/output/<job>/<ts>.md` failed to parse, but
`cron/data/blog_ingest/triage_latest.json` was valid JSON (all 13 decisions, correct
`checkpoint_run_id`). Ingested directly from the checkpoint. This is the
`references/ingest-pre-run-parse-false-alarm.md` pattern working exactly as written —
FIRST action on ANY pre-run `ok:false` is
`python3 -c "import json; json.load(open('.../triage_latest.json'))"`, never re-run the triage.

## 2. 503 in a delegate_task batch → parent completes the failed edits directly

Dispatched 3 parallel `delegate_task` children (one per rich entity page: ed-zitron,
gary-marcus, simon-willison). Child 0 succeeded; children 1 & 2 each returned
`API call failed after 3 retries: HTTP 503: Local LLM server is busy` (the local model
was saturated, exit_reason `max_iterations`, tokens 0/0).

**Lesson — do NOT re-delegate the 503'd children.** The 503 is the *local LLM server
being busy*, which usually persists for the rest of the window, so a re-delegate just
burns ~15s/child and likely 503s again. The parent (this agent) has `file`+`terminal`
and can do the `read_file`+`patch` edits itself. Completed gary-marcus (TAPM section)
and simon-willison (Recent Notes Dec 2026, 3 entries + 3 sources + `updated:` bump)
directly in a few patches. Rule of thumb:

- If >=1 child in the batch succeeded, the triage/article content is trustworthy — just
  apply the failed pages yourself.
- Only re-delegate if a child failed for a *content/logic* reason (wrong path, bad patch),
  not a transport/503 reason.
- 503 here is a transient local-server condition — capture the RETRY-PARENT-DIRECTLY
  pattern, never "delegate_task is broken".

## 3. "Already archived (dedup)" on a re-run = references may never have been applied

`archive_triage.py blog --keep-reference` returned
`{"ok": true, "message": "All items already archived (dedup)", "archived": 0}`.

That is NOT "nothing to do". It means a prior run of this same batch already archived
the skip+reference items. Combined with: (a) `triage_latest.json` carries the CURRENT
`run_id`, and (b) `grep "$(date +%F)" wiki/log.md` is EMPTY → the prior run applied
takes + archived but the `log.md` step never ran, so the whole batch (including
references) looks unprocessed to you while being silently half-applied.

Cross-check against `references/blog-wiki-ingest-2026-08-12-duplicate-recovery-reference-gap.md`:
`git show --stat <prior-commit>` for every non-skip `candidate_wiki_path`. Here none of
the 7 target pages had today's `updated:` date and none carried the new sections →
the batch genuinely needed full application. Verified the ed-zitron subagent's section
landed by `read_file` on the exact line range (subagent self-reports are not evidence),
confirmed all wikilink targets exist, then committed (both pre-commit hooks passed) and pushed.

## 4. Minor: sibling `/tmp/` and sibling-modified-file warnings are noise here

`patch` emitted `_warning: ... was modified by sibling subagent ... but this agent never
read it` on gary-marcus/simon-willison/openai-daybreak — expected because a sibling
`delegate_task` child touched the same file earlier in the batch. The patches still
applied cleanly (the fuzzy matcher resolved the unique anchors). Don't panic-re-read the
whole 1000+ line file on that warning; verify your specific insertion landed instead.
