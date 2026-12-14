# Newsletter triage patterns — 2026-12-03 (run 20261203T101300Z)

Batch: 4 newsletters / 80 raw links → 8 decisions (2 take, 2 reference, 4 skip-batch).
Sources: Irrational Analysis (Marvell/Lumentum + Credo 4QCY26), Interconnects Podcast #21
(Nathan Lambert + Florian Brand), beehiiv Amazon-Ergo digest (uid=965), Vanishing Gradients
(Hugo Bowne-Anderson & Hamel Husain).

## 1. Both dedup anchors stale at once → resolve directly, don't stall

On this run TWO cross-reference aids were simultaneously stale:

- `~/wiki/raw/inbox/newsletter-ingest/` newest file was `20261202T101051Z.json` — a summary of
  the *previous* day's batch (different subjects entirely: Simon Willison code-driven
  illustrations, Claude/post-quantum, Ben's Bites, Lenny's). It contained zero rows for any of
  today's 4 message_ids.
- `${HERMES_HOME}/cron/data/newsletter/triage_latest.json` carried `checkpoint_run_id`
  `20261201T101623Z` (Dec 1).

Checklist that worked (do it in this order, ~2 tool calls total):

1. `ls -lt ~/wiki/raw/inbox/newsletter-ingest/ | head -5` — read the newest filename, compare
   its date against **the `date` field of the candidates**, not today's date. Candidates are
   yesterday's mail (`date: 2026-12-02`) collected today.
2. Read the newest summary and grep it for the candidates' `message_id` values. **Filename date
   matching ≠ batch coverage.** If no message_id matches, the summary is a different batch →
   treat as absent.
3. `python3 -c "...print(d['checkpoint_run_id'])" triage_latest.json` — if it differs from the
   current `run_id`, the batch is FRESH and must not be skipped as already-triaged.
4. When both are stale: skip the inbox-priority-planning step entirely and go straight to URL
   resolution. Do not attempt IMAP re-fetch here — these were Substack, not beehiiv-403.

## 2. All-Substack batch: one script resolves every post

When every newsletter in the batch is Substack (no beehiiv), skip per-URL `web_extract` and run
ONE script that curls all post URLs and extracts JSON-LD + `<article>` paragraphs in a single
pass. 3 posts → 3 curl calls, full bodies (55 / 85 / 43 paragraphs), no LLM-summarization
truncation. Post URL is reconstructable from any candidate's `app-link/post?publication_id=...`
or from the `open.substack.com/pub/{handle}/p/{slug}` link without needing the token.

```python
import re, html, json
for i in (1,2,3):
    h = open(f"/tmp/nl_{i}.html", encoding="utf-8", errors="ignore").read()
    for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
        try:
            d = json.loads(x)
            if isinstance(d, dict) and d.get('headline'):
                print("HEADLINE:", d['headline'], "FREE:", d.get('isAccessibleForFree'),
                      "AUTH:", [a.get('name') for a in d.get('author', [])])
        except Exception: pass
    a = re.search(r'<article[^>]*>(.*?)</article>', h, re.S)
    body = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', a.group(1) if a else h, flags=re.S)
    ps = re.findall(r'<(?:p|h1|h2|h3|li|blockquote)[^>]*>(.*?)</(?:p|h1|h2|h3|li|blockquote)>',
                    body, re.S)
    txt = [html.unescape(re.sub(r'<[^>]+>', '', p)).strip() for p in ps]
    print("\n".join(t for t in txt if len(t) > 40)[:6000])
```

Use a desktop UA header. Sizes 300–430 KB returned HTTP 200 for `irrationalanalysis`,
`robotic` (Interconnects), `hugobowne` — none Cloudflare-challenged.

## 3. Author-entity "series section" is a take signal (podcast/episode numbering)

`entities/nathan-lambert.md` (430 lines) has an "Interconnects Newsletter & Media" section
documenting Podcast **#18** and **#20** in depth. Podcast **#21** was absent. When an author
entity page maintains a *numbered series* section (podcast episodes, newsletter issues, essay
installments), the highest-value enrichment is almost always **the newest installment** — grep
the page for the episode/issue number, not just the topic keyword. Topic-keyword grep would have
false-positived here (Ergo/Inkling/Nemotron all appear elsewhere in the wiki) and produced a
wrong skip.

Corollary: for interview/podcast takes, rate on the *concrete numbers the transcript carries*
(AA v5 score ~38, "6 months behind GPT-5.5", "Nemotron 4 Super Q1 2027", the license-split
taxonomy) — those are what the entity page lacks, not the topic name.

## 4. Multi-word coined-phrase grep is reliable where single keywords lie

Coverage check pattern that decided the Vanishing Gradients take:

```bash
for k in "PostTrainBench" "benchmark-industrial" "transition failure matrix" \
         "error discovery" "revenue-sharing license" "Marvell" "Credo"; do
  printf "%-28s " "$k"; grep -ril "$k" entities/ concepts/ events/ comparisons/ | head -4; echo
done
```

Single keywords mislead (`"Neon"` hit 5 pages, `"Ergo"` hit 10 pages — all substring/false hits
from "ergonomic" and unrelated model names). Distinctive multi-word coinages
(`benchmark-industrial`, `transition failure matrix`) returned **0 hits** and correctly
identified greenfield. Use both: single keyword for breadth, coined phrase for the greenfield
verdict. Pair with `find -iname` per the existing stub-page pitfall.

## 5. Substack noise counts for the batch-skip `body_excerpt`

The batch-skip entries carried exact counts of each noise class (9 `play_card*` variants, 2
`redirect/2/eyJ`, 3 `redirect/UUID`, @author profile, submitLike/post-comment/share/
restack-comment/email-read-in-app). This is cheap to produce from the candidate array and makes
the skip auditable — downstream can spot-check that nothing substantive was swallowed. Keep the
counts in `body_excerpt` for skip rows, not just a generic "substack UI noise".

## 6. No-new-page references: pick the adjacent existing page, don't create

The Irrational Analysis semiconductor/OCS piece was genuinely technical but outside the wiki's
LLM/agent/tooling center of gravity. Correct move was `reference` → 1-paragraph addition to
`concepts/ai-bubble-economics.md` (which already mentioned "Irrational Analysis"), *not* a new
`concepts/marvell-lumentum-merger.md`. Heuristic: AI-datacenter-interconnect / semiconductor
earnings content = reference tier at best; check whether an economics/infrastructure page
already cites the publication.

## 7. Archive stdout path looks nested — it's a symlink (again)

`archive_triage.py` printed
`/opt/data/.hermes/home/ai-topics/wiki/raw/archived/triage/newsletter/...`.
`readlink -f /opt/data/ai-topics/.hermes` → `/opt/data/ai-topics/.hermes`; the file landed
correctly and committed fine. Do not "fix" the path.

Commit + archive ran clean: `6ccf92c0d`, 3559 total archive URLs, targeted `git add` of only the
archive JSON, `archive_index.json`, and the 4 raw newsletter digests.
