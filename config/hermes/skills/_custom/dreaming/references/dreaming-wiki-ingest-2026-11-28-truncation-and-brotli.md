# Dreaming wiki-ingest — 2026-11-28 recipes (truncation recovery, brotli raw rescue, batch-skip archive gap, repair-script anchor)

Validated 2026-11-28, dreaming-wiki-ingest cron. Commit `fbfd35b95`, 5 files, tag + index + language hooks all green, no `--no-verify`.

## 1. Upstream dreaming-group died by TRUNCATION, not render-fail — no analysis to recover

Pre-run report:
```json
{"ok": false, "error": "failed to parse JSON response from dreaming-group output",
 "output_path": "/opt/data/.hermes/cron/output/c4a9e8d2f671/2026-11-28_18-19-58.md"}
```

The output file was **5,458 lines** — which superficially matches the "output file contains completed analysis (2,000+ lines)" variant in Pitfall #12. It was a decoy. The line count came from the cron prompt echo (the whole `dreaming` + `semantic-article-grouping` + `daily-rss-triage` + `blogwatcher-db` skill bodies get injected) plus the checkpoint's `existing_wiki_pages` array (3,485 slug strings) printed verbatim. The file ended with:

```
## Error
RuntimeError: Response truncated due to output length limit
```

**Discriminator (run this first, 1 call, decides the whole branch):**
```bash
grep -cn "^## Theme Cluster\|Cluster [0-9]\|Already Covered\|Actions:" <output_path>
```
Zero → there is **no persisted analysis**. Do not `tail -200` hunting for clusters; you will re-read the same skill prose. Go straight to independent triage.

**Also probe the checkpoint before trusting anything else** (field shapes are unstable — see Pattern E):
```bash
python3 -c "import json;p=json.load(open('/opt/data/.hermes/cron/data/dreaming/latest.json'))['payload'];print({k:(type(v).__name__, len(v) if isinstance(v,(list,str,dict)) else v) for k,v in p.items()})"
```
11-28 result: `total_articles: 0`, `rss_articles: 0`, `newsletter_articles: 0`, `recent_raw_articles: 219`, `existing_wiki_pages: 3485`, `truncated: False` → textbook Pattern E trigger.

**Stale-triage consumption check** — `triage_latest.json` was from 11-27 with 1 reference (`entities/elevenlabs.md`, govt voice agents). Confirmed consumed by checking the *page the reference named*, not the log:
```bash
git log -3 --format="%h %ci %s" -- wiki/entities/elevenlabs.md
# 1c852b903 2026-11-27 18:26:46 dreaming: wiki-ingest 2026-11-27 — enrich elevenlabs govt voice agents reference
grep -c "25 million\|8 million\|2,698\|No Go Voices" wiki/entities/elevenlabs.md   # 5 → content really applied
```
Post-dating dreaming-wiki-ingest commit + the article's specific numbers present in the body ⇒ safe to overwrite the triage JSON. (A log entry alone is not proof; the grep on specific data points is.)

Then: `check_archive_index_absence.py` (umbrella index = 3,463 normalized URLs) → **35 never-archived** raws in the 3-day window → read every body → 0 takes, 1 reference, 5 batch skips → save triage → `archive_triage.py dreaming --keep-reference` (6 candidates, 6 new, 0 dedup) → log → commit.

## 2. Rescue "Scrape failed: brotli" sitemap raws — do NOT skip them, do NOT treat as unscrapeable

Sitemap-monitor wrote a 14-line stub:
```
# what-is-agent-to-agent-communication
Scrape failed: brotli: decoder process called with data when 'can_accept_more_data()' is False
```
This is a **scraper-side brotli decoder bug, not a bot wall** — the page is plain static HTML. Left alone, every future cycle re-sees a 0-body raw and skips it, and the content is lost forever.

Working recovery (Chrome UA + **strip `br` from Accept-Encoding**, gzip branch only). `import brotli` is unavailable in the cron venv — requesting `br` then failing to decode is what produced the stub in the first place:
```python
import urllib.request, gzip, re
url = "https://elevenlabs.io/blog/what-is-agent-to-agent-communication"
req = urllib.request.Request(url, headers={
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36",
    "Accept-Encoding": "gzip, deflate"})          # never send "br"
raw = urllib.request.urlopen(req, timeout=25).read()
if raw[:2] == b'\x1f\x8b': raw = gzip.decompress(raw)
txt = re.sub(r'<script.*?</script>', '', raw.decode('utf-8','replace'), flags=re.S)
txt = re.sub(r'<style.*?</style>',  '', txt, flags=re.S)
txt = re.sub(r'<[^>]+>', ' ', txt); txt = re.sub(r'\s+', ' ', txt)
i = txt.lower().find('agent-to-agent')            # skip nav chrome via a body marker
print(txt[i:i+6000])
```
First attempt asked for `br` and returned 34,449 chars of compressed garbage (`LEN 34449` but mojibake) — the silent-success trap. Second attempt with `gzip, deflate` gave clean 20,857 chars. **Gate on a body marker, not length.**

