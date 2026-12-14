# newsletter-wiki-ingest patterns — 2026-12-12 (run 20261212T101025Z)

Validated recipe: ingest of a 4-newsletter / 80-candidate batch, 2 takes + 1 reference + 1 skip. Commit `1b7d5707b`.

## 1. Pre-run `ok:false` false alarm — CONFIRMED again
`{"ok": false, "error": "failed to parse JSON response from newsletter-triage output", "output_path": ...}` while
`cron/data/newsletter/triage_latest.json` was fully valid (written 10:37, batch run_id 20261212T101025Z).
First action per `references/ingest-pre-run-parse-false-alarm.md`: read the checkpoint directly, never rebuild.
Worked exactly as documented.

## 2. Sibling subagent `_warning` on patch is often a FALSE POSITIVE
During the 07:00–11:00 UTC parallel pipeline window, `patch()` returned
`_warning: ... was modified by sibling subagent '<uuid>' but this agent never read it` on 4 of 7 edits
(semianalysis.md, china-datacenter-buildout.md, data-center-local-backlash.md, index.md, anthropic.md).
In every observed case the file content was unchanged from what I had read and my edit applied cleanly.
Handling that worked: after each warned patch, one cheap re-verify (`grep -c "unique-new-string" file` or
re-`sed -n` the edited region) instead of a full read+re-patch cycle. Do NOT panic-rebuild the file.

## 3. Coverage-gap variant: THIRD-PILLAR gap next to rich sibling pages (take signal)
Two comprehensive concept pages existed on adjacent dimensions of ONE phenomenon
(`concepts/china-datacenter-buildout` = China side, `concepts/data-center-local-backlash` = US political consent),
but the US-side labor/logistics model (SemiAnalysis Labor Model: 510k craft workers @ Dec 2028 peak,
22.4k craft hours/MW, +142%/+160% electrician premiums, modularization −63% MEP hours) grepped 0 hits wiki-wide.
Rich siblings ≠ coverage of the missing pillar. Test: does ANY existing page contain the article's SPECIFIC
numbers/model name? Zero → greenfield take even when the topic umbrella looks "well covered."
Corollary that paid off: after creating the third pillar, add Related-backlinks from BOTH siblings so the
triad is mutually linked (buildout + backlash + labor-constraint).

## 4. Ingest-side wikilink validation (prevents the dangling-link hook miss)
Referenced `[[concepts/anthropic-ipo]]` from memory of the triage reason — the page does NOT exist
(hooks miss dangling links per `newsletter-wiki-ingest-2026-11-25-patterns.md`). Real targets were
`concepts/anthropic/2026-revenue-growth.md` and `events/anthropic-ipo-roadshow-2026.md`.
Rule: before writing any wikilink in an ingest edit, `find wiki/concepts wiki/events -iname "*keyword*"` first;
if absent, link the nearest real page or drop the bracket. Note triage `candidate_wiki_path` can also be
null for references — that never licenses inventing a page.

## 5. Lone-reference verification + archive idempotency
The batch had exactly 1 reference (Ben's Bites digest). Per Pitfall 4 of the skill, verified it landed in the
PAGE BODY (`grep -c "AI debates debunked" entities/anthropic.md` = 1) plus `updated:` bump + raw path in
frontmatter `sources` — archive ≠ applied. Then `archive_triage.py newsletter --keep-reference` printed
`"message": "All items already archived (dedup)", "archived": 0` — safe/idempotent to re-run at ingest time
when the triage run already archived; treat "already archived" as success, not failure.

## 6. Small operational notes
- index.md Concepts section count header (`## Concepts (2490 pages)`) lives far from the inserted entry
  (~line 1000 vs insertion at ~3417) — grep for the header separately, don't assume adjacency.
- Commit messages with apostrophes: use `'"'"'` shell escaping or drop the apostrophe; `&` still needs single quotes.
- log.md prepend script anchored on first `## [` line (file has NO H1-title entry line beyond `# Wiki Log`
  header block) — consistent with `references/log-md-prepend-no-h1-title.md`.
