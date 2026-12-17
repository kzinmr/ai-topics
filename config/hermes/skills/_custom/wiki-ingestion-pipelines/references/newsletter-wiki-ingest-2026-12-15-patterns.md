# newsletter-wiki-ingest patterns — 2026-12-15 (run 20261215T101439Z)

Session: 5-newsletter batch (Interconnects open artifacts #26, Lenny's How I AI,
beehiiv GPT-6.3 Astra promo, Hyperdimensional Dean Ball, Vanishing Gradients).
17 decisions (5 take / 7 reference / 5 batch skip). Outcome: 3 pages created,
10 updated, 2 commits (12dbb73 pages, dc1dc22 archive).

## 1. Pre-run `ok:false` false alarm — re-validated, 4th confirmation
Pre-run script reported `failed to parse JSON response from newsletter-triage
output` pointing at the cron output markdown file. The pipeline checkpoint
`triage_latest.json` was fully valid, same run_id, and UNAPPLIED (takes absent
from pages, archive present from triage step). Correct action: read the
checkpoint directly, verify `checkpoint_run_id` freshness, proceed. Never
rebuild the triage from a pre-run ok:false alone
(`references/ingest-pre-run-parse-false-alarm.md` pattern holds).

## 2. Reference-tier items must be APPLIED, not just archived
The triage had archived all skip+reference items, but none of the 7 references
had actually been written into their `candidate_wiki_path` pages. The ingest job
must independently apply every non-skip decision:
- reference → a real dated section or bullet in the page BODY (grep raw-hash +
  title after editing; a `sources:` URL alone ≠ coverage).
- null `candidate_wiki_path` references (Kimi-K3.1-Pro, Claire Vo author) still
  need a routing decision: K3.1-Pro cyber-removal → bullet in
  `concepts/cyber-frontier-models.md` Safety Considerations; Claire Vo entity
  page → deliberately skipped (single podcast appearance < SCHEMA page threshold,
  recorded the rationale in log.md so a future run doesn't re-litigate it).
- Gated/teaser content (Vanishing Gradients "10 things" behind a paid lesson) →
  dated section with the concrete teasers + raw path, plus an entry in the
  page's own `## Log` list when one exists.
This is the same failure class as
`references/blog-wiki-ingest-2026-08-12-duplicate-recovery-reference-gap.md` —
checklist: after applying, `git show --stat` must list EVERY non-skip
candidate_wiki_path.

## 3. New-tag workflow (concrete, worked)
Pre-commit tag validator blocked `insurance` (ai-insurance page) and
`safety-evaluation` (probe stub). Fixes:
- Coin a genuinely new tag → add it to SCHEMA.md taxonomy first (added
  `insurance` next to `ai-risk, data-center-politics` on the Meta line), `git add
  wiki/SCHEMA.md`, recommit. One commit, no --no-verify.
- Prefer an existing SCHEMA tag when one fits (swapped
  `safety-evaluation` → `model-integrity`, which already exists under Models).
Grep SCHEMA.md for candidate synonyms before coining.

## 4. Sibling-write warnings are dense in this window
`entities/thinking-machines-lab.md`, `entities/dean-ball.md`,
`entities/hugo-bowne-anderson.md`, `concepts/qwen.md`,
`concepts/openai/gpt-6-3-astra.md`, `concepts/open-weight-bill-push-dec-2026.md`,
`concepts/ai-adoption-org-design.md` ALL carried "modified by sibling subagent"
warnings on first patch (parallel sibling pipelines + raw-backlog jobs run in
this window). The targeted patch still applied cleanly, but the rule stands:
on a sibling warning, re-read the target region before the NEXT patch to the
same file (frontmatter `updated:` bump was done via a separate python rewrite —
combine frontmatter + body edits into one read/patch cycle when possible).

## 5. log.md rotation threshold is practically ~3500, not 5000
log.md hit 3438 lines post-append and no rotation fired; AGENTS.md guidance
says 5000. When rotating, cut on a `## [` boundary (established rule).

## 6. Multi-edit index.md via python rewrite, not many patches
Inserting 3 new entries + appending annotations to 2 existing entries + section
count bump was done as ONE python rewrite with `find(prefix)` helpers, then
`validate_index.py` (clean) + `sed -i` for the count. Cheaper and safer than 6
patch calls, avoids the `|-` line-prefix trap entirely.

## 7. Verification & archive closeout
- Post-apply: `python3 -c "import json; ..."` hardcoded-path verify (no pipes) —
  `Verified: 17 decisions | Takes=5 Ref=7 Skip=5`.
- `archive_triage.py newsletter --keep-reference` at the END (idempotent;
  returned cumulative 3787 URLs) then targeted `git add` of
  archive_index.json + the dated archive file, second commit, push.
