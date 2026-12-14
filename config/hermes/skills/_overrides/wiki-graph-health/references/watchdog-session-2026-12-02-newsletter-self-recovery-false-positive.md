# Watchdog 2026-12-02 — `ingest_ok_but_triage_failed` can be a STALE false positive (self-recovery)

Session: wiki-watchdog-fix, 2026-12-02. Clean run, 0 content fixes. One alert triaged
closed with a NEW adjudication pattern not covered by the 2026-11-13 playbook.

## The alert and why it was a false positive

Pre-run context carried: ``newsletter` chain broken: ingest_ok_but_triage_failed``.

Live verification showed the chain had ALREADY self-healed:

1. `newsletter-triage` crashed on HTTP 503 (local LLM busy) during run
   `20261201T101623Z` (6 newsletters) — same failure class as the 11-13 playbook.
2. But the downstream `newsletter-wiki-ingest` job **self-recovered**: it read the
   ingest checkpoint directly, resolved article bodies, and RECONSTRUCTED the triage
   output itself.
3. Evidence: `~/.hermes/cron/data/newsletter/triage_latest.json` carries
   `recovered_by: "newsletter-wiki-ingest"`, a `note_ja` explaining the 503 crash +
   rebuild, a `summary_ja`, `counts` ({take, reference, skip}), and a full
   `decisions[]` array, with `checkpoint_run_id` matching the crashed run.

**Verdict: report-only, no action.** The watchdog flag is computed from the triage
JOB's failure state, not from whether a usable `triage_latest.json` exists. Next
scheduled triage run clears it naturally. Do NOT force-rerun the triage job when
`recovered_by` is set and decisions are populated for the latest checkpoint.

## Triage recipe for any `*_but_triage_failed` alert

```bash
# 1. Which run is latest, and did ingest succeed?
python3 -c "import json; d=json.load(open('/opt/data/.hermes/cron/data/newsletter/latest.json')); print(d['ok'], d['run_id'], d['processed_count'])"
# 2. Is triage_latest.json a RECOVERY (has recovered_by) and does it cover the latest checkpoint?
python3 -c "
import json
d=json.load(open('/opt/data/.hermes/cron/data/newsletter/triage_latest.json'))
print('checkpoint_run_id:', d.get('checkpoint_run_id'))
print('recovered_by:', d.get('recovered_by'), '| ts:', d.get('triage_timestamp'))
print('counts:', d.get('counts'), '| decisions:', len(d.get('decisions',[])))
"
```

Decision table:
| triage_latest state | Action |
|---|---|
| `recovered_by` set, `checkpoint_run_id` == latest ingest run, decisions > 0 | **False positive — report & close** |
| Stale checkpoint_run_id (older than latest ingest), no recovery | 503/crash class → see `watchdog-session-2026-11-13-pipeline-alert-triage.md`; force-rerun `newsletter-triage` if LLM not busy, else report-only |
| Missing `ok` key entirely (old shape) | Treat as stale; check timestamps |

## Path gotcha: two `latest.json` files

- REAL current triage output: `~/.hermes/cron/data/newsletter/triage_latest.json`
  (lives in the **newsletter/** dir, keyed by `checkpoint_run_id`).
- Decoy: `~/.hermes/cron/data/newsletter-triage/latest.json` — dated 2026-05-11,
  dead. A naive `ls -t .../newsletter-triage/` sends you to this stale dir. The
  triage stage writes its checkpoint into the `newsletter/` data dir, NOT a
  `newsletter-triage/` dir.

## Other verified-clean baseline (no action needed — future runs can skip re-deriving)

- index.md corruption all zero, validate_index.py exit 0 (3,613 lines).
- 0 pages missing frontmatter, 0 missing `sources:` across 3,560 pages (the
  Section L `sources` gap is CLOSED as of this date).
- 0 L2 `|- [[` pipe-prefix files; log.md 1 H1 / 347 entries / 0 orphan `###`.
- Weekly graph report (11-27) recommendations all stale-but-done: browser-agent /
  training dir hubs exist (`1dfe15ae9`); 5-item missing-page queue closed 11-30
  (`e77a22e0c`). ALWAYS re-verify a >72h-old report's recommendations before
  executing — this is the second consecutive watchdog confirming it.

## Fresh facts worth remembering

- **55 content pages (>500 B) with zero outbound wikilinks** — standing backlog,
  above the watchdog 10-file ceiling → `wiki-health-fix` or human pass.
- **19 dirs with content but no `index.md` hub** (post-training 53 files, evaluation
  43, coding-agents 42, harness-engineering 34, security-and-governance 28,
  multi-agents 24, claude-code 19, local-llm 18, codex 11, training-infra 7,
  omar-khattab 7, …). Hub creation = page creation → out of watchdog scope, route to
  wiki-graph-analysis / `wiki-concept-from-research`. Detection: walk dirs, count
  non-index `.md` files, check for absent `index.md`.
- The `fix_log_header_burial.py` guarantee held again: fresh prepend buried `# Wiki Log`
  to L26, fixer (run LAST) restored it, 348 entries preserved.
