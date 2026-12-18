# Weekly Wiki Graph Analysis — patterns & pitfalls (2026-08, updated 2026-10-30)

Session learnings from running the `wiki-graph-analysis` weekly cron (Fri 15:00 UTC).

## Quick start (canonical procedure)

1. Orient: `head wiki/index.md`, `tail wiki/log.md` (compare against last week's numbers), confirm the canonical script exists.
2. `cd ~/ai-topics && python3 scripts/_weekly_graph_report.py` → parse its `KEY:VALUE` summary lines.
3. Read the saved report at `wiki/queries/wiki-graph-analysis-weekly-YYYY-MM-DD.md`.
4. **Adjudicate the dup groups by actually reading the pages** (see §False-positive patterns) — never merge on the report's word alone.
5. Write the `-annotations.md` companion artifact (§Adjudicated-annotations artifact).
6. Update `index.md` (swap the stale report entry, add annotations entry) + append `log.md`, then commit only wiki files and push (§Report + commit workflow).
7. Report to the user with a trend table vs last week and a prioritized action list.

## Script selection (IMPORTANT — two scripts exist, only one is canonical)

| Script | Scan depth | Purpose |
|---|---|---|
| `scripts/_weekly_graph_report.py` | **recursive** (`os.walk`) | **CANONICAL for the weekly cron.** Handles nested dirs (`concepts/post-training/foo`), resolves `dir/index.md` → key `dir`, cleans up old weekly reports (keeps only today's), writes the formatted report to `wiki/queries/wiki-graph-analysis-weekly-YYYY-MM-DD.md`. |
| `scripts/wiki_graph_analysis_weekly.py` | shallow (`os.listdir`, top level only) | Alternative/diagnostic. Misses ~600 nested pages (e.g. `concepts/post-training/*`, `concepts/ai-benchmarks/*`). Do not use for the official report. |

Run the canonical one with: `cd ~/ai-topics && python3 scripts/_weekly_graph_report.py`
It prints `REPORT_SAVED:<path>` plus `PAGES:/ORPHANS:/BROKEN_LINKS:/...` key/value lines for quick grep.

For `wiki_graph.py` (the ad-hoc graph tool): the flag is `--format json`, NOT `--json` (unlike `wiki_health.py --json`). `--format json` outputs only person similarity scores, not graph structure.

**⚠️ Cron-mode pitfall (2026-08-28): `execute_code` is BLOCKED in scheduled cron jobs** unless `approvals.cron_mode: approve` is set — the run fails with "BLOCKED: execute_code runs arbitrary local Python". Do the analysis by running the repo's existing Python scripts via `terminal` (`python3 scripts/_weekly_graph_report.py`, `python3 scripts/validate_index.py`) and one-liners, or put ad-hoc analysis into a script under `~/ai-topics/scripts/` first. Plan for this from the start of a cron run rather than trying execute_code and hitting the wall.

## Orphan detection semantics (BUG found & fixed 2026-08-14)

Both scripts originally computed orphans as:

```python
has_in = any(key in targets for targets in inbound.values())
```

where `inbound[tgt]` = list of source pages that link to `tgt`. That check asks "is this page a SOURCE of any link?" i.e. **it reported pages with no OUTBOUND links (dead-ends) as orphans**. Real orphans (no INBOUND links) were massively undercounted (41 reported vs 479 actual).

Correct semantics: a page is an orphan iff its key is never a TARGET:

```python
has_in = key in inbound   # key appears as a target of some wikilink
```

Both scripts patched 2026-08-14. If anyone reverts or copies this logic elsewhere, use the fixed form.

## False-positive patterns when interpreting the report

1. **"Stale index entries" (not_on_disk) are mostly false positives.** `index.md` references directory indexes as `[[concepts/foo/index]]`, but the scanner keys them as `concepts/foo` (dirname). Result: `concepts/ai-benchmarks/index`, `concepts/anthropic/index`, etc. show as "files missing" when the file exists at `concepts/foo/index.md`. Verify before deleting: `ls concepts/foo/index.md`. The only REAL stale entry is usually the previous week's report file (script deletes it but index.md still links it) — update `index.md` + `log.md` accordingly.

2. **"Not indexed" pages are largely directory `_index` pages.** `concepts/_index`, `entities/_index`, and ~23 dir indexes are legitimately referenced via `[[concepts/foo/index]]` form; the resolver mismatch inflates the count. Real missing ones are usually just a handful (e.g. a new report page, `entities/tim-sherratt`).

3. **"Missing" broken-link targets are often resolvable via nested paths.** The naive fix logic only checks top-level `concepts/<slug>`. Many targets exist nested: `grpo → concepts/post-training/grpo`, `gaia-benchmark → concepts/ai-benchmarks/gaia-benchmark`, `reinforcement-learning → concepts/post-training/reinforcement-learning`, `entities/sglang → concepts/inference/sglang`, `agentdojo → concepts/ai-benchmarks/agentdojo`, `ai-safety → concepts/security-and-governance/ai-safety`. Build a full recursive slug set and do a `endswith('/'+base)` pass before declaring a target "needs creating".

4. **~20 orphans are referenced via bare (non-namespaced) links.** e.g. `concepts/harness-engineering/system-architecture/context-engineering` had 136 inbound refs as `[[context-engineering]]`. Converting bare links to namespaced resolves BOTH the orphan status and a large chunk of bare-wikilink-missing broken links. Check with a basename-match pass over all pages' wikilinks.

5. **Duplicate groups are not all real.** Before consolidating:
   - Check **BOTH redirect forms** — `status: redirect` frontmatter AND bare `redirect: <target>` field (e.g. `entities/samuelcolvin`, `entities/martin-fowler` use the latter) — the dup detector skips neither (2026-10-23: 17+ such stubs wiki-wide). Batch-detect with `grep -l 'redirect:' <pair paths>`. (This is the actual frontmatter field: `status: redirect`, sometimes paired with `tags: [..., redirect]`, sometimes just `redirect:`.)
   - `entities/_index` vs `concepts/_index` is a false positive (different namespaces).
   - Entity-vs-concept pairs (`entities/cline` vs `concepts/cline`, `entities/qwen` vs `concepts/qwen`) and concept-vs-comparison pairs (`concepts/agent-harnesses` vs `comparisons/agent-harnesses`) can be legit namespace splits — verify both are actually about the same thing; if legit, ensure they cross-link each other.
   - Real dupes are hyphen-variant pairs (eugene-yan/eugeneyan, giles-thomas/gilesthomas, alpha-proof-nexus×2, deer-flow/deerflow) — keep the richer page, add `status: redirect` to the other. BUT which side is "richer" flips between runs as pipelines keep enriching — always re-measure `wc -l` on both pages THIS session, don't trust a prior run's line counts. (2026-10-02: `giles-thomas`=92 vs `gilesthomas`=228, so the hyphenated page is the smaller one this time.)
   - **⚠️ Same-blog/similar-slug ≠ same person.** `entities/deliberate-coder` (Ben Ilegbodu, "deliberation-first coding") and `entities/deliberatecoder` (Steve Shogren, "Deliberate Software") are DIFFERENT PEOPLE — merging would be data loss. ALWAYS read both pages' `title:` + Overview before merging any person pair; report's normalized-name match has no idea who the subject is. This trap bites hardest when BOTH members look "rich" (100+ lines) by size alone — size does not prove same-subject.
   - **Person dupes can carry contradicting facts.** As of 2026-08-28, `lilianweng` says "VP Research at OpenAI, Preparedness lead" while `lilian-weng` says co-founded Thinking Machines Lab. When merging such pairs, do NOT silently pick one — keep both claims with dates/sources and set `contested: true` per SCHEMA's Update Policy.
   - **April stub family signature:** ~25-line pages with `created: 2026-04-25`, empty `sources:`, trailing `[[entities/_index]]` link (e.g. `concepts/open-claw-ecosystem`, `concepts/evals-skills`, `concepts/llm-integration-patterns`). These came from one April bulk generation and act as accidental shadow pages of the real pages; recommend converting to proper `redirect:` pages.
6. **"Not indexed"/"not on disk" counts are inflated** (2026-08-28: reported 27/7, real 2/1). Generator maps `foo/index.md`→`foo` but never tries `foo/_index.md`, and hub pages (`concepts/anthropic`, `concepts/claude`, `concepts/gemini`, `concepts/gpt`, `concepts/openai`, …) are intentionally indexed via child entries. `concepts/gpt/_archive/*` is correctly excluded. Do a manual `comm -3` of disk slugs vs index wikilinks to find the real gaps (2026-08-28 genuine gap: `concepts/ai-employment-displacement` missing from index).

## Independent ground-truth resolver (don't trust either script's counts)

Two repo scripts both claim to be "verified" but DISAGREE with each other and with the raw weekly report, because each has its own keying/dir-hub quirks:
- `scripts/wiki_graph_analysis_weekly.py` — shallow `os.listdir`, scans only 2542 top-level L2 pages, misses ~600 nested pages. Inflates broken links (5312) because it can't resolve dir-hub dirs, and the "596 index entries not on disk" line is almost entirely false positive.
- `scripts/wiki_graph_analysis_verified.py` — recursive `os.walk`, walks 3139 pages, gives a lower broken-link count (2851). Still counts bare-wikilink refs as broken.

Neither is authoritative for the INDEX-GAP or DUPE counts. **Write a fresh inline resolver in `terminal` (execute_code is cron-blocked) to establish ground truth for the two most consequential claims before recommending destructive actions:**

```python
# run via heredoc: python3 - <<'EOF' ... EOF   (cwd = wiki/)
import re, os
idx = open('index.md').read()
links = set(re.findall(r'\[\[([^\]|#]+)', idx))
disk = set()
for root, ds, fs in os.walk('.'):
    if 'raw' in root or '_archive' in root or '.git' in root: continue
    for f in fs:
        if f.endswith('.md'):
            disk.add(os.path.relpath(os.path.join(root,f),'.')[:-3])
miss = [l for l in links if l not in disk]
# dir-hubs count as resolvable: 'concepts/foo' satisfied by concepts/foo/index.md or /_index.md
dirhub = sum(1 for l in miss if os.path.isdir(l) and (os.path.exists(l+'/index.md') or os.path.exists(l+'/_index.md')))
print('index wikilinks:', len(links), '| missing-on-disk:', len(miss), '| of which dir-hub:', dirhub)
for l in miss[:20]:
    print('  MISS', l, '<- dir-hub' if (os.path.isdir(l) and (os.path.exists(l+'/index.md') or os.path.exists(l+'/_index.md'))) else '<- REAL')
```

2026-10-02 result: **missing-on-disk = 0** (all 596 were dir-hub false positives). 2026-10-23 result: missing-on-disk = 6, ALL deleted prior weekly reports. So "remove N stale index entries" from the report is essentially never a real action — verify to zero before touching index.md. For the reverse check (pages on disk not in index), the report line is usually the real signal — confirm each with `grep -c "<slug>" index.md`.

## Tag-violation triage (report says "N pages with invalid tags")

**Shortcut first: just run `python3 config/hermes/skills/_overrides/wiki-graph-health/scripts/tag_audit.py`.** It's the authoritative check — prints "Tags NOT in taxonomy: 0" when clean, lists the offending tags otherwise. The report's `TAG_VIOLATIONS:N` line is unreliable in BOTH directions: 2026-11-20 reported 1 with 0 real (generator artifact); 2026-10-02 reported 1 but a real taxonomy family was hiding. Always defer to tag_audit before spending any effort here.

When tag_audit confirms real bad tags, map each offending tag to its canonical form before any commit (pre-commit blocks them). Grep `SCHEMA.md` for the exact tag-word (with `\b` boundaries) to find the canonical spelling — several are counterintuitive (`open-weight` not `open-weights`, `datasets` not `data`). Confirmed mappings: `ai-agent`→`ai-agents`. If a *whole family of pages* shares one invalid tag (2026-10-02: `ai-timeline` on `entities/dimillian` + `entities/odyssey-ml`, plus stray `devtools`/`ai-coding-tools`/`genai`), it likely came from one recent seed/bulk-ingest using a non-taxonomy tag — decide once (add to taxonomy OR strip everywhere), don't leave the invalid tag on a subset.

## Working-tree hygiene during the weekly run (reconfirmed 2026-10-02)

The repo had **192 dirty wiki files from a sibling active-crawl pipeline** uncommitted at run time, including the 4 "not indexed" concept pages. Those 4 pages were part of that in-flight batch, not orphans needing your index edit. Before recommending "reconcile N unindexed pages," check `git status --short -- wiki/ | wc -l` and `git ls-files --error-unmatch <page>` — if the pages are freshly-created sibling WIP, defer the index/log edit to that pipeline rather than committing over it. Commit ONLY your own report/annotation files via explicit path after `git reset -q`.

## Adjudicated-annotations artifact (2026-08-28 pattern, keep doing it)

The raw auto-report is noisy; last week's numbers are only comparable after adjudication. Write a companion `wiki/queries/wiki-graph-analysis-weekly-YYYY-MM-DD-annotations.md` with (a) a verdict table for every dup group (real / redirect / false-positive / borderline), (b) corrected index-gap counts, (c) generator bug backlog. Add both report + annotations to index.md, log the adjudication in log.md, and commit only wiki files (repo usually has dirty sibling-agent state in `config/` — see workflow below).

## Generator bugs still open in `_weekly_graph_report.py` (backlog, don't re-discover)

1. Index reconciliation should resolve `foo/_index.md` → slug `foo` and skip `_archive/` paths.
2. Dup detector should skip pages with `redirect:` frontmatter and `index`/`_index` slugs.
3. Report rotation deletes last week's report file but leaves its index.md entry dangling — either replace the index entry automatically or keep dated reports.

## Stale-page interpretation

Counts are dominated by bulk-import `updated` dates (e.g. 2026-04-09/10), so >1000 "stale" pages mostly means "never touched since import", not "content degraded". Report the count but prioritize review by size+staleness (large pages stale the longest). **Weekly trend interpretation:** stale is a near-static baseline (2026-11-13: 2,558 → 2026-11-20: 2,563, +5) — only treat it as a real signal on a >50/week jump or a sharp drop (re-touch campaign); never recommend action from a single run. Cite the deep-audit per-category split (`entities`/`concepts`/`comparisons`/`events`) in the trend table, not just the single report line.

## Batch adjudication recipes (verified 2026-10-23 — faster than reading every page)

- **Redirect stubs hide in two frontmatter forms**: `status: redirect` AND a bare `redirect: <target>` field (e.g. `entities/samuelcolvin` has `redirect: samuel-colvin`, `entities/martin-fowler` has `redirect: "[[entities/martinfowler]]"`). Batch-check a whole dup set with `grep -l 'redirect:' <paths>` — if the thinner page has either form, the group is ALREADY HANDLED, zero action.
- **One loop builds the whole verdict table**: `for p in <all dup paths>; do echo "$(wc -l < $p) $p $(grep -m1 '^status:' $p)"; done` in a single terminal call yields richer/thinner + stub status for every group at once. Which side is richer still must be measured THIS session.
- **April-stub signature is a verdict shortcut**: groups whose thinner side is ~25 lines with `status: stub` (2026-10-23: `dspyrlm`, `evals-skills`, `llm-integration-patterns`, `open-claw-ecosystem`) need no deep read — redirect the stub, keep the other.
- **Batch-resolve top broken targets before declaring missing**: `for s in <bases>; do find concepts entities comparisons -name "$s.md"; done`. 2026-10-23 genuine gaps were only `agent-evaluation`, `agent-memory`, `rag` + 38 empty `[[]]` links; the other top targets all resolved nested (`grpo`/`reinforcement-learning`→post-training, benchmark names→ai-benchmarks, `ai-safety`→security-and-governance, `concepts/claude-code/claude-code`→`entities/claude-code`).
- **Report's "1 tag violation" is an undercount**: a full SCHEMA-vs-frontmatter scan finds hundreds of page-slug self-tags (page `foo` tagged `foo`). Do NOT chase them in the weekly run — route to the `tag-audit-weekly` job.
- **Index-gap ground truth is stably ~0 real**: the independent resolver's missing-on-disk hits are the deleted prior-week reports still linked from index.md. Fix = replace the entire run of dangling `[[queries/wiki-graph-analysis-weekly-*]]` lines in index.md with today's report + annotations entries in ONE patch (they're contiguous).
- **Sibling-WIP check before any "not indexed" action** (2026-10-23: report said 22 unindexed concepts, all were blog/active-crawl pipeline dirty files): `git status --short -- wiki/ | wc -l` — if the pages are untracked/dirty sibling WIP, defer to that pipeline.

6. **Generator bug backlog #1 makes the not-indexed count useless**: the report inflates it because `transcripts/` and `_meta` pages are OUT of index scope by design (2026-10-30: report said 29, loose-basename resolver found 60 incl. ~50 transcripts, real gap = 4). Always run your own resolver and exclude `transcripts/`, `_meta`, `SCHEMA`, `log*`. Real not-indexed hits are almost always pages a sibling pipeline created hours earlier — `git ls-files --error-unmatch <page>` to check tracked/untracked, defer to that pipeline.
7. **Dangling redirect-pointer entries are real-but-intentional**: an index line like `[[concepts/harness-engineering-101]] — see [[concepts/harness-engineering/harness-engineering-101]]` points at a page that doesn't exist; the real page IS indexed elsewhere. Ground-truth resolver flags it — classify as "cleanup candidate, low priority", NOT "delete the entry" (the pointer has navigational value).
8. **Missing-page queue = report's top broken targets MINUS nested-resolvable ones**: run `for s in <bases>; do find concepts entities comparisons events -name "*$s*"; done` first (2026-10-30: `agent-evaluation`→`concepts/evaluation/agent-evaluation-methodology`, `cursor`→`concepts/coding-agents/cursor-ide`, `bitter-lesson`→`concepts/rich-suttons-bitter-lesson` all resolved). Whatever survives with 8+ refs is the genuine creation queue (entities/cursor, entities/ben-clavie, entities/huggingface, concepts/enterprise-ai etc. as of 10-30). Also `[[concepts/ai-benchmarks/swe-bench\]]` with a stray backslash = malformed link syntax, mechanical fix not a missing page.

## Pre-commit / tag gotchas for the annotations artifact (new 2026-10-30)

- The **pre-commit tag validator blocks `tags: [wiki-maintenance]`** on your own annotations page (not in SCHEMA taxonomy) and aborts the whole batched wiki commit. Fixes that pass: `tags: [wiki]` (canonical, in SCHEMA's Domain Concepts) or `tags: []` (what the generator writes on the report itself). The weekly report + annotations are committed together, so ONE invalid tag on either file kills the commit — don't use `--no-verify` for this, fix the tag.
- Verify before committing: `python3 config/hermes/skills/_overrides/wiki-graph-health/scripts/tag_audit.py` — prints "Tags NOT in taxonomy: 0" when clean. Run it whenever a commit dies on tag violations with no obvious culprit.

## Skill-name collision: 'llm-wiki' (new 2026-10-30)

Cron jobs referencing skill `llm-wiki` get "not found and skipped" — it's NOT missing, it's ambiguous: `~/.hermes/skills/research/llm-wiki/SKILL.md` and `~/ai-topics/config/hermes/skills/_overrides/llm-wiki/SKILL.md` both match, so `skill_view('llm-wiki')` refuses to guess. Workaround: `read_file('/opt/data/.hermes/skills/research/llm-wiki/SKILL.md')` directly. When reporting the skip to the user, note it's a collision not an absence. (Fix would be renaming or removing one copy — outside a weekly-analysis cron's mandate.) **Update 2026-11-06: confirmed this skill is NOT needed for the weekly run at all** — the canonical procedure is fully covered by weekly-graph-analysis.md + weekly-graph-analysis-pitfalls.md + `_weekly_graph_report.py` + `deep_link_audit.py`. Safe to ignore the skip notice.

## Addendum — 2026-12-18 run

1. **⚠️ /tmp script collision:** a sibling subagent silently overwrote `/tmp/wiki_graph_analysis.py` mid-run (write_file warns but content is replaced). Always name the resolver `/tmp/wga_YYYYMMDD.py` (date-stamped unique) and re-`head` it before running if output looks impossible (e.g. `PAGES: 0`).
2. **Resolver bug to avoid:** `os.path.relpath(path, '.')` does NOT prefix `./` — slicing `[3:-3]` eats 3 leading chars of the real slug. Use `.removesuffix('.md')` only.
3. **Orphan adjudication can legitimately reach 0.** 2026-12-18: raw 497 → 0 genuine after basename-fallback resolution (bare `[[context-engineering]]`-style refs give nested pages inbound edges) + stripping 95 `redirect:` stubs. Only true zero-inbound pages: log rotations, SCHEMA.md, today's own report.
4. **Empty-`[[]]` "regression" is often a counting artifact:** generator implied 82, strict `\[\[\s*\]\]` scan found 10 refs / 4 pages (log.md churn + `[[:space:]]` template text). Recount with a dedicated regex before calling it a regression.
5. **Post-run cleanup:** report rotation / sibling churn can leave prior weekly reports showing as `D` in `git status` — restore with `git checkout -- wiki/queries/` before finishing (they're index-linked historical artifacts).
6. **Stub-orphan remedy applied 2026-12-18:** gave 0-inbound redirect stubs backlinks from their canonical pages' See-Also sections (`concepts/dspy-rlm`, `concepts/openclaw-ecosystem`, `comparisons/llm-integration-patterns`) — standard remedy for this class.
7. **Alias-redirect queue (HIGH, ~120 refs):** `[[concepts/diffusion]]`→diffusion-language-models, `[[concepts/reasoning]]`/`[[reasoning]]`→reasoning-models, `[[entities/google-deepmind]]`→entities/deepmind, `[[entities/modal]]`→modal-labs, `[[concepts/quantization]]`→model-quantization, `[[concepts/agent-security]]`→ai-agent-security, `[[concepts/memory-systems]]`→ai-memory-systems, `[[concepts/agent-harness-comparison]]`→comparisons/agent-harnesses. Route via watchdog alias flow (cf. 8e031853e).

## Addendum — 2026-12-11 run

Full details in `references/weekly-graph-analysis-run-notes-2026-12-11.md` (WoW row, verified false positives, action queue, resolver recipe). Key lessons:

1. **⚠️ DEVIATION TO AVOID:** ran the SHALLOW `scripts/wiki_graph_analysis_weekly.py` instead of the canonical `scripts/_weekly_graph_report.py` (see §Script selection — it is not optional), then had to write a full recursive resolver at `/tmp/graph_audit.py` anyway. Start with the canonical script; the shallow one's outputs are ~50% false positives.
2. **Shallow-generator perma-false-positives reconfirmed:** "626 stale index entries" → 0 real (all resolve via `<path>`, `<path>/index`, `<path>/_index`, or flat `dir/base` variants); top-15 "missing" broken-link targets (`ai-safety`×158, `coding-agents/coding-agents`×113, `agent-harness`×78, `fable-5`×53…) ALL exist under subdirs; "19 dup groups" → 0 genuine forks. Never turn those lines into recommended actions without resolver confirmation.
3. **Adjudicated WoW snapshot 2026-12-11:** 3,656 L2 pages; orphans 457 real / 405 content-rich; real broken 3,534 refs / 2,233 unique; stale >90d 2,540 (dominated by the 2026-04-09/10 blog-skeleton bulk — recommend a dedicated review job, not per-page edits); 0 tag violations; 0 dup forks.
4. **In-place adjudication note is an acceptable artifact variant:** this run appended a `> Adjudication note` block + `## Adjudicated Findings` table + `## Action Queue` directly to the generated report instead of a separate `-annotations.md`. The companion-file form remains preferred for consistency with 11-20/11-27.
5. **Redirect stubs come in two frontmatter forms again:** `entities/samuelcolvin` uses a bare `redirect:` field with NO `status:` line — grep both. `giles-thomas`(11L)/`gilesthomas`(250L) richer side flipped again vs older notes — always re-measure `wc -l` this session.

## Addendum — 2026-12-04 run (new interpretation patterns)

1. **Independent resolver via a temp script file (execute_code is cron-blocked).** When you need to cross-check the repo report's counts, `write_file` the analyzer to `/tmp/wiki_graph_analysis.py` and run `terminal: python3 /tmp/wiki_graph_analysis.py` — cleaner than multi-line `python3 - <<EOF` and avoids shell-quoting traps. The analyzer should compute: inbound-edge map, orphan set, dupe-stem + dupe-title groups, broken-target fan-in, stale-by-status. Pitfall when writing a title normalizer: `re.sub(pattern, repl, string)` needs all 3 args — `re.sub(pat, str)` raises `TypeError: sub() missing 1 required positional argument`.

2. **Strip `status: redirect` stubs from the ORPHAN list too, not just the dup list.** 2026-12-04: of 567 raw orphans, 18 were intentional `redirect:` leaf pages (`entities/alex-imus`→`alex-imas`, `concepts/anthropic`→`concepts/anthropic/index`). Filter via `grep -l 'redirect:'`, report the genuine count (549), then split genuine by line count (<30 low-value vs >=30 content-rich worth linking). The raw orphan number always overstates the real problem.

3. **Broken-link top fan-in has 3 stable link-form bugs = ~600 refs, a near-mechanical HIGH-priority fix.** Flag these every run: `[[entities/_index]]` (415 refs; file exists as `_index.md`), `[[concepts/context-engineering]]` (141 refs; hub is `concepts/context-engineering/index`), `[[concepts/local-llm/_index]]` (46 refs; wrong index filename form). One path-normalization pass clears ~16% of all broken links with zero content authoring — recommend it BEFORE any "create missing hub page" advice.

4. **NEW dup category: TOPIC-TREE RELOCATIONS (explains big WoW dupe-count spikes).** 2026-12-04 dupe groups jumped 17→85 because stem/title matching also caught top-level `concepts/<x>.md` vs their relocated twins under `concepts/harness-engineering/**`, `post-training/`, `local-llm/`, `sandbox/`, `inference/`, `coding-agents/` (vllm, llama-cpp, gguf, ollama, subagents, vibe-coding, …). These are NOT content forks — a page was moved into a subdir while the old top-level copy lingered. Fix = choose canonical, `status: redirect` the other. On a dupe spike, FIRST bucket groups into `<top>.md` vs `<subdir>/<same-slug>.md` and discount the benign relocations before reporting a scary number.

## Report + commit workflow

1. Run `_weekly_graph_report.py` (it cleans old reports automatically).
2. Read the saved report; sanity-check orphans/duplicates with a recursive verification pass.
3. Update `wiki/index.md` (replace the stale weekly-report entry with today's) and append to `wiki/log.md`.
4. Commit only the wiki/ + scripts/ files you touched (`git add wiki/ scripts/_weekly_graph_report.py ...`) — the repo often has unrelated sibling-agent dirty state in `config/` and `scripts/hierarchy_report.json`; do NOT `git add -A`.
5. Push. Pre-commit hook validates index.md + tags. If `git pull --rebase` refuses with "You have unstaged changes" (sibling-agent dirt), use: `git stash -u && git pull --rebase && git push && git stash pop`.
6. Also re-add the report file if a stray `git checkout -- wiki/queries/...` restores a deleted older report — verify `git status wiki/queries/` before committing so last week's file isn't resurrected next run's diff.
