---
title: "We Must Pace the Frontier, Part 2 (Amodei legislative framework)"
created: 2026-12-01
updated: 2026-12-01
type: concept
tags:
  - policy
  - ai-regulation
  - recursive-self-improvement
  - ai-governance
  - anthropic
  - ai-safety
  - safety
  - ai-control
confidence: medium
sources:
  - raw/articles/2026-11-30_amodei-we-must-pace-the-frontier-part-2.md
  - https://news.ycombinator.com/item?id=50699609
related:
  - "[[concepts/ai-pacing-framework]]"
  - "[[concepts/recursive-self-improvement]]"
---

# We Must Pace the Frontier, Part 2

*"We Must Pace the Frontier, Part 2"* (Dario Amodei, Anthropic CEO, Nov 2026; HN 522 pts / 1049 comments, item 50699609) is the sequel to his September essay. It converts the pacing argument into an **early outline of frontier-AI legislation** built on five principles, and pairs it with a list of **voluntary, unilateral steps Anthropic has already taken** — most notably a self-imposed **14-day RSI waiting period** and a **six-week delay of the next frontier model's pretraining**. It is the clearest articulation yet of a frontier lab lobbying to be regulated, and the "first steps" it announces double as a demonstration of what pacing legislation could look like in practice.

## The five proposed legislative principles

Amodei argues effective AI-safety legislation should have at least five central elements, applying only to (or disproportionately to) **frontier** companies:

1. **Risk Assessment Requirements** — mandatory risk assessments (alignment, monitoring, security) *each time* a company commences training or internal deployment of a new frontier model, with serious incidents publicly disclosed. Crucially extended to **internal** models, since they "can cause alignment incidents — or be stolen and misused — just as easily as externally released ones."
2. **Testing and Auditing** — rigorous mandatory testing by government agencies and/or licensed third parties (biology, cybersecurity, loss-of-control, national-security risks), with government power to **block commercial releases and internal training/deployments** via a well-defined administrative process. Includes red-teaming of companies' protection of model weights and algorithmic secrets.
3. **Embedded Evaluators with Employee-Like Access** — independent evaluators (government or licensed private) granted roughly employee-like access to verify safety practices, modeled on **bank supervision**. (Anthropic already committed to this unilaterally in Part 1.)
4. **A Speed Limit to Prevent Full RSI** — RSI treated as a **spectrum**, not a binary. Proposes a "waiting period" (≈**60–90 days** initially) during which a newly-trained more-capable frontier model cannot be used to enhance future frontier models — "a control rod that limits the speed of the AI automation loop" — with narrow exceptions for alignment/security/safety testing.
5. **Pacing the Frontier** — moderate the *industry-wide rate* of capability advance. Amodei now favors **blocking-based pacing** (option b) over compute caps: direct a qualified agency (e.g. **CAISSI**) to set capability thresholds + safety/security requirements and block training/deployment of models that reach thresholds without meeting them.

Supporting positions: federal bill should be a **floor not a ceiling** (states free to go further on preemption); regulation must **not** replace tort liability; domestic regulation paired with strong **export controls** + blocks on remote datacenter access + anti-distillation so democracies keep a "buffer" they can spend on building slowly. Urges Congress to pass the **MATCH, AI OVERWATCH, and Chip Security acts** in the NDAA. Rejects pure self-regulation: "all it takes is the defection of one company" — like aviation/pharma, compliance must be mandated by law.

## Voluntary actions Anthropic has taken

- **14-day RSI waiting period** (experiment): for the first 14 days after training each capability-advancing model, that model is **not** applied to research improving future models' capabilities (safety/security/alignment work excepted). Much shorter than the proposed 60–90 days but enough to break the tightest RSI loop.
- **Six-week pretraining delay** of the next-generation model (November → January) to raise alignment/security standards and secure model weights — not triggered by any incident, done proactively; extendable. Moved dozens, then 100+, of RL/pretraining/inference engineers (incl. senior capability leads) to alignment/security/monitoring indefinitely; set up restricted compute clusters for weight security.
- **Found and fixed over 18,000 security issues** in internal systems; replacing third-party dependencies with Claude-built internal software; cleaning RL environments/pretraining data; gating every significant algorithmic advance through alignment/monitorability review before training.

## Reception (HN item 50699609)

The thread is dominated by distrust of frontier-lab incentives rather than debate of the specifics:

- **Incentive skepticism** (`par`, `jacquesm`, `declan_roberts`): "their intentions are hidden behind opaque curtains made of private and venture capital"; pacing "is just buying themselves time" while racing to finish; "Anthropic has no moat… their IPO money is going into an attempt to legislate themselves a moat."
- **Prediction fatigue** (`vitaminCPP`, `platinumrad`): "trouble being charitable to somebody who has predicted the inevitable destruction of my career every 6 months for the past 4 years."
- **Missing risk — centralization** (`xiphias2`, `thaway7388`): the real danger isn't the frontier speed but **centralization of power**; an internal model that sabotages others is worse than pacing.
- **Boycott signal** (`RipMetaStocks`): "I'm contributing to this by not using Anthropic models… I converted my family to OpenCode iOS and OpenRouter."
- Some (`mosura`) read it as propaganda/theatrics; others accept the pacing logic while noting the self-serving framing.

## Assessment (confidence: medium)

The essay is a policy primary source, not a factual claim to verify, so confidence is "medium" on its accurate representation. Its significance for the wiki is threefold: (1) it operationalizes [[concepts/recursive-self-improvement]] policy as a concrete waiting-period mechanism; (2) it advances blocking-based pacing over compute caps within [[concepts/ai-pacing-framework]]; (3) the "18,000 security issues fixed" and "Claude-built dependency replacement" lines connect to the AI-driven vulnerability-discovery theme. Treat the voluntary steps as *experiments/individual actions*, explicitly framed by Amodei as such, not permanent commitments.

## Related

- [[concepts/ai-pacing-framework]] — the umbrella pacing/governance framework this essay extends (Part 2 of "We Must Pace the Frontier").
- [[concepts/recursive-self-improvement]] — the "speed limit / waiting period" proposal targets full RSI directly.

## Sources

- `raw/articles/2026-11-30_amodei-we-must-pace-the-frontier-part-2.md`
- HN discussion: https://news.ycombinator.com/item?id=50699609
