---
title: "OpenAI Formal Mathematics Publication Program (722 Papers)"
created: 2026-10-08
updated: 2027-01-02
type: concept
tags:
  - openai
  - mathematics
  - ai-research
  - reasoning
  - open-weight
  - ai-safety
confidence: high
sources:
  - raw/newsletters/2026-10-07-openai-revolutionizes-math-with-ai.md
  - raw/newsletters/2027-01-01-grok-5-puts-musk-back-in-the-race.md
  - raw/newsletters/2026-10-07-41-experiments-while-the-team-slept-what-do-we-trust.md
  - raw/articles/2026-10-08_arxiv_deepmind_math-paper-withdrawals.md
  - raw/articles/2026-10-08_openai_openai-math-repo-history-withdrawals.md
  - raw/articles/2026-10-07_ahmath_ahmath-statement-on-openai-math.md
  - raw/articles/2026-10-08_akaragila_openai-partition-principle-mathematics.md
related:
  - entities/openai
  - entities/deepmind
  - concepts/openai/reflections-on-openai
  - concepts/ai-mathematics-theorem-proving
  - concepts/station-autonomous-math-discovery
  - concepts/mathcode
  - concepts/ai-benchmarks/hle
  - concepts/academic-reception-of-ai-math
  - entities/association-for-human-mathematics
---

# OpenAI Formal Mathematics Publication Program (722 Papers)

