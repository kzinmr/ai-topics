# Newsletter-wiki-ingest patterns (2026-12-31)

Session: run `20261231T101349Z` (Superintelligence uid=1042 + Vanishing Gradients uid=1043, 35 decisions, 2 takes / 9 refs / 24 skips).

## 1. Pre-run `ok:false` false alarm — confirmed recovery path (newsletter pipeline)

The wrapper reported `{"ok": false, "error": "failed to parse JSON response from newsletter-triage output", "output_path": ".../4e8b0d92c6a1/2026-12-31_10-45-43.md"}`. The output file was just the prompt echo + a valid markdown triage report. `triage_latest.json` at `${HERMES_HOME}/cron/data/newsletter/` was fully valid: matching `checkpoint_run_id`, correct action counts, complete `body_excerpt`/`reason_ja`. Per `references/ingest-pre-run-parse-false-alarm.md`: read the checkpoint directly, verify `checkpoint_run_id` == current `latest.json` run_id, proceed. This is the newsletter-pipeline instance of the blog-pipeline `ok:false` pattern in `wiki-ingest-downstream-verification-2026-11-09.md`.

## 2. log.md prepend: anchor can be at index 0

The canonical prepend script anchored with `idx = content.find("## [")` then `assert idx > 0` — **crashed with AssertionError** because log.md's newest entry starts at byte 0 of the file (no header line above it). The existing `log-md-prepend-no-h1-title.md` ref covers H1-burial, not this. Correct guard:

```python
idx = content.find("## [")
assert idx == 0 or idx > 0   # i.e. just assert idx >= 0 / content.startswith("## [")
new = content[:idx] + entry + "\n" + content[idx:]
```

Verify after: `head -4 wiki/log.md` shows your new entry heading first, and `grep -c "^## \[" wiki/log.md` count incremented by exactly 1 (old heading intact).

## 3. Sibling-dirtied tree vs `git pull --rebase`

`git pull --rebase` refuses with "cannot pull with rebase: You have unstaged changes" when sibling cron jobs have dirty files (this tree had ~16 modified + 40+ untracked from blog-ingest/dreaming/trending jobs). Since the commit was already made with targeted `git add` (only the 4 files this job owns), the safe sequence is:

```bash
git stash && git pull --rebase && git push; git stash pop
```

Do NOT `git add wiki/` wholesale — that sweeps siblings' half-written pages into your commit.

## 4. Take-verification on a metadata-only beehiiv raw (Gemini theft DeepDive)

The Superintel+ raw (`2026-12-30_getsuperintel_gemini-code-theft--113cf1e0.md`) contained only JSON-LD metadata + 21 cited links, no body (beehiiv JS-rendered, trackers Cloudflare-blocked at triage). The take was still valid because the *cited link set itself* was the gap: `github.com/constantterm/gln` grep'd zero hits across entities/concepts/events, and the existing concept page had no SEC 8-K or FSF-update coverage. Rule: for metadata-only raws, the take claim must rest on artifacts (URLs, repo names, filing IDs) that grep greenfield in the wiki — never invent body claims. Mark authenticity caveats inline in the page ("unverified", per the triage reason).

## 5. Same-author 4-days-apart essays are NOT duplicates (Hugo Bowne-Anderson)

Dec-27 year-in-review recorded 2027 prediction *headlines*; the Dec-31 predictions post is a separate document carrying all the concrete figures (Ramp 350+ skills, Anthropic 99%/88% agent messaging, Claude Tag GA 12/8, ChatGPT voice 250M/wk). The Dec-27 Log entry in the entity page made the overlap look complete — checking for the SPECIFIC numbers (grep "350", "250 million", "88%") in the entity page proved the gap. Corroborates the triage-side rule in `newsletter-triage-2026-12-31-patterns.md` (same-author posts ≠ duplicate) from the ingest side: verify the specific artifacts/numbers, not the topic heading.
