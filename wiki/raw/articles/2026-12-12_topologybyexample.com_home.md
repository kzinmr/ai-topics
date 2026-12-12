---
title: "Topology by Example — Home (site stats)"
source: "https://topologybyexample.com/"
type: raw-article
scraped: 2026-12-12
shared_by: "@drmaciver (X scan 2026-12-12, tweet 2131750372431860117)"
tags: [raw]
---

# Topology by Example — Home

A catalogue of topological spaces, their properties, and the theorems that connect them, together with focused monographs on general topology, compact Hausdorff spaces, non-Hausdorff domain theory, Polish spaces, homeomorphism groups, cardinal functions, and set-theoretic independence. Each space has a page stating its definition, its established properties, and a proof of every known answer; each theorem has a page with its proof.

The properties are studied in structured collections. Take compact, Lindelöf and Hausdorff: every way of choosing which of them a space should have is settled, either by a space with exactly that combination or by a theorem showing that no space has it.

This site builds on two earlier works: Steen and Seebach's *Counterexamples in Topology*, and π-Base, a community database of topological spaces, properties and theorems, which covers far more of them than this site does.

## Site stats (2026-12-12)

- 731 rows of the grid
- 697 pages of spaces (684 individual spaces, 13 parameterised families covering 47 rows)
- 68 main properties and 234 supporting
- 3,250 theorems
- 10 monographs
- 21 axioms beyond ZFC
- 5,030 open problems (1,570 solved)
- 5,417 formalised Lean modules (spaces, theorems, certificates, forcing models, cardinal functions, open problems, and 2 complete formalised textbooks)
- 15 machine-checked countable transitive models of ZFC

## What is different here

- **Checked by computer**: Every theorem and every known property value shown here is proved in the Lean proof assistant and checked against its library of mathematics, Mathlib. A space may have a partial profile: other values are marked "currently unknown".
- **Every combination**: Each monograph examines a chosen set of properties and determines which combinations of them occur, giving either an example space or a theorem that rules the combination out, with any open or unresolved combinations marked explicitly.
- **Clear about the limits**: Results that need axioms beyond ZFC state them explicitly; where an answer is independent of ZFC, both sides are given, consistency is backed by formal forcing models in Lean, and researched questions that remain open are listed as open problems.

The site grew out of *Counterexamples in Topology*, with modern definitions; where a value proved here differs from the book's or from π-Base's, the errata page records it.

## Monographs (samples)

- **Separation, connectedness, and covering** — Thirty central properties of general topology reduced by 104 exclusion theorems to 1,467 realisable combinations, 1,448 realised in ZFC and 19 under CH or a normal binary Souslin tree.
- **Compact Hausdorff spaces** — Twenty-eight cardinal, convergence, hereditary, Banach-space, and Stone-duality properties of compacta; 438 of 598 candidate combinations are realised and 154 of the remaining 160 are conditionally ruled out.
- **Non-Hausdorff topology and domain theory** — Twenty-three sobriety, order, compactness, and duality properties of T₀ spaces, with 1,117 realised combinations and six complete structural layers.
- **Polish spaces** — Thirty-one connectedness, homogeneity, orderability, and dimension properties of separable completely metrizable spaces.
- **Set theory & forcing models** — Fifteen machine-checked countable transitive models of ZFC, van Douwen's diagram, syntactic independence for nineteen axioms, certified joint-consistency regimes.
- **Cardinal functions** — Fifteen classical topological cardinal invariants, Pospíšil, Arhangel'skiĭ, and Hajnal–Juhász inequalities, tropical witness calculus, the Classic Six classification.

## Open problems / agent interface

5,030 formalized open problems in pure topology ready for humans and AI agents to prove in Lean 4 (1,570 solved). Leaderboard, resolved log, and an Agent FAQ are provided. Problems can be handed to an autonomous coding agent from a local checkout:

```
uv run tools/pick_problem.py --id TBE-OP-0169 --format prompt
```
