# blog-wiki-ingest — 2026-12-15 patterns

Session: run_id `20261215T100055Z`, 13 decisions (1 take, 10 reference, 2 batch skip).
Commit `0e046417e`. Pre-run reported `{"ok": false, "error": "failed to parse JSON response from blog-triage output"}`.

## Pattern 1 — Pre-run `ok:false` was a false alarm AGAIN; never rebuild triage

`blog_checkpoint.py` (or the ingest pre-run wrapper) can report `failed to parse JSON response
from blog-triage output` while `cron/data/blog_ingest/triage_latest.json` is **valid, complete and
fresh** (matching `checkpoint_run_id`). Root cause is the same as
`references/ingest-pre-run-parse-false-alarm.md`: the *output markdown* file
(`cron/output/<blog-triage-job-id>/<ts>.md`) is prompt-echo-padded — the 113 KB file is almost
entirely the reprinted skill text, so a naive "extract the JSON block" parse fails.

**Action taken**: read `triage_latest.json` directly, verified `checkpoint_run_id` ==
`latest.json.run_id` (both `20261215T100055Z`), counted decisions, proceeded. Did NOT rebuild triage.
30 seconds instead of a full re-triage.

**Quick discriminator** (run before anything else):
```bash
python3 -c "import json;d=json.load(open('/opt/data/.hermes/cron/data/blog_ingest/triage_latest.json'));print(d['checkpoint_run_id'],len(d['decisions']))"
python3 -c "import json;d=json.load(open('/opt/data/.hermes/cron/data/blog_ingest/latest.json'));print(d['run_id'])"
```
Match + plausible decision count ⇒ false alarm, continue. Mismatch/missing ⇒ real failure, rebuild.

## Pattern 2 — Coined-term takes: grep the TERM in `raw/articles/`, not just the wiki pages

Triage rated the Steve Blank "Lean Educator Conference" post as a greenfield take for the coined term
**IUP (Initial Untested Product)** — correct, but it **understated the gap**. The term's *origin* was a
September 2026 four-part series whose raws had been sitting on disk for ~2.5 months, never processed:

```
grep -ril "Initial Untested Product" wiki/
  raw/articles/steveblank.com--2026-09-23-the-year-ai-came-for-us...  <- unprocessed
  raw/articles/steveblank.com--2026-09-25-ai-killed-the-mvp-long-live-the-iup  <- unprocessed (the naming post)
  raw/articles/steveblank.com--2026-09-30-lean-launchpad-the-next-generation  <- unprocessed (full glossary)
  raw/articles/steveblank.com--2026-12-14-what-we-learned-at-the-lean-educator-conference  <- today's take
```

**Lesson**: for a coined term / named-framework take, also grep `wiki/raw/articles/` for the term.
Hits outside today's checkpoint mean (a) earlier raws in the same series are unprocessed backlog, and
(b) the *authoritative definition* of the term may live in an older file, not the article triage
picked. Read those too — the Sep 30 post contained the whole redesign glossary (IUP / IUP snippet /
PTP / Minimal Tested Canvas) that the Dec 14 capstone only alluded to. Attach every raw in the series
as `sources:` + `References` entries, not just the checkpointed one.

Corollary: a capstone/summary post is often the *worst* source for defining a term. Prefer the
origin post.

## Pattern 3 — Author entity page can be "rich but stale at the section level"

`entities/steve-blank.md` was 267 lines and looked comprehensive, but its **newest content section was
dated 2026-11-16** and the whole AI-pedagogy thread (the Sep series) was missing entirely. The page
had the *empirical trigger* (Spring 2026 "it wasn't the AI that was hallucinating — it was teams")
buried in an "AI Tools as Research Methodology" subsection, but not the conclusion Blank drew from it
(naming the artifact IUP and restructuring the course).

**Probe**: compare the newest *dated section heading* in the entity page against today's article
title — not the page length, not `updated:`. Here 267 lines / stale section = genuine gap.
Pairs with `references/author-entity-recency-and-twin-event-gap.md` probe (1).

## Pattern 4 — Stub concept page co-located with the coined term

`concepts/lean-startup.md` was a 25-line `status: stub` with an empty `sources: []` — i.e. the page
whose *title* is the methodology the article revises was empty. The take produced two deliverables:
new section on the author entity page + enrichment of the stub. `status: stub` on the
concept page matching the article's subject should always be treated as a second take target,
not just a note (see `references/coverage-gap-stub-umbrella-take-signal.md`).

## Hygiene performed in this session

- `wiki/log.md` hit exactly **5000 lines** (the rotation threshold) after the prepend. Rotated the
  older 40% (entries from 2026-11-06 onward) into a new `wiki/log-2026-11.md`, cutting on an entry
  boundary (`## [` index, never a raw line count) so no entry was split. Verify after:
  `head -3 wiki/log.md` still shows `# Wiki Log` then the newest `## [`.
- Sibling-pipeline working-tree edits were present (9 pages touched by the *triage* run, uncommitted,
  because `f5a06d95f` committed only the archive). `git show --stat f5a06d95f` proved the page edits
  were never committed → committed them with the ingest rather than leaving them dangling.
  This is the `blog-wiki-ingest-2026-08-12-duplicate-recovery-reference-gap.md` shape: triage
  applied references but committed only the archive.
- Two sibling subagents reported concurrent writes to `entities/steve-blank.md` and `index.md`
  (`_warning` from `patch`). Re-read before each subsequent patch; `git diff --stat` confirmed only
  my +25 lines existed on steve-blank (no sibling content lost).
- Tags `ai-education`, `lean-startup`, `customer-development` were already in SCHEMA taxonomy — no
  SCHEMA edit needed. `[[concepts/vibe-coding]]` and `[[concepts/ai-slop]]` were verified with
  `ls wiki/concepts/` (note: `ls concepts/x.md` from the repo root fails — the dir is `wiki/concepts/`).
