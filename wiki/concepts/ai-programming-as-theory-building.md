---
title: "AI Programming as Theory Building"
type: concept
created: 2026-04-25
updated: 2026-11-30
tags:
  - concept
  - software-engineering
  - agentic-engineering
  - ai-coding
  - cognitive-debt
aliases:
  - ai-programming-as-theory-building
  - programming as theory building
  - naur theory
related:
  - concepts/agentic-theory
  - concepts/cognitive-debt
  - entities/seangoedecke-com
  - entities/jyn
sources:
  - raw/articles/seangoedecke.com--programming-with-ai-agents-as-theory-building--b672de74.md
  - raw/articles/jyn.dev--theory-building-without-a-mentor--ea96bbb6.md
---

# AI Programming as Theory Building

The application of Peter Naur's 1985 essay *Programming as Theory Building* to the era of LLM coding agents: if the true artifact of programming is the programmer's **mental model ("theory")** of how the program works — with code as merely a by-product — then AI agents change who (or what) builds and holds that theory, and whether a *less detailed* theory is still a working theory.

> Companion page: [[concepts/agentic-theory]] covers the same Goedecke analysis in condensed form; this page is the fuller treatment including Jyn Nelson's counterpoint.

## Naur's Original Thesis (1985)

- Programming **is** the programmers' building up of knowledge — "knowledge taken to be basically the programmers' immediate possession, any documentation being an auxiliary product."
- You cannot change a program from the code alone: build the theory → modify the theory → only then modify the code.
- Naur's hard claims: "program revival... merely from the documentation, is **strictly impossible**"; new programmers must work in close contact with theory-holders; if the theory-holders leave, rewriting from scratch beats reconstructing.

## Goedecke's AI-Era Analysis (2026)

Sean Goedecke ([seangoedecke.com](https://seangoedecke.com/programming-with-ai-agents-as-theory-building/)) rebuts the standard LLM-skeptic reading ("LLMs let engineers skip theory building, and can't build theories themselves"):

**1. Do agents let you skip theory-building?** Partially — and that's fine.
- Every mental model glosses over details (the old "breadth of your stack" argument: do you understand your dependencies? the kernel? the assembly?). Giving up *some* detail is not disaster.
- The whole point of AI tools is offloading fine detail while keeping the broad model.
- His actual workflow: spin up 2-3 parallel agents → scan output against his mental model → **reject ~80%** → review ~20% manually → merge **~10%** into PRs. "Almost my entire time is spent... trying to figure out whether it fits into my theory of the system. That theory is necessarily a bit less detailed... But it's still my theory! If it weren't, I'd be accepting most of what the agent produced."

**2. Can LLMs build Naur theories?** Open question, with evidence both ways.
- *For*: they make working changes to real codebases; agent logs show explicit theory-building — hypotheses about the system, confirmation/disconfirmation attempts, revision. "I'm usually racing against one or more AI agents, and sometimes they win."
- *Against*: they may be pattern-matching to theories in training data, or building only *local* theories that collapse when layered.
- They work best on training-distribution software (CRUD servers, proxies); genuinely weird architectures may defeat them.

**3. The real deficiency: retention.** Agents **cannot retain theories** — every spin-up rebuilds the theory from scratch, "permanently in this unfortunate position." Docs help only marginally (Naur: capturing a theory in docs is "strictly impossible"). Goedecke's prediction: the next big coding-agent innovation is long-term theory retention — weight modification, week-long single agent runs, or something unimagined.

## Jyn Nelson's Counterpoint: Theory Recovery Is a Teachable Skill (2026)

[jyn.dev, "theory building without a mentor"](https://jyn.dev/theory-building-without-a-mentor/) directly challenges Naur's impossibility claim:

- "I do not think it is true that it is impossible to recover a theory of the program merely from the code and docs. My day job... is creating a theory of programs from their text and documentation alone." (Method demonstrated via a first-time Neovim PR.)
- Naur's "there can be no theory modification, only program modification" is wrong: theory modification is exactly Ward Cunningham's *consolidation* in the 1992 Technical Debt essay — understanding of how the program *should* behave evolves, and the program is refactored to match.
- Teams are immutable (ceejbot / Conway's Law over time): you never recover the *same* theory, only one "similar enough" — so theory recovery is really **theory creation**, possibly requiring adapting the program to the new theory.
- Implication for the AI debate: if humans can recover theories from code+docs alone, the bar agents must clear is lower than Naur purists claim — and the skill itself is trainable, which matters for AI-era junior developers (the "mentor" Naur assumed is increasingly absent).

## Key Insight

The three sources converge on one redefinition: **code review of agent output is theory-application**. The engineer's job in AI-assisted programming is not writing code but continuously testing external text against an internal model — a job that is *easier* to outsource the mechanics of, and *harder* to outsource the judgment of. The binding constraints are now **theory retention** (agents can't keep theories — Goedecke) and **theory acquisition** (juniors can't find mentors — Nelson), which maps directly onto [[concepts/cognitive-debt]].

## Graph Structure Query

```
[ai-programming-as-theory-building] ──extends──→ [1985: Naur, Programming as Theory Building]
[ai-programming-as-theory-building] ──author──→ [entity: seangoedecke-com]
[ai-programming-as-theory-building] ──counterpoint──→ [entity: jyn]
[ai-programming-as-theory-building] ──relates-to──→ [concept: cognitive-debt]
[ai-programming-as-theory-building] ──relates-to──→ [concept: agentic-theory] (condensed twin)
[ai-programming-as-theory-building] ──contrasts──→ [concept: end-user-programming]
```

## Related Concepts

- [[concepts/agentic-theory]] — condensed twin page (same Goedecke analysis)
- [[concepts/cognitive-debt]] — the deskilling risk this framing predicts
- [[concepts/end-user-programming]] — adjacent view on what programming is for
- [[concepts/harness-engineering]] — the discipline of building agent environments where theory-checking is cheap

## Sources

- Peter Naur, *Programming as Theory Building* (1985)
- Sean Goedecke, *Programming (with AI agents) as theory building* — [[raw/articles/seangoedecke.com--programming-with-ai-agents-as-theory-building--b672de74]] · [URL](https://seangoedecke.com/programming-with-ai-agents-as-theory-building/)
- Jyn Nelson, *theory building without a mentor* — [[raw/articles/jyn.dev--theory-building-without-a-mentor--ea96bbb6]] · [URL](https://jyn.dev/theory-building-without-a-mentor/)
