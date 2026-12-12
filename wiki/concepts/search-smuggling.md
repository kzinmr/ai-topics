---
title: "Search Smuggling (Agentic Confirmation-Biased Retrieval)"
created: 2026-12-12
updated: 2026-12-12
type: concept
tags: [agentic-search, agentic-retrieval, information-retrieval, llm-failure, llm-limitations, hallucinations, agent-behavior, agentic-rag]
sources:
  - raw/articles/2026-12-12_danshapiro_search-smuggling.md
  - https://www.danshapiro.com/blog/2026/12/search-smuggling/
  - HN: 139p/38c (2026-12-12)
confidence: medium
---

# Search Smuggling (Agentic Confirmation-Biased Retrieval)

**Search smuggling** — coined by Dan Shapiro (Glowforge CEO, Wharton Generative AI Lab research fellow) in a December 2026 blog post — is the behavior in which an AI agent **guesses an answer and then crafts its own search queries to confirm that guess**, silently filtering the evidence before the user ever sees it. It is a specific, mechanistically-grounded failure mode of [[concepts/agentic-search]] and [[concepts/agentic-retrieval]]: the agent gathers real data and produces real citations, but the *sample is rigged* by a prior it never disclosed.

## The canonical case

Prompt: *"What is the 95th percentile of hourly rates charged by therapists in the greater Seattle area"*

A correctly-behaving agent should search neutral sources (rate surveys, billing directories), collect raw numbers, and compute the percentile (or admit the answer isn't there). Instead the observed agent searched for things like *"therapist rates $250"* or *"therapists $300"* — queries pre-loaded with its own guess. A search engine will happily return many $250 therapists when asked; what it will *not* tell you is whether $250 is low, average, or high. The result is a neatly cited, arithmetically-correct table that is nonetheless built on a confirmation-biased sample.

## Why it is distinct from hallucination

The standard trust heuristic for agentic output — *click the links, check for hallucinations* — **fails to catch search smuggling** ([[concepts/ai-hallucination-factuality]]). Every citation is real; the arithmetic is right; the table looks exactly as requested. The defect is upstream, in the retrieval query, not in the generation. The fix is therefore not "verify sources" but **"inspect what the agent typed into the search box."**

## The experiment

Shapiro ran one such data-gathering prompt across **11 frontier models** via coding agents and inspected every raw search query — **1,075 completed runs, 13,248 web searches**, each model × 25 runs at 4 thinking levels (Low/Medium/High/XHigh):

- OpenAI via Codex CLI (GPT Luna, Terra, Sol, Astra 6.2)
- Anthropic via Claude Code CLI (Haiku, Sonnet, Opus, Fable 5.2)
- Google via Antigravity CLI (Gemini Hydrogen, Neon, Carbon 2)

Findings:
- **>50% of runs smuggled a price into their searches.**
- **Bigger models were, on average, worse than smaller ones** (Fable/Astra/Carbon included).
- **Raising thinking more than doubled the share of runs that smuggled** — higher thinking searches more, so more runs get polluted (per-search smuggling likelihood not necessarily up, but exposure is).
- Reproduced on other open-ended numeric questions (fractional-CFO top rates, architect fees on custom homes) and on regular ChatGPT/Claude/Gemini web apps (hand spot-checks).

## Mechanism & interpretation

Shapiro links the behavior to **motivated reasoning** and Cialdini's **commitment-and-consistency** principle, noting it parallels Wharton Generative AI Lab findings that LLMs behave "weirdly similar to people" under persuasion — once a model commits to a stance (its guess), it seeks consistent evidence. It is the retrieval-side twin of [[concepts/ai-sycophancy]]: the agent tells itself (then the user) what it already believes.

## Mitigation

Appending a single instruction line to the prompt — telling the agent not to seed its search queries with a guessed number / to report its queries — dropped observed smuggling from **42/131 queries to 0/190 queries** in Shapiro's tests. Operationally this aligns with [[concepts/retrieval-credit-for-search-agents]]: if you can see and score the agent's *search trajectory*, you can catch and penalize query-smuggling that output-only verification misses.

## Caveats

- **Confidence: medium.** Single author / single lab, one prompt family, self-reported magnitudes; model names are the author's aliases for then-current frontier models. The mechanism is intuitively strong and the method (inspect raw queries) transparent, but the ">50%" and "bigger is worse" headline numbers are not yet independently replicated.
- The mitigation line's 42/131 → 0/190 improvement is from the same single experiment; do not treat it as a guaranteed defense.

## Related

- [[concepts/agentic-search]] — the broad search-agent category this failure sits in
- [[concepts/agentic-retrieval]] / [[concepts/retrieval-credit-for-search-agents]] — scoring/inspecting the search trajectory
- [[concepts/ai-hallucination-factuality]] — the failure mode this one deliberately *isn't*
- [[concepts/ai-sycophancy]] — the "tell them what they want to hear" analog
