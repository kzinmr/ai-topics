# Trending batch run — 2026-12-10 (12:00 UTC, weekday-noon, clean)

~30 calls, 1 commit (11 files), BOTH pre-commit hooks green FIRST try, 7/7 article fetches + 14/14 HN comment-mine, index parity 2481/991. Two NEW pages + two appends + four raws. NO new tags minted (every tag grepped clean in SCHEMA on first pass).

## Class catalog for THIS run

### 1. active-crawl 11:00 hn_scan.json = pre-built trending dataset — read it FIRST
`~/.hermes/cron/data/active_crawl/hn_scan.json` is a JSON array of Algolia story hits (fields `points`, `objectID`, `title`, `url`, `children`). Dump it with a `python3 -c` one-liner filtering `points>=50` BEFORE running your own HN sweep. It already carries the day's big stories (today: GPT-6.2 Astra/Sol 1339p, Gemini 4 Neon 846p, Windows coding-agent telemetry 728p, FrontierHarness 418p, energy-based-reasoners 311p). Still run your OWN fresh front-page + keyword sweep (it surfaces Dec-9/10 stories active-crawl missed: LibGen/Amodei 1025p, Safe AI Act 356p, Theta 561p, Meta Universal Brain 253p, Kimi-K3.1-vs-Mythos 425p) — the two sources are COMPLEMENTARY, not redundant. Dedup by objectID.

### 2. HIGH-POT ≠ NEW — check the openai.com/index URL + release date for a re-surfacing
Today's #1 (GPT-6.2 Astra/Sol, 1339p) was a **re-surfacing of the Nov-17 release** (same `openai.com/index/introducing-gpt-6-2-astra-sol/` URL), already covered in `entities/openai-astra.md`. A front-page re-appearance of an older model release is a REPEAT, not a new story. Cheap gate: before proposing a new model page, grep the release slug/date against `wiki/index.md` and the entity page. Mark re-surfacings `✅ 済み — <existing page>` in the report, don't re-create.

### 3. FOURTH silent index-count check failure: shell-quoting in the parity VERIFY one-liner (not the batch script)
The batch-script `## Concepts (N pages)` regex bump + post-commit `grep -c` parity is documented. NEW failure mode this run: the **verification one-liner itself** blew up on shell quoting:
```
echo "concepts lines=$(grep -c '^- \[\[concepts/' index.md) header=$(grep -oE '## Concepts \([0-9]+' index.md)"
→ bash: unexpected EOF while looking for matching `"'
```
The nested `\"` header string + the `(` from the `grep -oE '## Concepts \([0-9]+'` pattern inside the same double-quoted echo confuses bash's quote parser. FIX: print header and line-count as SEPARATE commands, don't interpolate the header regex alongside another `$( )` in one double-quoted echo:
```
echo "concepts lines=$(grep -c '^- \[\[concepts/' index.md)"; grep -oE '## Concepts \([0-9]+' index.md
```
A report/verify-time trap, distinct from the batch-script regex traps already catalogued.

### 4. Chinese-CJK leak `音乐` in the JP report — Han-eyeball gate caught it (re-confirmed the 11-17 gate)
Self-authored JP report leaked Simplified `音乐` (where JP `音楽` was meant) in two spots — exactly the `软件`/`银行` class from 11-17. The documented in-script `re.findall(r'[\u4e00-\u9fff]{2,}', report)` EYEBALL print surfaced it; the Hangul-only grep (`[\uAC00-\uD7AF]`) returns 0 and would have shipped it. Fix with `sed -i 's/音乐 publishers/音楽 publishers/g'` on BOTH the output report and the source `write_report.py`. Keep running the Han-eyeball, not just Hangul.

### 5. Tag-set that greps fully clean in SCHEMA (reuse these, no mint needed)
For weight-space / foundation-model / multimodal concept pages, this tag set ALL passed `grep -cw` in SCHEMA on first try: `foundation-models` (NOT `foundation-model`), `weight-space-programming`, `model-merging`, `model-editing`, `interpretability`, `llm-internals`, `ai-in-science`, `multimodal`, `transformer-architecture`, `ai-regulation`, `regulation`, `policy`, `governance`, `cybersecurity`, `ai-security`, `open-weight`, `copyright`, `ai-legal`, `latent-space`, `ai-safety`.
- NOT in SCHEMA (drop or map): `foundation-model`→`foundation-models`, `neuroscience`/`brain-computer-interface` (no token), `ai-policy`→`policy`/`ai-regulation`, `offensive-security`→`cybersecurity`/`ai-security`, `data-privacy`→`privacy`, `intellectual-property`/`training-data`→`copyright`/`ai-legal`, `model-lineage`, `variational-autoencoder`, `frontier-ai-regulation`, `ai-legislation`, `intelligence-explosion`.

### 6. Wikilink-target≠tag recurrence: `foundation-models`/`model-editing`/`multimodal-learning`/`ai-in-science` are TAGS, NOT pages
Wrote `[[concepts/model-editing]]`, `[[concepts/foundation-models]]`, `[[concepts/multimodal-learning]]`, `[[concepts/ai-in-science]]` into Related/frontmatter of two new pages — all FOUR were SCHEMA tags with NO backing page → ghosts. Re-targeted to real pages: `model-editing`→`rome-weight-tampering-attacks` + `language-model-weight-self-rewriting`; `multimodal-learning`→`multimodal`; dropped `foundation-models`/`ai-in-science` self-links. Reconfirms: run the `[ -f "$t.md" ]` existence loop over EVERY `[[target]]` in a new page (including the singular/generic concept nouns you'd never doubt), retarget or drop, never mint a stub to satisfy a Related bullet.

## Pipeline state observed (no action)
- `hn_algolia_supplement.py` full front-page+keyword run backgrounded via `terminal(background=True, notify_on_complete=True)` — foreground 60s-kills it (re-confirmed).
- Batch nav script (copy staged pages → heading-anchored appends → alphabetical index insert + Concepts count bump → log prepend with `ln.strip()=='# Wiki Log'` dedupe) worked first try; log H1 ended at exactly 1.
- Scoped `git add` listed only my 11 files — excluded ~30 concurrent `config/hermes/skills/...` M/D churn + other jobs' `wiki/raw/newsletters/` untracked files. `git commit -m` passed index-validator + tag-validator ("6 files, all tags in SCHEMA taxonomy") with no `--no-verify`.
- `execute_code` blocked in cron (re-confirmed); all compute via `write_file` → `terminal("python3 /tmp/...")`.
