# Newsletter Triage Patterns — 2026-11-28 (run 20261128T101929Z)

Batch: 2 newsletters (SemiAnalysis Substack uid=947 "AWS Challenger: Trainium3 Inference and Microarchitecture Deep Dive", beehiiv uid=948 "Nvidia halts AI server shipments to Southeast Asia"). Yield: 1 take / 1 reference / 22 skips.

## 1. SemiAnalysis direct-curl recovery — confirmed again, no paywall

`curl -sL https://newsletter.semianalysis.com/p/{slug}` returned HTTP 200 with a 746KB page; 87+ substantive `<p>` paragraphs extracted with a plain regex strip. No paywall overlay, no Cloudflare. This is now the reliable FIRST path for SemiAnalysis articles (publication_id=6349492) — do NOT bother with `open.substack.com` first.

Extraction recipe (cron-safe, write_file → terminal):
```python
html = curl -sL with browser UA
paras = [strip_tags(p) for p in re.findall(r"<p[^>]*>(.*?)</p>", html, re.DOTALL)]
keep = [p for p in paras if len(p) > 60]   # drop chrome
import html as H; p = H.unescape(p)         # &#x27; etc.
```
The JSON-LD is embedded inside the first `<p>` (SubscribeSign-in blob) — headline/description parsing still works via the ld+json regex.

Save the recovered body as a durable raw file: `wiki/raw/newsletters/{date}-{slug}-full-body.md` with frontmatter (title, date, source URL, publication+post_id, author, access note, tags: [newsletter, raw]). Commit it same session — downstream wiki-ingest re-reads it instead of re-fetching.

## 2. Coverage-gap test for model/hardware-release articles in existing clusters

The Trainium3 take passed because: `concepts/custom-ai-silicon.md` covered only the Oct 2026 TRAINING-side SemiAnalysis piece, and `concepts/ai-benchmarks/agentx-inferencex.md` only the Aug 2026 CUDA-moat side. The article's specific numbers (73.5% vs 53% profit margin at p90 135 tok/s, 144GB HBM Short King, 17% of Blackwell FP4 flops, DGE/TMA comparison, Neuron profiler praise from Anthropic) appeared NOWHERE in the wiki. Test remains: does the existing page contain the SPECIFIC numbers/claims? Cluster pages existing ≠ release covered.

## 3. beehiiv expired-token: per-SOURCE, per-batch verdict OK with 5-link sample

All 20 v2/c links (uid=948, ~15h after send) returned 403 consistently. Sampled Links 1-5 via curl `-o /dev/null -w "%{http_code}|%{url_effective}"` (cheap, no body download) — all 403 with no redirect chain → token-expiration verdict for the batch, no retry. Consistent with the "test ONE link, decide the batch" guidance; 5-link sample adds confidence when the inbox summary is absent.

## 4. DDG html search returns HTTP 202 challenge under cron curl — do not rely on it

`curl https://duckduckgo.com/html/?q=...` returned HTTP 202 with zero result anchors (bot challenge). This blocked the "identify the news story behind a 403'd beehiiv headline" workaround. Future sessions: skip DDG-html via curl in cron; if headline identification matters, use web_search tool if available, else degraded subject-line path.

## 5. Missing inbox summary for current batch (normal)

`~/wiki/raw/inbox/newsletter-ingest/` carried only a `-triage.json` from the PREVIOUS day's run (uid=945/946), nothing for the current checkpoint. This is the normal degraded path — proceed with URL resolution + subject-line assessment, do not stall.

## 6. Batch-skip rows for digest chrome

Represent all ~15 Substack chrome links (author profiles, like/comment/share, read-in-app, redirect/2 OAuth, redirect/UUID) as ONE batch-skip decision row anchored on item 3, plus a separate row for the redirect/2 OAuth link. Represent all 20 unresolvable beehiiv links as one main skip row (item 1, full reasoning) + compact per-item rows citing the sampled 403. Keeps decisions array at 24 without losing per-item dedup coverage in the archive (archive_triage.py --keep-reference ran clean, index grew to 3463).
