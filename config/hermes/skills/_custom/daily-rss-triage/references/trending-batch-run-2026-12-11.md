# Trending batch run — 2026-12-11 (weekday noon, clean run)

**Cost**: ~35 terminal/tool calls, 1 commit / 20 files, BOTH pre-commit hooks green FIRST try, 8/10 primary fetches + 11/11 comment-mine, index parity 2490/991 exact.

## New / reconfirmed classes

### 1. Self-authored CJK leak INSIDE a latin-token quote (Hangul gate caught it, Han gate did not)
The report's translated nomel quote shipped as `SQLインジェクションが 뉴스를埋め尽くした` — a Hangul syllable glued to a katakana+ASCII run. The documented `hangul:` counter printed **3** (non-zero = fail), which is what caught it; a Han-only eyeball would have passed clean since every other CJK run was legitimate JP kanji. **Corollary to the 12-06 lesson: the three gates are complementary, not redundant.** Hangul count must be exactly 0 (not "low"), the Han list must be eyeballed for simplified-only forms, and the katakana/latin adjacency list read by hand. Here each gate caught what the others missed.

Also caught by the `STRAY` literal sweep: a placeholder fragment `「ラブ that are in on it」` — a half-translated stub where English `labs` got katakana-mangled into `ラブ` mid-string. Cheap rule: add the suspect English phrase itself to the literal sweep list when the report quotes an English coinage inside 「」.

### 2. Two-hook green on the first commit is achievable — the SCHEMA pre-check is the whole enabler
Before writing any page, batched ALL planned tags across all 3 new pages into one `grep -cw` loop. Fired on 5 tokens (`open-weights`, `ai-policy`, `llm-reasoning`, `deceptive-behavior`, `linguistics`) + `gitlab`=0. Resolution without a single commit round-trip:
- `open-weights` → **`open-weight`** (sibling `open-weight-ai-regulation.md` frontmatter is the oracle)
- `ai-policy` → **`policy`** (family: `policy`, `policy-lag`, `off-policy`, `on-policy`, `platform-policy`, `responsible-scaling-policy`)
- `llm-reasoning` → **`reasoning`** (family: `reasoning`, `reasoning-model`, `hybrid-reasoning`, `causal-reasoning`)
- `deceptive-behavior` → **`model-integrity`** (no `decept*` token exists anywhere in SCHEMA — grep the stem first, then map)
- `linguistics` → dropped; `psycholinguistics` is the only linguistics-adjacent token and didn't fit
- `gitlab` → minted (first carrier, Models line 2nd category list)

**`grep -o '[a-z0-9-]*<stem>[a-z0-9-]*'` on the STEM, not just the full token, is what makes mapping fast** — it shows the whole family in one call so you pick a real sibling instead of guessing a synonym and firing again.

### 3. Two `SCHEMA.md` lines both start with `- **Models**:` — positional patch is unsafe
Lines 32 and 35 are both `**Models**` category lines (a second, separate list). `patch` with a unique scalar anchor worked, but the `_warning: modified by sibling subagent` fired on it (concurrent job had touched SCHEMA). Rule holds: **anchor SCHEMA patches on a unique tail token of the correct line** (`weight-editing, speech-recognition` was unique to line 32), never on the `**Models**` prefix or a line number.

### 4. `trustmebrocertificateauthority.com` is a mirror, not an origin
The 545p "Is your son an open source AI hacker?" URL resolves to a security-notice-style wrapper hosting an Agentic-adequacy.org poll page. Fetches fine (15.7 KB) but the content is a satirical poll + comments, not an essay. Classified as raw-only, not page-worthy. Same class as the `.dev` lookalike traps: an odd TLD/domain shape in an HN lead story often signals a mirror/aggregator — fetch, judge, don't assume primary.

### 5. Known-good fetch results (update the gate map)
OK first pass with Chrome UA + gzip sniff: `blog.dera.page`, `nickalexander.org`, `claude.com/resources/articles/*` (**Anthropic marketing pages are now urllib-fetchable — the historical nav-heavy/403 note no longer applies to `/resources/articles/`**), `github.com/<owner>/<repo>` README (64 KB, body after nav chrome), `openface.co`, `trustmebrocertificateauthority.com`.
FAIL: `grafana.com/press/...` → 404 (press-index URL rot, content recovered from Algolia comment tree), `techcrunch.com/2026-12-09/...` → 404 (TechCrunch date-slug rot, same class as the dbreunig 404 note). `news.ycombinator.com/item?id=` fetches the full thread text (329 KB) as a bonus primary for Ask HN posts with no external URL.

### 6. Ask HN posts (no `url`) still mine well via the item tree
"Why are we taking AI executives seriously?" (843p, `url: None`) produced 14 usable author-attributed comments from the Algolia tree and a 329 KB raw HN page. Do not skip zero-URL Ask HN stories for evidence gathering — just don't page-ify them without a real primary.

## Pipeline position
Ran at 12:01 UTC after active-crawl 11:00 / hot-post 09:30 / blog+newsletter ingest ~07:40. Coverage grep before proposing pages caught Theta, weight-space-programming, Meta universal-brain, pretraining-data-misalignment, Kimi K3, and the July open-weight regulation debate as already-covered → report marks them ✅ with real paths, and the only new pages were the three genuinely-absent ones. `wiki/concepts/claude/` exists as a cluster dir — new Claude concept pages belong inside it.
