# Dreaming group-stage: saturation with a single non-AI reference (2026-12-01)

Validated run `20261201T180015Z` (10 RSS articles, 2026-11-24→12-01). Outcome: **0 takes, 1 reference, 9 skips** — a textbook saturation day that still produced a reference, and group-stage staging that excluded log.md. Two durable lessons.

## Lesson 1 — A single reference can be a NON-AI topic when it's a recurring author-roundup series

All 4 AI-relevant articles were already consolidated by the morning pipelines (verified at line level — see table below). The sole `reference` was **nesbitt.io "This Week in Package Management: 28 Nov 2026"** — a *non-AI* weekly roundup — kept as a reference because it carried a specific unfixed **supply-chain security CVE** (Hex.pm RCE CVE-2026-129514 via `__struct__` key injection before routing/auth; Composer GHSA-374h-4mh9-7rpm bypass).

Detection rule: **a recurring weekly/digest series from a tracked author is a coverage gap if the author's entity page's latest entry predates the issue.** The weekly-roundup pattern that usually means "skip" becomes `reference` when the latest issue contains specific, dated, unfixed security or technical CVE data the entity page hasn't accumulated yet.
- Probe: `grep -n "this-week-in-package-management\|this-week" entities/<author>.md` and `grep -n "updated:" entities/<author>.md` — compare the latest ingested issue date against today's.
- Here `entities/andrew-nesbitt.md` had roundups through 2026-11-21 but NOT 11-28 → genuine gap → `reference` (candidate_wiki_path = `entities/andrew-nesbitt.md`), low-priority entity enrichment delegated to `dreaming-wiki-ingest`. This is the AI-adjacent supply-chain-security / agent-skill-supply-chain-attacks context that justifies keeping a non-AI roundup.

## Lesson 2 — Group-stage (triage-only) Takes=0 staging: EXCLUDE log.md

When the cycle is **verification-only** (all 4 AI candidates ✅ already covered, the 1 reference delegated to the downstream `dreaming-wiki-ingest`, no page created/updated by THIS job), the ONLY output is the archive JSON + index. Stage those two files explicitly and **do NOT prepend a log.md entry** — there is no wiki content change to record at group stage; the downstream `dreaming-wiki-ingest` owns the log entry once it applies (or confirms) the reference.

```bash
git add wiki/raw/archived/triage/dreaming/<date>_<run_id>.json \
        wiki/raw/archived/triage/archive_index.json
git commit -m "dreaming: group triage <run_id> (0 takes, N refs, M skips; saturation)"
```

This differs from the existing `references/dreaming-saturated-day-commit-pattern.md` (which stages log.md because that variant's cycle DID record a saturation verification entry). Discriminator: did THIS job touch any wiki content page or write a verification narrative worth logging? Group-stage triage-only → no, exclude log.md.

## Already-covered verification table (the 4 AI candidates)

| Candidate | Real page (verified by line refs) |
|-----------|-----------------------------------|
| "Your LLM Judge Is Hallucinating Too" (ZoomInfo, AI Engineer) | `concepts/evaluation/llm-as-judge.md` L244-291 — "Judge hallucination as a named failure (AI Engineer, Nov 2026)" section: story-vs-receipts, 1,081-recurrence/caught-once, fixed yes-no rubric |
| "Autocomplete for Actions: System One" (Workday, AI Engineer) | `concepts/system-one-models.md` (updated 2026-11-29), raw in sources; System One/Jev thesis covered |
| "Just pick the smarter model" (Goedecke) | `entities/seangoedecke-com.md` L629-672 — dedicated section created TODAY by blog-wiki-ingest |
| "The Shaving of Yaks" (Giles Thomas) | `entities/gilesthomas.md` L210-219 — "Blog Cadence vs Yak-Shaving / Weight-Tying Training Difficulty" section (updated 11-30) |

## Tool-usage confirmation (already known, re-confirmed)
- `tirith:pipe_to_interpreter` blocks `python3 script.py | python3 -c "..."` too, not just `cat | python3` — for archive output verification, just run the archive once and trust its printed `total_archive_urls` + `git status` for the landed file, don't pipe the JSON to a parser.
- Prior-cycle "already covered" signal: the **same AI Engineer talk pair + Goedecke piece appeared in the prior consumed triage** `20261129T180328Z` (log.md dreaming wiki-ingest entry). Cross-cycle recurrence of a talk/article is a strong "already covered" tell — grep `triage_latest.json` history and log.md for the article's raw basename.
