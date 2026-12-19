---
title: "Topology by Example (DRMacIver)"
created: 2026-12-12
updated: 2026-12-19
type: concept
tags:
  - mathematics
  - lean
  - ai-in-science
  - formal-verification
  - coding-agents
  - open-source
aliases: ["TBE", "topologybyexample", "Topology by Example"]
sources:
  - "https://topologybyexample.com/"
  - "https://drmaciver.com/2026/12/topology-by-example/"
  - "https://github.com/DRMacIver/topology-by-example"
  - "https://github.com/DRMacIver/topology-by-example/pull/356"
related:
  - "drmaciver"
  - "ai-mathematics-theorem-proving"
  - "formal-verification-llm-agents"
---

# Topology by Example — AI-native mathematical knowledge base

**URL:** https://topologybyexample.com/ · **Repo:** [DRMacIver/topology-by-example](https://github.com/DRMacIver/topology-by-example) · **Author:** [[entities/drmaciver]]

## Overview

Topology by Example (TBE) is David R. MacIver's general-topology knowledge base, announced in a 2026-12-12 blog post as having graduated from "interesting little project" to "potentially world-changing obsession". Its stated purpose frames the whole design:

> Topology by Example is an attempt to provide one answer to the question "What genuinely new ways of doing mathematics can AI enable?", rather than just having AI do the old way of doing mathematics at a break-neck speed.

It is a catalogue of topological spaces, their properties and the theorems connecting them, organised into monographs (general topology, compact Hausdorff spaces, non-Hausdorff domain theory, Polish spaces, homeomorphism groups, cardinal functions, set-theoretic independence). Every theorem and every known property value is **proved in Lean 4 against Mathlib**; results needing axioms beyond ZFC say so, and independence results are backed by formal forcing models.

## Method: exhaustive combination enumeration

The generative idea is to exploit a specific AI capability MacIver names directly:

> this was a great way to use one of my favourite features of AI: **You can devote an unreasonable amount of effort to relatively minor problems.**

The template question is: *pick a set of assumptions and a set of properties — which combinations are realisable?* Each combination is settled either by an example space or by an obstruction theorem, with unresolved cells left explicitly open. This generalises his earlier Equational Theories project (prove/refute every implication between equational laws a magma can satisfy) and the compact/Lindelöf/Hausdorff grid.

Because the properties are tightly interlinked, raw combinatorics collapse: the first monograph (Separation, Connectedness, and Covering) covers 30 properties but only 1,467 realisable combinations rather than ~10⁹.

**Problem discovery is automated alongside problem solving** — any property set yields a table of rows, and the hard cells locate the live research frontier. Problems are semi-automatically generated from the dataset, with an LLM in the loop rejecting (and solving) trivially solvable candidates before they reach the list.

## Scale (2026-12-12 snapshot)

| Metric | Value |
|---|---|
| Grid rows / space pages | 731 / 697 (684 spaces + 13 parameterised families) |
| Properties | 68 main, 234 supporting |
| Theorems | 3,250 |
| Monographs | 10 |
| Open problems | 5,030 (1,570 solved) |
| Lean modules | 5,417 (incl. 2 complete formalised textbooks) |
| Axioms beyond ZFC | 21 |
| Machine-checked transitive ZFC models | 15 |

Lineage: builds on Steen & Seebach's *Counterexamples in Topology* and the community database π-Base, with an errata page recording where TBE's proved values disagree with either.

## Agent-facing design (the interesting part for agents)

TBE is built for LLM/agent contribution, not just consumption:

- Every open problem page carries a copy-pasteable **agent prompt** plus a CLI handle: `uv run tools/pick_problem.py --id TBE-OP-0169 --format prompt`.
- An **Agent FAQ** is the onboarding doc ("point your LLM at the Agent FAQ and go earn yourself some topology points").
- A **leaderboard** and resolved log gamify contributions; MacIver is unabashed: *"I unironically think these leaderboards are a great innovation in mathematical research, even if they're a bit obnoxious. Very much remind me of the SETI at home days."*
- Guards against agent gaming: solvers must not edit or weaken a target statement — a genuine formalization bug or vacuity goes to an issue/PR. On 2026-12-09 issue #46 caught exactly this class of bug on TBE-OP-0169 (the empty space vacuously witnessed the existence claim).
- "Open" is honest about provenance: *"A fair percentage of solves turn out to be from literature that I or my agents had missed. These are recorded with appropriate citations and get full points."*

