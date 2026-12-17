# blog-ingest cron: iteration budget, tool gating, sibling writers (2026-12-16)

Convergent lessons from the `blog-ingest` agent cron run on 2026-12-16 (42 scanned / 20 triaged /
17 raw saved / 1 concept created / 8 pages enriched). The run produced good pages but **did not
close out** — it hit the max-iteration cap before `log.md` was appended and before
`git add wiki/ && git commit && git push`, leaving 17 raw articles uncommitted. That is the
failure mode this note exists to prevent.

## 1. `execute_code` is BLOCKED in cron runs — plan for it, don't discover it

First tool call of the run was `execute_code` (a trivial `git status`). Rejected:

> BLOCKED: execute_code runs arbitrary local Python (including subprocess calls that bypass
> shell-string approval checks). Cron jobs run without a user present to approve it. Use normal
> tools instead, or set approvals.cron_mode: approve only if this cron profile is intentionally
> trusted.

This is a **policy gate, not a broken install**. Retrying, uninstalling, or "fixing" it is waste.
Consequences for these pipelines:

- Batch file inspection that you'd normally write a loop for must be expressed as a **single
  `terminal` command** (`for f in ...; do sed -n '1,15p' "$f"; done`, `grep -c`, `wc -l`). One
  shell round-trip replaces 5–10 `read_file` calls and costs 1 iteration instead of 10.
- Wikilink verification (`references/pre-commit-wikilink-verification.md`) is written as a bash
  loop **for this reason** — run it in `terminal`, never port it to Python.
- Do NOT suggest `approvals.cron_mode: approve` as a workaround. That disables the gate for every
  cron job on the profile. The iteration savings do not justify removing the only sandbox between
  a scheduled job and arbitrary local execution.

## 2. Reserve iterations for the close-out — budget the run backwards

The cap is the binding constraint on a blog-ingest run, not token count. The costliest habit is
`read_file`-ing every candidate raw article before deciding whether it's worth a page.

Triage cheaply first (1 iteration for ~5 articles):

```bash
cd /opt/data/ai-topics/wiki && for f in raw/articles/<a>.md raw/articles/<b>.md; do \
  echo "=== $f ==="; sed -n '1,25p' "$f"; done
```

Only fully `read_file` the 2–3 articles you've already decided to write pages for.

Then **reserve the last ~5 tool calls** for: wikilink check → `index.md` rows → `log.md` append →
`git add`/`commit` → `git push`. Run them in that order.

**Partial commit beats no commit.** When the budget is nearly gone, commit whatever exists — raw
articles plus completed pages with index rows — rather than holding out for a complete set. An
uncommitted `wiki/raw/articles/` tree is the worst state: it is invisible to `blog-triage` /
`blog-wiki-ingest`, and the next `wiki-watchdog-fix` may not notice. Committing a half-finished
set is recoverable; nothing committed is not.

**Make the report carry the debt.** If close-out didn't happen, the final response must state it
explicitly (as this run did: "log.md append + commit/push pending, re-run before 07:50
blog-wiki-ingest"). The report is the only channel the operator sees.

## 3. Sibling writers are editing the same pages — patch small, read before mutating

While this run worked, four target pages returned:

> WARNING: `/opt/data/ai-topics/wiki/entities/george-hotz.md` was modified by sibling subagent
> '<uuid>' but this agent never read it. Read the file before writing to avoid overwriting the
> sibling's changes.

`george-hotz.md`, `agent-sandbox-patterns.md`, `datasette-agent.md`, `troy-hunt.md`,
`dragos-inference-canary-study.md`, `simon-willison.md` and `index.md` all tripped it — expected,
since the daily pipelines (`x-accounts-scan`, `newsletter-wiki-ingest`, `hot-post`,
`skeleton-enrich-daily`, `wiki-watchdog-fix`) run against the same tree.

Mitigations that worked:

- **Append-shaped edits only.** Insert a new `### <dated heading>` section or a single `Related`
  bullet; never rewrite a section you didn't author. The pre-commit hook already blocks >50% size
  reduction, but it cannot detect a *lateral* clobber.
- **Unique anchors, or expect the ambiguity error.** One `patch` failed with *Found 2 matches*
  because a bullet text appeared in both `Recent Themes` and `Core Ideas`. Widen `old_string` with
  a neighbouring line rather than reaching for `replace_all=True`.
- **Pagination is a red flag for full-file writes.** `simon-willison.md` is ~1,160 lines / 204 KB
  and `read_file` returned `"truncated": true` with a hint. After that, only targeted `patch` is
  safe — and note the tool's own warning: a paginated partial view is explicitly *not* a licence to
  overwrite.
- **Index inserts need a verified unique line.** Grep the line you'll anchor on (`grep -n
  "concepts/agent-quota-resets]]" index.md`) and confirm it appears once before patching, since
  `index.md` is the most contended file in the repo.

## 4. One `patch` self-inflicted near-loss, caught by diff review

To insert before a heading, the first attempt used `old_string = "## X Activity Log\n"` →
`new_string = "## X Activity Log"`, which **deleted a blank line** and then reported a
"last read with offset/limit pagination (partial view)" warning. Fixed with a symmetric
re-insertion. Rule: when inserting relative to an anchor, keep the anchor byte-identical between
old and new strings and add content around it — never shrink the anchor. Always read the returned
unified diff; the tool hands you the regression on a plate.

## 5. Stub enrichment is the highest-yield action, so look for stubs

`concepts/have-i-been-pwned.md` was a `status: stub` TODO page that has existed since 2026-04-25.
A single Troy Hunt release turned it into a real page. When triaging, cross-reference saved
articles against stubs (`grep -l "status: stub" concepts/*.md entities/*.md`), and against
`grep -rin "<new-tech-term>" concepts entities events | head` — a brand-new tool class with only
incidental mentions (this run: ARTEX appearing on just two lines) is a **new concept page**, not an
edit to the nearest existing page.

Also: check for an existing concept page before linking. `[[concepts/tech-debt]]` was written from
plausibility and had to be removed — no such page exists (the tag `tech-debt` exists in SCHEMA, the
page does not; `concepts/lean-software` is the real neighbour). This is the same lesson as
`pre-commit-wikilink-verification.md`, restated: link targets come from a listing you just read.

## 7. 2026-12-17 clean-run baseline (raw-only ingest)

2026-12-17 run: 25 scanned / 20 triaged / 13 saved / **0 pages** — checkpoint `total_new: 25`
but `saved_articles` listed only 13 (script's scrape filter dropped thin/duplicate captures).
When `saved_articles` matches the on-disk untracked set, this job is a raw-ingest-only pass:
append a log entry, `git add wiki/raw/articles/ wiki/log.md`, commit, push. Do NOT start reading
every article to synthesize pages — that is `blog-triage` (07:30) / `blog-wiki-ingest` (07:50)'s
job. Note the top triage candidates in the log entry. Also opportunistically commit any
sibling-job leftovers sitting in `git status` (skills/, scripts/) in a separate commit so the
next job starts clean.
