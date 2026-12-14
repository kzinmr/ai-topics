# Blog triage patterns — 2026-12-14 (run 20261214T101435Z)

Batch: 20 candidates. 18 from a single source, **Han, Not Solo (leehanchung.github.io)**, all
**2024-08 → 2025-03** posts (i.e. a back-catalog dump, not new content), plus 1 Simon Willison
link-blog and 1 xeiaso.net gadget post. Result: 2 take / 5 reference / 13 skip.

## Pattern 1: back-catalog dump vs. entity page that only covers the "famous era"

The author already had two rich entity pages (`entities/han-lee.md` 100 lines,
`entities/hanchunglee.md` 140 lines) — but both document **only the 2026 "Hidden Technical Debt
of AI Systems" series** (Agent Runtime / Agent Harness / Agent Evaluation Infrastructure, the
`E = {T,H,V,S,C}` taxonomy). Every 2024–2025 post was **unassessed backlog**, and neither entity
page's `sources:` list nor `log.md` mentioned any of the 18 files.

Lesson: an entity page looking comprehensive is **not** evidence that the author's whole corpus
is triaged. Compare the **date range of the raw batch** against the **date range of the sources
the entity page cites**. A batch whose URLs are all older than the entity page's earliest cited
post is backlog → triage each on its own merits, do not batch-skip on "author already documented".

This is the inverse of the usual batch-skip efficiency rule (single source, 5+ articles, entity
page confirms the topics) — that rule requires the entity page's documented topic list to
actually match the batch. Here it matched nothing.

## Pattern 2: old-but-evergreen method articles beat old-but-dated hype articles

Within one old batch the take/reference/skip split tracked **whether the article is a method or a
moment**:

- **Evergreen method → take/reference.** Statistical recipes (Spearman ρ / Kendall τ rank
  agreement, Cohen's κ, bootstrap CIs) and a first-party reverse-engineering record stay useful
  regardless of publication date.
- **Moment-bound hype commentary → skip.** "AI Winter Is Coming" (Sep 2024), "How Reasoning
  Tokens Work" (Oct 2024, right after o1), "Reasoning and Inference-Time Scaling" (Oct 2024),
  "What Semiconductor History Teaches Us About LLM Systems" — all superseded by 2026 pages
  (`concepts/test-time-scaling.md`, `concepts/post-training/`, `concepts/reasoning-models.md`,
  `concepts/automated-prompt-optimization.md`).

## Pattern 3: statistics-for-evals is a real coverage gap (greenfield candidate)

Wiki had **no rank-agreement statistics page**. What exists:
- `concepts/evaluation/judgment-list.md:88` — one-line Turnbull mention of "rank correlation
  metrics like Kendall's Tau" (mention ≠ coverage).
- `concepts/evaluation/llm-as-judge.md:190` — Spearman ρ values inside a BINEVAL/G-Eval table.
- `concepts/evaluation/evals-how-to-know-whether-an-ai-system-works.md` — covers **Cohen's κ**
  (raw 60% vs all-pass 57%, κ=0.15; ~0.6 to gate a release, ~0.8 to run unsupervised),
  **bootstrap CI** ("accuracy 0.700, 95% CI [0.583, 0.817]", Miller 2024) and the **detection
  floor** (60 cases ⇒ ~12-point resolution).

So κ and bootstrap were already covered **with better numbers** → reference, not take. Only rank
statistics were greenfield → take at ★★★★★. Always check the eval cluster before rating a
statistics article: `concepts/evaluation/evals-how-to-know-whether-an-ai-system-works.md` is the
de facto statistics page and pre-empts most naive "intro to eval stats" takes.

Recommended downstream: consider ONE consolidated `concepts/evaluation/inter-annotator-agreement-
statistics.md` (κ + τ + ρ + bootstrap CI) with Lee's articles as sources, rather than a
rank-only page — the four raws are one series (2025-03-01 / 03 / 12-23 / 08-11).

## Pattern 4: old Claude Code anatomy is a gap even inside a deep claude-code cluster

`concepts/claude-code/` has 19 pages, and `claude-code-source-patterns.md` (92 lines) is about
the **2026** modular-prompt architecture. Lee's "Poking Around the Claude Code Agent"
(2025-03-07, 34 KB) is the **March 2025 first-party anatomy** — `npm pack @anthropic-ai/claude-code`
→ `cli.mjs` 20 MB obfuscated single file → prettified with Claude Code itself (~200k lines,
public gist) → system prompts recovered from function returns; Sonnet 3.7 Thinking + Haiku 3.5
two-model split. Zero wiki references to it → ★★★★☆ existing-page update. A dense sub-cluster
does not mean every era of the product is covered; grep for the raw hash / version string.

## Pattern 5: Simon Willison link-blog with a prior same-topic entry → reference

`shot-scraper video` (Datasette Advent Day 13, Dec 13) is a 3-paragraph link blog. The same
feature was already covered at release (`entities/simon-willison.md:692`, Jun 30 2026 entry with
storyboard.yml + Playwright) and at `:1081` (webframe evaluation). Only new angle: "the YAML format
is designed to be easy for agents to write after reading `--help`". No standalone `shot-scraper`
tool page exists (only a comparison-table row in
`concepts/harness-engineering/agentic-workflows/rodney.md:119`). Reference to the author entity
page, not a new page. Check `grep -n shot-scraper entities/simon-willison.md` before treating
Willison tool posts as newsworthy.

## Non-AI skip

`xeiaso.net/blog/2026/bullying-works/` — 944 words on systemd slices limiting Chrome to 16 GiB +
an XKCD-386 Bluesky anecdote. No AI content; do not add to `entities/xeiaso-net.md` either.

## Builder-script note

`make()`-style helper with a positional `excerpt` argument: the last item in a literal list got an
extra `")` (`unmatched ')'` at line 187) — same family as
`references/newsletter-triage-2026-12-09-patterns.md`. `ast.parse` gate via terminal caught it
before execution. Also: the skip-loop helper passed bare filenames, so `raw_path` lost its
directory prefix — verify every `raw_path` with `os.path.exists()` after saving, not just JSON
parseability.
