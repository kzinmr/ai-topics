---
title: "Anneal — Formal verification for Rust in Lean 4"
type: concept
created: 2026-12-09
updated: 2026-12-09
tags: [formal-verification, formal-methods, rust, lean4, lean, developer-tooling, ai-in-science]
sources:
  - raw/articles/2026-12-09_hn-anneal-lean.md
related:
  - "[[concepts/formal-methods]]"
  - "[[concepts/formal-verification-llm-agents]]"
  - "[[concepts/lean-software]]"
---

# Anneal — Formal verification for Rust in Lean 4

**Anneal** is a Google-released tool for **formally verifying Rust programs using Lean 4** ([github.com/google/anneal](https://github.com/google/anneal)). It hit HN front page on December 9, 2026 (407 points) and sits at the intersection of two threads this wiki tracks: the rise of **Lean 4** as a practical proof assistant for software ([[concepts/lean-software]], [[concepts/formal-methods]]) and the broader push to make formally-verified code tractable alongside LLM agents ([[concepts/formal-verification-llm-agents]]).

## What it is

A Lean 4-based verification framework targeting **Rust** — bringing machine-checked proofs to a language whose selling point is already compile-time memory safety. It extends the Lean ecosystem beyond math/theorem-proving toward systems-code guarantees, following tools like Verus and the broader "verified Rust" line.

## The HN debate: does Lean make Rust's guarantees redundant?

The thread's central question was whether formal verification subsumes the reason to use Rust at all:

- *"If we have formal verification for Rust programs (in Lean 4), could we also formalize a less-safe language like C?... what is the purpose of Rust if by using Lean 4 formal verification, we could also verify code in C?"* (Retro_Dev) — and a sharper version: *"You can just verify the memory safety in C, the Rust guarantees are completely pointless"* (uecker).
- **Counterpoint:** Rust's guarantees are *free and local*; Lean proofs are expensive and must be written/maintained. Verifying C's UB-laden semantics is possible in principle but the practical surface (concurrency mutations are UB, "can't talk about byte 16 of `foobar`'s implementation") makes it far harder.
- **The "rewrite everything" argument:** *"All of the world's software is about to be rewritten (probably in Rust or successor languages)... C, C++, and even Rust do not need to exist - we can do better"* (echelon), tied to an agent thesis — *"We are year one into agents being really good at their job. I can't fathom how good they'll be in 10 years"* — versus immediate pushback *"We are zero years into that. They still are worse than a human"* (bigstrat2003), and the institutional-knowledge objection that Fortran/COBOL rewrites have been proposed "a few thousand times" and nobody is letting an LLM loose on 50 years of undocumented business logic (awesome_dude).

## Assessment

- **Confidence: medium.** Primary artifact is the public Google GitHub repo (high confidence it exists and does what it says); the thread's forward-looking agent claims are speculative opinion, recorded here as the community reaction rather than fact.
- Durable relevance: it is a concrete instance of Lean-4-for-software, complementing the LLM×formal-methods angle already on [[concepts/formal-verification-llm-agents]] rather than duplicating it.

## Related

- [[concepts/formal-methods]] — the discipline
- [[concepts/formal-verification-llm-agents]] — LLMs producing/checking formal proofs
- [[concepts/lean-software]] — Lean 4 as a software/proof platform

## Sources

- [google/anneal (GitHub)](https://github.com/google/anneal)
- [HN discussion (item 50818064, 407 pts)](https://news.ycombinator.com/item?id=50818064)
