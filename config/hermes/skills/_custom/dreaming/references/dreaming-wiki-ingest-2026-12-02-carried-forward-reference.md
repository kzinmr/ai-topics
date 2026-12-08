# dreaming-wiki-ingest — 2026-12-02: upstream committed triage+archive but never applied its own reference

## Situation

- Pre-run script: `{"ok": false, "error": "failed to parse JSON response from dreaming-group output", "output_path": "/opt/data/.hermes/cron/output/c4a9e8d2f671/2026-12-02_18-15-14.md"}`
- Output file: 5,600 lines. Analysis lives after `## Response` at **line 5563** (locate with `grep -n '^## Response\|^## Theme\|^### Cluster'` — offsets drift daily).
- Checkpoint `latest.json` → `p["payload"]`: `total_articles: 10` (all RSS, all dated 2026-11-29), `newsletter_articles: 0`, `recent_raw_articles: 234`, `existing_wiki_pages: 3511`.
- `triage_latest.json` (mtime 18:17, run `20261201T180015Z`): 10 decisions, **0 takes / 1 reference / 9 skips**.
- Upstream commit `a4c7658e2` at 18:18 = `triage_latest.json` + dated archive JSON + `archive_index.json` only. **No entity/concept page touched.**

## The failure mode: one reference dropped by TWO consecutive cycles

The single reference (`entities/andrew-nesbitt.md` ← Nesbitt "This Week in Package Management: 28 Nov 2026", raw `nesbitt.io--2026-11-28-this-week-in-package-management-html--d0529bfd.md`) was already marked `reference` by the **11-29** cycle and again by the **12-01** cycle. Neither applied it. The entity page's digest catalogue stopped at the Nov 21 instalment (L598-611); the Nov 28 raw had sat in `raw/articles/` for 3 days with zero wiki coverage.

This is systemic to the "upstream triages + archives + commits, then the render crashes" sequence: the upstream's commit boundary lands *after* archiving but *before* enrichment, and every later cycle sees a fresh-looking triage JSON that re-decides the same item as `reference` and again never applies it.

**Diagnostic that distinguishes "stale reference, safe to skip" from "orphaned reference, must apply":**

```bash
cd /opt/data/ai-topics
# 1. Was the candidate page EVER modified since the reference was first raised?
git log --since="2026-11-29" -- wiki/entities/andrew-nesbitt.md
# 2. Did the upstream commit touch any content page? (archive-only = not applied)
git show --stat <upstream-sha>
# 3. Is the article's SPECIFIC claim in the page body? (not the sources list)
grep -c "CVE-2026-129514\|Hex.pm" wiki/entities/andrew-nesbitt.md
# 4. Has any prior dreaming log entry claimed to apply this item?
grep -n "28 November 2026\|This Week in Package Management" wiki/log.md | head
```
Zero hits on 1/3 while the reference recurs in `triage_latest.json` → orphaned. Apply it.