**Leaderboard recruiting (Dec 18, 2026)**: MacIver shared the live leaderboard with tongue-in-cheek self-deprecation — *"[He takes] great personal pride in being at the absolute bottom of [his] leaderboard … It probably won't remain the case forever. [He] prove[s] slightly too many theorems by accident. Anyone want to unseat me by contributing one (1) theorem?"* ([tweet](https://x.com/drmaciver/status/2133870614926762307), [leaderboard](https://topologybyexample.com/problems/leaderboard.html)). This is a recruiting call for exactly the agent-contribution mechanism described above — a tracked person's own post nudging others to land a Lean-4-accepted theorem and climb the board, consistent with the SETI@home framing already quoted. Logged as reinforcement of the gamified-contribution design rather than a new fact.

## Multi-agent authorship in practice

PR #356 (*Finite T0 spaces: Lean-certified 230-row classification and homotopy groundwork*, draft opened 2026-12-10) is a transparently multi-model artifact: `Generated with Claude Code`, `Co-authored-by: Codex <codex@openai.com>` on the Z3/poset-search commits, and `Co-Authored-By: Claude Fable 5.2` on a proved exclusion rule. It certifies exactly 230 realised rows across 23 projected properties in Lean, with kernel-certified witnesses and a decision-tree upper-bound certificate.

MacIver's model-comparison claim (2026-12-12, author-reported): *"Still a work in progress, but made way more progress on [PR #356] with 6.3 than I had with any previous model. Also got a huge number of (individually minor) novel results in the infinite case for compact Hausdorff spaces on the same project."*

## Thesis: dense formalised corpora as research instruments

The conceptual bet is that concentration of checked theory is itself productive:

> another thing I'm trying to do with this project is something like… put so much theory in one place that new theory just starts falling out automatically from it.

> Being able to gather all of this information together in one place where you can see how all the pieces fit together coherently is a genuinely novelty, enabled by both Lean and LLMs.

For humans, monographs that "would previously have been years of work to write" become "days of mostly automated work". For machines, once material is formalised, resolution reduces to search plus classic automated theorem proving "because you've already done the hard parts". He is explicit that most of the output is *gathering* literature rather than novelty, and treats that as a feature. He also keeps humans in the loop on the hard end: *"Many of the hard open problems on the site are ones that I suspect an LLM plus a good topologist could crack, but I am very much not a good enough topologist for and they get stuck on too."*

## Case study: TBE-OP-0169 (Lipham's Question)

MacIver's self-declared "nemesis" problem, tweeted out on 2026-12-12 asking "can anyone (or their LLM) solve this problem for me? It's my nemesis at this point. Right bastard of a problem." (Blog: *"This is an absolute bastard of a problem. I've spent so many tokens on it, and I don't have the first idea of how I might tackle it myself."*)

Does there exist a separable, completely metrizable (Polish) biconnected space with no dispersion point? Importance A, Difficulty D5, 720 points, Type A (ZFC), domain Continua/Hyperspaces & Dimension Theory; from Lipham (2018) *Widely-connected sets in the bucket-handle continuum*, §7 Q1. A positive answer also settles TBE-OP-0700 and TBE-OP-1186. Open in ZFC and even under CH; TBE proves every Polish biconnected space has a countable dispersion set, while the CH witness is non-separable.

## Related Pages

- [[entities/drmaciver]] — creator; Hypothesis/Hegel author, PBT-and-agents advocate
- [[concepts/ai-mathematics-theorem-proving]] — the broader LLM-theorem-proving landscape
- [[concepts/formal-verification-llm-agents]] — Lean/Mathlib agent workflows, proof-as-reward
- [[concepts/autoformalization]] — the formalisation bottleneck TBE's tooling works around
- [[concepts/coding-agents]] — Claude Code / Codex as co-authoring agents here
