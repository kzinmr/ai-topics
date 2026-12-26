# Newsletter triage / 503-rebuild patterns (validated 2026-12-23)

## Context
`newsletter-triage` (job 4e8b0d92c6a1) crashed with `RuntimeError: HTTP 503: Local LLM server is busy`.
Pre-run script reported `ok:false` "failed to parse JSON response". This is the **crash** path, not the
prompt-echo false alarm. Detection per `newsletter-wiki-ingest-2026-12-10-triage-503-rebuild.md`:
output file is a prompt-echo (starts `# Cron Job: newsletter-triage (FAILED)`, ends with an Error block),
`grep recommended_action` finds only schema-template hits, and `triage_latest.json` run_id is STALE
(20261222T101106Z != current 20261223T101054Z). Ingest rebuilt the triage itself.

## NEW: beehiiv 403 + already-covered-page = clean SKIP (not a conditional-take dangling item)
The inbox pre-triage summary marked the beehiiv item `Claude Opus 5.6 takes the crown` as a
**conditional take** (classification high, `downstream: process-after-url-resolution`), telling ingest to
promote to take "if the body verifies". When ingest then verified:
- ALL `link.mail.beehiiv.com/v2/c/` links return **HTTP 403** with NO redirect chain (curl `-w "%{http_code} %{url_effective}"`
  stays on the tracking URL) = expired-token window. Body unreachable.
- The surface claim ("takes the crown" = benchmark leader) was **already captured** by `concepts/claude/opus-5-6.md`
  (68 lines, built by the Dec 22 newsletter-wiki-ingest run) — AA Intelligence Index #1, Opus 5.6 max 65, +3 over Fable 5.2.

**Decision: SKIP, not the inbox's conditional take.** The subject-only anti-hallucination gate blocks a take
because the body is unreachable, AND the reachable claim is already covered. The inbox's "promote to take if
verified" branch silently assumes verification will succeed; when it can't (403) AND coverage already exists,
downgrade straight to skip. Do NOT leave the item as a dangling `take` with `candidate_wiki_path` pointing at
the existing page — that forces the downstream to re-open a fully-covered page.

Reusable test: before honoring an inbox "conditional take on URL resolution", ask two questions in order —
(1) is the body actually resolvable right now? (curl 1 link; 403-with-no-redirect = no), and
(2) does the existing page already contain the article's SPECIFIC claim (grep the numeric/ranking payload,
not just the model name)? If body unreachable AND claim covered -> skip.

## NEW: beehiiv raw .md has NO `hp.beehiiv.com` link (unlike Substack) — recovery routes differ
The raw newsletter digest (`raw/newsletters/*.md`) for a beehiiv send stores ONLY the `link.mail.beehiiv.com/v{1,2}/c/...`
tracking URLs and NO anchor text. Unlike a Substack post page, it contains **no `hp.beehiiv.com` web-version link**,
so the "skip hp.beehiiv.com as boilerplate" table row does not apply — there is simply nothing there to skip,
and no cheap web-version fallback exists.

When a beehiiv item is genuinely worth recovering (NOT the already-covered case above), the only recovery
routes are: (a) IMAP re-fetch of the original email to read the From header / reconstruct the publication slug
(the raw .md does not store headers), or (b) browser-based decode of the tracking URL to recover the beehiiv
publication + article slug. Do NOT waste calls trying direct `getsuperintel.com/p/...`-style canonical slugs
that don't appear in the digest. For the 2026-12-23 item, coverage was already complete, so recovery was skipped
and the item archived.

## Rebuild execution notes that held up
- Checkpoint dict in this pipeline shape has NO `candidates` key — the list is `processed_messages` (each:
  message_id, subject, source_label uid=NNN, raw_path, articles[]). Confirmed again.
- Built the triage JSON via `write_file` -> `/tmp/nl_triage_<date>.py` -> `terminal python3` (CJK reasons),
  gated nothing needed since reasons were built as plain string vars (no nested ternaries, no star-glyph defaults).
- `archive_triage.py newsletter --keep-reference` printed archive_path under `/opt/data/.hermes/home/ai-topics/...`
  (the home symlink to the canonical repo) — NOT a nested-path bug, leave it.
- Pre-commit hooks (index validate + tag validator) passed on the log.md + archive commit. Targeted `git add`
  of just `wiki/log.md` + the archive file; left sibling jobs' uncommitted `config/hermes/skills/` changes untouched.
- Reference-only Lenny/Suno podcast ep (Suno CPO, AI music + copyright): `concepts/ai-music-copyright.md` already
  covers Suno (GEMA suit, Warner partnership); thin podcast text body -> reference + archive, no page edit.
  Confirms the pure-podcast low-scope skip/reference posture even when schema.org verifies the ep.
