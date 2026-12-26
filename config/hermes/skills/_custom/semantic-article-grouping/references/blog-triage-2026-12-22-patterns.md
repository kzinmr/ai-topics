# Blog triage 2026-12-22 — frontier-model release greenfield detection

Run `20261222T100053Z` (20 candidates → 3 takes / 3 refs / 14 skips).

## Core pattern: generation-string vs family-name grep for model releases

A NEW frontier model version (Claude Opus 5.6 / Sonnet 5.6, released 2026-12-21) had
**zero coverage across the entire wiki** even though adjacent pages were rich:

- `grep "Opus 5.6\|Sonnet 5.6"` across `entities/ concepts/ events/` → **0 hits**
- BUT `entities/simon-willison.md` was packed with mentions of the OLD generation
  (`GPT-5.6 Sol`, `Claude Fable 5.2`) — a keyword grep on the FAMILY name
  ("claude", "opus", "fable") returns noisy false-positive "covered" signals.
- `concepts/claude/` contained `fable-5.md`, `opus-5.md`, `opus-4-8.md` … up to 5,
  but NO `opus-5-6.md`. The 5.6-generation page simply never existed.

**Rule:** for a model release, grep the EXACT generation/version string
(`"Opus 5.6"`, `"Sonnet 5.6"`), not the family name (`"opus"`, `"claude"`). A page that
cites an earlier generation of the same family does NOT cover the new one. Old-generation
saturations in author pages are a false-positive coverage trap.

## Sibling backlash cluster ≠ release page (the gap this session found)

The Anthropic pretraining-block story had a *full ecosystem* of reaction pages created by
the trending pipeline the day before:
- `concepts/mitnc-no-claude-license.md` (MITNC-1.0, HN 1955)
- `concepts/dumpclaude-cancel-claude-campaign.md`
- `concepts/anthropic-ai-rd-safeguards-pretraining-blocks.md` (updated 2026-12-21)
- `concepts/claude-ml-task-refusal-reports.md`

…but the **model release itself** (Opus 5.6/Sonnet 5.6 capabilities, AA Index score,
hands-on) had no page. The backlash cluster documents only the *controversy side*. A model
release that is "overshadowed" by a policy story still needs its own release page. Test:
does the release's OWN data (benchmarks, pricing, hands-on) live anywhere? Backlash pages
listing the model name in passing ≠ release coverage.

## Dormant raw as a free seed source

When creating a new model-release page, grep `raw/articles/` for the EXACT version string —
a raw saved months earlier by another pipeline may be uncited by every wiki page and become
a free seed source. Here `raw/articles/2026-11-28_testingcatalog_claude-opus-5-6-ab-route.md`
(early leaked-route sighting) sat in raw/ for ~3 weeks cited by **no page** — appended to the
take's `reason_ja` as a suggested source for the downstream ingest.
Command: `grep -rin "<version string>" raw/articles/ | head` then check each hit is cited
somewhere (`grep -rl "<raw filename stem>" entities/ concepts/ events/`).

## Cross-pipeline pre-run awareness (informational, no action)

At blog-triage time (10:00 UTC) the newsletter-ingest pipeline had ALREADY dropped two raws
matching the same story (How I AI Opus 5.6 review, "The next Claude won't help outsiders
build AI like Claude"). These are downstream `newsletter-wiki-ingest`'s to process — blog
triage does NOT consume them, but the take's `reason_ja` should flag the duplicate topic so
the downstream doesn't create a second Opus 5.6 page. Check `wiki/raw/newsletters/` for the
model's subject string before committing a greenfield new-page claim.

## Entity↔entity integration gap (Together AI × SkyPilot)

Company-partnership announcement: `entities/skypilot.md` had zero "together" mentions AND
`entities/together-ai.md` had zero "skypilot" mentions — a bidirectional 0-hit is a strong
take signal for an existing-page update. Benchmark numbers in the raw (NCCL bus bw 451 GB/s)
justified take over reference.

## Builder sanity (already in SKILL.md, reconfirmed)
`write_file`→`terminal` builder gated with `python3 -c "import ast;ast.parse(...)"` before
run; ASCII `"*"*stars` not `★`; `None` not `null`; dedup by `item_id` not URL (would collapse
blog-1 + blog-2 which share the `concepts/claude/opus-5-6.md` target path). Targeted `git add`
of only the archive files — left the sibling newsletter-ingest pipeline's uncommitted
`raw/newsletters/` files alone.
