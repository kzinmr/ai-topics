---
title: "Cryptanalysis Research Restrictions (Anthropic cyber safeguards)"
type: concept
created: 2026-12-09
updated: 2026-12-28
tags: [cryptography, ai-safety, ai-regulation, nsa, policy, ai-research, controversy, frontier-model-monitoring, safety-washing]
sources:
  - raw/articles/2026-12-09_anthropic-cyber-safeguards-cryptanalysis.md
  - raw/articles/2026-12-09_paulgrub-crypto-essay.md
  - raw/articles/2026-12-09_hn-cryptanalysis-restrictions.md
  - raw/articles/2026-12-27_deepmind_dedicated-cryptanalysis-safeguards-gemini.md
related:
  - "[[concepts/nsa-post-quantum-migration-advisory]]"
  - "[[concepts/cryptographic-capability-concealment]]"
  - "[[concepts/ai-cryptographic-vulnerability-discovery]]"
---

# Cryptanalysis Research Restrictions (Anthropic cyber safeguards)

On **December 8, 2026** Anthropic updated the Claude Usage Policy and expanded its **cyber safeguards** to prohibit using Claude to *"develop novel or improved methods to break widely used cryptography, or to solve the mathematical problems its security relies on"* ([claude.com changelog](https://claude.com/changelog/cyber-safeguards-cryptanalysis)). It is the first time a frontier lab has codified a *cryptanalysis research* ban into a usage policy, and it turns the [[concepts/nsa-post-quantum-migration-advisory]] episode from a migration-timeline story into a fight over **who is allowed to do cryptographic research with AI**.

## What the safeguard says (Anthropic)

- Applies to **Claude Opus 5.5, Fable 5.2, Mythos 5.2**; Anthropic expects it to affect **< 0.006% of Opus sessions**.
- Blocked: research aimed at finding **new ways to break widely used cryptography** — attacks on today's standard algorithms, their post-quantum replacements, or the design of secure protocols. Impacted requests get flagged under a new **"cryptanalysis"** category.
- Applies to **all customers, including the Cyber Verification Program**.
- Explicitly *not* blocked: adding encryption to an app, non-cryptographic quantum algorithms, or finding bugs in crypto code (outdated cipher suites, weak random seeds).
- Anthropic concedes it *"may block some non-violative work, including the design of new cryptography and math research that overlaps with it, like number theory and computational complexity theory"* — the over-blocking is acknowledged, with `/feedback` offered as the remedy.

## The counter-essay: Paul Grubbs, "Un cri de Cœur chiffré"

Michigan CS professor **Paul Grubbs** published a direct rebuttal the same day ([web.eecs.umich.edu/~paulgrub](https://web.eecs.umich.edu/~paulgrub/essay.html), 376 HN pts). His thesis: the safety concerns are *legitimate*, but restrictions now contemplated *"could be nothing short of a catastrophe for public cryptographic research"* — enabling *"the NSA [to] accomplish in one fell swoop what it has sought... over the past half-century: the strangulation of independent, and especially academic, research in cryptography."* His line: *"The NSA could win the next Crypto War without firing a shot, all in the name of AI safety."*

Grubbs documents the escalation: internal frontier-lab restrictions → government involvement → NSA's Dec 2 post-quantum migration call citing undisclosed AI findings → Anthropic's sweeping Dec 8 restrictions. Colleagues report frontier models now **rebuffing ordinary academic crypto work** they assisted with weeks earlier.

## The HN debate (item 50813672)

- **Restrict-then-liberalise camp:** *"it should be restricted at least for a while... only handed out to accredited researchers and trusted organizations... by the time open weight models are capable of this, the majority of low-hanging fruit already have been identified"* (karlgkk).
- **"The cat is out of the bag" camp:** *"restricting global access to things... there is trillions of flops of GPUs out there, restricting access means giving blackhats an edge. That is all"* (asdfsa32); *"Information wants to be free"* (LPisGood).
- **Incentive-distortion critique (tptacek):** restricting research on *deployed* crypto while leaving *unused* crypto easy pushes grad students toward low-value "constructive" projects — already a known pathology in academic cryptography that rewards construction over offense.
- **The un-drawable line (keeganryan):** you cannot separate "studying lattice algebra for theoretical FHE" from "ML-KEM, which is deployed"; any constructive security proof uses the same tools as cryptanalysis. This directly attacks the safeguard's central distinction.

## Abliteration reality check

In the companion thread on Anthropic's own changelog post (item 50811208), commenters noted the restriction is largely unenforceable against motivated users: *"Essentially every open weight model has uncensored/heretic/abliterated versions"* — citing a fresh **Cyber-Frost-35B** (a Qwen4-35B-A3B abliteration) on Hugging Face within hours ([nfriedly]). The counterpoint is that *generic* refusal removal breaks legitimate safety (prompt-injection defense), so targeted abliteration is the real technique, not blanket de-refusal ([Onavo]). One thread observed the empirical record: *"Open weight [frontier] hasn't led to the end of the world, only to a modest uptick in cybercrime — exactly what people who didn't have a vested interest in closed AI predicted"* ([ls612]), undercutting the closure case that underpins the safeguard.

## Google DeepMind follows suit (Dec 27, 2026)

Nine days after Anthropic, Google DeepMind announced **"Dedicated cryptanalysis safeguards for Gemini"** (official blog, Dec 27, 2026; HN 176 pts): the Generative AI Prohibited Use Policy is updated to make explicit that reducing the security of widely used cryptography is prohibited, and safeguards are rolling out on the latest Gemini models (**presently Carbon and Neon**). This makes the cryptanalysis ban a **de facto frontier-lab industry norm** — two of the big three labs, unilaterally and within three weeks of the Dec 2 NSA/CISA/ONCD advisory (which DeepMind cites, noting it joined "seven other AI labs and internet companies" in pledging support for PQC migration).

DeepMind's formulation is *broader in theoretical scope* than Anthropic's: blocked uses include breaking widely used schemes, weakening hardness assumptions, **or "reducing the gap between computational complexity classes in ways that impact cryptography"** (i.e., P-vs-NP-style results with crypto consequences). Carve-outs explicitly preserved: PQC code migration, crypto-library usage, defensive security reviews, textbook study of cryptography/cryptanalysis, and generating/checking mathematical proofs (cites the AlphaProof Code formal verification of the Signal protocol). DeepMind acknowledges false positives ("unnecessary refusals"), promises refinement, and points to its **Fairwind Program** for defender engagement.

Differences worth tracking: DeepMind names affected models (Carbon, Neon) but publishes no impact estimate (Anthropic: <0.006% of Opus sessions); DeepMind frames engagement "with the U.S. government" openly. Whether OpenAI follows (its model-spec/cyber guardrails currently lack an explicit cryptanalysis clause) is the next checkpoint. Meanwhile classical, non-AI cryptanalysis continues openly — see [[concepts/sha512-collision-attacks]] (ePrint 2026/3595, same week).

## Assessment

- **Confidence: high** on Anthropic's policy text (official changelog) and Grubbs' essay (author's own page).
- **Contested, dated:** whether restrictions meaningfully slow adversaries (Grubbs/tptacek) versus buying defenders months (karlgkk/JoshTriplett) is unresolved and is the live question. This is the **industry-side** of the same event as the NSA advisory and the labs' Dec 5 joint statement; the concealment rationale is analyzed abstractly in [[concepts/cryptographic-capability-concealment]] (Goldwasser's "slowing legitimate research won't stop adversaries" argument there is the labs' own justification).

## Related

- [[concepts/nsa-post-quantum-migration-advisory]] — the Dec 2 policy event that triggered the chain
- [[concepts/cryptographic-capability-concealment]] — the theory of provably hiding model skills
- [[concepts/ai-cryptographic-vulnerability-discovery]] — the underlying AI-found crypto break

## Sources

- [Claude changelog: cyber safeguards for cryptanalysis](https://claude.com/changelog/cyber-safeguards-cryptanalysis)
- [Paul Grubbs, "Un cri de Cœur chiffré"](https://web.eecs.umich.edu/~paulgrub/essay.html)
- [HN discussion (item 50813672, 376 pts)](https://news.ycombinator.com/item?id=50813672)
- [HN discussion of the changelog (item 50811208, 190 pts)](https://news.ycombinator.com/item?id=50811208)
- [Google DeepMind: Dedicated cryptanalysis safeguards for Gemini (Dec 27, 2026)](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/) — raw: `raw/articles/2026-12-27_deepmind_dedicated-cryptanalysis-safeguards-gemini.md`
