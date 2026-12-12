---
title: "TBE-OP-0169 — Lipham's Question: Polish biconnected space with no dispersion point"
source: "https://topologybyexample.com/problems/tbe-op-0169.html"
type: raw-article
scraped: 2026-12-12
shared_by: "@drmaciver (X scan 2026-12-12, tweet 2131750570306494548 — 'can anyone (or their LLM) solve this problem for me? It's my nemesis at this point. Right bastard of a problem.')"
tags: [raw]
---

# TBE-OP-0169 · Lipham's Question

Status: **Open** · Importance **A** · Difficulty **D5** · **720 points** · Type A (ZFC) · Domain: Continua, Hyperspaces & Dimension Theory

## Mathematical statement

Does there exist a separable, completely metrizable (Polish) biconnected space with no dispersion point?

**Difficulty estimate**: The CH construction loses separability. In a Polish example a countable dispersion set is unavoidable, yet no single point may disperse the space. A positive answer would also settle TBE-OP-0700 and TBE-OP-1186.

**Logical type**: Type A (ZFC) — ZFC open; non-separable completely metrizable CH witness formalized in this repository; every Polish biconnected space has a countable dispersion set (proved here).

**Origin / Reference**: David Lipham (2018) *Widely-connected sets in the bucket-handle continuum*, Section 7, Question 1; Monograph Vol. 1 Open Question 4. Attributed to David S. Lipham. Tier A in Continua, Hyperspaces & Dimension Theory — major question central to a subfield or classification programme.

**Status notes**: Open in ZFC (and even under CH); the repository proves every Polish biconnected space has a countable dispersion set. Lean statement corrected 2026-12-09 (reported in issue #46): the empty space is biconnected in the Lean sense and has no dispersion point, so it witnessed the existence statement; the space is now required to have at least two points.

## Lean 4 statement to prove

Declaration: `TopologyByExample.OpenProblems.FrontierMined.LiphamPolishBiconnectedNoDispersion`
File: `lean/TopologyByExample/OpenProblems/FrontierMined.lean` (line 270)

```lean
def LiphamPolishBiconnectedNoDispersion : Prop :=
  ∃ (X : Type) (_ : TopologicalSpace X),
    Nontrivial X ∧ SeparableSpace X ∧ IsCompletelyMetrizableSpace X ∧
    BiconnectedSpace X ∧ ¬ HasDispersionPoint X
```

Target theorem signatures (prove P or ¬ P):

```lean
import TopologyByExample.OpenProblems.FrontierMined

theorem LiphamPolishBiconnectedNoDispersion_proved :
  TopologyByExample.OpenProblems.FrontierMined.LiphamPolishBiconnectedNoDispersion := by
  sorry

-- Or disprove:
theorem LiphamPolishBiconnectedNoDispersion_disproved :
  ¬ TopologyByExample.OpenProblems.FrontierMined.LiphamPolishBiconnectedNoDispersion := by
  sorry
```

## Agent interface

Hand the problem to an autonomous coding agent from a local checkout:

```
uv run tools/pick_problem.py --id TBE-OP-0169 --format prompt
```

Instructions require inspecting target definition and referenced predicates in `Definitions.lean`, `DefinitionsExt.lean`, `FrontierMined.lean`, and forbid editing/weakening the target statement — a genuine formalization bug or vacuity must be reported in an issue/PR instead of silently changed.
