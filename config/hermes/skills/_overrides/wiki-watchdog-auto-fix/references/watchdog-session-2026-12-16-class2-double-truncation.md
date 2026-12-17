# Watchdog session 2026-12-16 — Class 2 double-truncation, triage-skip raws, snapshot-count trap

Alert: `blog chain broken: triage_ok_but_wiki_ingest_failed`. Resolved as pure Class 2
(written-but-uncommitted) recovery — 0 structural fixes needed. Commit `2def24751` (58 files).

## 1. NEW sub-class: BOTH stages truncate, yet the work is already DONE

Normal Class 2 = ingest truncated before index/log registration. This run was different:

- `blog-ingest` (1bf4c6492c1e @10:00) finished ALL substantive work — 17 raws saved, 1 new
  concept, 8 enrichments, **index.md already updated** — then truncated before log append +
  commit/push. Its own `## Error` block even self-diagnosed ("Recommend re-running the commit
  step").
- `blog-wiki-ingest` (9a7d1e3c4b20 @10:46) then truncated too, while improvising around a
  pre-run `ok:false, failed to parse JSON response from blog-triage output`.

Consequence: the Class-2 "register untracked pages in index.md" step was **already satisfied** —
always `grep -c '<new-slug>' wiki/index.md` BEFORE registering, else you double-index.

## 2. Triaged-as-`skip` / `reference` raws stay untracked — this is EXPECTED, not an orphan

The triage report commit (`daa45b4d9`) commits only the archive JSON, not the skipped raws, and
the truncated ingest never committed them. Do NOT treat "untracked raw with no wiki page" as an
error: cross-check `triage_latest.json` decisions first.
- Both `take`s verified already applied → Class-2c APPLY NOT triggered. Beal-conjecture/OpenAI
  take had landed via an unrelated **hot-post** commit (`342e09c4c`), so it looked "unprocessed"
  against the blog pipeline alone. Always check whether another pipeline already consumed a take.
- Skipped raws (glean/hex/pinecone/elevenlabs vendor blogs, johndcook pure-math, pluralistic,
  shkspr) were retained for `dreaming` consolidation → commit as-is, don't delete.

## 3. TRAP: `wiki_snapshot.entities_count/concepts_count` are FILESYSTEM counts

Watchdog context reported entities 984 / concepts 1,909. Never reconcile `index.md` header counts
against these — nested subdir pages (27+ topic dirs) are legitimately indexed by `_index.md` hubs,
not as main-index lines. Recompute headers from index lines only
(`l.lstrip().startswith('- [[concepts/')`) per `watchdog-session-2026-11-08.md`.

## 4. Self-reburial recurred in the trivial way — fixer LAST still required

Plain `new_entry + content` prepend put the watchdog entry above `# Wiki Log` (header buried at
line 23). Ran `fix_log_header_burial.py` after the prepend → "header restored, 265 entries
preserved, 0 pipe corruption". Rule from 11-14/12-11 holds: run the fixer after your own prepend,
then assert `head -1 == '# Wiki Log'` before commit.

## 5. Verified-clean baseline (for future comparison)

index.md 3,720 lines, `validate_index.py` exit 0; pipe/line-number/triple-bracket = 0;
L2 `^|- [[` (entities+concepts) = 0; no-frontmatter scan across 5 namespaces = 0;
log.md `^### 2026-` orphans = 0; `# Wiki Log` = 1; tag audit 0. Pre-commit hooks passed WITHOUT
`--no-verify` (new page's 9 tags all in SCHEMA — check tags with a per-tag loop over SCHEMA before
committing a truncated run's new page). `git add -- wiki/` + `git diff --cached --name-only |
grep -v '^wiki/'` (must be empty) is the cheap scope-discipline gate; 8 dirty
`config/hermes/skills/**` files left untouched.

## 6. Deferred (unchanged NEEDS-HUMAN, do not act from watchdog)

Weekly graph report 2026-12-11 is 5 days stale: 9 missing hub pages (~110 refs), top-20 orphan
hub-linking, 2,540 stale blog-skeleton pages, generator `os.walk()`/`status: redirect` fix. All
belong to Friday `wiki-graph-analysis` / human. `active_crawl` error + `wiki_health` disabled +
`llm-wiki` name collision (11 jobs) = config-safety boundary, report only.

## 7. SKILL.md 100K limit: `skill_manage patch` is net-neutral-hostile

Adding a session-reference line to an already ~101K SKILL.md failed twice
(`content is 101,031/100,924 characters (limit: 100,000)`). Solution: use the ordinary `patch`
FILE-EDIT tool on the override path
(`config/hermes/skills/_overrides/wiki-watchdog-auto-fix/SKILL.md`) and **net-shrink in the same
edit** — replaced the obsolete `### 2026-09-27 session detail (embedded — reference file pending)`
block (1,910 chars; the reference file now exists, verified) with the new session pointer → 99,635
chars. Rule: at the cap, every addition must fund itself by deleting stale embedded content.
`skill_manage(action='patch', file_path=...)` works fine for `references/**`.
Also note `skill_manage` patch requires the `name` argument — omitting it fails with
`Skill '' not found`.
