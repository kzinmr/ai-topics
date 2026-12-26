# Non-English characters in EXTRACTED article bodies vs the JP pre-commit hook

**Context**: The third pre-commit validator (`.githooks/pre-commit-jp-check.py`) blocks any new/staged non-`raw/` wiki file that introduces characters in `[\u3040-\u309F\u30A0-\u30FF\u4E00-\u9FFF\uFF00-\uFFEF]` into a previously JP-clean file. The pattern includes **CJK Unified Ideographs**, so it fires on legitimately-English articles that quote Chinese company names, and on full-width punctuation leaking in from Substack/beehiiv HTML extraction.

**Validated 2026-12-24** (newsletter-wiki-ingest run 20261224T101040Z): `events/us-export-control-bill-s6088-dec-2026.md` was BLOCKED as "NEW FILE with Japanese content" — the only CJK-range chars were two parenthetical Chinese company names in an English SemiAnalysis piece: `Shanghai Aishengna (爱晟纳)` and `Yuliangsheng (宇量昇)`. Smart quotes, em-dashes, `§`, `…`, `·` all pass; only CJK-range chars trip it.

**Recovery recipe (do NOT use `--no-verify` — this is real policy, per the Nov-22 reference):**

1. Enumerate offending chars first (fast triage):
   ```python
   t = open(path).read()
   bad = {repr(ch): t.count(ch) for ch in set(t) if ord(ch) > 0x3000}
   ```
2. **Full-width punctuation** (`，。：；！？（）、「」`) from Substack extraction → plain `str.replace()` to ASCII equivalents. These often ride along invisibly in curl-extracted bodies; sweep them before the first commit attempt.
3. **Genuine Chinese/Japanese proper nouns** in an otherwise-English body → romanize in place and drop the CJK parenthetical:
   - Before: `Shanghai Aishengna (爱晟纳) leading the effort ... Yuliangsheng (宇量昇)`
   - After: `Shanghai Aishengna (romanized; Chinese script omitted for wiki language policy) ... Yuliangsheng`
   The pinyin romanization is usually already present in the surrounding English text; the CJK gloss is redundant.
4. Re-`git add` the file and re-commit. The hook re-runs clean.

**Three JP-hook blocker classes to keep straight:**
| Case | Fix |
|---|---|
| Your own Japanese `reason_ja`-style prose copied into a page/log entry | Translate to English (Nov-22 ref recipe: `blog-wiki-ingest-2026-11-22-deferred-reference-and-english-hook.md` under `wiki-ingestion-pipelines`) |
| Full-width punctuation auto-injected by Substack/beehiiv HTML extraction | ASCII-replace (step 2 above) |
| Chinese company/person names inside an English-language source article | Romanize + drop CJK parenthetical (step 3 above) |

**Prevention**: when pasting curl-extracted `<article>` bodies into a non-`raw/` page, run the step-2 sweep proactively before staging. Files under `wiki/raw/` are exempt from the hook, so `.body.md` companion files can keep the original CJK verbatim — the romanization only applies to the Layer-2 page.

## Companion technique: `.body.md` raw files for tracking-URL-only checkpoints

When a newsletter checkpoint raw file (`raw/newsletters/<date>-<slug>.md`) contains **only tracking/redirect URLs** (typical Substack email digest — ~20 links, all `substack.com/redirect/...`, `app-link/post?...`, `@handle` profiles), the Layer-2 page would have no citable raw source. Recovery used 2026-12-24 for both takes:

1. Find the canonical `open.substack.com/pub/{pub}/p/{slug}` URL in the digest (the restack/read-in-app links reveal it even when the app-link token rows are noise).
2. `curl -sL` with a desktop browser UA, extract `<article>` → `<p>` paragraphs (strip tags, keep paras >40 chars). JSON-LD `body_html` is usually empty; the `<article>` fallback works.
3. Save the full extracted body as a **sibling raw file**: `raw/newsletters/<same-stem>.body.md` (raw/ is exempt from the JP hook, so keep original punctuation/quotes verbatim there).
4. In the Layer-2 page frontmatter, list BOTH raws plus the live URL:
   ```yaml
   sources:
     - raw/newsletters/<stem>.md
     - raw/newsletters/<stem>.body.md
     - https://newsletter.semianalysis.com/p/<slug>
   ```
This converts "raw file is just URLs, triage body was unreadable" into a durable, citable full-text source for future re-verification.
