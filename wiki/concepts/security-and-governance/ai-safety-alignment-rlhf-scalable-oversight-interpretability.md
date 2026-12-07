---
title: "AI Safety & Alignment — Hub (RLHF, Scalable Oversight, Interpretability)"
type: concept
aliases:
  - ai-safety-alignment-rlhf-scalable-oversight-interpretability
  - ai-safety-and-alignment
created: 2026-04-25
updated: 2026-12-06
tags:
  - ai-safety
  - alignment
  - interpretability
  - methodology
  - redirect
related:
  - concepts/security-and-governance/ai-safety
  - concepts/ai-alignment
  - concepts/interpretability
  - concepts/post-training/rlhf
  - concepts/ai-control
sources: []
---

# AI Safety & Alignment — Hub

> **Routing hub.** Two bulk-generated stubs — this one and [[concepts/security-and-governance/ai-safety-and-alignment]] — carried tag-pile titles (`ai-safety, alignment, rlhf, scalable-oversight, interpretability` and `ai-safety-and-alignment`) and attracted a combined **~15 inbound wikilinks** from pages that needed an entry point into the safety cluster, while holding no content themselves. This page is that entry point. It does not restate the material; it tells you which of the six canonical pages to open, and adds the one organising frame none of them provides: the **alignment / control / oversight / interpretability** division of labour.

## Start Here — The Six Canonical Pages

| Question | Page | Notes |
|---|---|---|
| What *is* the field, and what are its competing schools? | [[concepts/security-and-governance/ai-safety]] | The umbrella. Three paradigms: empirical/engineering (OpenAI–Brockman), research/alignment-science (Anthropic, Thinking Machines), structural/architectural (Drexler–CAIS). Plus the 2023–24 safety exodus. |
| What does "aligned" even mean, and can it be achieved? | [[concepts/ai-alignment]] | Negative vs positive alignment; the preference–wellbeing divergence; Sean Goedecke's Alignment Impossibility Thesis (Nov 2026). |
| How do we train behaviour from feedback? | [[concepts/post-training/rlhf]] | The RLHF reference page, incl. DPO/ORPO/KTO/GRPO spectrum and Goodhart over-optimization. See also [[concepts/post-training/rlhf-dpo-preference]]. |
| How do humans supervise systems better than themselves? | [[concepts/ai-control]] | The *second* line of defense — system-level mitigations assuming the model is adversarial. Complements alignment rather than replacing it. |
| What is happening inside the model? | [[concepts/interpretability]] | Mechanistic approaches, landmarks, developer significance, and the alignment-impossibility skepticism. |
| What principles are encoded instead of learned? | [[concepts/constitutional-ai]] | CAI as Claude's character/values framework, plus Boaz Barak's anthropomorphism critique. |

## The Four-Position Division of Labour

The reason "AI safety" generates so much talking-past-each-other is that these four activities are often conflated. Keeping them separate is the most useful single frame:

```
            addresses the CAUSE                addresses the IMPACT
        ┌──────────────────────────┐      ┌──────────────────────────┐
        │  ALIGNMENT               │      │  AI CONTROL              │
        │  make the system want    │      │  assume it wants the     │
        │  the right thing         │      │  wrong thing; contain it │
        │  (RLHF, CAI, RLAIF)      │      │  (monitoring, ACLs,      │
        │                          │      │   sandboxing, honeypots) │
        └──────────────────────────┘      └──────────────────────────┘
                      ▲                                   ▲
                      │  tells us what to fix             │  tells us when
                      │                                   │  alignment failed
        ┌─────────────┴────────────┐      ┌───────────────┴────────────┐
        │  INTERPRETABILITY        │      │  SCALABLE OVERSIGHT        │
        │  read the model's       │      │  evaluate outputs we       │
        │  internals              │      │  cannot check ourselves    │
        │  (mech interp, sparse   │      │  (weak-to-strong, debate,  │
        │   encoders, steering)   │      │   RLAIF, process rewards)  │
        └──────────────────────────┘      └────────────────────────────┘
```

| Position | Core question | Failure mode if pursued alone |
|---|---|---|
| **Alignment** | Will the system pursue the goals we intend? | Optimizing a proxy → Goodhart / reward hacking; no ceiling, only a floor (see negative-vs-positive alignment) |
| **Interpretability** | Do we actually know what it is doing? | Audits look clean while behaviour drifts; no guarantee of behavioural coverage |
| **Scalable oversight** | Can a weaker supervisor reliably judge a stronger model? | Human raters saturate; LLM-as-judge inherits the judge's own blind spots |
| **AI control** | What happens when the above all fail? | Containment becomes the *only* defense; single-point-of-failure security posture |

The wiki's position, per [[concepts/ai-control]]: control is a **complement** to alignment, not a substitute — prudent precisely because the other three can fail silently.

## The Two Paradigms (Condensed)

- **Empirical/engineering safety** — safety scales *with* capability via testable iteration: RLHF, red-teaming, eval environments, safety integrated into the product pipeline. Criticised for trading rigour for product velocity.
- **Alignment-science research** — invest before scaling: scalable oversight, interpretability, constitutions, process supervision ("Let's Verify Step by Step"). Criticised for timelines that lag deployment reality.
- **Structural/architectural** — reframe away from a single world-optimizing agent altogether: CAIS, bounded agent-services, oracles that predict human concerns. See [[concepts/comprehensive-ai-services]].

Full treatment, including named proponents and the 2023–24 safety exodus, is on [[concepts/security-and-governance/ai-safety]].

## Where Specific Inbound Links Belong

Pages linking here should ideally point deeper. Suggested re-routing:

| If the linking page is about… | Point instead at |
|---|---|
| model training, reward models, preference data | [[concepts/post-training/rlhf]] |
| deception, scheming, monitoring | [[concepts/ai-control]], [[concepts/openai-misalignment-monitoring]] |
| mechanisms, features, steering, abliteration | [[concepts/interpretability]] |
| consciousness / philosophy-of-mind arguments | [[concepts/ai-consciousness-debate]], [[concepts/ai-alignment]] |
| confidence and calibration of claims | [[concepts/llm-confidence-calibration]] |
| corporate/military use of frontier models | [[concepts/security-and-governance/ai-safety-military-governance-claude]], [[concepts/ai-military]] |

## Related Concepts

- [[concepts/security-and-governance/ai-safety]] — umbrella page
- [[concepts/ai-alignment]] — meaning/possibility of alignment
- [[concepts/interpretability]] — internal-state methods
- [[concepts/constitutional-ai]] — principle-encoded alignment
- [[concepts/post-training/rlhf]] — feedback-based training
- [[concepts/ai-control]] — containment layer
- [[concepts/agent-safety]] — the agent-era extension (tools, sandboxes, permissions)
- [[concepts/security-and-governance/responsible-scaling-policy]] — governance instruments

## Sources

No single article — this is a navigation hub synthesized from the six canonical pages above. Content claims are sourced there.
