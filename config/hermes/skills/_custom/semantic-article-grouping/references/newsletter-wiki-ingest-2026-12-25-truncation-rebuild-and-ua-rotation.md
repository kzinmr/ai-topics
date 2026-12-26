# newsletter-wiki-ingest 2026-12-25 — truncation rebuild, beehiiv UA-rotation, archive-dedup-as-consumption-signal

Validated 2026-12-25 (run 20261225T101024Z, Superintel+ uid=1032 + TPW #190).

## 1. New pre-run failure mode: triage crash via output truncation → full rebuild

Pre-run reported `ok:false` "failed to parse JSON response from newsletter-triage output"; the output .md ends with:

```
RuntimeError: Response truncated due to output length limit
```

Distinct from the two documented causes (markdown-wrapped JSON → checkpoint survives; `HTTP 503: Local LLM server is busy` → 12-10 rebuild ref). Here the triage agent emitted candidate dumps but never produced a decisions array, and `triage_latest.json` was **STALE (yesterday's run_id)**. Verification sequence that decided "rebuild, don't consume":

1. Read output .md tail → confirm `RuntimeError: Response truncated...` and absence of a decisions JSON block.
2. `python3 -c` on `triage_latest.json` → print `checkpoint_run_id` → compare to current run_id in `latest.json`. MISMATCH + old mtime → triage never produced output for this batch.
3. Rebuild the triage JSON per the 12-10 recipe (see `newsletter-wiki-ingest-2026-12-10-triage-503-rebuild.md`): candidates live under `processed_messages` (no `candidates` key), noise-filter per the §B tables, resolve URLs, build decisions with a `write_file`→`terminal` builder gated by `ast.parse`, save to `triage_latest.json` with `checkpoint_run_id` = current run_id.

## 2. Beehiiv v2 trackers: 200 with browser-UA rotation — and the inbox "403 blocked" note is not the verdict

Inbox pre-triage summary for the batch claimed "beehiiv v2 redirects return HTTP 403 to curl (bot protection)". **False** — a plain `urllib` GET with a Chrome UA header resolved the v2/c/ tracker to `read.getsuperintel.com/p/{slug}` at HTTP 200, full 757 KB beehiiv page, `isAccessibleForFree: true`. Reinforces `inbox-summary-false-403-claim.md`: test ONE link YOURSELF with a browser UA before accepting any "blocked" verdict, whether it comes from a prior run or the inbox summary.

Body extraction recipe that worked (no web_extract):
- `re.sub` strip `<script>/<style>` → grab the `beehiiv-ff` container div → strip tags → keep lines >40 chars. JSON-LD gave headline/date/`isAccessibleForFree`/description but `articleBody` empty (standard caveat).
- Save free-preview body as raw article under `wiki/raw/articles/` with `access: free preview (paywalled tail)` frontmatter, then use as `sources:` entry for downstream pages.
- Typical split: ~40–60 substantive lines in the free preview; tail numbers (exact post-mitigation percentages, cost figures) land paywalled — mark such claims with qualifiers and `confidence: medium`.

## 3. archive_triage.py dedup_skipped == total → the crashed triage partially consumed the checkpoint

`archive_triage.py newsletter --keep-reference` returned `{"candidates": 8, "new_archived": 4, "dedup_skipped": 4}` — the 4 TPW batch-skip entries were already in `archive_index.json`, i.e. the crashed triage had archived skips before dying even though its decisions JSON never landed. **Pattern:** after a truncation-crash rebuild, a high `dedup_skipped` count is EXPECTED, not an error; it is also a useful forensic signal that the dead run consumed part of the batch (mirrors the applied-batch-missing-triage recovery family). Do not "re-fix" by removing archive entries.

## 4. Git small pitfalls hit in the commit stage

- `git status --short --cached` is not a valid option → use `git diff --cached --stat` to inspect staged files.
- Push with dirty sibling tree: `git stash && git pull --rebase && git push && git stash pop` when unstaged sibling changes block the rebase.
- Tag block was a single person-name tag (`sam-altman` on an events page). Fix by mapping to an existing SCHEMA tag (`ceo`) rather than editing SCHEMA.md — person entities are wikilink targets, not tags. Check `grep -n "<name>" wiki/entities/<name>.md` first; only register a new SCHEMA tag when the concept genuinely lacks an equivalent.

## 5. Yield shape for this batch type (2 newsletters, 1 editorial beehiiv + 1 link digest)

4 takes / 2 references / 6 skip entries (12 decisions after batch-skipping TPW's 20 links into 3 entries). One take downgraded to existing-page update after reading the 12/22 `openai-voyager-gpt-ada` page and finding it lacked the concrete game artifacts (dual-source take-as-update pattern, 08-14 ref). Two greenfield takes (TM rule-breaking, Enveda ENV-096) confirmed by zero-hits grep of the specific numbers/names in non-raw wiki dirs.
