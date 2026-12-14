# log.md prepend: header-burial variant (newsletter-wiki-ingest, 2026-11-28)

## Context
Cron run `newsletter-wiki-ingest` 20261128T101929Z. Pre-run script reported
`ok:false` ("failed to parse JSON response from newsletter-triage output").
Recovery per skill fallback worked: read
`${HERMES_HOME}/cron/data/newsletter/triage_latest.json` directly — valid JSON,
24 decisions (take 1 / reference 1 / skip 22). Confirms the "first action on ANY
parse failure: read the checkpoint directly" rule.

## The pitfall: naive prepend buried the file header
The existing `log-md-prepend-no-h1-title.md` reference (in `wiki-ingestion-pipelines`)
says log.md has NO H1 title line and to anchor on `## [`. But at this moment
`wiki/log.md` DID have a header block:

```
# Wiki Log

_Log of all wiki changes. Newest entries at top._
## [2026-11-28 10:00 UTC] blog-ingest | ...
```

A script that unconditionally prepends (`content = entry + content`) leaves the
header stranded BELOW the new entry:

```
## [newest entry I just prepended]
...
# Wiki Log                      <-- buried mid-file
_Log of all wiki changes..._
## [previous newest entry]
```

The inverse failure of the no-H1 case: the header's presence/location is not
stable across sibling runs because every prepender pushes content above it.

## Robust recipe (validated 2026-11-28)
1. Before prepending, `head -5 wiki/log.md` and note whether a `# Wiki Log` /
   `_Log of..._` header block is at the top, absent, or already buried.
2. Prepend the new entry to the very top (do not search for an anchor line).
3. Verify with `head -8 wiki/log.md`: the new entry must be first, and the
   header block (if any) must appear exactly once and not sit between entries.
4. If the header got buried, repair with a targeted script: assert the header
   block occurs exactly once (`content.count(broken) == 1`), remove it, and
   `lstrip('\n')`. Do NOT try to re-insert it at the top — sibling runs treat
   the file as header-less; removing the stranded copy is enough.
5. `grep -c "Wiki Log" wiki/log.md` — a count >1 means duplicates remain.

## Other verified-good patterns from this run
- Triage checkpoint verification via hardcoded-path `python3 -c "import json; d=json.load(...)"`
  (no pipes) worked; `cat file | python3` would be blocked by tirith.
- `archive_triage.py newsletter --keep-reference` output: printing
  `/opt/data/.hermes/home/ai-topics/...` is the known symlink, not a nested-path bug.
- Staged-commit hygiene: `git diff --cached --name-only` (there is NO
  `git status --short --cached` — unknown option).
- Pre-commit hooks (validate_index + tag validator) passed cleanly for an
  existing-page enrichment; all tags reused from SCHEMA taxonomy, no new tags needed.
- Sibling-write warning on index.md patch (another subagent had modified it):
  resolved by re-reading via the targeted grep + patch on a unique line before editing.
