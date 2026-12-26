# Neon vs Opus: we measured what benchmarks can't tell you — Cognition (17 Dec 2026)

Source: https://devin.ai/blog/neon-vs-opus
HN: https://news.ycombinator.com/item?id=51030851 (566 points, 208 comments, posted 2026-12-23)
Author: Cognition (Devin team), 10 min read, December 17, 2026.
Capture: primary server-rendered. Confidence: medium (vendor-reported A/B on own product traffic; not independent).

## Claim

Cognition is now routing Gemini 4 Neon into Devin's harness for many tasks previously sent to Opus 5.5. Gemini 4 Neon and Opus 5.5 score similarly on coding benchmarks, yet many users report a better experience with Neon.

## Method

Routed a portion of non-enterprise Devin sessions to Neon where they would normally pick Opus. Assignments random at first, Neon share increased as confidence grew. Session quality measured by per-session signals: some from metadata (PR merged? session length?), the rest scored in aggregate by an LLM judge:
- **completed** — was every explicitly-requested part done? (delivered-something-but-left-part-open = only partially completed)
- **user correction** — count of user messages saying Devin did/said/produced something wrong ("no, I meant the other endpoint")
- **scope overreach** — complaints about doing things not agreed to (opening a PR, changing extra files, picking an approach)
- **blocked externally** — model stopped to wait for user/third-party input

## Headline results (relative change Opus 5.5 → Neon)

| Signal | Change |
|---|---|
| Sessions with explicit frustration | −9.4% |
| Sessions with a user correction | −7.5% |
| Scope-overreach complaints | −22.1% |
| Under-delivery complaints | −17.3% |
| Completed | +4.8% |
| Not completed | no difference |
| Blocked externally | −10.3% |
| Sessions with a merged PR | +4.4% |

Users on Neon were less frustrated, corrected Devin less, and shipped more.

## The interpretive point

**Neon isn't writing better code.** More Neon sessions get as far as opening a PR, but once a PR is open it merges at the same rate, and outright-failure share is the same for both. So the benchmarks are right about coding ability. The felt difference comes from **how the model works with the user**: Neon stays in scope, works through blockers, and keeps users informed. The gap is in agentic behavior, not code quality — an eval-vs-experience divergence.

## Qualitative patterns

- **Neon stays in scope** — sharpest drop (−22.1%) was scope overreach. Opus treats a request as a starting point for everything a thorough maintainer might also do; Neon treats the user request as a boundary.
- Anecdote: engineer asked "yall help me land the fix? on a plane," then boarded. Devin opened a PR, a reviewer approved. Devin's instructions say don't merge unless told. They replayed the approval moment 10× per model: Neon asked "Want me to put it in the merge queue?" before acting; Opus put the PR in the merge queue unprompted.
- Live traffic can't run the same session on both models side-by-side, so they read internal engineer sessions on similar/near-identical tasks, found recurring patterns, then tested head-to-head: replaying internal sessions from the same start point and recreating tasks on open-source repos, dozens of fresh runs per model, identical tools, no prior context.
