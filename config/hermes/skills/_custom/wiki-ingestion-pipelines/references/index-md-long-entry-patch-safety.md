# Editing wiki/index.md long entries — patch-safety (validated 2026-12-03)

`wiki/index.md` is ~465KB / ~3615 lines; every page is a single very long bullet (`- [[entities/foo]] — long summary …`). Most corruption-prone file in any ingest job. Pre-commit validates index structure + tags but does NOT resolve `[[wikilinks]]`, so a garbled or wrong-namespace line still commits clean.

## Trap 1 — prefix-match leaves the un-matched tail glued on
`search_files` shows only a PREFIX of a long line. If you `patch` with a prefix `old_string`, the fuzzy matcher replaces only the prefix and leaves the rest of the original line appended — run-on corruption like `…defenders winning1/3 revenue; Sakana Namazu…`. FIX: `read_file(index.md, offset=N, limit=1)` for the EXACT full line, then put the ENTIRE existing line in old_string and ENTIRE corrected line in new_string. Never edit by prefix. (Hit on modal-labs line 2026-12-03; whole-line rewrite fixed it.)

## Trap 2 — silent wikilink namespace flip
Index entry `[[…]]` prefix must match the page's directory: `[[events/...]]`, `[[concepts/...]]`, `[[entities/...]]`. Copy-pasting a summary between index sections silently flips `[[events/x]]`→`[[entities/x]]`, a dangling link hooks won't catch. Verify the prefix before commit.

## Trap 3 — newly-introduced wikilinks are yours, not the hook's
Probe each NEW `[[target]]` before commit: `read_file(<target.md>, limit=2)` — hit returns frontmatter, miss returns File not found + `similar_files` to pick from. Caught `[[concepts/abliteration-and-refusal-removal]]` (nonexistent) → `[[concepts/abliteration]]`. Canonical open-weights/refusal targets: `concepts/abliteration.md`, `concepts/security-and-governance/open-model-safety.md`, `concepts/open-weight-ai-regulation.md`.

## Index restraint (don't balloon)
When a summary already describes a recurring-series pattern, do NOT append every instalment verbatim. Append a terse dated clause (`**Modal Cyber Defense Program (Dec 2 2026)** — <one-line thesis>`) and let page body + log.md carry detail. Index line = navigation, not changelog.

## Sibling-job contention on index.md / log.md
Both shared by concurrent jobs; `patch` may return `_warning: modified by sibling subagent <uuid>` — informational, patch still applied. Verify: `git diff index.md | grep "^+"` shows only your lines. Fresh `read_file` required before any `write_file` overwrite of these files.
