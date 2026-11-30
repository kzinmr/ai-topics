# Newsletter Triage Patterns — 2026-11-30 (run 20261130T101215Z)

Batch: Lenny's Podcast "Coding is solved—now what do we do? | Simon Willison" (pub 10845),
The Signal "Jensen Huang Returns, Elon Musk Goes Orbital, Dario Amodei Speaks Up" (pub 293154),
Irrational Analysis "TomorrowX Irrational Recap + SMTC Earnings" (pub 1509468).
All three checkpoint bodies were 100% noise (OAuth/UUID redirects + play_card/like/comment/share UI).
Yield: 6 takes / 5 references / 8 skips (19 decisions incl. 3 batch-skip rows).

## 1. Irrational Analysis (pub_id=1509468) = semiconductor-finance newsletter → full batch-skip

`irrationalanalysis.substack.com` / @irrationalanalysis is a **semiconductor buyside finance
newsletter**, not an AI-tech publication. Even when it resolves to a 200-paragraph body
(202 paras, 618KB HTML), the content is investor commentary (iConnections conference recap,
Micron LTA/"SCA" take-or-pay skepticism, Cerebras Feldman earnings-call mockery, Samsung
thesis). Zero model/product/technical facts; external links only Wikipedia metaphor pages
(Moral patienthood, Jonestown). Subject-line tells: "Earnings", "Market Thoughts", "Recap",
ticker names (SMTC), "megapost", self-declared "low-effort filler post".
→ Batch-skip all 20 links as one row. HBM/LTA/disaggregated-inference themes are already in
`concepts/cerebras-disaggregated-inference.md`, `concepts/inference/`.

## 2. The Signal: essay-week vs roundup-week both yield ~4-6 takes (Nov 2026)

`thesignal.substack.com/p/{slug}` worked first try (208KB HTML, 55 paras, 24 external links) —
subdomain bypass still valid. Sections in this issue and coverage outcomes:

| Section | Verdict | Reason |
|---|---|---|
| Jensen return + Trump CNBC + $1.16T/$952B | reference | `events/nvidia-ceo-transition-2026.md` (updated 11-25) already has Zitrón primary detail incl. Trump campaign + market data |
| **Claude Ship** (beta: Claude reviews+approves PRs per team policy) | **take** | grep "Claude Ship" wiki-wide = 0 hits; app-layer (CodeRabbit) disintermediation evidence → `entities/anthropic.md` |
| **Claude Artifacts as Mac/Win desktop apps** | **take** | 0 hits in anthropic/claude pages |
| Dario Amodei Axios "AI must be governed democratically" | skip (folded) | policy framing; `entities/dario-amodei.md` MATCH/OVERWATCH covers his governance views |
| **FCC approves 1M SpaceX orbital DCs, "Starmind", Bastrop late-2027** | **take** → `concepts/space-gpus.md` | page stuck at Jan-2026 *filing* state, `updated: 2026-04-10` — **filed ≠ approved**; state-change coverage trap |
| OpenAI science lab (9 papers/day) | take ★★★ | VP≠VNP + ω=9/4 covered by `concepts/openai-math-preprint-race.md`/`complexity-theory-ai-breakthrough-2026-11.md`, but NEW: 35/322 GPT-6 proteins bound in lab, METR 7x pretraining-score acceleration, Pachocki contribution split |
| Alexandr Wang / Riemann proof | reference | Alpöge–Claude event already covered (`events/2026-11-20-alpoge-riemann-hypothesis-claude`); only Wang-citation angle is new |
| **Meta AI conversations → ads, no opt-out outside EU/UK/KR** | **take** → `entities/meta.md` | 0 hits; privacy/monetization structural fact |
| Labs buying vertical apps (Harvey/Hebbia) 2027 prediction | reference | X-origin unverified prediction — never take a rumor; supporting facts (Cursor $60B, Latham Nvidia) already covered |
| Alex Banks launches "IN AI" show w/ Anthropic | reference → `entities/alex-banks.md` | author-career update, page `updated: 2026-10-26` stale |

## 3. Lenny's Podcast Simon Willison episode → author-entity take, not skip

Pure-podcast pub_id=10845, but Simon Willison episodes carry substantive show-note theses.
This one (1h14m, "Coding is solved—now what do we do?") has claims absent from
`entities/simon-willison.md` despite the April "AI State of the Union" episode being there:
prompt injection "may be solved" (reversal of "impossible"), self-defined "AI mania",
"every engineer needs a marketing co-founder", 2027 predictions, "job changed more in the
past year than the rest of my 27-year career". → take ★★★ as limited show-notes enrichment
(audio itself unrecoverable). Do NOT auto-skip Lenny's when the guest is a tracked wiki entity —
cross-check the guest entity page for that specific episode first.
Prior Lenny's episodes appearing as reference links (AI State of the Union, Fei-Fei Li) → batch-skip.

## 4. Workflow notes

- Pre-run: latest inbox summary was yesterday's run (20261129T101046Z) → batch is fresh;
  prior `triage_latest.json` (11-29) stale. Same-day log.md had no newsletter-triage entry.
- All 3 posts resolved first-try via `open.substack.com/pub/{handle}/p/{slug}` (lenny,
  irrationalanalysis) and `thesignal.substack.com/p/{slug}`; script
  `/tmp/extract_substack_bodies_20261130.py` (standard curl + `<article>` `<p|h2|h3|li>` extraction).
- Builder via write_file→terminal with `ast.parse` gate; `"★" * stars` inside a `make()` helper
  did NOT trip the scanner this run when written via write_file (heredoc remains forbidden for CJK).
- `archive_triage.py newsletter --keep-reference` → 13 candidates, 1 dedup-skipped, path shows
  `/opt/data/.hermes/home/ai-topics/...` = symlink, verified with `readlink -f` (do not move).
- `git pull --rebase` fails with "unstaged changes" when sibling sessions have dirty
  `config/hermes/skills/` files → `git stash && git pull --rebase && git push && git stash pop`.
  (Simpler: just `git push` if branch is up to date.)
- Two stray `wiki/raw/articles/2026-11-30_nvidia_sec-*.md` files appeared (sibling sitemap
  job) — did NOT commit them; they are not this pipeline's output.
