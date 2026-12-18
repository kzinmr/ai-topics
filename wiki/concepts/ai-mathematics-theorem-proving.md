---
title: "AI for Mathematical Theorem Proving and Theoretical Computer Science"
created: 2026-08-01
updated: 2026-12-18
type: concept
tags:
  - model
  - reasoning
  - benchmark
  - ai-safety
  - mathematics
  - ai-in-science
  - cryptography
  - formal-verification
sources:
  - raw/articles/2026-08-01_openai_ten-advances-mathematics-tcs.md
  - raw/articles/garymarcus.substack.com--p-levent-alpoge-has-solved-the-riemann--f15f14f8.md
  - raw/articles/2026-12-07_hn-discussion_tencent-hymath.md
---

# AI for Mathematical Theorem Proving and Theoretical Computer Science

## Overview

AI systems are increasingly being applied to formal mathematical reasoning, theorem proving, and open problems in theoretical computer science. In August 2026, OpenAI announced ten significant advances achieved by an internal version of Astra, its next major model, spanning high-dimensional geometry, coding theory, arithmetic circuit complexity, group theory, operator algebras, quantum complexity, lattice cryptography, and extremal combinatorics. All ten problems had seen no progress on their main results for at least a decade, and several had been open for much longer.

The results were notable not only for their breadth but for the workflow: the AI system generated the mathematical arguments autonomously, humans helped prepare manuscripts, and then the model formalized each argument into a Lean certificate, providing machine-checkable proofs. The total inference cost for generating solutions was approximately $2,000 at API rates. OpenAI also released the model's narrated reasoning walkthroughs for each solution, offering transparency into how the system approached these problems.

## Key Results

### Connes Rigidity Conjecture (Operator Algebras)

The model produced a disproof of Alain Connes's longstanding conjecture that certain groups are uniquely determined by their von Neumann algebras. This was a central open question in operator algebras that had resisted resolution for decades, with deep connections to [[concepts/formal-verification-llm-agents|formal methods]] and the foundations of mathematical structure.

### High-Dimensional Sphere Packing

New upper bounds on sphere-packing density were established, reaching the Cohn-Elkies threshold. The results also included exponentially improved bounds on the maximum size of binary codes at prescribed minimum distances and analogous results for spherical codes. These problems sit at the intersection of geometry, information theory, and coding theory.

### Arithmetic Circuit Complexity

New lower bounds were established for computing the permanent using arithmetic circuits and formulas, including an arithmetic-formula lower bound of order n^4 / log n. This represents progress on fundamental questions in computational complexity about the resources needed to compute specific functions, with ties to the P vs NP question.

### Group Theory: Non-Sofic Groups

A construction was produced establishing the existence of non-sofic groups, addressing a central open question in group theory. The sofic group question had been a major open problem connecting group theory with dynamics and operator algebras.

### Lattice Cryptography: Closest Vector Problem

Polynomial-factor hardness of approximation was demonstrated for the Closest Vector Problem (CVP), a foundational lattice problem related to post-quantum cryptography. This result has direct implications for [[concepts/cryptography-patterns|cryptographic security assumptions]] underlying lattice-based cryptosystems.

### Additional Results

The remaining results included an exponential parallel repetition theorem for general two-player quantum games, resolution of Ehrhart's volume conjecture in all dimensions, a superexponential lower bound for multicolor triangle Ramsey numbers (resolving Erdos problem 183), and results on compactness and degeneracy conjectures in extremal graph theory (resolving Erdos problems 146 and 180).

## Implications for AI in Science

These results mark a significant milestone in the application of AI to pure mathematics and theoretical computer science. Unlike previous AI-for-math efforts that focused on assisting human mathematicians or proving known theorems, these results targeted long-standing open problems and produced novel mathematical arguments. The use of Lean formalization ensures that each result can be independently verified by the mathematical community.

The announcement explicitly addressed questions of attribution, with OpenAI stating that "claiming human authorship for a proof generated entirely by an AI system would misrepresent both the system's contribution and the nature of genuine human intellectual work." This represents an evolving norm around [[entities/openai|AI companies]] taking responsibility for AI-generated research outputs while being transparent about the origin.

## Comparison to Other AI-for-Science Efforts

