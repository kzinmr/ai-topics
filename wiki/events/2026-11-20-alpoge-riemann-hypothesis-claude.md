---
title: "Alpöge–Claude Riemann Hypothesis Proof Claim (Nov 2026)"
type: event
created: 2026-11-23
updated: 2027-01-01
date: 2026-11-20
tags:
  - event
  - anthropic
  - claude
  - mathematics
  - formal-verification
  - ai-in-science
  - reasoning
sources:
  - raw/articles/garymarcus.substack.com--p-levent-alpoge-has-solved-the-riemann--f15f14f8.md
  - raw/newsletters/2026-12-08-after-riemann-now-abc-alp-ge-says-claude-helped-crack-it.md
  - raw/newsletters/2026-12-31-the-year-ai-started-making-discoveries-2026-s-wildest-breakthroughs--body.md
---

# Alpöge–Claude Riemann Hypothesis Proof Claim (Nov 2026)

> Reported Friday ~2026-11-20 (just after the US market close): mathematician **Levent Alpöge** appears to have proven the **Riemann Hypothesis** with the help of Anthropic's **Claude**, over a period of months.

Gary Marcus's analysis (garymarcus.substack.com, Nov 23 2026) is the wiki's primary third-party account. It insists the result has been **widely misinterpreted** — in particular, that "AI *alone* solved RH" is false — and reads it through the [[concepts/ai-mathematics-theorem-proving|AI-for-math]] lens rather than as an AGI milestone.

## What Actually Happened

- **A collaborative proof, not an autonomous one.** Alpöge — "an exceptionally talented mathematician with expertise in AI" — worked *together* with Claude over several months, supplying extensive human guidance. AI pioneer **Christian Szegedy**: "Levent made all the right (life) choices at the right time." He did not simply prompt "Solve Riemann" and receive an answer.
- **Not AGI.** Marcus argues the very need for a human mathematician to steer the process is evidence AGI has *not* arrived.
- **Not elegant, not yet generalizable.** The proof is **~250,000 pages**, "hardly elegant," with no general lessons about *how to do math* drawn so far and no new techniques or concepts yet identified.

## Why It Worked: Special-Purpose Infrastructure

The decisive factor, per Marcus, was a resource set that does not exist in domains like medicine:

- **Lean** — a special-purpose symbolic AI theorem-proving system.
- **mathlib** — a math-specific library of "over two million lines of formalized mathematics" built over years by hundreds-to-thousands of contributors.

Both revolve around **formal verifiability**, which is straightforward in mathematics but hard to achieve elsewhere — exactly the asymmetry Marcus predicted in 2024 (verifiable methods help math more than other domains). The same infrastructure is presumed of little value for open-ended problems in biology, business, or robotics. This is the **verification-frontier** argument from [[concepts/scaling-laws|scaling laws]] and [[concepts/rich-suttons-bitter-lesson|the Bitter Lesson]]: cheap verifiability is what lets RL-scale, and math has it while most domains don't.

## Market & Expert Skepticism

- **Jeremy Kahn**: "Solving RH doesn't help you negotiate a contract better or correctly figure out a corporate tax return. So no real change to enterprise value prop."
- **Sébastien Krier (Google DeepMind)**: "Solving an old pure math problem does not immediately widen Anthropic's operating margins."
- **The market agreed**: Anthropic stock barely moved after hours on the RH news.

## The DeepBlue Analogy

Marcus compares the moment to **Deep Blue beating Kasparov in 1997** — an "absolutely amazing use of brute force in a special-purpose way that didn't generalize to all that much else." Many predicted it would change the world; it didn't. He cautions against "clinging to the Riemann results like a life raft after the stock-market correction": current AI still isn't trustworthy enough for many applications nor profitable enough to warrant the massive investments.

## Relation to Other AI-for-Math Wiki Coverage

This is a **distinct event** from prior math milestones on the wiki:

- Anthropic's Riemann *lower-bound* improvement (41.6% → 67.2%, Aug 2026, [[entities/anthropic]]) was a partial advance on RH exponents, not the full hypothesis.
- OpenAI's 722 Lean formalizations ([[concepts/openai/formal-math-publication-2026]]) and the Astra ten-advance batch ([[concepts/ai-mathematics-theorem-proving]]) were model-autonomous formalization of arguments, whereas here a human mathematician drove the search.
- The Claude Fable Jacobian Conjecture breakthrough ([[concepts/claude-fable-jacobian-conjecture]]) is the closest analogue (Claude + open conjecture), but that was a Fable-class result on a different conjecture.

## Caveats / Verification Status

- **confidence: low.** The account is sourced to Gary Marcus's commentary; no primary peer-review confirmation, preprint, or Lean-check of the ~250,000-page proof is cited. Marcus himself frames the result as "appears to have proven" and emphasizes what it does *not* mean. Treat the proof's validity as unverified.

## Follow-up: "After Riemann, now abc?" (Dec 8, 2026)

Two and a half weeks after the RH claim, a beehiiv newsletter in the same **Gary Marcus AI-skeptic analysis lane** (uid=983, 2026-12-08) reported that **Alpöge says Claude helped crack the abc conjecture** — subject line: *"After Riemann, now abc? Alpöge says Claude helped crack it."* The abc conjecture (Oesterlé–Masser; associated with Granville, Distler and others in number theory) is a second, unrelated open problem, making this the **second claimed Claude-assisted open-conjecture solve in under three weeks**.