Rebuild the raw in place, keeping the original frontmatter and only replacing the body (split on `"---\n", 2`), and tag the provenance in the body so nobody later mistakes it for a full scrape:
```
Written by Jack Limebear. Published Nov 27, 2026. (Body recovered via urllib on 2026-11-28
after the sitemap scraper's brotli decoder failed; marketing blog, nav chrome stripped.)
```
Value: the recovered body carried the run's only genuine gap — ElevenLabs stating ElevenAgents handles multi-agent handoffs **natively via `transfer_to_agent` + Workflows rather than through the A2A protocol**, plus the voice-vs-text MCP latency asymmetry. Both were absent from a 623-line `entities/elevenlabs.md`. Had we trusted the stub, the cycle would have been a false Takes=0.

**Generalize the probe**: any raw whose body starts with `Scrape failed:` is a rescue candidate. Run the urllib test before classifying it a skip.

## 3. Batch-skip decisions with empty `url` never enter `archive_index.json` — quantify it in the report

`archive_triage.py` dedups on each decision's `url` field. Batch-skip rows (a whole group of low-value files collapsed into one decision) legitimately carry `url: ""`, so:

```
{"candidates": 6, "new_archived": 6, "dedup_skipped": 0, "total_archive_urls": 3466}
```
6 newly archived but the umbrella index moved only +3 (3,463 → 3,466) — the 3 URL-bearing decisions indexed, the 3 URL-less batch rows did **not**. The dated JSON *is* the permanent "why dismissed" record, so this is correct behaviour, not a bug. But: those batch groups will be re-triaged by the next cycle.

Two consequences worth acting on:
- **Don't report `new_archived == candidates` as full dedup coverage.** Compare the `total_archive_urls` delta against the count of URL-bearing decisions and state the residual risk explicitly in the report ("2 batch-skip rows are URL-less → recorded in dated JSON only, may re-surface next cycle").
- If a batch group is worth cross-cycle dedup, **populate `url` on one representative member** (usually the single representative the upstream table enumerated, e.g. one Cohere fr/ko/de article) and name the rest in `reason_ja` with a grep recipe. Mixed approach used 11-28: the two ElevenLabs singletons + the representative Cohere URL got indexed; the 14-file non-AI row and the 8-file Cohere row stayed URL-less by design.

## 4. `repair_log_md_header.py` — default it as the FIRST log action; its italic check is stricter than reality

The header state on 11-28 was: L1 `# Wiki Log`, L2-3 blank, L4 first entry — the `_Log of all wiki changes. Newest entries at top._` italic line had been **stripped or buried by sibling health-fix/watchdog jobs**, and `grep -n "_Log of all wiki changes" wiki/log.md` matched only *inside* body text. My hand-written prepend guard (asserting `headers == [0]` and `italic == [1]`) exited 2, i.e. refused to run — which is what saved it.

The canonical repair script reported `header indices: [0] italic: None` and still produced a **correct** header block:
```
# Wiki Log
(blank)
_Log of all wiki changes. Newest entries at top._
(blank)
## [2026-11-28 18:35 UTC] dreaming wiki-ingest | ...
```
Post-verify cheaply, no full read:
```bash
grep -n "^# Wiki Log" wiki/log.md | head -3    # exactly one, at line 1
sed -n '1,6p' wiki/log.md                        # header, blank, italic, blank, your entry
git diff --stat wiki/log.md                      # ~+27/-0 for one entry; never large deletions
```

**Lessons**:
1. **Default the repair script as the FIRST log action every cycle**, never a hand-written prepend. Its italic check is stricter than the file actually is (it reported `None` because the on-disk line was gone — an exact-match check would also miss `  _Log of all wiki changes..._` with leading whitespace a sibling prepended), but it rebuilds the head from scratch so a wrong check is harmless. A hand-rolled prepend anchored on the italic line *fails* in exactly this state, and a prepend anchored on `lines[0]` silently corrupts the head.
2. A hand-written guard that **refuses to write** is a feature. Keep the structure assertion in any bespoke script even when the repair script is the default path.
3. The italic line is not durable — sibling `wiki-health-fix` / `wiki-watchdog-fix` jobs routinely strip, bury, or indent it (they ran twice today: `414e8da17`, `9287e9bd9`). Never assume header-block integrity from a prior cycle.

## 5. Vendor-batch dedup is per-URL, not per-vendor

The prior cycle's reference (`Fixing the front door to government`) verified ✅ covered with 5 specific-number greps, so it was excluded from the archive re-run decisions. But the *same vendor's sibling* — `what-is-agent-to-agent-communication`, a different URL published the next day — was genuinely uncovered. `grep -c` the prior article's numbers, then still walk the sibling list with `find wiki/raw/articles -name "*<vendor>_*"`. Same failure class as the documented multi-article reference pitfall, reached from the archive side.
