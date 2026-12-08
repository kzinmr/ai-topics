# Dreaming wiki-ingest — reference-enrichment day recipes (validated 2026-11-27)

Session: dreaming-wiki-ingest cron, 2026-11-27 ~18:25 UTC. Pre-run reported
`ok:false, "failed to parse JSON response from dreaming-group output"` with
`output_path` (5,476-line cron output). Recovered without re-triage; enriched
1 reference; 2 clean commits (`1c852b903`, `9cc2e65c9`), both pre-commit hooks
green, zero `--no-verify`, despite a 29-file dirty sibling tree.

## State that day (reference-enrichment variant of the archive-only case)

- Upstream dreaming-group committed triage + archive + a log entry (commit
  `a0dc0957d`, 3 files: log.md + archive JSON + archive_index.json) but did
  NOT enrich. Wording discriminator confirmed: upstream log said
  "1 reference … archived" (triage framing), not "Enriched:" — plus
  `git show --stat` touched no entity/concept pages.
- `triage_latest.json` (11 decisions: 0 takes, 1 reference, 10 skips) was
  valid on disk at the canonical path → Pitfall #12 direct recovery, no
  fallback chain needed, output file never opened.
- The sole reference (`entities/elevenlabs.md`, 596 lines) verified as a
  genuine gap via content grep (SSA/IRS/Ukraine/Poland/Brazil → 0 hits), not
  just title/keyword match.

## Recipe 1 — archive re-run then revert timestamp churn (reference days too)

The documented `git checkout --` revert rule under the saturated-day commit
pattern is framed for Takes=0 days; it applies identically on
reference-enrichment days:

1. Run `python3 scripts/archive_triage.py dreaming --keep-reference` after
   enrichment (idempotent; expected here: candidates=11, new_archived=0,
   dedup_skipped=9 — upstream archive was already complete).
2. `git diff --stat -- wiki/raw/archived/` will show exactly 2 one-line diffs
   (`archived_at` on the dated JSON, `updated` on archive_index.json).
3. `git checkout -- wiki/raw/archived/triage/archive_index.json wiki/raw/archived/triage/dreaming/<date>_<runid>.json`
   before staging. Never commit pure timestamp churn.
4. Stage only: enriched page(s) + `wiki/log.md` (and `wiki/index.md` if the
   summary refresh is bundled; this run split it into a 2nd commit).

## Recipe 2 — index-summary staleness gate on reference-enrichment days

After enriching a page, do NOT assume the `wiki/index.md` summary line is
current. This run the elevenlabs index line still summarized JUNE developments
(Ads Engine, Anarock, latency guide) while the page body already carried
November sections (Scribe v3, Kotoba acquisition, Campaign Manager, PostNord).

Gate: `grep -n "<slug>" wiki/index.md` → read the summary → if it predates the
page's latest `## (Month Year)` headings, rewrite it in a separate tiny commit
(`wiki: index — refresh <entity> summary`). Author the patch anchor as the
`- [[entities/slug]]` line prefix (stable), NOT the old summary text (sibling
jobs rewrite summaries). Index-only commits pass index-validator + tag
validator cleanly. Add the new development names to the summary so future
grep-based coverage checks hit them.

## Recipe 3 — wikilink sweep catches the guessed link; watch the fix patch too

Confirmed the existing "verify every wikilink target" pitfall: one link
(`concepts/deepfakes-and-synthetic-media`) was guessed from the topic and did
not exist. The single-call sweep

```bash
cd ~/ai-topics/wiki && grep -oE "\[\[[^]|]*" entities/<page>.md | sed 's/.*\[\[//' | sort -u \
  | while read t; do [ -f "$t.md" ] || echo "MISS $t"; done
```

caught it before commit. Retarget to the nearest real page or drop — do not
mint a stub. Also watch the fix itself: replacing the last item of a
comma-separated Related list can leave the previous link duplicated
(happened here: `[[concepts/voice-agent-evaluation]]` appeared twice after the
fix patch) — re-read the diff of the fix patch, not just the original.

## Non-issues (do not re-investigate next time)

- Chaining a `python3 scripts/archive_triage.py ... | python3 -c "..."`
  verification in one terminal call triggers `tirith:pipe_to_interpreter` —
  run the archive command and the git-status verification as SEPARATE
  terminal calls.
- `repair_log_md_header.py` (skill-dir path, invoked as
  `python3 config/hermes/skills/_custom/dreaming/scripts/repair_log_md_header.py wiki/log.md /tmp/entry.md`)
  worked first try even on a healthy header (header L0, italic L1) — running
  it as the DEFAULT first log action stays correct when the header looks fine.