This work exists within a broader ecosystem of AI-for-science initiatives. [[concepts/gpt/gpt-rosalind|GPT-Rosalind]], OpenAI's model for biology and life sciences, demonstrated capabilities in protein design and genomic analysis but operated primarily in applied domains rather than pure mathematics. [[concepts/claude-science|Claude Science]] by Anthropic targets life sciences with a different approach, providing an interactive workbench for researchers. The Astra model's mathematics results are distinctive in targeting pure theoretical advances rather than applied scientific problems.

The formal verification workflow — generating proofs and then certifying them in Lean — connects to broader work in [[concepts/formal-verification-llm-agents|LLM-based formal verification]], where AI systems are used to produce machine-checkable proofs. The mathematics results suggest that frontier models can contribute not just to verification but to original discovery.

## Open Questions

Several open questions remain about the role of AI in mathematical research. How should the mathematical community evaluate and integrate AI-generated proofs? What does it mean for a problem to be "solved" when the solution was produced by a model rather than a human? The Leiden Declaration on AI and Mathematics, signed by many mathematicians, reflects ongoing debate about the appropriate role of AI in the discipline. OpenAI has emphasized that it hopes the community will "engage deeply with these results, place them in context, and bring the ideas behind them to life through new research and discovery."

## The Alpöge–Claude Riemann Hypothesis Claim (Nov 2026)

In November 2026, mathematician **Levent Alpöge** reportedly proved the **Riemann Hypothesis** with Anthropic's Claude over several months of collaboration — the highest-profile AI-math claim since the Astra ten-advance batch. Gary Marcus's analysis treats it as a cautionary case against over-reading AI-for-math results, and it sharpens the page's core theme: **formal verifiability is the asset**, not model autonomy. See [[events/2026-11-20-alpoge-riemann-hypothesis-claude]] for the full event account.

The claim has since been adopted as a **marketing proof point** by industry leaders even while it awaits peer review: in November 2026 Meta's AI chief **Alexandr Wang opened a new Meta article with the AI-assisted Riemann Hypothesis proof** — described as "possibly humanity's hardest problem, which is still awaiting peer review" — and used it to argue that superintelligence is arriving and that humans keeping control of an AI *"1,000 times smarter than us is hard to imagine."* The reception pattern is worth noting: an unverified proof is being cited as evidence for a superintelligence thesis, which is precisely the over-reading Marcus's analysis warns against (via The Signal, Alex Banks, 2026-11-29; Inc. profile of Wang). ^[raw/newsletters/2026-11-29-jensen-huang-returns-elon-musk-goes-orbital-dario-amodei-speaks-up.md]

Key points relevant to this concept:

- **Human-driven, not autonomous.** Unlike Astra's autonomous argument generation, here a brilliant human mathematician "made all the right (life) choices at the right time" (Szegedy) and drove a deeply collaborative process. AI alone could not have done it.
- **Lean + mathlib were the decisive infrastructure.** The proof leaned on the **Lean** symbolic prover and **mathlib** (2M+ lines of formalized mathematics). Marcus argues this is the same special-purpose, *verifiability-rich* setup that makes math tractable for AI — and that it transfers poorly to biology, business, or robotics.
- **250,000 pages, no new techniques yet.** The proof is "hardly elegant," with no generalizable math lessons or new concepts extracted so far.
- **No commercial impact.** Kahn and Krier (DeepMind) both noted solving RH does not widen Anthropic's enterprise value or operating margins; the market barely moved on the news.
- **DeepBlue analogy.** Marcus frames it like 1997's Deep Blue vs Kasparov — an amazing but *special-purpose* brute-force result that did not generalize.

