# Trending-batch clean run — 2026-12-03 (weekday noon, ~30 calls, 1 commit 11 files, hooks green first try)

Baseline: `6780fd2e8` "wiki: trending-topics 2026-12-03 — NSA PQC advisory + Astra covert-underperformance pages, Ergo/lattice/Amodei enrichments, daily scan report". Both pre-commit hooks (index validator + tag validator + JP check) passed on the FIRST `git commit -m`, no `--no-verify`, one commit, pushed clean, index header parity exact at the post-commit check.

## 1. The sibling-exclusion grep on log.md — a NEW-page discovery signal (not just a dedup signal)

The documented pattern is "read the sibling's log.md entry to see what it already covered / pruned." This run surfaced the inverse: active-crawl's 11:45 entry said it **EXCLUDED** two topics — "the NSA/post-quantum cluster and the Dwarkesh internal-external-gap essay (both captured same-day by blog-wiki-ingest at 10:00/10:45 UTC)." Checking which of those actually had wiki pages showed:
- Dwarkesh essay → already enriched (blog-ingest, `concepts/recursive-self-improvement`) — done
- **NSA/post-quantum cluster → NO page anywhere** (`find concepts -iname "*quantum*"` returned only iqm-quantum-computers + the crypto cluster pages; no NSA advisory page).

Rule: a sibling's "excluded, captured by sibling X" list is a **hand-off list, not a covered list** — verify each named topic with a `find` sweep; the one(s) with no page are deliberately-left-for-you NEW pages. This is how the run's lead story (2360p NSA advisory, the day's #1) was correctly identified as genuinely uningested despite every pipeline having touched PQC-adjacent content that morning.

Corollary for the coverage table: `grep -il "<topic>" concepts/<subdir>/*.md` (per the 11-10 pitfall) plus a `find -iname` sweep per primary — a topic can have raw saved, hot-post mention, index.md line-bumps, and sibling enrichment, yet still have no decision-grade page. Decide APPEND vs NEW per existing page, not per topic.

## 2. openai.com THIN-render class — 200 + plausible length but nav chrome (new sub-class of the fetch gate)

`openai.com/index/joint-statement-post-quantum-cryptography/` fetched HTTP 200, ~2500 chars stripped, reported OK by a length-only guard — but it was nav menu + ONE paragraph of statement + "Keep reading" footer. openai.com is fetchable (per the 12-01 note) yet announcement pages can still thin-render. Detection: judge by CONTENT MARKERS not length — assert the article's expected opening phrase is present (e.g. find "We strongly support the guidance") and treat a miss as FAIL. Recovery that worked: the joint statement body was short and quotable from the fetch itself; for the fuller Astra safety report, openai.com/safety-alignment/* DID return full body (~4k chars of substance) on direct fetch. Also recovered context from the HN item tree as always. Do NOT save the chrome-only slice as a raw article.

## 3. JP report: simplified-Han leak caught by the documented eyeball gate

The 11-17 Han-grep gate (`re.findall(r'[\u4e00-\u9fff]{2,}', report)` eyeball) paid off again: a simplified-Han form (理论 for 理論) leaked into JP prose. Caught in-script before delivery; fixed by a `python3 -c` replace on the SOURCE write_report.py and re-run (per the 11-16/11-17 rule: fix the source script, not just the output). The Hangul grep + bracket-balance count + simplified-substring assert all ran in the same write_report.py — keep all four gates in the script, they take zero extra calls.

## 4. Tag pre-validation that produced the first-try-green commit

Five planned subject tags whole-word FAILED and were swapped BEFORE writing (all mapped to same-topic sibling frontmatter, zero mints): `security-policy`→`policy`+`cybersecurity`, `nsa`→DROP (not a tag; "NSA" lives in the title/body only), `gpt-6-astra`→`model`+`openai` (sibling `entities/openai-astra` uses `model, openai, ai-safety, preparedness-framework, cybersecurity, safety`), `model-evaluation`→`evaluation` (ResearchArena sibling uses `evaluation`), plus the known-minted `covert-underperformance`/`sandbagging` verified `grep -cw`=1 first. Note `model-evaluation` substring-greps several SCHEMA tokens — compound false-pass class again; whole-word + `grep -o` stem sweep is the only safe pair. Also: sibling tag sets worth reusing verbatim — agentic-misalignment = `agent-safety, anthropic, ai-agents, security, lab, alignment`; ai-cryptographic-vulnerability-discovery = `security, formal-verification, vulnerability, model, coding-agent`.

## 5. Misc confirmations (positive validation, no action needed)

- 18-target batched fetch_sources: 14 OK / 1 THIN (openai PQC, class #2) / 3 FAIL (nsa.gov 403 → HN tree reconstruction; careersatdoordash 403 → title-only, parked in the report's "next-ingest candidate" table; ut-infraai.github.io 404 but the HN item was alive AND already ingested by active-crawl — a 404 URL whose HN item a sibling already covered = skip, don't re-mine).
- 10/10 comment-mine with read(3_000_000); author-attributed quotes flowed into pages' HN-discussion sections.
- Log prepend: the entry guard (`'<your distinctive subject>' not in log`) correctly SKIPPED on a no-op re-run — busy-day guard works when the guard string is distinctive to YOUR entry, not just `## [date] trending-topics`.
- /tmp sibling-write warnings ("modified by sibling subagent ... you never read") on write_file of fresh-named scripts (sweep.py, gather.py, batch_update.py) were benign — full overwrite intended; ignore them.
- The backgrounded `hn_algolia_supplement.py --days 2` ended up unnecessary — the combined points-sweep + 13-keyword sweep in ONE ~120s foreground script sufficed on a weekday (fits under the 60s-per-... note only because the terminal timeout was raised; a single script with sleep(0.3) between keywords returned everything). Kill leftover bg jobs at the end.
- Pre-staged file hygiene: ~20 `M`/`D` files from sibling jobs in `config/hermes/skills/` stayed unstaged; scoped `git add` of exactly the 12 owned files kept them out (pitfall #20 re-confirmed).
- Index counters: batch script bumped Concepts 2438→2440 for its 2 inserts; the post-final-commit parity check (grep -c both headers vs `^- [[concepts/` / `^- [[entities/` counts) found EXACT parity (2440/2440, 988/988) — reconciliation was a no-op; keep the check anyway, it costs one call.

## 6. SKILL.md 100k ceiling — patch tool fails on the whole file

A small reference-pointer patch to SKILL.md failed with "content is 100,647 characters (limit: 100,000)" — the patch action re-validates the FULL resulting file, so at the ceiling you cannot even ADD a line. Options: (a) keep learnings in references/ only and defer the SKILL.md pointer line until a later run trims the body (the reference-list is append-mostly; retire oldest reference pointers into the reference files themselves when space is needed); (b) if a SKILL.md edit is unavoidable, pair it — remove an equal-sized redundant paragraph in the same patch (prefer replacing the longest duplicated pitfall restatements, e.g. the page-name-not-a-tag family appears in both the Key Pitfalls bullet and the 11-12 section).
