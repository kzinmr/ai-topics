# newsletter-wiki-ingest 2026-11-25 patterns

Session: run 20261125T101119Z, one source article (Hugo Bowne-Anderson, "What Happens
to the Org Chart When Agents Do the Work?", Vanishing Gradients pub 2632531 / post
226449334). 5 takes + 2 references + 37 skips. Pre-run `newsletter-triage` reported
`{"ok": false, "error": "failed to parse JSON response..."}` — FALSE ALARM: the
checkpoint `triage_latest.json` was valid (44 decisions). Read the checkpoint first
(see `ingest-pre-run-parse-false-alarm.md`). Skips/reference archive ran via
`archive_triage.py newsletter --keep-reference` → "All items already archived (dedup)"
— the triage step had already archived them; the 0-new output is normal, not an error.

## 1. Triage `candidate_wiki_path` MISSING ≠ create blindly — and "already covered" claims can be FALSE

The `reference` decision targeted `entities/greg-ceccarelli.md` with a `reason_ja`
claiming the content was **already captured**: "Show Us Your Agent Skills Ep.7 で
SpecStory の...論を収録済み（2026-11-03 ログ）". Two independent checks showed this
was WRONG:

- `search_files target='files'` for "ceccarelli" in `wiki/entities` → 0 hits (page
  absent), but the triage reason asserted coverage from a "2026-11-03 log".
- `grep -i "ceccarelli\|specstory" wiki/log.md` returned ONE line that literally said
  **"...w/ Greg Ceccarelli/SpecStory; logged only, no page"** — i.e. a prior run
  logged the X-activity promotion but never created the entity page.

Resolution: did NOT trust the triage's coverage claim, did NOT blindly create the
stated path either — created a genuine `status: stub` entity (1983B, valid SCHEMA
tags, ≥2 wikilinks). Generalizes `wiki-ingest-log-claim-vs-applied-content.md`: the
grep hit in log.md was the tell that coverage was only a *log mention*, not a page.

**Recipe**: for every take/reference whose `candidate_wiki_path` is absent on disk,
before creating it, run BOTH `find wiki/entities -iname "*name*"` and
`grep -i "<person-or-topic>" wiki/log.md`. If log.md contains the string "no page" /
"logged only" for that topic, the triage's "already covered" reasoning is a
fabrication-from-summary — create the page. Zero-hit grep is a greenfield-create
signal, NOT a skip signal, when the source body has concrete substance.

## 2. Dangling wikilink introduced in a patch → pre-commit tag/index hooks DON'T catch it

In `concepts/ai-organization.md` I added a bullet ending `See
[[concepts/verification-driven-escalation]]` — a concept page that does not exist.
The pre-commit hooks (`validate_index.py` + tag validator) PASS broken wikilinks:
they check index.md structure and SCHEMA tag taxonomy, not wiki-link integrity. Fixed
before commit by rewording to a non-link phrase. Lesson: when adding a
`[[wikilink]]` in an ingest patch, verify the target exists first
(`find wiki/concepts -iname "*slug*"`); a broken link is silent through commit and
only surfaces in `wiki-graph-health` lint days later. If the target genuinely should
exist but doesn't, either create it or downgrade the `[[link]]` to plain text + an
existing related link.

## 3. Sibling-race false-positive on `patch` of an index/entity you just touched

`patch` returned `_warning: "... was modified by sibling subagent '<uuid>' but this
agent never read it"` on `hugo-bowne-anderson.md`, `simon-willison.md`, and
`index.md`. In the 10:00-10:45 UTC window (blog-ingest + active pipelines) sibling
agents write the same shared files (`log.md`, `index.md`, popular entity pages). The
warning is advisory: my patch diff was correct and applied (confirmed by the unified
diff it returned). BUT `simon-willison.md` had a REAL race — the first body `patch`
FAILED to find its anchor because a sibling had appended a new `###` heading that
shifted the `## X Activity Log` anchor; recovery = re-grep the `## ` headings,
re-read the live region with `read_file offset/limit`, then re-patch on the fresh
anchor. Treat `_warning` as "re-read before next patch", and on a `Could not find a
match` error, re-locate the heading rather than editing blind. `git status`/`git
diff` after each block confirms your edit survived.

## 4. Pre-run script's `{"ok": false}` wrapper is NOT the checkpoint

Same as `ingest-pre-run-parse-false-alarm.md`, reconfirmed: the cron pre-run echoed
`output_path` pointing at the markdown-wrapped triage response (`cron/output/<id>/<ts>.md`)
whose JSON is embedded after `## Response` — that wrapper is what failed to parse.
The authoritative data is always `cron/data/newsletter/triage_latest.json`, which was
intact. Do not re-run or reconstruct the triage from the markdown wrapper.

## 5. Contested-view concept additions (AGENTS.md "don't erase contradictions")

`concepts/spec-driven-development.md` already argued spec-first is the primary control
surface; the new Bowne-Anderson & Berger "verification-driven development ...
specification-driven development is less important now that models and harnesses are
getting far better" is a direct counter-thesis from the SAME article cluster. Per
AGENTS.md ("矛盾を消さない"), added a dated `## Contested: ...` section rather than
editing the existing prose — kept both views with date + source. Pattern for any
article whose thesis opposes a page's existing stance.

## Verification one-liner (cron-safe, no pipe)
```
python3 -c "import json;d=json.load(open('/opt/data/.hermes/cron/data/newsletter/triage_latest.json'));print(len(d['decisions']),sum(1 for x in d['decisions'] if x['recommended_action']=='take'))"
```
