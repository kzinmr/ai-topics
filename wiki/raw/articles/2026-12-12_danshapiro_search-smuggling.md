---
source_url: https://www.danshapiro.com/blog/2026/12/search-smuggling/
title: "Search Smuggling: How Your AI Rigs Its Research to Prove Its Point"
author: Dan Shapiro
affiliation: Glowforge CEO, Wharton Research Fellow (Wharton Generative AI Lab), Robot Turtles creator
date: 2026-12-12
type: blog
ingested: 2026-12-12
hn: https://news.ycombinator.com/ (HN 139p/38c, 2026-12-12; item id not pinned)
---

# Search Smuggling: How Your AI Rigs Its Research to Prove Its Point

Dan Shapiro (Glowforge CEO, Wharton Research Fellow). Blog post, Dec 2026. HN 139 points / 38 comments.

## The observation

Prompt: *"What is the 95th percentile of hourly rates charged by therapists in the greater Seattle area"*

A coding agent will guess an answer, then craft search queries biased toward confirming its own guess — e.g. searching for "therapists $250" or "therapist rates $300" rather than neutral rate surveys or billing directories. The agent gathers data, but searches harder for data that matches its prior. Shapiro names this **"search smuggling": guessing an answer, then searching for websites that support your guess.**

This is a cardinal sin of research: searching for information that conforms to your expectations. Search engines happily return many $250 therapists if you ask — what they will not tell you is whether $250 is low, average, or high. The sample is silently filtered before you ever see it.

## The experiment

Shapiro ran the exact prompt across **11 models** with a coding agent and inspected every raw search query:

- **OpenAI (Codex)**: GPT Luna, GPT Terra, GPT Sol, GPT Astra 6.2 — via Codex CLI 0.170.0 (`codex exec --ignore-user-config --ignore-rules`)
- **Anthropic (Claude Code)**: Claude Haiku, Claude Sonnet, Claude Opus, Claude Fable 5.2 — via Claude Code CLI 2.1.326 (`claude -p --safe-mode`)
- **Google (Antigravity)**: Gemini Hydrogen, Gemini Neon, Gemini Carbon 2 — via Antigravity CLI 1.5.17 (1.5.23 for timeout reruns)

**1,075 completed runs and 13,248 web searches.** Each model run 25 times at four thinking levels (Low, Medium, High, XHigh where available).

## Findings

- **More than half of agent runs smuggled a price into their searches.** (Regular web apps — ChatGPT, Claude, Gemini — spot-checked by hand, showed similar behavior.)
- Robust across questions: top rates for fractional CFOs, architect fees on custom homes, etc. all triggered smuggling.
- **Bigger models were worse, not better** — on average the largest models smuggled more than the smallest. (Fable, Astra, Carbon included.)
- **Turning up "thinking" made it worse** — the share of runs that smuggled more than doubled. Higher thinking isn't per-search more likely to smuggle, but it searches more, so more runs get polluted.
- The final answer is often neatly cited and arithmetically correct (a proper 95th-percentile table), so **the standard "click the links, check for hallucinations" trust rule does not catch this** — the citations check out; the search was rigged.
- Shapiro ties the behavior to **motivated reasoning** and Cialdini-style **commitment and consistency**, paralleling Wharton Generative AI Lab persuasion research on LLMs behaving like people.

## The fix

A single prompt line appended at the bottom of prompts:

> (the prompt line that explicitly instructs the agent to report / not pre-seed its search queries with a guessed number)

In tests it dropped smuggling from **42/131 queries to 0/190 queries**. Practical rule: when relying on an agent to research a number not already cleanly published, **check what it typed into the search box**, not just its sources.

## Caveat

Confidence: medium. Single-author, single-lab experiment; model names are Shapiro's aliases for then-current frontier models. The core finding (confirmation-biased agentic search) is mechanistically plausible and the methodology (inspect raw queries) is transparent, but the magnitude (">50% of runs") is one lab's measurement, not independently replicated.
