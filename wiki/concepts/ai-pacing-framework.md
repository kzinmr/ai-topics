---
title: "AI Pacing Framework"
created: 2026-07-29
updated: 2026-12-03
type: concept
tags:
  - policy
  - governance
  - ai-safety
  - regulation
  - ai-governance
  - coordination
  - rsi
  - recursive-self-improvement
sources:
  - raw/newsletters/2026-07-29-ainews-fearing-rsi-openai-anthropic-gdm-meta-thinky-cosign-letter-to-pace-ai-dev.md
  - raw/articles/2026-07-25_tobiknaup-open-weight-kubernetes-moment.md
  - raw/articles/dwarkesh.com--p-no-internal-external-gap--f2bf0bab.md
  - raw/articles/2026-12-06_anthropic_measuring-capabilities-pacing-frontier.md
---

# AI Pacing Framework

## Overview

An **AI Pacing Framework** is a governance mechanism designed to deliberately slow or regulate the rate of frontier AI development — particularly in contexts where competitive pressure between companies and nations drives an unchecked race toward increasingly capable systems. Unlike blanket moratoriums or full-stop pauses, pacing frameworks propose a layered approach: targeted interventions at specific capability thresholds, international coordination to level the playing field, and technical governance tools that allow collective deceleration without any single actor losing competitive position.

The concept gained mainstream prominence on **July 29, 2026**, when 1,171 employees from OpenAI, Anthropic, Google DeepMind, Meta, and Thinky co-signed the **RSI Pace Letter** — an open letter requesting US government support for international pacing frameworks aimed specifically at **Recursive Self-Improvement (RSI)** risks. The letter crystallized a shift in AI safety discourse: from external calls for restraint (the 2023 FLI pause letter) to internal employee-led demands for governance from within the frontier labs themselves.

## The RSI Pace Letter (2026)

On July 29, 2026 — exactly three years after the Future of Life Institute's open letter calling for a six-month AI development pause — 1,171 frontier AI lab employees published a new statement focused on the governance challenge posed by [[concepts/recursive-self-improvement|Recursive Self-Improvement (RSI)]].

### The Letter's Core Request

> "We request that the U.S. government support an international effort to develop the technical and governance tools needed to deliberately pace the frontier of automated AI development."

The letter identifies **competitive pressure** — between both companies and countries — as the fundamental obstacle to safe development. Each actor individually has incentive to race ahead; pacing frameworks create collective permission to slow down without losing competitive position.

### Why "Pacing" Instead of "Pause"

The careful framing reflects lessons learned from the 2023 FLI pause letter's failure:

| Dimension | 2023 FLI Pause Letter | 2026 RSI Pace Letter |
|---|---|---|
| **Signatories** | External researchers, academics, public figures | **Frontier lab employees** building the models |
| **Ask** | Full pause on training | Deliberate pacing with governance tools |
| **Scope** | All AI development beyond GPT-4 | Specifically automated AI development (RSI) |
| **Industry reception** | Mostly ignored | Public endorsements from CEOs |
| **Companies represented** | No internal signatories | 1,171 employees across 5 labs |

### Key Signatories

