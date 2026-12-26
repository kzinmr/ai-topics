# Triage commits ONLY the archive — takes/references never applied (no sibling commit to diff)

## Situation (validated 2026-12-19, batch 20261219T100007Z)

The blog-triage agent ran, produced a valid `triage_latest.json` (1 take, 1 reference, 12 skip),
saved the JSON, and ran `archive_triage.py` — then committed and pushed **only the archive file**:

    06e7e1522 wiki: blog triage 20261219T100007Z archive (1 take, 1 ref, 12 skip)

The take (`entities/ed-zitron.md`) and reference (`concepts/siri-ai.md`) were **never written to their
pages**. The downstream blog-wiki-ingest run had to apply both from scratch.

Compounding signal (benign here): the pre-run script reported
`"ok": false, "error": "failed to parse JSON response from blog-triage output"` pointing at the
triage OUTPUT markdown file. That file was 112 KB prompt-echo-padded. This is the **known
parse-false-alarm** (see `references/ingest-pre-run-parse-false-alarm.md`) — the checkpoint JSON was
valid and fresh (`checkpoint_run_id` matched the batch). Read the checkpoint, never rebuild.

## Why the EXISTING recovery recipe goes silent here

`references/blog-wiki-ingest-2026-08-12-duplicate-recovery-reference-gap.md` recovers dropped
references by `git show --stat <prior-commit>` and checking every non-skip `candidate_wiki_path`
appears in the diff. That assumes a prior **ingest** commit exists that applied takes and swept up
log entries. When triage commits ONLY the archive, the "prior commit" is the archive commit, which
correctly shows just `raw/archived/triage/...` — so a naive diff check reads as "nothing to apply."
Do NOT conclude the batch is done from that.

## Verification that catches it (do this on EVERY blog-wiki-ingest run)

For each non-skip decision, verify by `candidate_wiki_path`, not by commit history:

1. `read_file` the `candidate_wiki_path` page.
2. grep the page BODY for the article's unique claim / raw-hash / title — NOT just the frontmatter
   `sources:` list (a URL in `sources` != content captured).
3. Absent => the take/reference was never applied => apply it now (patch, never overwrite rich pages).
4. Also confirm `wiki/log.md` has no same-batch `blog-wiki-ingest` entry for this `checkpoint_run_id`
   (a missing entry is the tell that ingest never ran, vs. ran-but-dropped-references).

## Apply + commit recipe that worked

- Enrich via `patch` (997-line ed-zitron, 176-line siri-ai — both rich, never `write_file`).
- Bump frontmatter `updated`, add the raw to `sources` (concept pages), extend `index.md` one-liners,
  prepend `log.md` on the `## [` anchor.
- Fix dangling wikilinks you introduce: before using `[[concepts/x]]`, `ls wiki/concepts/ | grep x`
  (`google-ai-overviews` did not exist; `google-ai-overviews-liability` did). Pre-existing dangling
  links already in the page (e.g. `concepts/neocloud` used in an older section) are NOT yours to fix.
- Commit is targeted `git add wiki/<the 4 files you touched>` — the working tree had sibling
  `M wiki/concepts/consumer-ai-data-liquidation-in-bankruptcy.md` + an untracked newsletter raw; left
  both untouched.
- `git pull --rebase` fails on unstaged sibling changes => `git stash` -> `git pull --rebase` ->
  `git push` -> `git stash pop`.
