# blog-triage patterns — 2026-12-02 (run 20261202T100002Z)

Batch: 16 candidates + 4 unsaved_articles. Outcome: 3 takes / 4 references / 6 skips (+1 batch-skip row covering 4 Datasette alphas) / 4 unsaved skips. Archive: 10 items, commit `cdea32890`.

## 1. `execute_code` blocked at TOOL level in cron mode (not just subprocess)

The skill's existing guidance says "`execute_code` with `subprocess.run` is blocked". This session the block was broader: the very first `execute_code` call was a **plain file-discovery script** (os.listdir + os.path.getsize, no `subprocess`, no network) and still returned:

```
BLOCKED: execute_code runs arbitrary local Python (including subprocess calls
that bypass shell-string approval checks). Cron jobs run without a user present
to approve it.
```

**Lesson**: on cron runs, treat the FIRST `execute_code` block as terminal for the whole session. Do not strip `subprocess` and retry — the same call shape fails identically. Switch permanently:

- Content reading → `read_file`, batched 3-4 files per parallel block (worked well for 16 raws in ~5 blocks).
- Triage JSON build → `write_file` to `/tmp/blog_triage_<runid>.py` + `terminal python3`.
- Verification → `terminal` `python3 -c "...json.load(open('<hardcoded path>'))..."` (no pipes).

Every `execute_code` snippet in SKILL.md (Output Structure Option A, Post-Triage Verification "interactive" variant) is inert under this profile — use the cron-mode variants exclusively.

## 2. `candidate_wiki_path` pointing at a non-existent page (self-caught)

Assigned `concepts/runtime-security.md` as `candidate_wiki_path` for a reference item without checking it exists — the string appeared in SCHEMA.md's **tag taxonomy** line and was mistaken for a page path. `ls` showed no such file.

**Rule**: validate every `candidate_wiki_path` with a single `ls <wiki_root>/<path>` batch before saving. If absent, either (a) repoint to a real sibling page, or (b) deliberately leave it as a **new-page greenfield** target and make that explicit in `reason_ja`. Never let a path silently inherit from a SCHEMA tag name, a wikilink fragment, or an index.md entry you only grepped for.

Corollary pitfall: `grep -c "<keyword>" SCHEMA.md` returns hits from the giant tag-taxonomy lines (Engineering / Infrastructure / Meta / Domain Concepts) — a "tag exists" verdict says NOTHING about whether a page exists, and vice-versa. Tag-existence check and page-existence check are two different probes; do not let one answer the other's question.

## 3. Release-note cluster batch-skip (Datasette 1.0a44/a45/a46 + Advent Day 1)

Four simonwillison.net candidates (382B–1.4KB) were alpha release notes. Batched into ONE skip row (`item_id: blog-3/6/7/16-batch`, stars=2, one combined `body_excerpt`) after confirming `entities/simon-willison.md` already documents the 2026-11-15 "five releases in one day" 1.0a43 sprint with many datasette-family raws in sources. Release-note micro-deltas between consecutive alphas are below wiki threshold when the author's entity page already carries the 1.0 sprint narrative.

Guardrail applied: read each of the four bodies anyway (cheap, <1.5KB each) to confirm none was actually an essay in disguise.

## 4. Take signals that beat keyword grep this batch

- **Model-generation gap in a product page**: `concepts/openai-daybreak.md` is rich but frozen at the GPT-5.5-Cyber / GPT-5.6-Cyber generation; the Dec 1 OpenAI×AWS post introduces GPT-6 Cyber / Sol / Luna on Bedrock + AWS Continuum integration. Grep for the *model generation string*, not the product name — "Daybreak" hits everywhere, "GPT-6 Cyber" hits zero in the concept page. Same shape as the GPT-6.2 Astra/Sol ancestor-page pattern.
- **Post-acquisition milestone vs acquisition page**: `concepts/codex/astral-acquisition.md` covers the March acquisition of Astral (uv/Ruff/ty) but has zero of the *ty 1.0* facts (OpenAI's default type checker, median 24x speedup, 73% peak-memory reduction). An acquisition page ≠ the tool's release history.
- **Thesis rename = new content** (same family as the covered-trend/counter-trend variant): Ed Zitron's "The Rot-Bomb Bubble" is an evolution of the documented "Rot-Com Bubble" thesis. `grep -ri "rot-bomb" concepts/ entities/` → 0 hits while `rot-com` exists. When the author coins/renames the thesis, treat the numeric payload (FRB Nov report $3T off-balance-sheet, export-control $44-60B loss, GPU rental −30-40% in 2 weeks) as the deciding test, not the thesis name.
- **Coined-term reference tier**: a ~20-line post can still be a `reference` if it introduces a term with 0 wiki-wide hits (Gary Marcus's "TAPM / Total Addressable Profitable Market"). Grep the coined term before downgrading short posts to skip.

## 5. unsaved_articles handling (clean pass)

4 items: NYT paywalled obituary, NYT sports/politics, YouTube soundbar review, LWN `[$]` paywalled crypto article. All marked skip with `body_excerpt: "（unsaved_articles — 抽出不可）"`. No rescue attempted: none is on a plain curleable blog domain (NYT/LWN paywalled, YouTube is video), so the Aug 2026 curl-`<article>` rescue exception does not apply. Kept them in a separate `unsaved_articles_decisions` array so the downstream consumer sees them without inflating the main `decisions` count.

## 6. Same-day dedup was a clean no-op — worth re-checking anyway

`grep "2026-12-02" wiki/log.md` returned empty and `triage_latest.json` carried the *previous* day's `checkpoint_run_id` (20261201T100002Z) → batch confirmed fresh. The 22:30 x-accounts-scan log entry from the previous night is a useful orientation marker for what was just ingested (Monty host-function-calls, Gemini 4 Neon case study) and helped avoid re-taking those topics.
