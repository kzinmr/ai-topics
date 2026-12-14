# Newsletter-triage / ingest patterns — 2026-12-09 (run 20261209T101108Z)

Session: newsletter-wiki-ingest cron, 4 newsletters (Ben's Bites, Lenny's, beehiiv Gary-Marcus-lane, Simon Willison). Pre-run script reported `ok:false, "failed to parse JSON response from newsletter-triage output"`.

## 1. Pre-run `ok:false` + valid `triage_latest.json` = consume, never rebuild (confirmed again)
The output file `cron/output/<job>/<ts>.md` was the full prompt echo (skill text baked in, ~158KB). `triage_latest.json` was written 1 min earlier and parsed cleanly (1 take / 3 ref / 6 skip). First action on ANY parse failure: `json.load` the checkpoint directly. Rebuild only when the checkpoint is stale (different `checkpoint_run_id`) or unparseable.

## 2. `git pull --rebase` fails with unstaged sibling changes — but plain push still works
Recurring in the parallel pipeline window: sibling agents leave `config/hermes/skills/` files modified → `git pull --rebase` aborts with "cannot pull with rebase: You have unstaged changes". Do NOT stash sibling work. Just run `git push` directly — if remote hasn't moved it fast-forwards fine. Only reach for fetch/inspect if push is rejected non-fast-forward.

## 3. Tag taxonomy: `standards` is NOT a valid SCHEMA tag
New page needed tags for an industry commitment letter. `standards` raised zero hits in SCHEMA.md. Valid substitutes used: `interoperability`, `memory-standards`, `community-project` (all in the AI Agents bucket). Pattern: for standards/coalition/letter pages reach for `community-project` + `interoperability`, not a coined `standards` tag. Pre-commit tag validator catches this class before commit; fix proactively by `grep -c "<tag>" wiki/SCHEMA.md`.

## 4. Beehiiv v2/c/ expired-token batch skip worked at subject-line tier
uid=983 (Gary Marcus AI-skeptic lane, same family as prior Alpöge items): Link 1 curl → HTTP 403 with no redirect chain → treated ALL 20 `link.mail.beehiiv.com/v2/c/` links as one expired token window (no retries), per existing skill rule. Take was still legitimate at subject-line + inbox-summary tier because the new fact (abc conjecture follow-up) was verifiable-absent from the existing event page and clearly labeled confidence: very low. Lesson: 403-blocked beehiiv items CAN be takes when the subject line states a specific new fact and you mark confidence accordingly — the degraded path forbids forcing a take from a *vague* subject, not from a *specific* one.

## 5. Same-event dual-source → update existing event page, keep both interpretations
Alpöge RH event page (69 lines, frozen Nov 23) got a dated "Follow-up: After Riemann, now abc?" section instead of a new page. Followed AGENTS.md "don't erase contradictions": recorded BOTH the face-value reading (standing Claude collaborator across conjectures) and the skeptic-lane reading (speed of successive unverified claims is itself the story), with verification status as explicit bullets. Also added a 1-paragraph dated subsection to the umbrella concept page (`ai-mathematics-theorem-proving`) rather than a new page.

## 6. Inbox "importance: high" downgrade: Substack re-send of an already-raw-captured blog post
uid=984 Simon Willison post rated high/ingest by inbox, but the simonwillison.net canonical URL 404'd and `raw/articles/simonwillison.net--2026-dec-7-transcribe-2--c7acab19.md` (blog-ingest, Dec 8) already held the full body. Final: reference to author entity only, not a new page. Standard dual-publishing dedup — worked; worth re-checking the raw/articles filename pattern before trusting inbox importance on Willison Substack items.

## 7. Logo-wall signatory extraction via alt text + honest partial capture
interoperable-context.org/letter collaborator list was a 16-logo image wall. curl → `re.findall(r'alt="([^"]{2,40})"')` recovered only 4 names (OpenAI, Microsoft, NVIDIA, Notion). Raw article records the partial capture explicitly ("remaining logos require manual confirmation before being cited as signatories"), and the concept page lists confirmed set + notes conspicuous absences (Anthropic, Google) as an open question. Pattern: when signatory/member lists are image-only, capture what alt text gives, mark the gap, never guess names.

## 8. Log prepend script anchoring on first `## [` line (no H1 in log.md)
Confirmed the existing rule: log.md has no H1 title — first line IS `## [date] ...`. Builder inserted the new entry at `lines.insert(idx)` where idx = index of first line starting with `## [`, which correctly pushes the previous newest entry down. Verify with `head -4 wiki/log.md` after.

## 9. validate_index.py before commit
`python3 scripts/validate_index.py` → "✓ wiki/index.md clean" run after hand-editing index.md (new page line inserted alphabetically within the context-engineering section; event index line extended with follow-up clause). Cheap gate before the pre-commit hook.
