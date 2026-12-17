---
title: "Problem Finding vs Problem Solving (AI critique)"
created: 2026-12-17
updated: 2026-12-17
type: concept
tags: [ai-ethics, automation, ai-agents, human-ai-interaction, cognition, cognitive-science, education, ai-skepticism, philosophy, context-engineering]
sources:
  - raw/articles/2026-12-17_fastai-problem-finding.md
  - https://www.fast.ai/posts/2026-12-09-problem-finding/
  - HN discussion: https://news.ycombinator.com/item?id=50926332 (525p, 2026-12-16)
confidence: high
---

# Problem Finding vs Problem Solving (AI critique)

**"AI Undermines Decades of Research on Effective Problem Solving"** is part 1 of a two-part fast.ai essay by **Rachel Thomas** (published 2026-12-09, based on her invited keynote at the **NeurIPS 2026 Education Track**). Its core claim: the current AI trajectory — models trained to take a *well-defined problem* and emit a *solution* — optimizes for the *easy* half of cognition while quietly de-prioritizing the hard half that 50+ years of research says actually determines outcomes: **finding and formulating the right problem to solve.**

> Companion essay (part 2) covers AI and human happiness. Cited collaborator: Nathan Cooper (first flagged the literature); feedback by Jeremy Howard. This is a *critical* counterweight to the [[concepts/agentic-engineering]]/[[concepts/harness-engineering/agentic-loop]] automation consensus.

## The central distinction

Thomas marshals a cross-disciplinary literature — art, molecular biology, industrial design — all converging on the same finding: **the hardest part of problem solving is not solving the problem, it's deciding what problem to solve.** Today's foundation models are optimized for the *solution* step and, in her framing, actively "filter out exploratory work from which unexpected solutions have historically emerged."

### Evidence

- **Getzels & Csikszentmihalyi (1960s, SAIC still-life study)**: art students given 60 minutes; "problem finders" who spent up to 50 min *exploring/starting over* were rated more original and, five years later, had **more successful art careers**. The students who rushed straight into sketching were **most likely to have left the field entirely.**
- **Molecular biology (activator/inhibitor)**: participants told to hunt for "the activator gene" ran a series of failed experiments and got stuck; those who asked the broader "what explains the anomaly?" reached the real insight (it was *inhibition*, not activation). Framed as **finding evidence for a known hypothesis vs. finding the hypothesis in the first place.**
- **Industrial design — problem/solution-space co-evolution** (Maher & Poon 1994; replicated on the "Dutch train litter bin" study with professional designers): for hard problems neither the problem space nor the solution space is well-defined up front; they **co-evolve** through back-and-forth reframing.

## The "bitterest lesson"

Playing on Rich Sutton's *Bitter Lesson*, **Diogo Almeida** (TypeSafe AI co-founder) is quoted: the *bitterest* lesson is that **doing the right task matters more than data, compute, and algorithms** — "What good is progress if you're not doing the right task in the first place?" An algorithm that optimizes beautifully toward the wrong goal is confidently lost in "a subspace that does not contain what we most need to find."

## Automation agents vs collaboration agents

The essay's most actionable frame is a taxonomy from Princeton's **Arvind Narayanan**:

| | **Delegation / automation agent** | **Collaboration agent** |
|---|---|---|
| Good for | Well-defined task, intentions specified up front (problem *solving*) | Evolving goal, problem *finding* |
| Reliability | Critical | Possibly a *hindrance* (exploration needs tolerance of mess) |
| Train / scaffold / eval | One way | "should be trained, scaffolded, and evaluated differently" (Narayanan, ICML 2026) |
| Effect on human skill | Automation logic | Augmentation logic |

Thomas ties this to her own **2018 anti-AutoML essays** and **ICML 2019 keynote** — "how can humans and computers work together… as opposed to trying to automate humans away?" — and notes fast.ai/Answer.AI's **SolveIt** attempts to build co-evolving, small-iterative-step work *against* the grain of how foundation models are trained.

## The normative / political point

Thomas argues the industry's single automation-first path is a **set of concrete executive choices**, not an inevitability. She quotes Nobel economist **Daron Acemoglu**: when we say models are "misaligned with human objectives… which humans? Whose objectives?" — AI leaders' interests differ from workers' and the developing world's. Her closing position: more people with *different values* should get to shape which AI path we take (the throughline of her decade of fast.ai work).

## Why it matters for the wiki

This is a well-sourced intellectual foundation for the "collaboration vs automation" school, and a direct critique of the [[concepts/harness-engineering/agentic-loop]]/delegation-agent paradigm that dominates agent engineering. Pair with [[concepts/ai-skepticism-movement]], [[concepts/ai-agent-traps]] (automation failure modes), and [[concepts/harness-engineering]] (scaffolding is exactly what Narayanan says collaboration agents need *differently*). The automation/collaboration split is a recurring axis in [[concepts/agentic-engineering]] that deserves its own framing.

## Related

- [[concepts/harness-engineering/agentic-loop]], [[concepts/agentic-engineering]] — the automation paradigm under critique
- [[concepts/ai-skepticism-movement]], [[concepts/ai-agent-traps]]
- [[concepts/harness-engineering]] — scaffolding/eval differences
- [[concepts/context-engineering]] — "more context" as a partial (insufficient) answer
- [[concepts/jeremy-howard]] — co-author / fast.ai co-founder