This contrasts with the OpenAI Astra results above (single-model, model-generated arguments + Lean certificates) and with [[concepts/claude-fable-jacobian-conjecture|Claude Fable's Jacobian Conjecture]] work. The recurring lesson across all three: Lean/mathlib-style machine-checkable verification is what lets frontier models contribute to math, and that same verifiability is scarce outside formal domains.

### "After Riemann, now abc?" (Dec 8, 2026)

A Dec 8, 2026 beehiiv newsletter in the same AI-skeptic commentary lane reported that **Alpöge says Claude also helped crack the abc conjecture** — the second claimed Claude-assisted open-conjecture solve in under three weeks, while the first remains unverified. Sourcing is degraded: all 20 click-tracker links were expired beehiiv tokens (HTTP 403), so the claim rests on the subject line and the ingest pre-triage summary; **confidence very low**. No peer review, preprint, or Lean/mathlib check has been reported for the abc claim, and the Lean+mathlib infrastructure argument above is only *presumed* to extend to it. The episode sharpens this page's core theme once more: an unverifiable proof is epistemically closer to a benchmark claim than to a theorem — verification, not generation, is the product. See the Dec 8 follow-up section in [[events/2026-11-20-alpoge-riemann-hypothesis-claude]]. ^[raw/newsletters/2026-12-08-after-riemann-now-abc-alp-ge-says-claude-helped-crack-it.md]

## Cogentic: the multi-agent harness pattern (2026-11-25)

Google Research shipped a batch of preprints (deterministic subexponential integer factorization,
discrete logs) produced by **Cogentic**, a harness in which existing LLMs — Gemini 4 Argon in this
batch — collaborate through a central orchestrator and a **shared database of intermediate proofs**
(method paper: arXiv 2609.40324; HN 494 pts). That is a third operating model alongside OpenAI's
industrial Lean pipeline and the human-led Alpöge/Anthropic GRH proof. Reported differentiator: the
Google papers are said to be **human-reviewed before publication** but carry **no Lean formalizations**
— the inverse of the OpenAI profile.

The useful reality check came from the thread's complexity accounting: against GNFS's ~10^47 operations,
the new algorithm needs ~10^2572 for a 4096-bit RSA key, so "the only improvement here is that this is
guaranteed to work for arbitrary numbers" (vlovich123). See
[[concepts/google-cogentic-proof-discovery]].

## Tencent HyMath / HyProver (December 2026)

On December 6, 2026 **Tencent Hy** published a research report, "Making open-source models reliable
research assistants for mathematicians" (HN 50784883, 921 pts), claiming its **HyProver** system solved
**five previously unsolved open problems** — with the striking framing that the Chinese open-weight
models involved (Hy4, Kimi K3.1 Pro, DeepSeek V4.1 Flash, Qwen4-Max, GLM-5.4) were run under honest,
explicitly *non-benchmaxxed* conditions, and the report self-criticizes its own evaluation. Commenters
praised the uncommon candor ("a level of honesty rarely seen in major LLM labs") while flagging the
weakness of **model-as-judge** grading and arguing proofs should be verified in Lean/other formal
systems — the same formalization bar OpenAI's Astra results set (see [[concepts/cross-llm-representation-transfer]]
for the same-week Hazy Research result on transferring representations between these models). The Hy
models' modest standing on the Artificial Analysis Intelligence Index (~35) was cited as evidence that
math-proof performance is a poor barometer for general reasoning. Caveat: the primary page is a
client-rendered SPA behind an auth-gated API and could not be captured at ingest; this section rests on
the HN thread (raw: `2026-12-07_hn-discussion_tencent-hymath.md`) — confidence low-to-medium pending the
full paper. If the five open-problem claims survive Lean formalization, this becomes the first
open-weight-led open-problem milestone; watch for a formalization announcement or arXiv preprint.

## Mathocalypse Tracker (Dec 18, 2026)

A live tracker now counts how many of the **100 most-studied open math problems** (zbMATH-ranked, 1996–2025 weighted) have been solved during 2026, with an AI/Human+AI/Human attribution taxonomy and written-vs-formal proof typing; announcements without public proofs are excluded. See [[concepts/mathocalypse-tracker]] — it is the empirical scoreboard the Alpöge–Claude and Anthropic conjectures debates keep referencing.

## Related Pages

- [[entities/openai|OpenAI]] — Company behind the Astra model and these results
- [[concepts/station-autonomous-math-discovery|Station]] — Decentralized multi-agent math discovery on the AlphaEvolve catalogue (arXiv:2608.23691, Aug 24, 2026); complementary paradigm: multi-model collaboration vs. Astra's single-model depth + Lean certificates
- [[concepts/gpt/gpt-rosalind|GPT-Rosalind]] — OpenAI's model for scientific discovery in biology
- [[concepts/claude-science|Claude Science]] — Anthropic's AI workbench for life sciences
- [[concepts/topology-by-example|Topology by Example]] — DRMacIver's Lean-4/Mathlib formalised topology catalogue with 5,030 agent-solvable open problems (Dec 2026); the "dense checked corpus as research instrument" paradigm, agent-facing via prompts + leaderboard
- [[concepts/formal-verification-llm-agents|Formal Verification for LLM Agents]] — Broader context for AI and formal methods
- [[concepts/cryptography-patterns|Cryptography Patterns]] — Cryptographic concepts relevant to lattice-based results