On October 6–7, 2026 OpenAI announced (https://openai.com/index/openai-revolutionizes-math-with-ai) what it calls the first industrial-scale program of AI-generated formal mathematics: **722 Lean 4 formalized papers** covering **8,290 theorems**, of which **1,563 resolve long-standing open problems** — roughly **90% of Lean-4-formalizable open problems** in the surveyed corpus. The headline result is a formal proof of the **quasi-Riemann hypothesis** and **89 other Millennium Prize–related problems**. The model behind the run is **GPT-5.6-Codex**, and the artifacts (proofs, `proof.md` / `proof Lean.lean` pairs, READMEs with progress notes) were published on **Hugging Face** and mirrored on arXiv.

## Why this is a capability story, not a benchmark story

AI2's interpretation (https://arxiv.org/pdf/2610.00072) frames the announcement as the moment "AI capability stopped being a benchmark story and became an evidence story." Unlike SWE-bench-style evals, the 722 papers are **verifiable, citable artifacts**: a Lean 4 proof either compiles or it does not, and it does not saturate. The AI2 note "41 experiments while the team slept — what do we trust?" makes the trust argument explicitly: benchmarks degrade under optimization pressure, formal proofs cannot.

## The 400,000-worker "swept" pipeline

OpenAI describes a fully **swept** (autonomous) pipeline in which GPT-5.6-Codex ran approximately **400,000 parallel worker sessions** ("experiments while the team slept"). This is the agentic-scaling pattern applied to mathematics: no human-in-the-loop per problem, long-horizon tool use (Lean REPL interaction, library search), and massive parallelism with automatic grading by the Lean kernel.

## Independent replication within 24 hours (and the caveat)

**Google DeepMind** ran its own solver over the published corpus and reported **505 of 722 problems resolved** in its first pass, then **677** (later 678) after iteration — and **formally withdrew three of its own pre-existing papers** (related to the Weil-class / Kuga–Satake / Hodge-conjecture line) because a sign error invalidated a stabilization-trace cancellation argument that two dependent papers relied on. DeepMind also reports **~42% (300/719)** of its top-line results now machine-formalized.

The caveat matters for how much of this is "new mathematics" versus "translation work": DeepMind's withdrawals show that even carefully curated human formal libraries contain defects, and that AI-generated formalization is currently as much an **audit and mechanization engine** for existing literature as a discovery engine. The two labs' numbers (OpenAI 1,563 open problems "solved", DeepMind resolving 677 of OpenAI's 722) are **not directly comparable** — different solvers, different success criteria (full formal closure vs. partial progress notes), different problem sets — and should be read as "two frontier labs can now mechanically grind a large fraction of a formalized open-problem corpus," not as a leaderboard.

## The 24-hour withdrawal cascade (October 7-8)

The release was marketed as settled progress, but within a day the `openai/math` repo's own `history.md` recorded **three withdrawals** — *Algebraicity of Weil classes on split abelian eightfolds*, *Algebraicity of Kuga-Satake Correspondences for K3 Surfaces*, and *The rational Hodge conjecture for products of K3 surfaces* — after a sign error invalidated a stabilization-trace cancellation argument that two dependent papers relied on. A further **14 manuscripts received proof repairs** (Lipschitz heights/Ashkin-Teller, Kähler MMP/abundance, taming/hypersymplectic deformation, Box Transport, BSD), and 13 more were re-versioned to cite the corrected companions. Formalization coverage of top-line results was reported at **300/719 (~42%)**. ^[raw/articles/2026-10-08_openai_openai-math-repo-history-withdrawals.md]

## Community reaction: "power, not scholarship"

The release triggered an organized academic backlash. The **[[entities/association-for-human-mathematics|Association for Human Mathematics]]** issued a statement (Oct 7) declaring that "releasing over 700 files at once is not a demonstration of scholarship, but a demonstration of power," and accusing OpenAI of ignoring its own Advisory Group on Mathematics and AI. Set theorist **Asaf Karagila** — the domain expert on the Partition Principle vs. Axiom of Choice problem OpenAI claimed to solve — reviewed the preprint and said it "sucked," warranting desk rejection, and called the mass release "the equivalent of a Denial of Service" on the community. The next-day withdrawals retroactively strengthened these critiques. See [[concepts/academic-reception-of-ai-math]] for the full analysis.

## Open questions

- What fraction of the 1,563 "long-standing open problems" are genuinely open versus obscure/uninteresting restatements? The corpus-selection policy is not fully disclosed.
- Does Lean-kernel verification transfer credit to the model, the retrieval/strategy scaffolding, or the Lean mathlib ecosystem?
- If formal proof becomes commodity labor, what happens to the "AI did X breakthrough" framing that currently anchors AI-safety capability reports?

## November 2026: the preprint race (omega = 9/4, VP != VNP)

Two further `openai/math` preprints in as many days moved the program from bulk publication into
an explicit lab-vs-lab priority race. On Nov 24 OpenAI posted **"The matrix multiplication
exponent is nine fourths"** — omega = 9/4 = 2.25 *exactly* (upper and lower bound), with roughly
eight additional results in the same drop (HN 705 pts / 388 comments). On Nov 23 it posted
**"VP and VNP are different"**, stating it solved the separation *before* Anthropic (HN 94 pts).

Two reception facts matter more than the claims. First, the top of the matrix-multiplication
thread was a notation correction, not a verification: "Title is incorrect (it says O(n^2.25) …),
we already knew that … It should be Θ(n^2.25)" (orlp), with a sub-thread on whether the epsilon
in the upper bound permits big-Theta at all, and a challenge about rectangular sizes where the
lower bound is below 2.25 (vlovich123). Second, the VP != VNP framing converted the release into
a priority dispute whose proposed fix is procedural, not mathematical — advance commitment of
results via trusted-timestamped hashes ("They don't even need to publish the hashes in advance …
if they timestamp them using a trusted TSA", layer8), against the charge that both labs are
"spending tens of millions to destroy a small but prestigious academic community in order to
generate PR that's disproportionate to the actual value of the generated proofs" (uptrails).

No independent verification of either November preprint had appeared as of Nov 25, on a channel
whose October cohort lost 3 papers and required 14 repairs inside 24 hours. See
[[concepts/openai-math-preprint-race]] and
[[concepts/academic-reception-of-ai-math]].

Source: raw/articles/2026-11-25_openai_openai-math-matrix-multiplication-exponent.md,
raw/articles/2026-11-25_openai_openai-math-vp-vnp-preprint.md (HN 50637220, 50632756).

## The "science lab" framing: 9 papers/day, protein design, METR 7× (The Signal, 2026-11-29)

Beyond the complexity-theory preprints, The Signal (Alex Banks, 2026-11-29) aggregates OpenAI's
publication program under a **"science lab"** frame and supplies three concrete numbers not
recorded elsewhere on this page or in [[concepts/openai-math-preprint-race]]:

1. **Nine papers in a day** — one day's `openai/math` cohort included a paper claiming to prove
   that a core calculation behind AI chips cannot get any faster in theory.
2. **35 of 322 GPT-6-designed proteins bound their targets in the lab** — a wet-lab hit rate for
   proteins designed by GPT-6 models ([openai.com/index/gpt-6-models-demonstrate-intrinsic-protein-design-capabilities/](https://openai.com/index/gpt-6-models-demonstrate-intrinsic-protein-design-capabilities/)), extending the program from formal math into experimental biology.
3. **METR: OpenAI's pre-training scores improving ~7× faster since early 2026** — an independent
   capability-side acceleration measurement from METR (see [[concepts/anthropic-metr-regulatory-capture]]).

The credit-attribution caveat is the load-bearing nuance: **Pachocki said most of that jump comes
from years of research and computing power**, with the part where *"AI helped AI"* being relatively
small — a useful counterweight to recursive-self-improvement readings of the same acceleration
curve (cf. [[concepts/recursive-self-improvement]]). ^[raw/newsletters/2026-11-29-jensen-huang-returns-elon-musk-goes-orbital-dario-amodei-speaks-up.md]

## January 2027: 55 papers, Penrose's cosmic censorship challenged (Superintel, 2027-01-01)

OpenAI published **55 additional math papers written by an internal AI model**, of which **6 directly address Roger Penrose's cosmic censorship conjecture** — the claim (from general relativity) that singularities formed by gravitational collapse are always hidden behind event horizons. The AI produced a proof that **in Einstein's equations a black hole need not always hide the singularity**: it constructs a case in which no black hole forms and light from the extreme region escapes, i.e., a counterexample regime to naive cosmic censorship. Critically for this page's epistemology thread, the **main proof step is machine-verified**, placing it on the stronger side of the "AI generates plausible math" vs "AI generates checked math" divide that runs through the 722-paper program's history (cf. the October 24-hour withdrawal cascade above).

**James Maynard** (Oxford, Fields medalist) assessed that AI models **"are starting to do proper theory-building"** — notable as a mainstream endorsement distinct from the AHM/Karagila backlash recorded on [[concepts/academic-reception-of-ai-math]], and a direct counterpoint to the "power, not scholarship" reaction from the program's first week.

This continues the November preprint-race trajectory (omega = 9/4, VP != VNP) and extends the program's targets from complexity theory into **mathematical physics** — a domain where conjectures are older, more famous, and more scrutinized, which raises both the stakes and the peer-review risk.

Sources: Superintel (Kim Isenberg), "Grok 5 puts Musk back in the race" (2027-01-01) — raw: `raw/newsletters/2027-01-01-grok-5-puts-musk-back-in-the-race.md`. ^[raw/newsletters/2027-01-01-grok-5-puts-musk-back-in-the-race.md]

## Related

- [[entities/openai]] — the lab behind GPT-5.6-Codex and the publication program
- [[entities/deepmind]] — independent replication and the three withdrawals
- [[concepts/openai/reflections-on-openai]] — internal culture context for Codex
- [[concepts/ai-mathematics-theorem-proving]] — the broader Lean/autoformalization arc
- [[concepts/station-autonomous-math-discovery]] — autonomous math-discovery agent research
- [[concepts/mathcode]] — earlier code-and-math reasoning evals
- [[concepts/ai-benchmarks/hle]] — Humanity's Last Exam, the soft-eval counterpart
- [[concepts/academic-reception-of-ai-math]] — mathematicians' backlash (AHM, Karagila)
- [[entities/association-for-human-mathematics]] — the group that condemned the release
