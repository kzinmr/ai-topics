# Trending-batch run 2026-12-15 (weekday-noon, clean run)

Class catalog additions for the daily trending-topics batch run. One genuinely NEW class; the rest are reconfirmations of the documented clean-run skeleton (which worked end-to-end).

## NEW class: SHORT common-noun tag passes BOTH grep gates and still BLOCKS

`grep -cw media wiki/SCHEMA.md` returned **1**, and the substring form `grep -o '[a-z0-9-]*media[a-z0-9-]*'` returned `media-consumption` — yet the pre-commit tag validator **BLOCKED** `wiki/concepts/ai-content-fatigue.md` with `media: not in SCHEMA`. The lone `-cw` hit was the substring inside the compound `media-consumption`; bare `media` was never a token.

This is the documented `-cw` false-pass class, but sharpened to its most dangerous subclass: **short common-noun tags** (`media`, `content`, `consumer`, `product`, `model`, `safety`, `training`, `interface`) whose whole word almost NEVER stands alone in SCHEMA because it is always embedded in a longer canonical compound. For these, `grep -cw` is not just necessary-not-sufficient — it is actively misleading because the count is non-zero. The `grep -o '[a-z0-9-]*<tag>[a-z0-9-]*' | sort -u` listing is MANDATORY, and if it returns ONLY longer tokens, the bare tag is a FAIL.

The 12-15 run pre-grepped its whole tag set and caught every FAIL (`ai-products`→`ai-product`, `ai-generated-content`→`ai-content-detection`, `consumer-behavior`→`consumer`, `voice-interface`→`voice-ai`) — `media` was the ONE miss, precisely because it was the single short common noun where the author read `cw=1` as a green light instead of inspecting the `-o` listing. Prevention: for ANY tag ≤6 chars or that reads as a generic subject noun, skip the `-cw` check entirely and go straight to the `-o` compound listing + sibling frontmatter (`grep -A10 tags: <sibling>.md`).

Recovery (1 round, matches the documented sibling-map path): `grep -o '[a-z0-9-]*media[a-z0-9-]*' SCHEMA.md` → only `media-consumption` → `patch` the tag, `git add`, re-`git commit -m`. Commit was preserved, no revert, both hooks green on re-run.

## Reconfirmations (no action needed, positive validation of the clean-run skeleton)

- **Batch script pattern held perfectly**: one idempotent `batch_1215.py` did staged-page copies → two-pass raw sha256 (`s.replace('sha256: pending', ...)`) → alphabetical index insert scoped to section bounds with `_index`-skip → `## Concepts (N pages)` +3 bump → log prepend with `ln.strip()=='# Wiki Log'` dedupe (forced exactly 1 H1). Zero mis-inserts across 3 pages + 3 raws + index + log.
- **`cp` run as its OWN terminal call then `ls -la`** confirmed the file landed before backgrounding the HN scan — the documented chained-cp silent-skip class was avoided by construction, not luck.
- **HN foreground 60s cap** confirmed: `hn_supp.py --days 2 --min-points 20` was backgrounded with `notify_on_complete`; the points-only sweep (`search?tags=story&numericFilters=created_at_i%3E{cutoff},points%3E120`) ran fine in foreground (<60s). The keyword block caught the Gemini Agent / AI-anxiety / AI-outwriting / TRACE Act / Lean-proof stories that the decayed `front_page` block missed.
- **fetch_sources.py + mine_comments.py pair**: 8/8 primaries fetched with Chrome UA + gzip sniff (openai.com/index/meet-skydive 10.5k chars — openai.com /index/* urllib-fetchable as documented, no 403 this run; sid.ai 34k, ngrok 49k), 8/8 comment trees mined with `read(3_000_000)` + depth<=2 + min-len 90. Report-grade author-attributed quotes in one run each.
- **Sibling coverage discipline**: `git log --since 00:00 --name-only` + `find concepts entities -iname` before proposing any page — correctly marked DeepSeek-V4.1 / Astra / Inkling / Qwen4 / AI-insurance / Modal-sandboxes / TRACE-Act as already-covered (morning newsletter/blog/active-crawl already created them) and only minted 3 genuinely-new pages.
- **`pipe_to_interpreter` block** fired once on `cat latest.json | python3 -c` (expected, documented) — recovered by writing a no-pipe `read_news.py`. The `tirith` gates behaved as documented.
- **Report pre-delivery gates caught one real defect**: the Han-eyeball gate flagged Simplified-Chinese `fan dui` form (should be the JP `hantai`) leaked into JP prose — invisible to the Hangul-only grep. Fixed with `sed -i` on the report (report is outside wiki/, hook-exempt). Reconfirms the Hangul+Han+bracket trio is necessary but the Han list needs an eyeball pass, not just a zero-count.
- **Post-commit count reconciliation caught a sibling race**: Concepts header read 2516 vs 2517 real lines (a concurrent job inserted a line after the batch script's bump) → one tiny reconciliation commit. Both hooks green, parity 2517/991.

## Run shape (for cost calibration)
~30 tool calls, 2 commits (13 files: 3 pages + 3 raws + report + index + log + 1 reconciliation), 8/8 fetch + 8/8 mine, hooks green after ONE single-tag fix (`media`).
