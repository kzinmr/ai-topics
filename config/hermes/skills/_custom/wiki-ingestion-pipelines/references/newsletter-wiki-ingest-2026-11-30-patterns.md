# newsletter-wiki-ingest patterns — 2026-11-30 (committed-but-unapplied triage recovery)

## Situation
Pre-run script reported `ok:false` — `failed to parse JSON response from newsletter-triage output`.
As usual this was a FALSE ALARM: the markdown wrapper failed to parse, but the pipeline checkpoint
`/opt/data/.hermes/cron/data/newsletter/triage_latest.json` was valid and used directly.

## NEW twist: triage committed but content NEVER applied
The git log showed a **same-day `wiki: newsletter triage report <run_id>` commit** for THIS run —
but that commit only committed the triage JSON / inbox summary, NOT any page edits. The actual
`take` content had never been written to the target pages. Detection signal:
- Every take-target page had a STALE `updated:` frontmatter date (meta 11-11, space-gpus 04-10,
  formal-math 11-25, anthropic 11-29) while the triage `checkpoint_run_id` was TODAY.
- Content grep returned 0 for the take's key facts (e.g. "Claude Ship" 1, "Starmind" 0, "ad targeting" 0).

**Lesson:** a same-day `wiki: newsletter triage report <run_id>` commit is NOT proof the takes were
applied. Always `git show --stat` it — if no entity/concept pages appear in that diff, the ingest
never ran and you must apply the takes yourself from the valid checkpoint. (Contrast the skill's
existing "verify candidate_wiki_path exists + read content sections" rule: here the pages existed
but were untouched, which only the `updated:` date + content grep exposes.)

## Same-day CROSS-PIPELINE dedup of a take (not just references)
One of the 6 takes — Simon Willison Lenny's Podcast #2 "Coding is solved" — was ALREADY applied
earlier that day by **blog-wiki-ingest** (`20261130T100930Z`) via the simonwillison.net raw
(`simonwillison.net--2026-nov-29-lennys-podcast--bba992f8.md`), verifiable at entities/simon-willison.md.
The newsletter-triage re-surfaced it because the same person posted to both Lenny's Substack AND
his own blog. The existing "cross-pipeline dedup — newsletter-pipeline consumed blog triage take"
rule covers the reverse direction; this is blog-pipeline-won-the-race for a NEWSLETTER take. Check
the other pipeline's `triage_latest.json` decisions array + `grep "$(date +%F)" wiki/log.md` for the
title/person BEFORE applying, then skip the duplicate take.

## patch() heading-collapse pitfall (two near-misses this run)
- Replacing a UNIQUE heading string (`## November 2026: the preprint race...`) with `## Related`
  to "insert before" silently renamed the section. The safe idiom to insert BEFORE a heading is to
  match `## Heading\n\n<first body paragraph...>` and re-emit the heading + new section + body,
  NOT to replace the bare heading with `## Related`.
- Collapsing a heading and its body onto one line when the `old_string` accidentally swallowed the
  blank line after the heading. Re-read the exact block (with the trailing blank line) before patch.
Both were caught by re-reading after patch and reverted before commit. Verify with
`grep -c "<key fact>" <page>` after each edit.

## wikilink dangling guard
`[[entities/metr]]` was used but no METR entity page exists -> would create a dangling link (hooks
don't check `[[wikilinks]]`). Fixed by pointing at the existing `concepts/anthropic-metr-regulatory-capture`.
Before adding any `[[new-slug]]`, `find wiki -iname "*slug*"`. See `pre-commit-wikilink-verification.md`.

## commit hygiene
Only the ~10 wiki files changed by THIS job were `git add`-ed individually — the worktree had many
unrelated `config/hermes/skills/...` modifications from sibling jobs that must NOT be swept in.
`git push` fast-forwarded fine even though `git pull --rebase` refused (unstaged sibling changes);
rebase refusal does not block a clean fast-forward push.

## Verified outcome
5 takes (1 dedup-skipped) + 5 references applied across anthropic, meta, space-gpus,
openai/formal-math-publication-2026, ai-mathematics-theorem-proving, harvey,
nvidia-ceo-transition-2026, alex-banks, the-signal. All tags SCHEMA-valid (privacy, platform-policy),
index clean (no new pages -> no index change), archive ran (12 archived / 1 dedup), pushed 9a5e06317.
