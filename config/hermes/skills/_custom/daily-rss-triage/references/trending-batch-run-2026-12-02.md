# Trending-topics clean run — 2026-12-02 (weekday noon)

~40 tool calls, 2 commits (23 files + 1 index-reconciliation), both pre-commit hooks green after ONE single-tag fix, 10/12 primaries fetched + 12-story comment mine. Result: 5 new concepts (amazon-ergo, anthropic-lattice-cryptography-result, claude-ml-task-refusal-reports, nvdriver-clean-room-reimplementation, anthropic-api-account-suspension-risk), 10 raws, 5 appends (prompt-caching, ai-cryptographic-vulnerability-discovery, entities/hetzner-ai, weights-as-code, crowdgpt). Working clean-run skeleton from 11-11/11-19 still holds; the new classes below are the deltas.

## Class 1 — foreground `terminal()` is HARD-CAPPED at 60s, ignoring both your `timeout=` param and your own `timeout 150` shell wrapper

The skill's HN-script note says "run it as `timeout 120/150 python3 hn_algolia_supplement.py ... > /tmp/hn/out.txt`". Run that in the FOREGROUND it dies:
```
terminal(command="timeout 150 python3 hn_algolia_supplement.py --days 2 --min-points 25 > /tmp/hn/out.txt 2>&1", timeout=...)
-> {"exit_code": 124, "output": "[Command timed out after 60s]"}   # truncated/empty out.txt
```
The Hermes foreground terminal kills the command at 60s regardless of (a) the `timeout=` argument you pass and (b) an inner shell `timeout 150` — the inner timer never gets a chance to fire. This is NOT a script bug; the script runs fine in 30–45s.

**Correct invocation:** `terminal(..., background=True, notify_on_complete=True)` → `process(action="wait", session_id=..., timeout=120)`. NOTE `process.wait`'s `timeout` is itself clamped to 60s per call ("Requested wait of 120s was clamped to configured limit of 60s") — it returns `status:"exited"` once the bg proc is done, or re-`poll`. Then read the file in two `sed -n '1,120p'` / `sed -n '120,300p'` passes. The batch fetch/mine scripts (~12 URLs each) finished in ~40s so foreground was OK for THEM, but trim any single foreground batch to <~12 network fetches or background it.

## Class 2 — 15th page-name≠tag instance: `legal` (nvdriver page)

Tagged `concepts/nvdriver-clean-room-reimplementation.md` (an IP/copyright page) with `legal` — the topic noun — and the tag hook blocked commit (`legal: not in SCHEMA`). Plain substring grep false-passes (matches `legal-tech`, `ai-legal`). Cheapest recovery per the documented pattern: **DROP** (mapped to the already-canonical `copyright`, which the page also carried) — no SCHEMA mint, since `copyright`/`law` already exist as carriers. Re-confirmed: for any tag that is also a page-title word, `grep -cw <tag> SCHEMA.md` whole-word before writing; prefer drop/swap to what a same-topic sibling actually uses over minting.

## Positive confirmations (no action needed)

- **HN long-form article (Twitter/X) comment-tree fallback held**: claude-ml-refusal (Reddit 403 → saved Algolia `/items/50698797` tree as raw with `type: article` + `hn:` frontmatter) and nvdriver threads both produced report-grade author-attributed quotes (depth <=2, cap 40, `read(3000000)`, min-len 90). The `mine_comments.py` + `fetch_sources.py` two-script pair (one write_file each, print-and-continue) remains the evidence-gathering skeleton.
- **sibling-dedup discipline**: OpenAI/AWS re:Invent, ty 1.0, Rot-Bomb Bubble, distillation, weights-as-code, crowdgpt, Hetzner were all already created by blog/newsletter/active-crawl by 12:00 — I only appended HN-reception or a dated section to existing pages instead of new-page creation, and `find concepts entities -iname` verified every wikilink target before writing.
- **index reconciliation still a follow-up commit**: batch-script header bump lagged the real `grep -c '^- [[concepts/'` count (sibling had inserted lines); fixed in a tiny `wiki: index page-count reconciliation` commit AFTER the main commit, never by re-running the batch script.
- **SCHEMA self-tag mint**: added `covert-underperformance` (Models line) + `clean-room-reimplementation` (Domain Concepts line) BEFORE creating pages, so those two never fired.
