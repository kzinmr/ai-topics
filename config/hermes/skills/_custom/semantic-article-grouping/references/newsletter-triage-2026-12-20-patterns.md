# Newsletter triage patterns — 2026-12-20 (run 20261220T101033Z)

Batch: 4 newsletters, 79 decisions (2 take / 1 reference / 76 skip). Yield 2 takes from a small batch.

## 1. Custom-domain Substack direct fetch beats open.substack.com (both rich bodies)

For Substack articles, `curl` the publication's **custom domain** `/{slug}` path directly — NOT `open.substack.com/pub/{pub}/p/{slug}`:

| Publication | Working URL | Result |
|---|---|---|
| Interconnects (Nathan Lambert) | `https://www.interconnects.ai/p/anthropics-guardrails-against-open` | 228KB, `<article>` → 39 substantive `<p>` |
| SemiAnalysis | `https://newsletter.semianalysis.com/p/chinas-west-texas-inside-inner-mongolias` | 311KB, 58 `<p>` free-preview (despite paywall) |
| AI Weekly | `open.substack.com/pub/aiweekly/p/...` | worked (143KB, 3 `<p>`) |
| AI Weekly (aiweekly.com) | `https://www.aiweekly.com/p/...` | 251KB but "Please check the URL" error page — **custom domain failed, open.substack worked** |

So: try custom domain first for editorial pubs (interconnects.ai, newsletter.semianalysis.com), fall back to `open.substack.com` for aggregator pubs. JSON-LD `<script type=application/ld+json>` returned EMPTY (`{}`) for BOTH Interconnects and SemiAnalysis — the `<article>`/`<p>` extraction is the reliable body path, not JSON-LD (consistent with existing caveat). Filter `<p>` to `len > 40` chars to drop nav chrome.

## 2. "Event page captured official position ≠ author's rebuttal captured" (NEW coverage-gap variant)

`concepts/anthropic-ai-rd-safeguards-pretraining-blocks.md` existed (52 lines, `updated: 2026-12-19`) capturing Anthropic's **official** Dec-18 "Expanding safeguards on AI research" announcement + the HN hypocrisy thread. But Nathan Lambert's Interconnects essay rebutting it was NOT in that page, and not in `entities/nathan-lambert.md` either. Genuine take → author-entity enrichment.

The rebuttal carried **author-specific arguments the official-source page structurally cannot hold**: compute-multipliers-are-ideas-and-uncontainable, "10-20 labs within a year of the frontier" diffusion estimate, anti-China posture critique (the "can Dario write anything without shoehorning China" meme), summer frontier-lab security-incident → "secrets already leaked" argument, "knowledge won't be solved by one company in San Francisco", and the "internal models aren't limited" self-contradiction.

**Test**: when a fresh article critiques/analyzes an event whose *official* concept page already exists, do NOT skip on "event covered". Grep the **author's entity page** for the article's distinctive coined terms. Zero hits + concrete novel framing = take as author-entity enrichment with `[[concepts/<event>]]` wikilink. This is the "opposing-thesis / author-perspective" family (cf. existing "covered trend ≠ covered counter-trend").

## 3. Same-author second-visit with hard new numbers = existing-page update take

`concepts/china-datacenter-buildout.md` existed (81 lines, `updated: 2026-11-08`, created from the *Nov 7* SemiAnalysis "We Visited China's Stargate" free preview). The Dec-20 follow-up "China's West Texas: 34GW" is the **same author / same region / later report** and materially supersedes the page's numbers:
- page says "25GW of announced projects" → report says **Inner Mongolia 34GW committed, Ulanqab 25GW (was 10GW in 2025), Horinger 9GW**
- new: 34GW delivery breakdown (4 delivered / 4 under construction / 7 announced), live capacity 3× 2026→2028, $0.055/kWh, Mengxi independent grid, 228m world's-tallest cooling tower, Alibaba Zhenwu M890 supernode in Ulanqab, Ulanqab 2.1ms from Beijing

**Test** (extends the existing same-event dual-source pattern): same publication re-covering a region/topic the page already covers → grep the page for the report's SPECIFIC new figures (the "34GW" string, the new operator/model names). If absent → take as existing-page update (bump `updated`, add dated subsection), NOT skip. Note both reports are paywalled — the free preview is what's fetchable; capture free-portion numbers.

## 4. beehiiv uid=1021 — whole-batch Cloudflare "Just a moment..." + no inbox summary

Amazon "open model" beehiiv digest: sampled Links 1,2,3,4,6,9 — **ALL** returned 6334-byte Cloudflare "Just a moment..." interstitial (per-URL CF kill-switch did NOT help here — unlike uid=438 where Link 2 cleared). No inbox pre-triage summary for 2026-12-20 (latest was 20261218T101018Z). Degraded path: subject line "Anyone can download Amazon's new AI model. So what does 'open' actually mean?" → Amazon Ergo open-washing discussion. `concepts/amazon-ergo.md` (90 lines) already covers open-washing / $20M clause / 1.1T MoE comprehensively → ★☆☆☆☆ skip, do NOT force a take on unreachable body. Matches existing expired-token/CF sub-case guidance; this run confirms the "test one link → if ALL 1-3 challenged, assess at topic level → grep existing concept page" path with a real Ergo example.

## 5. Cron execute_code subprocess block reconfirmed (expected, not a bug)

`execute_code` with `subprocess.run` was BLOCKED ("cron jobs run without a user present to approve"). The documented `write_file → /tmp/script.py → terminal python3` path works. CJK builder gated with `ast.parse`-equivalent lint passed clean (no em-dash/ASCII-quote issues). archive_triage.py: 77 candidates → 2 new_archived / 75 dedup_skipped (UI links already in index from prior runs — normal for a 4-newsletter batch where ~75 are recurring substack chrome).