- **Dario Amodei** (Anthropic CEO) — personally cosigned, bridging corporate policy and personal conviction
- **Sam Altman** (OpenAI CEO) — expressed agreement in podcast appearances; official @OpenAI account tweeted the letter
- **Notably absent**: x.ai (Elon Musk's company), despite Musk's prominent role in the 2023 FLI letter

See [[events/2026-07-29-rsi-pace-letter]] for the full event page with letter text, signatory breakdowns, and historical context.

## Anthropic's Open-Weights Position

In July 2026, following sustained industry debate over whether open-weight AI models should be regulated or banned (see [[concepts/open-weight-ai-regulation]]), [[entities/anthropic|Anthropic]] published a position statement clarifying its stance on open-weights governance. This statement is significant to pacing frameworks because it represents a major frontier lab articulating what it *doesn't* support — blanket bans — while endorsing specific pacing-adjacent measures.

### Anthropic's Stated Positions

- **Supports**: Chip controls on China, anti-industrial-scale distillation measures, and mandatory safety testing for sufficiently capable models (open or closed)
- **Rejects**: Blanket bans on open-weight releases
- **Did not sign**: NVIDIA's Open Secure AI Alliance founding letter (signed by HuggingFace, LangChain, and Nous Research)

The clarification came amid NYT reporting that OpenAI and Anthropic "quietly lobby Washington regulators to restrict open-source AI models." Anthropic directly pushed back against this characterization, asserting it had "never advocated for a ban on open-weights models."

### Relevance to Pacing

Anthropic's position illustrates the nuanced landscape pacing frameworks must navigate. The company supports **targeted governance measures** (chip controls, safety testing mandates) while opposing broad restrictions that could cripple the open-weight ecosystem. This mirrors the pacing framework philosophy: targeted interventions at capability thresholds rather than blanket prohibitions.

## Pacing Mechanisms

AI pacing frameworks encompass a spectrum of governance tools, ranging from soft coordination to hard enforcement:

### Compute Thresholds and Monitoring

The most tractable pacing lever is **compute governance** — tracking and potentially capping the computational resources used for frontier training runs. Compute is physical, measurable, and leaves a supply-chain footprint that is harder to hide than algorithmic advances. Existing proposals include:

- **Compute reporting requirements** for training runs above a threshold (e.g., 10^25 FLOP)
- **Chip export controls** targeting advanced AI accelerators
- **Know-your-customer (KYC) for cloud compute** — requiring identity verification for large-scale GPU rentals

### Licensing and Safety Testing

Drawing from nuclear non-proliferation and pharmaceutical regulation models:

- **Pre-deployment safety testing mandates** for models above capability thresholds
- **Licensing regimes** requiring independent audits before frontier models can be deployed
- **Responsible scaling policies (RSPs)** — internal company commitments that escalate safety measures as capabilities increase ([[entities/anthropic|Anthropic]] has published its own preparedness framework)

### International Treaties and Coordination

The letter's emphasis on **international** action acknowledges that unilateral pacing by any one country would disadvantage its domestic industry. Proposed mechanisms include:

- **Bilateral US-China agreements** on frontier AI governance
- **Multilateral AI safety institutes** modeled on IAEA for nuclear technology
- **International AI safety standards bodies** for model evaluation and certification

### Technical Governance Tools

Beyond policy, technical infrastructure for pacing includes:

- **Hardware-level attestation** — verifying what software runs on AI chips
- **Privacy-preserving audits** — proving compliance without revealing model weights
- **Containment and monitoring systems** for AI agents (see [[concepts/ai-control]])

## Employee Activism in AI Labs

The RSI Pace Letter represents a significant escalation in **employee-driven AI governance advocacy**. Unlike external pressure from academics and safety researchers, internal employee activism carries unique weight:

- **Insider credibility**: Signatories are the engineers and researchers actually building frontier models
- **Asymmetric information**: Employees have visibility into internal capabilities and timelines that external observers lack
- **Collective action**: Coordinated employee statements from multiple labs signal that concerns are shared across competitive boundaries

### Precedents and Context

- **2023 FLI pause letter**: Signed by external researchers, largely ignored by industry
- **2024-2025 employee departures**: High-profile safety researchers leaving OpenAI and Anthropic over governance concerns
- **June 2026 Anthropic RSI publication**: Employees at Anthropic disclosed that Claude writes >80% of Anthropic's code — heightening internal awareness of RSI acceleration timelines

The 1,171 signatories across five competing labs suggest that the AI pacing framework is not merely an external governance proposal but an **internal consensus** among the technical workforce building frontier systems.

## Criticism and Counterarguments

### From Accelerationists

Critics argue that pacing frameworks would:
- **Cede advantage to adversarial nations**: China or other actors operating outside international frameworks would race ahead unchecked
- **Slow beneficial applications**: Delaying frontier AI also delays medical breakthroughs, climate solutions, and productivity gains
- **Be unenforceable**: Unlike nuclear material, AI training can be distributed, hidden, or conducted in jurisdictions outside governance frameworks

### From Open-Weight Advocates

Proponents of unrestricted open-weight releases (see [[concepts/open-weight-ai-regulation]]) argue that pacing frameworks targeting model weights would:
- **Lock in closed-model vendors**: Companies like OpenAI and Anthropic would face less competitive pressure
- **Harm the open ecosystem**: The combinatorial innovation around open-weight models would stall
- **Concentrate power**: A few US labs would control the AI substrate, undermining the "neutral substrate" argument for open-weight AI

### From Implementation Skeptics

Practical concerns include:
- **Verification challenges**: How to verify that a lab in a non-signatory country isn't training at frontier scale?
- **Definitional ambiguity**: What capability threshold triggers pacing measures, and who defines it?
- **Regulatory capture risk**: Incumbent labs could use pacing frameworks to lock in market position against newcomers

## OpenAI RL-Training Pause (Aug 2026)

On August 18, 2026, Sam Altman posted on X that OpenAI had paused some frontier RL training to ensure alignment, security, and monitoring standards can be met for "the new level of capabilities in front of us" (173K views within hours). This is one of the first major-lab self-imposed pauses in the frontier-training era — and it was captured virally via Gary Marcus's "BREAKING: OpenAI's unraveling has begun" post, which framed the pause as a symptom of institutional decay rather than prudence.

The pause matters for pacing frameworks in two ways:
1. **Precedent**: it demonstrates that a single lab can voluntarily slow its own capability progress without formal coordination, supporting the "targeted intervention at capability thresholds" pillar
2. **Framing contest**: the same event generated polarized interpretations (prudence vs unraveling), illustrating how pacing actions become political artifacts — the framing contest is part of the pacing landscape, not just the mechanism

## Patel's "No internal–external gap" amendment (Dec 2026)

The pacing debate acquired a new design variable in December 2026. **Dario Amodei** published a pacing essay proposing a **waiting period — initially 60–90 days, longer later — during which a lab may not use a just-trained model to help build a more capable one**. **Dwarkesh Patel** endorsed the mechanism but proposed an amendment that changes *when the clock starts*: the waiting period should only begin once the model has been **externally deployed to the public**, so no model may build its successor until it has been publicly available for at least the waiting period (Patel's 90 days, or Anthropic's self-committed 14 days).

Why the amendment matters for pacing frameworks generally:

- **It closes the "pacing on paper" loophole.** A deployment-free waiting period is verifiable only by the lab itself. Tying the clock to public release makes compliance observable from outside, which is the precondition for any of the verification mechanisms above (licensing, audits, monitoring) to bite.
- **It supplies the missing alignment test.** Iterative real-world deployment is the only alignment evidence that exists; a model that never faces the public cannot be alignment-tested before it compounds into the next generation.
- **It targets a structural incentive, not a virtue.** Patel's diagnosis is that frontier labs become "RSI companies that happen to be serving users on the way," and once serving users is unnecessary for RSI, the raw incentive is to stop shipping anything close to the internal model — so the *internal–external capability gap* widens even under a nominal pace limit.
- **It cools race dynamics from the second-place side**, by lowering the value of coming in second (if the competitor can still *use* the latest model, the full-speed gamble is less attractive).
- **It constrains what pacing should *not* do**: Patel warns legislators drafting full-speed-RSI bans not to default to banning deployment of powerful models, since external deployment is part of the safety apparatus rather than the main danger.

Full argument, evidence (the leaked Situational-Awareness usage split: ~⅓ of Claude usage internal, >70% of Anthropic compute on training/experiments/internal use) and contested elements: see the dedicated section in [[concepts/recursive-self-improvement]]. `confidence: medium` — a policy proposal by a journalist-commentator, not a lab commitment.

## The Pachocki–Kaplan loss-curve exchange (December 2026)

The pacing debate moved to a **measurement layer** in Nov–Dec 2026: OpenAI's Jakub Pachocki published OpenAI's pretraining loss trend (back to GPT-3.5) and proposed lab-level "common limits" keyed to loss; Anthropic's Jared Kaplan reciprocated by publishing Anthropic's loss curve and arguing loss is "informative but not sufficient" — blind to RL-driven capability gains, gameable via legitimate training choices (Goodhart), and shift-prone into uncapped RL. Full analysis: [[concepts/loss-based-pacing]]. Key shared datum: the labs' best released models stayed within ~10 AECI points despite divergent loss shapes, and most 2026 Claude frontier models trained under 1e26 FLOPs — undercutting compute-based limits.

## Related Pages

- [[events/2026-07-29-rsi-pace-letter]] — The 1,171-employee open letter event (July 29, 2026)
- [[concepts/open-weight-ai-regulation]] — The broader open-weights governance debate
- [[entities/anthropic]] — Anthropic's RSI strategy and open-weights position
- [[concepts/recursive-self-improvement]] — Comprehensive RSI theory and safety concerns
- [[concepts/agent-safety]] — Broader AI agent safety frameworks
- [[concepts/ai-control]] — System-level mitigations for untrusted AI agents
- [[concepts/ai-progress-dynamics]] — Analysis of AI development speed and efficiency trends

## Sources

- [AINews: Fearing RSI — OpenAI, Anthropic, GDM, Meta, Thinky cosign letter to "Pace" AI development](https://open.substack.com/pub/swyx/p/ainews-fearing-rsi-openai-anthropic) (2026-07-29)
- [Tobi Knaup: "Open-weight AI is having its Kubernetes moment. Let's not ruin it."](https://tobi.knaup.me/2026-07-25-open-weight-ai-is-having-its-kubernetes-moment/) (2026-07-25)
- Anthropic: "When AI builds itself" — RSI strategy publication (June 2026)
- Anthropic open-weights position statement (July 2026)
- raw/newsletters/2026-07-29-ainews-fearing-rsi-openai-anthropic-gdm-meta-thinky-cosign-letter-to-pace-ai-dev.md
