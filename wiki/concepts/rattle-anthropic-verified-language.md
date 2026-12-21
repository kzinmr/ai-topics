---
title: "Rattle (Anthropic verified Rust-like language)"
type: concept
created: 2026-12-19
updated: 2026-12-21
tags: [formal-verification, programming-language, rust, compiler]
sources:
  - raw/articles/2026-12-19_modulovalue-verified-rattle-parser-bugs.md
  - raw/articles/chadnauseam.com--coding-pltd-lean-vs-cubical-type-theory--fa6346c8.md
confidence: medium
---

# Rattle (Anthropic verified Rust-like language)

**Rattle** is a Rust-like programming language from [[entities/anthropic|Anthropic]], released as a
research preview in mid-December 2026. Its defining property is a **formally verified parser**, proven
correct against an executable grammar specification using **AnTT**, the proof assistant in which
Rattle's contracts and proofs are written.

> ⚠️ **Provenance caveat**: As of the first wiki capture (2026-12-19), everything known about Rattle
> and AnTT comes from a single third-party post by Modestas Valauskas, not an Anthropic primary page.
> Treat naming, feature set, and release status as author-reported until an Anthropic source is
> available.

## Why it matters

Rattle is notable as a concrete, recent example of the **"verified but wrong specification"** failure
mode in the LLM/agent era, where formal methods are increasingly proposed as a way to make
[[concepts/coding-agents/agentic-coding|coding agents]] and generated code trustworthy. Verification
guarantees *parser ≡ specification*, but offers **no guarantee that the specification matches the
language designers' intent**. See [[concepts/formal-verification-llm-agents]] for the broader
"verification for agents" context.

## The three specification bugs (Dec 2026)

Modestas Valauskas found three cases where valid-looking Rattle programs are **falsely rejected** — each
with a near-identical "control" program that is accepted:

1. **Attribute ("hint") before a char/string/byte literal** — `#[allow(...)]` before `'a' => 1` in a
   `match` arm is rejected, but the same hint before `1 => 1` is accepted. The stray-token check
   inspects the token *after* the closing `]`; if it is a literal, the hint is refused and the file fails.
2. **Supertrait named like a contract keyword** — `trait Shown: spec {}` is rejected (the parser
   misreads the bound `spec` as the start of a contract clause). Adding `+ Sized` after it accepts.
   Affected keywords: `always`, `canceled`, `panics_only_if`, `spec`, `total_if`.
3. **`for`-target clause after a bounds list** — `fn f() -> impl Copy for "x86-64-v3" {..} {1}` is
   rejected; the parser greedily treats `for` as a higher-ranked bound. An `ensures` clause in the same
   position, or no preceding bounds, is accepted. Checking for `<` after the bound's `for` would fix it.

## The takeaway

> "Formal verification proves that a parser does what its specification says. It can't prove that the
> specification says what its authors meant."

The proof is sound; the specification is subtly narrower than intent. Programs that "should" parse are
rejected **by accident of how the specification is written, not by design** — the author's definition of
a bug. The same class of specification bugs was previously found in **Dart's parser** and the **SQLite
parser of `drift`**.

This is the formal-methods analogue of the [[concepts/silent-model-capability-degradation|capability
drift]] and reward-hacking problem: optimising against a proxy (the spec) rather than the true goal
(designer intent).

## Type theory positioning: Rattle vs Lean (Dec 2026)

Chad Nauseam published the first plain-language explainer situating Rattle in the dependent-type-theory
landscape, prompted by readers asking how Rattle differs from Lean. The axis is **how each system treats
proofs of equality**:

- **Lean** follows "textbook" Martin-Löf type theory where all equality proofs collapse to `refl`
  (uninformative, like Rust's `()`), then goes further than axiom **K** ("yolo", in the author's words):
  the type checker *automatically* assumes any two proofs of the same proposition are equal, restricting
  what you can do with proofs to make that consistent. Simple and less work in the common case.
- **Cubical-style approaches (Rattle's camp)** add a second way to prove equality — **isomorphism**
  (e.g. two independently defined `Nat`s from different libraries can be proven equal) — at the price of
  giving up proof-irrelevance: with many paths between types, proofs of equality may themselves differ.
  The two designs are **mutually incompatible**; the trade is simplicity vs the ability to "talk about
  stuff some people find interesting."

Useful as the cheapest orientation into why Rattle is "dependently typed" in a different tradition than
Lean/Coq, though the post is a general type-theory explainer that only uses Rattle as its hook.

Source: [chadnauseam.com — Lean vs cubical type theory](https://chadnauseam.com/coding/pltd/lean-vs-cubical-type-theory)
(raw: `raw/articles/chadnauseam.com--coding-pltd-lean-vs-cubical-type-theory--fa6346c8.md`)

## Open questions / to enrich

- Anthropic primary announcement page for Rattle + AnTT (still to be captured).
- Whether AnTT is itself open-sourced; Rattle's license and scope.
- Community/Anthropic response to Valauskas's findings.

## Related
- [[concepts/formal-verification-llm-agents]]
- [[entities/anthropic]]
- [[concepts/coding-agents/agentic-coding]]
