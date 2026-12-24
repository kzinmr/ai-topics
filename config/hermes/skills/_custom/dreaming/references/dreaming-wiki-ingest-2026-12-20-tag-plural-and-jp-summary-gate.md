# Dreaming wiki-ingest — 2026-12-20 clean recovery (two new pre-commit gates)

Clean run. Pre-run `ok:false` (`failed to parse JSON response from dreaming-group output`), output file 5,638 lines ending `RuntimeError: Response truncated due to output length limit` with `grep -c '^## Theme Clusters'` == **0** → **State B** (grouping killed before render). Did NOT mine the output file. Checkpoint `payload.total_articles: 3` (2 YouTube talks + a Datasette Bluesky sign-in = effectively 0 AI-actionable) + `recent_raw_articles: 299` → Pattern E over the archive-index absence list (81 never-triaged raws via `config/hermes/skills/_custom/dreaming/scripts/check_archive_index_absence.py`). Cross-checked `git log --since="2026-12-18"` + same-day log.md. Outcome: 2 takes + 2 references, 8-file selective-staging commit, both hooks green after ONE tag fix.

## NEW gate 1 — self-name PRODUCT tag: use the SINGULAR canonical, not the page's plural title

Authored `concepts/openai-intelligent-ui.md` and tagged it `products` (matching the page subject "Intelligent UI ... products"). The tag validator BLOCKED the commit:

```
❌ Tag taxonomy violations detected. Fix options: 1. Add 'products' to SCHEMA.md ... 3. Use an existing SCHEMA tag instead
```

`grep -cw products wiki/SCHEMA.md` → 0, but `grep -cw product wiki/SCHEMA.md` → 2 (SCHEMA's Products category line carries the **singular** token `product`). Fix: swap `  - products` → `  - product` on the page frontmatter, re-stage, re-commit → `✅ Tag validation passed — 6 files`.

This is the documented page-name≠tag family (responsible-scaling→responsible-scaling-policy, legal→law, lean→formal-methods, licensing, emulation) with a crisp new discriminator: **for PRODUCT-type tags, SCHEMA stores the SINGULAR** (`product`, not `products`). The cheap pre-write gate stays the same — `grep -cw "<tag>" wiki/SCHEMA.md` on EVERY planned subject tag including tags lifted from the page's own title/topic noun — but on a plural-product fire, try the singular before minting. No SCHEMA mint needed here.

## NEW gate 2 — T3 一言要約 atomic-snippet must be ENGLISH in non-raw pages

The `hermes-report-quality` T3 format (`**一言要約**: 15–30 tokens`) is a REPORT technique. Writing that literal `一言要約` line into a NEW concept page's body trips the language-policy hook (`All non-raw/ wiki content must be in English`), same class as the documented 6-token JP parenthetical fire. Prevention that cost zero round-trips this session: before staging, run a CJK range scan on every non-raw wiki file touched and rewrite any `一言要約`/`詳細` line to `**One-line summary**:` in English:

```bash
python3 -c "import re,sys
for f in sys.argv[1:]:
    n=sum(1 for l in open(f,encoding='utf-8',errors='replace') if re.search(r'[\u3040-\u30ff\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff\uff00-\uffef]',l))
    print(f,'CJK-lines:',n)" wiki/concepts/<new>.md wiki/index.md wiki/log.md
```
A clean run prints `0` for every file. Reports under `inbox/` stay Japanese; only non-raw wiki pages are gated.

## Positive confirmations (no action needed, re-validated)

- **State-A-vs-B discriminator works**: `ok:false + output_path` + `grep -c '^## Theme Clusters'`==0 → build your own triage; stale `triage_latest.json` (Dec 18) correctly ignored as consumed.
- **`check_archive_index_absence.py` is the decisive never-triaged signal** (81 hits). It correctly surfaced both genuine OpenAI greenfield stories (Intelligent UI, human-oversight study) that the upstream saturation pass would never have seen.
- **Dual/split-across-siblings gate caught a covered-elsewhere pair**: `claude-conjectures-anthropic.md` (raw re-scrape of the same Dec-17 article) and `rattle-anthropic-verified-language.md` (already had the modulovalue parser-bug content) both verify ✅ covered via a body `grep`, not just frontmatter `sources`. Marked skip, not reference.
- **Modal red-teaming raw** (`modal.com--...red-teaming-modal...`) already fully in `entities/modal-labs.md`'s "Modal Cyber Defense Program" section (open-weights red-team benchmark table + Black October) → skip, per the source-in-frontmatter ≠ content but here content-WAS-present test.
- **`repair_log_md_header.py` (skill-dir path, not repo-root scripts/)** handled a pre-existing header-burial (italic line at L51, single header at L1): `header indices: [0] italic: 51` → rebuilt head, entry landed once after the italic line, `grep -c '^# Wiki Log'` stayed 1.
- Selective staging of 8 explicit files avoided sweeping ~7 sibling `config/hermes/skills/` edits + stray root `?? README_mn.md / anom.md / ...` files. Push plain (no `git pull --rebase` needed — only local delta vs main).
