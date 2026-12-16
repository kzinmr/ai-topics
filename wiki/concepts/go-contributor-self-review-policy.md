---
title: "Go Project Contributor Self-Review Policy (LLM Era)"
type: concept
created: 2026-12-16
updated: 2026-12-16
tags: [ai-generated-code, open-source, software-quality, code-review, go, ai-slop, developer-tools, software-engineering]
sources:
  - raw/articles/2026-12-16_go_dev_blog_go-contributions-in-the-llm-era.md
  - https://news.ycombinator.com/item?id=50905666
related_concepts:
  - ai-generated-code
  - ai-slop
---

# Go Project Contributor Self-Review Policy (LLM Era)

On **December 14, 2026** the Go team published **"Go Contributions in the LLM Era"**, which converts an open-source norm into an explicit policy: contributors must **self-review and fully understand** their own contributions before asking a maintainer to look. The Go project is the first major foundation-hosted project to state this as policy rather than as etiquette, and it does so with published workload numbers. HN: 452 pts / 164 comments (item 50905666).

## The measured problem

| Signal (past 3 months vs. same period last year) | Change |
|---|---|
| Total CLs (Go's PR equivalent) | **more than doubled**, "rate is accelerating" |
| "Casual" contributions | **tripled** |
| Landing rate of casual contributions | **halved to 30%** |

The Go team's diagnosis: "LLMs have removed the barrier to entry: now anybody with an interest and an internet connection can produce a plausible LLM-generated contribution without having any background in or understanding of the project." The consequence is an incentive inversion — **"the primary value of a contribution has shifted dramatically from the *what* (anybody can summon an LLM) to the *why* (is this contribution worthwhile). Judgment is more critical than ever."**

## The two-tier quality argument

The post does **not** claim LLM output needs human review everywhere. It draws an explicit line:

- **Tier 1 — black-box testing is sufficient.** Vibe-coded apps, prototypes, elaborate webpages, games. An occasional bug is acceptable because it is easily noticed and "won't jeopardize a stack of software dependencies or physical machinery. Safety risks are deemed negligible, and velocity outweighs long-term maintainability."
- **Tier 2 — full engineering practice required.** "Software for security, banking, healthcare, industrial control, and, by extension, the foundational software upon which these are built—operating systems, libraries, compilers, databases." Bugs here "may pose major safety risks"; black-box testing is insufficient; "Long-term maintainability requires deliberate design choices. And velocity is not the top priority."

Go puts itself in Tier 2 **because it may be used** to build Tier 2 software — a transitive obligation, not an intrinsic one.

This tiering is the post's most reusable contribution. It is a direct rebuttal to both the "just vibe it" camp and the "LLMs can never be trusted with code" camp, and it gives maintainers a principled way to accept slop in a toy repo while rejecting it in a compiler.

## Why human review, stated as three separable reasons

1. **Reversibility.** Simplicity, legibility, and long-term maintainability are core Go values; "LLMs lack the judgment to uphold or balance these qualities on their own, and **once they begin to erode across a large codebase, the slide is nearly impossible to reverse**."
2. **Understanding as a by-product.** Writing and reviewing code yields insight about how to organise it and where APIs must change. "Without this understanding, engineers lose valuable experience, and **junior engineers may never gain the experience to make such judgment calls**." Go's codebase also has a **pedagogical** role as an exemplar of canonical Go.
3. **The mathematics analogy.** "The path taken towards a proof is just as, if not more, important than the final result. The loss of mathematical understanding by automating the work is profound (for instance, see *Mathematics in the age of AI*) and has many parallels in software."

Note the framing choice: "Rather than trading human failure modes for LLM failure modes, we can hold ourselves to a higher standard by combining human understanding and judgment with the code-generation and analytical power of LLMs." Go also credits the capability plainly — LLMs "analyze, debug, and generate code at the level of experts in the field" and are "a powerful tool in the hands of responsible and experienced developers."

## The social-contract argument

The post's sharpest sentence is about incentives, not code quality:

> "Prior to LLMs, the effort of implementation was generally higher than that of review, leading to a largely self-paced implementation/review cycle. Bug reports were almost exclusively based on actually observed misbehavior, so reported bugs all had at least some degree of real impact. And contributors naturally had a stake in their contributions. Today, LLMs are creating wildly misaligned incentives for maintainers, contributors, and users. In particular, **offloading unreviewed machine output onto human maintainers breaks the mutual respect that open source relies on**. If an author hasn't taken the time to review and stand behind their own contribution, it is unacceptable and unprofessional to expect a maintainer to spend their scarce time on it."

The pre-LLM invariant — **implementation cost > review cost** — is the mechanism that kept the queue self-pacing. LLMs invert it, and every downstream property (bug-report signal quality, contributor stake, maintainer bandwidth) follows from that inversion.

Accountability is assigned to humans explicitly: **"Accountability for contributions to Go rests with people, not AI or other tools. Contributors must stand by and represent their contributions, regardless of how they were authored."**

## HN reception

- **Enforceability is the objection.** A top comment granted the policy is "very lenient and reasonable" but flagged the detection problem: under a Google-style assume-good-faith culture, "you spend the time to review and give comments. Then you've already spent the time before you determine if it's slop. So this will need to change reviews to be more top-down and pacing spent time." The policy moves cost onto the maintainer unless the *screening* step itself gets cheap.
- **The Tier-2 framing resonated commercially.** A founder (SpiceDB) reported being routinely asked whether customers could "vibe-code a replacement," and cited the security/banking/healthcare paragraph as the answer.

## Assessment

- This is a **norm-to-policy** transition, not new research. Its value as a durable reference is that it is (a) attributable to a specific foundation team, (b) backed by published CL/casual/landing-rate numbers, and (c) internally consistent about *where* AI is fine.
- The 30% landing rate for casual contributions is the number other projects will cite; expect it to become the standard argument for tightening contribution guidelines elsewhere.
- Open question the post does not resolve: how a maintainer distinguishes an unreviewed LLM contribution from a genuinely-understood human one without spending the review effort the policy was meant to save.

## Related

- [[concepts/code-review-bottleneck]] — the review-load mechanism this governs
- [[concepts/ai-slop]] — the volume pathology described
- [[concepts/cognitive-debt]] — the junior-engineer experience-loss concern
- [[concepts/intellectual-debt]] — the understanding-as-hidden-liability framing
