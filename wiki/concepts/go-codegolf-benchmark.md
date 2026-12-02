---
title: "go/codegolf Benchmark (Frontier Models vs 2015 Google Golfers)"
type: concept
created: 2026-12-02
updated: 2026-12-02
tags:
  - code-generation
  - benchmark
  - benchmark-integrity
  - competitive-programming
  - evaluation
  - llm-evaluation
  - hn-popular
sources:
  - raw/articles/2026-12-02_go-codegolf.md
related:
  - "[[concepts/ai-benchmarks/index]]"
  - "[[concepts/ai-benchmarks/benchmaxxing]]"
  - "[[concepts/coding-agents/agentic-coding]]"
confidence: medium
---

# go/codegolf Benchmark (Frontier Models vs 2015 Google Golfers)

## What it is

A **byte-count benchmark** that pits frontier LLMs against the archived human records of `go/codegolf`, an internal Google code-golf contest the author (an ex-Googler, former handle `@binjin`) ran in 2015. It resurfaced on Hacker News on 2026-11-22 (HN 471 pts) with the claim that **"GPT-6.2 Astra is the first model to beat Googlers' code golf records."**

- **32 problems** recovered from the 2015 weekly contest
- **8 languages**: JavaScript, Python, Go, C++, Haskell (original 2015 + Rust added later), plus Ruby, Raku (Perl 6), Racket, GolfScript for the model runs
- **256 cells** = model × problem × language
- **Scoring by byte count, not just correctness**

## Why it's an interesting eval design

Most code-generation benchmarks (HumanEval, SWE-bench, etc.) score **pass/fail** — does the code work? go/codegolf scores **size** — how short is the code, given that it works? This is a different and complementary signal:

- It rewards **deep language fluency and idiom mastery** (the "save a byte" tricks: clever one-liners, operator golfing, exploiting deterministic-but-weird semantics) that pass/fail tests are blind to.
- It is a **clean adversarial yardstick against memorization**: the human byte records are from 2015, pre-dating the LLM era, and the human solutions are *never published* on the site — only their byte counts. A model can't copy a known-short solution; it has to independently rediscover golfing ingenuity.
- **Everything is allowed except non-determinism**: undefined behavior, compiler quirks, non-standard library features, even hardcoding every test case all count, as long as the program is deterministic and passes the full test suite. This pushes models toward genuinely creative compression rather than "clean code."

## Scoring formula

```
cell score = (best known size ÷ your size)²
```

- A cell matching the best-known size = 100% (gold mark).
- A cell where no other competitor has beaten it = filled mark.
- The leaderboard's two summary scores roll these up across the 256 cells.
- To score 100% across a whole run you must match the best-known size in **every** cell.

## The oracle / reference-size problem

A benchmark that scores against "best known" needs a way to set the bar in cells that had no 2015 human record (the 4 added languages: Ruby, Raku, Racket, GolfScript). The author used a **model as oracle**:

- The **first oracle was GPT-6.2 Astra.** It ran on the four added languages to set their reference sizes, then on the original four.
- When a model beats every competitor in a cell, the Problems page shows its byte count as **"Known Best"**, but never its code.

⚠️ **Benchmark-integrity caveat:** using a frontier model (GPT-6.2 Astra) as the oracle that sets reference sizes for the added languages creates a circularity — the same model family being ranked is the one whose outputs define "best known" in those columns. The author mitigates by scoring the *original four languages* (JS/Python/C++/Haskell) against **archived human 2015 scoreboards** — those byte counts are genuine pre-LLM human records, never shown as code. The headline "beat the Googlers" claim rests on JS/Python/C++ human records, which is the methodologically sound part.

## Headline result

Per the TL;DR and leaderboard framing: **humans have already been beaten on 31 of the 32 problems** in the human-scored languages (JS/Python/C++). Models have beaten the human byte counts in many cells. The leaderboard by default lists models that beat Humans on JS/Python/C++ first, ranked by Overall, then Humans, then everyone else.

- Haskell has human records but they are **much weaker**, so the humans' main score is JS/Python/C++ (the languages the 2015 regulars actually golfed in). Counting Haskell in the human score would understate the human baseline.
- Humans have no Overall score because they have no entries in Ruby/Raku/Racket/GolfScript.

## Interpretation

This is a **genuine capability milestone** for code golfing specifically: the 2015 Google regulars were self-described "code-golf enthusiasts," a hard-to-beat specialist population, and the byte-count records survived eleven years before a model family surpassed all but one problem. It's a vivid demonstration that byte-level code compression — historically a niche human "party trick" skill — is now automatable.

**But calibrate the significance:** beating a byte-golf record is a narrow, artificial criterion. It does not mean models write better production code, more maintainable code, or even correct code more reliably — only that they can now produce the *shortest deterministic test-passing program* for a curated set of small algorithmic puzzles. Treat it as a striking **fluency/creativity signal**, not a general coding-competence result.

## Caveats / Confidence

`confidence: medium`: single-author personal project (not a lab-maintained benchmark), self-hosted leaderboard, and one model family (GPT-6.2 Astra) used as the oracle that sets reference sizes in half the columns. The human-record comparison (JS/Python/C++ vs 2015 archived scoreboards) is the credible core; the added-language columns depend on model-generated oracles and should be read with that in mind. Verify per-problem byte counts against the live site before citing specific numbers.

## See Also

- [[concepts/ai-benchmarks/index]] — benchmark directory
- [[concepts/ai-benchmarks/benchmaxxing]] — gaming benchmark metrics
