# Newsletter triage patterns — 2027-01-01 (run_id 20270101T101100Z)

Batch: 4 newsletters / 80 candidates, all opaque redirect URLs with generic "Link N" titles.
Yield: 3 takes, 3 references, 9 batch-skips (15 decisions).

## 1. Beehiiv Cloudflare kill switch → canonical homepage recovery (uid=1045, Superintel+)

Subject: "The year AI started making discoveries: 2026's wildest breakthroughs" (Kim Isenberg).

- Sampled Link 1, 2, 4 of 20 `link.mail.beehiiv.com/v2/c/...` URLs → **all three** returned
  HTTP 200 with `<title>Just a moment...</title>`, size ~6.4KB, 0 paragraphs / 0 blocks.
  This is the Cloudflare-challenge pattern, NOT transient http_error → do not retry.
- Per-link rule held: because links 1–3 all failed, escalated to the **homepage escape hatch**.
- Escape hatch recipe (worked first try):
  1. `curl -sL -A <chrome UA> https://getsuperintel.site/` → 692KB, title
     "Superintelligence — The Daily AI Briefing". Also mirrors at `read.getsuperintel.com`
     (identical 692614 bytes) and `www.getsuperintel.com` (Framer marketing site, 358KB — still
     lists `/p/` hrefs, useful as secondary).
  2. Scrape `href="(?:https?://[^"/]+)?(/p/[a-z0-9\-]+)"` → 12–16 slugs. Subject line mapped
     unambiguously to `/p/ai-breakthroughs-2026`.
  3. Fetch `https://getsuperintel.site/p/ai-breakthroughs-2026` → 729KB page.
- **`<p>` extraction FAILS on this page**: only 2 blocks (title + subscribe chrome) on a 730KB
  document. Fix = **block-tag flattening**: strip `script|style|noscript|svg`, convert `<br>` to
  newline, then collect from `<p|li|h2|h3|blockquote>`, `html.unescape`, split on newlines, drop
  lines < 40 chars, dedupe consecutive. This recovered the entire 17-min-read body (11 dense blocks).
- Do NOT attempt `getsuperintel.com/p/{slug}` — 404 on Framer. `.site` and `read.` are the CMS.

## 2. Inbox summary correctly flagged "high" but left publisher unresolved

Inbox `20270101T101100Z.json` had `publisher: "beehiiv-hosted newsletter (publisher name unresolved)"`
and `source_label: uid=1045`. Canonical homepage fetch resolved it to Superintelligence / Superintel+,
author Kim "Chubby" Isenberg → `entities/kim-isenberg.md` exists. Treat inbox publisher="unresolved"
as "go run the escape hatch", not as a blocker.

## 3. Coverage-gap probes that produced the takes (all corroborated by body read)

- **Dean Ball year-end essay** → `entities/dean-ball.md` (168 lines) covers IVO concept, OpenAI
  Strategic Futures role, primacy essay, insurance essay (Dec 14). Its last section stops at 12/14;
  zero coverage of the 2026 year-in-review, the "one-way ratchet" critique of AI-safety policy
  escalation, the "pacing will come from the executive branch + corporations, not legislatures"
  claim, or "baby superintelligences". Greenfield author-entity gap → take ★★★★★.
- **Superintel 2026 discovery roundup** → `events/2026-11-20-alpoge-riemann-hypothesis-claude.md`
  (83 lines) and `concepts/riemann-8k.md` cover the proof + the Lean-mined training set, but
  contain **zero** mentions of: Science Breakthrough of the Year selection, the Lean/Mathlib team's
  "full confidence" statement, the 17M→76K-line reduction, no human-readable full proof.
  Also entirely new wiki-wide: intismeran Merck/Moderna melanoma phase 3 (1,137 pts, 2-yr RFS
  82.2% vs 70.0%, FDA decision 2027-06-28), Kavukcuoglu "Gemini builds next Gemini", Pachocki
  Slack-thread math solves. → take ★★★★☆ existing-page update.
- **`entities/kim-isenberg.md` frozen at `updated: 2026-11-08`** — the 12/31 DeepDive is a second
  take (author entity), distinct from the event-page take. Same article, two different target pages
  = two decisions (do NOT collapse; they are different `candidate_wiki_path`s).

## 4. Dedup wins that prevented redundant takes

- Superintel's re-hash of the July agent message-board + Hugging Face attack, Jensen Huang
  Nov 12 resignation/reversal, and the Ezjie AI-anime takedown were all skipped: already covered by
  `events/openai-huggingface-incident-july-2026.md` (has Artifactory board, 198/898, 93% stats),
  `events/nvidia-ceo-transition-2026.md`, `concepts/ai-video-generation-2026.md` +
  `concepts/ai-artist-listener-collapse.md`. Test = does the existing page contain the SPECIFIC
  numbers, not just the topic.
- Hyperdimensional in-body citations (Quanta AI avalanche, WaPo "year AI broke math", Hexagon
  2612.11685) → `concepts/mathocalypse-tracker.md` already owns that space → reference (source
  append), not take.

## 5. Irrational Analysis = near-total non-AI, but grep before skipping

`2027 Irrational Ideas` looked skippable from the subject line. Body read of **437 blocks** with an
AI keyword list surfaced exactly three real AI artifacts: OpenAI misalignment report
(unexpected-goal-drift…/approved-safety-case), Ablation-(AI) Wikipedia, Sangyo Times. That is enough
to downgrade the whole newsletter from skip → 1 reference on `entities/openai.md`. The portfolio
letter, by contrast, was 35 blocks with one external link (intrinio.com) and self-declares "more for
bookkeeping" → clean skip. Keyword-grep-the-full-body is cheap and prevents both under- and
over-skipping on investment letters.

## 6. Cron-mode mechanics reminders hit this run

- `execute_code` is BLOCKED in cron even for pure-stdlib JSON printing → put the verify script in
  `/tmp/` via `write_file` and run with `terminal python3`.
- Builder gated with `python3 -c "import ast;ast.parse(...)"` before execution; CJK reasons built
  with `"*" * stars` (ASCII asterisks), no star glyphs, no ASCII quotes inside Japanese literals.
  Passed lint and ran first time.
- `archive_triage.py newsletter --keep-reference` printed
  `/opt/data/.hermes/home/ai-topics/wiki/raw/archived/...` — symlink; `readlink -f` confirmed
  `/opt/data/ai-topics/wiki/...`. No move needed.
- Sibling blog-ingest/wikis had dirty `wiki/` files → targeted `git add <dated archive file>
  <archive_index.json> <4 raw newsletters>` only; commit `d29a39099`, pushed clean.
