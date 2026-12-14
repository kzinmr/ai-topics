# Newsletter Triage/Ingest Patterns — 2026-12-04 (run 20261204T101048Z)

## 1. Triage died on output-length truncation → rebuild is CORRECT (distinct from 12-03 false alarm)

Pre-run script reported `{"ok": false, "error": "failed to parse JSON response from newsletter-triage output", "output_path": "..."}`.

**Decision procedure — read the TAIL of the output file first:**
- If it ends with `## Error` + `RuntimeError: Response truncated due to output length limit` and has NO `"recommended_action"` occurrences → the triage agent **genuinely never produced output**. Rebuild triage from checkpoint + inbox summary (this session's path, validated).
- If it's prompt-echo padding with a valid `{...}` block after `## Response` → false alarm, just read it (12-03 pattern, `blog-wiki-ingest-2026-12-03-parse-fail-double-ingest.md`).
- Distinguishing grep: `grep -n '"recommended_action"\|## Response\|RuntimeError' <output.md>` — all hits inside the skill-echo prompt section (lines ~10-500) means no real output.

**Staleness check before rebuilding**: compare `triage_latest.json` `checkpoint_run_id` vs `latest.json` `_checkpoint.run_id`. Different ⇒ batch is FRESH, downstream must rebuild. (Here: triage_latest was 20261203, checkpoint 20261204T101048Z.)

## 2. SemiAnalysis + publication custom-subdomain curl recipe (full bodies without web_extract)

Both resolved HTTP 200 with complete `<article>`/`<p>` bodies via plain curl + Chrome UA:
- `newsletter.semianalysis.com/p/{slug}` — 591KB HTML, 73 substantive paragraphs (paywall only gated the last section; free preview here covered Trn3SR/Ergo/Graviton5 fully).
- `aiweekly.substack.com/p/{slug}` (publication custom subdomain, NOT open.substack.com) — TPW bodies are thin (~10 paras) but the intro paragraph lists all curated items, and each item's external URL is directly curlable.
- `vercel.com/blog/...` — plain curleable, 43 paras.

**Recipe** (cron-safe: write_file to /tmp + terminal, subprocess inside the script file):
1. `curl -sL -A "<Chrome UA>" <url>` → regex `<article>...</article>` → `<p>` tags → strip tags, unescape `&#x27;` `&amp;` `&#8212;` etc. → keep paras >50 chars → dedupe preserving order.
2. Save as raw with frontmatter `title/type: article/source/origin: newsletter raw (run <id>)/publisher/fetched/tags: [newsletter, raw]` into `wiki/raw/newsletters/{date}-{slug}-FULL.md`.
3. Point triage `raw_path` and page `sources:` at the FULL raw, not the 4KB tracking-URL digest the ingest pipeline saved.

**Paywall tail detection**: last paragraph "Now, behind the paywall we will go through..." → note in triage reason what the free preview covered vs what's gated; here the free preview carried all headline numbers so the take stood.

## 3. Inbox summary made the rebuild fast

`wiki/raw/inbox/newsletter-ingest/<run_id>.json` had `canonical_url` + publication_id + relevance/importance per item → skipped all URL-discovery work; 5 newsletters → 2 relevant + 1 monitor_only + 2 out-of-scope resolved in one read. Trust inbox for pub identification/priority, still read bodies (BODY-READING MANDATE) for the 2 takes.

## 4. Tag-validator fix without SCHEMA edit

New page tag `decision-models` blocked commit (not in SCHEMA's 1193 tags). Fix: map to two existing canonical tags (`classifiers, model-routing`) instead of adding a new tag — preferred when an existing pair covers the concept, avoids SCHEMA churn. Check candidates via `grep -in "<keyword>" wiki/SCHEMA.md` across ALL taxonomy sections (Models appears twice with different tag lists).

## 5. Batch-skip row for Substack UI chrome

~73 noise links across 4 Substack items collapsed into ONE skip decision (`skip-substack-ui-noise-batch`) enumerating the profiles/chrome/OAuth patterns. Keeps decisions array at 13 for a 5-newsletter/~100-link batch. Downstream archive_triage.py handled it fine (candidates=11, new_archived=11).

## 6. Sibling-write warnings on entity/index pages

`patch`/`terminal` edits returned `_warning: modified by sibling subagent ... never read it`. Mitigation used: `grep -c` the unique insertion string after each edit (count==1) instead of trusting the write. Left the warning acknowledged, no rollback needed.

## 7. log.md prepend anchor

Anchored on first line starting `## [` (file has NO H1). Insert before it via Python line scan; verified with head. (Matches existing `log-md-prepend-no-h1-title.md` reference — reconfirmed.)
