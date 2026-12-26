# Dated newsletter-triage patterns — 2026-12-21

Session: `newsletter-triage` run_id `20261221T101031Z`, single newsletter
"Skydive." = **AI by Aakash** (Aakash Gupta, `aibyaakash.com`, Substack `publication_id=5747120`).

## 1. `make()`/`d()` helper + noise-loop item_id collision (silent take→skip downgrade)

When a helper `d(idx, ...)` stamps `item_id = f"{message_id}-{idx}"` and a separate loop
builds one skip per surviving raw-digest link:

```python
for i in noise:          # noise = ["1","6","7","8","9","10", ... "20"]
    decisions.append(d(int(i), f"Link {i} (Substack wrapper)", ...))
```

the skip loop silently OVERWRITES take/reference entries whose indices fall inside the
noise list — the dedup pass keyed on `item_id` keeps only the **last writer**, so a `take`
becomes a `skip` and the total count drops without any error.

**Observed (Dec 21 2026):** intended 7 takes / 4 refs / 16 skips → script reported
`decisions=20 take=6 ref=4 skip=10`. Links 6–9 (restack-comment, email-read-in-app,
subscribe-widget) collided with takes #6/#7 and references #8/#9.

**Fixes (either):**
- (a) exclude already-assigned indices from the noise list:
  `noise = [n for n in noise if n not in assigned_indices]`
- (b) assert uniqueness before saving:
  `ids = [x["item_id"] for x in decisions]; assert len(set(ids)) == len(ids)`

**Always** print `collections.Counter(x["recommended_action"] for x in decisions)` and
compare to the intended counts — a mismatch is the only visible tell.

## 2. Pre-run inbox summary can already be body-verified — but still read the body yourself

`~/wiki/raw/inbox/newsletter-ingest/{run_id}.json` occasionally carries
`stage: "newsletter-triage"` with a rich `rationale`, `importance`, `suggested_pages` and
`priority_order` (the upstream stage already scraped the canonical body and even quotes
verifiable claims). In this run its topic estimate was **accurate**, and it correctly
flagged all 20 raw links as Substack wrappers.

Still apply the BODY-READING MANDATE — do not decide from the inbox `rationale`:

```python
# write_file → /tmp/extract_<slug>_<date>.py ; terminal → python3 <path>
urls = ["https://www.<custom-domain>/p/<slug>",          # try custom domain FIRST
        "https://open.substack.com/pub/<pub>/p/<slug>"]   # fallback
for u in urls:
    r = subprocess.run(["curl","-sL","--max-time","25","-A","Mozilla/5.0 ... Chrome/120",u],
                       capture_output=True, text=True, timeout=35)
    art = re.search(r'<article[^>]*>(.*?)</article>', r.stdout, re.DOTALL)
    paras = [re.sub(r'<[^>]+>','',p) for p in
             re.findall(r'<p[^>]*>(.*?)</p>', art.group(1) if art else r.stdout, re.DOTALL)]
    if len([p for p in paras if len(p.strip())>40]) > 15:  # effectively free
        ...  # save to /tmp/, read with read_file
```

Custom domain (`www.aibyaakash.com`) worked on the first attempt — 519 KB HTML,
103 paragraphs / 18,138 chars. The `<article>` hrefs are also the cleanest map of the
newsletter's curated external links (filter `substackcdn`, `/redirect/`, `/app-link`,
`x.com/`, `aibyaakash.com/i/<post_id>/` section anchors).

## 3. Never copy inbox `suggested_pages` verbatim — it cannot see page DEPTH

The inbox proposed creating `wiki/entities/openai-skydive.md` ("no existing page").
In reality `concepts/openai/skydive.md` already existed (65 lines, created 12-15,
updated 12-18) covering the official announcement + HN thread + two OSS clones.
Correct decision: **★★★★☆ existing-page update**, not ★★★★★ new page.

Conversely the inbox missed two genuine greenfield gaps that grep found:
- `comparisons/voice-agent-landscape.md` — zero hits for "quick write"; no voice-tools
  comparison page in `comparisons/` at all → ★★★★★ new page (Skydive vs Claude quick
  write vs Wispr Flow vs Granola vs Speechify, plus the Menlo Ventures dual-backing of
  Wispr Flow and Anthropic conflict).
- `birch` / `swinnerton` → **0 hits wiki-wide** while the sibling event page
  `events/2026-11-20-alpoge-riemann-hypothesis-claude.md` exists → ★★★★★ new event page.

Workflow: grep every inbox `suggested_page` keyword in `entities/ concepts/ events/
comparisons/`, then read the matched page's section headings — a short page missing the
article's specific numbers is an update target, not an absence signal.

## 4. Cross-pipeline dedup verdicts for this batch (Dec 21 2026)

| Topic | Existing page | Verdict |
|---|---|---|
| Skydive hands-on (17×, OSWorld 11→2 min, Ari Weinstein ex-Apple Shortcuts/Sky, Jarvis 5P/3H/2F, 12 min = 7% weekly quota) | `concepts/openai/skydive.md` 65 lines | take ★4 (update) |
| voice-tool 4-way comparison + Menlo conflict | none | take ★5 (new) |
| xQc TTS prompt-injection near-miss / Vals AI Minecraft livestream cheating | `xqc` 0 hits; `vals ai` incidental only | take ★4 → `concepts/agent-safety.md` |
| Muse Video 2 arena ranks (Higgsfield #1, AA #1, 98-pt gap, open caught up Jul via MiniMax H3) | `concepts/muse-video-2.md` has specs, no ranks | take ★4 (update) |
| BSD rank conjecture (OpenAI) | 0 hits | take ★5 (new event, contested label) |
| 4-state frontier-model pause suit (+ CNBC URL in body) | absent | take ★4 (new event) |
| DeepSeek V4.1-Flash-1214 OpenRouter #2, 1/17 Opus 5.5 | `entities/deepseek-v4.1-flash.md` 88 lines, already has "1/15th cost" | reference ★3 |
| OpenAI Feb IPO / $1.25T / Anthropic $2.12T / pretraining block | both covered in depth | reference ★3 — **42% miss CONTRADICTS existing "~20% below forecast" → dated contested subsection, never overwrite** |
| Titanium / sovereign KR / Gemini Live Duplex 1 / Claude widgets / Perplexity / Irregular | mostly stub-covered | reference ★3 |
| Freefall OSS clone | `skydive.md` already lists OpenSky + divemakeup | reference ★3 (append a 3rd bullet) |

## 5. Notes
- `archive_triage.py newsletter --keep-reference` → `candidates: 14, new_archived: 1,
  dedup_skipped: 13` (the 10 wrapper links share the canonical URL, so 13 dedup against
  the index; the 4 references were already indexed from a prior run). Expected, not an error.
- Commit `0db6898d5` also swept 10 unrelated `raw/articles/` files staged by a sibling
  pipeline — harmless, but check `git show --stat` after committing so you can report
  accurately about what your own run changed.
- `git add -A wiki/` passed both pre-commit hooks (triage JSON is the only new artifact;
  no CJK written into non-`raw/` pages because this job does not edit pages).