**Do NOT read `archived: 0` as coverage.** `archive_triage.py dreaming --keep-reference` returned `{"ok": true, "message": "All items already archived (dedup)", "archived": 0}` — the upstream had already archived all 10 URLs at 18:18. Archive state and enrichment state are fully independent (SKILL Pitfall #23's absolute-saturation row). Only the page-body grep settles coverage.

## Adjacent-job duplicate check (Step 0)

Today's sibling jobs — trending-topics (5 concepts), active-crawl (3 topics), blog-wiki-ingest (3 takes / 4 refs), newsletter-wiki-ingest, health-fix, watchdog — touched none of the 10 checkpoint articles. Confirmed by grepping each topic name against `wiki/index.md` + the specific claim against the candidate page, NOT by trusting the upstream's own "already covered" table.

## Verification table (Deep Sleep gate output)

| Candidate | Status | Details |
|---|---|---|
| Nesbitt 28-Nov digest (Hex.pm pre-auth RCE) | ❌ Genuine gap | Entity digest catalogue frozen at Nov 21 (L598-611); Nov 28 raw unrepresented since 11-29; `concepts/package-management.md` is a 25-line `status: stub`; supply-chain pages had zero Hex.pm / CVE-2026-129514 / Packagist hits |
| AI Engineer talks (LLM Judge hallucination, Autocomplete for Actions) | ✅ Already covered | `concepts/evaluation/llm-as-judge.md` L244, `concepts/system-one-models.md` L104+L149, `entities/zoominfo.md`, `entities/workday.md` |
| Goedecke "Just pick the smarter model" | ✅ Already covered | `entities/seangoedecke-com.md` L312/L665/L672 + `concepts/ai-compute-pricing-paradox.md` |
| Non-AI ×5 + gilesthomas yak-shaving | ✅ Skip | score < 0.45 |

## Enrichment execution notes (single target → parent `patch`, no subagent)

Per SKILL Pitfall #12 step 4: ≤5 targets with full article body + full target page already in parent context → patch directly. Cost this run: 5 `patch` calls + verification greps, zero `delegate_task`.

Pitfalls hit / avoided on the 650-line entity page:

1. **`sources:` appears TWICE** — once as the inline frontmatter `sources: [...]` list, once as the trailing `## References` bullet list. A `patch` whose `old_string` was just the last References bullet (`- raw/articles/...280f8438.md\n`) hit the frontmatter-side occurrence and produced a merged `- a.md, b.md` line. Fix sequence: (a) for the **frontmatter**, anchor on the closing `]` plus the following `created: 2026-04-24` line to force the frontmatter block; (b) for the **References list**, anchor with two adjacent bullets for uniqueness. Then `sed -n '644,652p'` to confirm no merge. Same class as the documented "raw basename appears twice" Aug-2 pitfall, sharpened: the disambiguator is the *delimiter after* the basename (`]` → frontmatter, `\n- ` → References).
2. **Insert before a sibling `###` heading**, never after a content block: `old_string = '### "The Contributor Pledge" (Nov 30, 2026)'` (unique), `new_string = <new subsection> + blank line + <same heading>`. Preserves chronological series order and never touches a table separator (Pitfall #19 class).
3. **`updated:` bump is a bare scalar** — `updated: 2026-12-01` → `updated: 2026-12-02` is unique in the file, safe. Do NOT reuse a whole-file `re.sub(r"^updated: .*$", ...)` (documented log-prepend trap).
4. **Wikilink targets verified before commit** — `[[entities/contributor-pledge]]` and `[[concepts/ai-supply-chain-security]]` both `[ -f ]`-verified; `[[concepts/package-management]]` deliberately NOT linked as a primary (25-line stub — linking a stub as authority is graph debt). CJK scan (`grep -Pn '[\x{3040}-\x{30FF}\x{4E00}-\x{9FFF}\x{FF00}-\x{FFEF}]'`) returned zero matches; commit passed tag validation + language hook, no `--no-verify`.

## Log prepend

```bash
printf '\n' > /tmp/dreaming_log_full_20261202.md
cat /tmp/dreaming_log_entry_20261202_1835.md >> /tmp/dreaming_log_full_20261202.md
printf '\n' >> /tmp/dreaming_log_full_20261202.md
cd /opt/data/ai-topics && python3 config/hermes/skills/_custom/dreaming/scripts/repair_log_md_header.py wiki/log.md /tmp/dreaming_log_full_20261202.md
```
The repair script is the DEFAULT first log action (handles sibling header-burial transparently). Post-checks: `grep -c '^# Wiki Log'` == 1, `sed -n '1,6p'`, `git diff --stat wiki/log.md` = **+25/-1** (clean prepend; a large deletion count means over-collapse — see the NEVER-global-collapse pitfall).

## Staging & commit

```bash
git add wiki/entities/andrew-nesbitt.md wiki/log.md   # NOT git add wiki/
git commit -m 'dreaming: wiki-ingest 2026-12-02 — apply carried-forward <item> reference (Hex.pm pre-auth RCE); Takes=0 saturation'
git push   # skip pull --rebase; sibling tree is permanently dirty (documented 2026-08-26)
```
Commit `a02cc4c14`, 2 files +44/-3, both hooks green. Four untracked `wiki/raw/newsletters/*` files from sibling jobs deliberately left unstaged.

## Follow-up flagged for a proactive-crawl job (NOT for dreaming)

`concepts/package-management.md` remains a 25-line `status: stub` while 10+ weeks of Nesbitt digests accumulate in `entities/andrew-nesbitt.md`. Dreaming's promotion threshold (0.45–0.65 band = add-to-existing-page) will never mint that concept page; take-authoring (≥0.65) belongs to active-crawl / trending-topics. Record the decision in the log entry so a later index audit doesn't read the missing concept as a dreaming omission.

## Index-entry restraint (validated same run)

`wiki/index.md` already carried a summary line for `[[entities/andrew-nesbitt]]` describing the recurring "This Week in Package Management" catalogue pattern. Deliberately **no index change** for the new instalment: appending each weekly digest to the summary line balloons it with zero navigational signal. Add or extend an index entry only when the page itself is new, or a genuinely new *kind* of content lands. Document the no-change decision in the log entry so a later index audit doesn't read it as an omission.

## SKILL.md at the 100k cap — how to land a new dated variant

`dreaming/SKILL.md` sits at the 100,000-char limit; any net addition is rejected. The dated-variant cluster at the end of Pattern E (the `Group variant: ... Stub-raw: ... Enrich-execution: ... Quick all-skip: ... Ref-enrichment day: ...` run-on) is the intended extension point. To add a pointer: write the `references/` file FIRST, then in ONE patch simultaneously shorten an existing descriptor and append the new pointer (e.g. `Ref-enrichment day (churn-revert, index staleness, link-fix dup):` → `Ref-enrichment day:`). Aim for a net delta under ~35 chars. The full narrative always lives in the reference file, never in SKILL.md.
