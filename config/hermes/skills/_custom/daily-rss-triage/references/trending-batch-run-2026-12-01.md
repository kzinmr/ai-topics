# Trending batch run — 2026-12-01 (weekday-noon clean run)

Weekday-noon trending-topics run, 12:00 UTC. ~62 tool calls, 1 commit (18 files, +987 lines), BOTH pre-commit hooks green FIRST try, index counts reconciled without a follow-up commit. 13/15 primary fetches OK, 15/15 HN comment trees. Three new concepts (weights-as-code, crowdgpt, we-must-pace-the-frontier-part-2) + 4 appends + 7 raws + 4 SCHEMA mints.

## New classes this run

### 1. openai.com/index/* and openai.com/safety-alignment/* are NOW urllib-fetchable (2026-12-01)
The skill has long documented `openai.com/index/*` as a 403 gate class (fall back to HN tree / GitHub README). **This changed 2026-12-01**: both `openai.com/index/people-must-remain-in-control-of-the-future/` (5636 chars) and `openai.com/safety-alignment/misalignment-reports/covert-underperformance-on-safety-research-tasks/` (20230 chars) fetched OK first pass with the Chrome-UA + gzip-sniff + strip_html fetcher. Treat the openai.com 403 as a CONDITIONAL failure — always try the direct fetch first, fall back to the Algolia comment tree only on an actual 403/401. reuters.com (401), reddit.com (403), and the Cloudflare/beehiiv classes are UNCHANGED.

### 2. `frontier-labs` is a grep-false-pass tag (extend the compound-tag / page-name-not-equal-tag family)
Planned tag `frontier-labs` on the Amodei Pace-Part-2 concept page returned `grep -cw frontier-labs SCHEMA.md` == **0** (FAIL), even though substring grep hits `frontier-model`/`frontier-company`-style tokens. Also `ai-policy` wc=0 — the pacing-framework sibling (`concepts/ai-pacing-framework.md`) uses bare **`policy`** (+ `governance`, `regulation`, `ai-governance`, `coordination`, `rsi`), NOT `ai-policy`. Cheapest recovery: DROP `frontier-labs` (redundant — `anthropic`/`openai` org tags already carried), and swap `ai-policy` to `policy`. Rule reconfirmed: for ANY planned subject tag, `grep -cw` whole-word, and on a fire map to what the same-topic sibling frontmatter actually uses rather than minting.

### 3. JP-report Simplified-Chinese leak class — `竞品` defeats BOTH the Hangul grep AND the eyeball Han gate
The documented pre-delivery gate `grep -P '[\x{AC00}-\x{D7AF}]'` (Hangul) returns 0 on Simplified-Chinese leaks. The `[\u4e00-\u9fff]{2,}` EYEBALL Han gate is also weak: `竞品` (simplified, U+7ADE U+54C1) blends visually with the 100+ legit JP kanji compounds in a long report and was missed on first write. The reliable detection is a **targeted Simplified-set grep** run inside the report-writing script before it writes the file:
```python
simpl = ['竞品','软件','银行','审查','哪个']   # unambiguously-simplified forms only
hits = [w for w in simpl if w in report]
assert not hits, f"simplified-Chinese leak: {hits}"
```
(Do NOT blanket-grep common chars like 训练/数据 — those are also valid JP kanji; the assert above is only safe for unambiguously-simplified forms like 竞品/软件/银行/审查/哪个. Fix by editing the SOURCE `write_report.py` via `patch` and re-running, not just the output file.) 竞品 -> 競合 (JP 合 is U+5408, not simplified 品 U+54C1).

### 4. Index count reconciliation is a NO-OP when post-commit parity holds
After the final commit, re-check `grep -c '^- \[\[concepts/'` and `grep -c '^- \[\[entities/'` vs the `## Concepts (N pages)` / `## Entities (N pages)` headers. This run they already matched (2427/2427, 985/985) — sibling-job inserts had already been committed at HEAD, so the reconciliation commit was correctly skipped. Only emit the follow-up header-fix commit when the two counts actually diverge (the sibling-race class in pitfall "Index count reconciliation must run AFTER the final commit").

## Positive confirmations (no action)
- 24h points-only sweep (`search?tags=story&numericFilters=created_at_i%3E{ts},points%3E100&hitsPerPage=50`, cutoff=yesterday 12:00 UTC) is high-yield on WEEKDAYS too — caught Nvdriver 898p, CrowdGPT 491p, weights-as-code 514p, geohot 247p, Cloudflare Clairic 191p that the keyword block alone under-surfaced.
- The points sweep caught the dominant multi-story topic (Anthropic lattice crypto: 692/643/550/279p) which the front_page block had decayed out of.
- Combined fetch_sources + mine_comments two-script pattern held: 13/15 fetch (only doordash 403 + lemire 520), 15/15 comment trees, no batch abort on individual failures.
- SCHEMA mint (4 tags) + staged pages via write_file->shutil.copyfile + heading-anchored appends (Related->Sources fallback) + idempotent log prepend with strip()-based H1 dedupe -> single scoped `git add` (18 files, ~20 concurrent sibling skill files excluded) -> `git commit -m` passed both hooks green, no `--no-verify`.

## Caution: SKILL.md size ceiling
The main SKILL.md was already ~100.3 KB (the documented ~100k ceiling) at the start of this run. Add new learnings as `references/*.md` files, NOT by lengthening SKILL.md — an in-place append to an already-oversized SKILL.md risks silent truncation/corruption on patch. Keep SKILL.md edits to short in-place replacements of existing text only.