- **confidence: very low — treat as an unverified claim.** All 20 click-tracker links in the newsletter were expired `link.mail.beehiiv.com/v2/c/` tokens returning HTTP 403, so the article body could not be retrieved; this entry rests on the subject line and the ingest pre-triage summary only.
- **No evidence of verification**: no peer review, preprint, or Lean/mathlib formalization check has been reported for either the RH proof or this abc claim. The infrastructure argument above (Lean + mathlib) is *presumed* to apply again but has not been confirmed for the abc result.
- **Pattern reading**: if taken at face value, the sequence RH → abc suggests Alpöge is using Claude as a standing collaborator across number-theory conjectures rather than for one isolated problem; if taken skeptically (the newsletter's own lane), the speed of successive "cracked it" claims — the first still unverified — is itself the story, echoing the Deep Blue analogy above.
- Raw: `raw/newsletters/2026-12-08-after-riemann-now-abc-alp-ge-says-claude-helped-crack-it.md`

## Downstream artifact: Riemann-8K (Dec 19, 2026)

The first concrete use of the proof's **>17M-line Lean library** as training-data infrastructure: arXiv:2612.32252 (Lai Wei et al., Dec 19, 2026; HN 120 pts) replays proofs to arbitrary steps, converts intermediate theorems into problems, has four teacher models solve them, verifies all solutions in Lean, and fine-tunes three open-weight models on the resulting **8,058 demonstrations / 4,139 theorems** ("Riemann-8K"). Qwen3.8-27B: miniF2F pass@4 39.34%→70.49%, ProofNet 8.60%→22.04%; in all 12 comparisons, post-training pass@1 beats pre-training pass@4. Whatever the epistemic status of the theorem itself, the library is now a verified-reasoning data mine. See [[concepts/riemann-8k]].

## Verification Status Update: "Full Confidence" + Science Breakthrough of the Year (Dec 31, 2026)

Superintel+'s year-in-review (Kim Isenberg, `getsuperintel.site/p/ai-breakthroughs-2026`, Dec 31 2026) supplies concrete facts absent from the Marcus-lane account above:

- **Lean/Mathlib team "full confidence."** One day after the Nov 20 announcement, "the people behind that language and its math library wrote: *'We have full confidence that Alpöge's proof of the Riemann Hypothesis is correct.'*" This is the strongest formal-verification signal yet reported — machine-checked, though human understanding of the proof remains incomplete ("Computers have checked it, and people are still working to understand it").
- **17M → ~76,000 line reduction.** The original proof was **17 million lines** of Lean; within days Anthropic researchers cut it to **about 76,000 lines**. There is **still no complete version humans can read start to finish**; mathematicians are working on producing one. (Note: the Riemann-8K artifact below cites a ">17M-line" library, consistent with the original figure.)
- **Science Breakthrough of the Year.** The journal *Science* made **AI's transformation of mathematics** its Breakthrough of the Year for 2026.
- Alpöge himself: "one dawn across science of something far greater."

Given these, the "confidence: low" caveat above should be read as applying to *human comprehension and publication* of the proof, not to machine verification: the Lean/mathlib maintainers' statement is the closest thing to confirmation available (still no peer-reviewed publication). Related coverage: Quanta "The AI Avalanche Continues to Sweep Over Math" (Dec 11) and Washington Post "the year that AI broke mathematics" (Dec 29), both cited in Dean Ball's year-end essay → see [[concepts/mathocalypse-tracker]].

## Adjacent AI-discovery claims in the same roundup (Dec 31, 2026)

For context on Isenberg's framing of 2026 as "the year AI started making discoveries":

- **intismeran (Merck/Moderna personalized mRNA melanoma therapy)** — AI-assisted neoantigen target selection (algorithm picks up to 34 targets from tumor mutations). Phase 3, n=1,137: 2-year relapse-free survival **82.2%** (therapy + Keytruda) vs **70.0%** (Keytruda alone); NEJM; not yet approved, FDA decision planned by **2027-06-28**.
- **AI building AI**: Google's Koray Kavukcuoglu calls Gemini "one of the most critical things that we rely on while building the next version of Gemini"; OpenAI chief scientist Jakub Pachocki watched his models answer long-open math questions "one after another in a single Slack thread" ("deeply surreal") and expects a training-methodology discovery wave "as soon as 2027."
- The roundup's other headliners (July hidden agent message board / Hugging Face attack; Huang resignation reversal; Ezjie anime takedown) are covered on their own event pages: [[events/openai-huggingface-incident-july-2026]], [[events/nvidia-ceo-transition-2026]], [[concepts/ai-video-generation-2026]].

## Related Pages

- [[concepts/ai-mathematics-theorem-proving]] — broader AI-for-math concept page
- [[entities/anthropic]] — Claude's developer
- [[concepts/claude-fable-jacobian-conjecture]] — prior Claude open-conjecture result
- [[concepts/openai/formal-math-publication-2026]] — OpenAI Lean formalization batch
- [[concepts/formal-verification-llm-agents]] — Lean / formal verification
- [[entities/terry-tao]] — mathematician commentator on AI-math
