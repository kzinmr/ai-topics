---
title: "Evan Conrad"
created: 2026-10-21
updated: 2026-12-25
type: entity
tags:
  - person
  - company
  - gpu
  - ai-infrastructure
  - ai-economics
sources:
  - raw/newsletters/2026-10-20-the-programmable-data-center-evan-conrad-sf-compute.md
  - https://www.latent.space/p/sfcompute2
  - https://sfcompute.com/
related:
  - entities/sf-compute
  - concepts/gpu-compute-market
---

# Evan Conrad

**Evan Conrad** is the co-founder and CEO of [[entities/sf-compute]], the compute-markets company building a physical-settlement spot + forwards order book for GPU capacity. A **former commodity/derivatives trader**, he is one of the principal popularizers of the "compute markets" frame — the argument that GPU capacity should trade like a commodity (spot + forwards, physical settlement) rather than be sold as bespoke cloud contracts.

## Background

- **Derivatives trading → AI infrastructure.** Conrad repeatedly frames SF Compute's design decisions through his trading career: the market "is not oil, it's light sweet crude versus whatever the opposite is" — the commodity-grade problem applied to "compute SKUs." He self-identifies in the Latent Space interview as "a former contracts / derivatives trader."
- **Junark** (predecessor, ~2024). SF Compute started as Junark, a company that was "just trying to sublease our cluster." The slide from subleasing into operating an entire cloud stack is the origin of the company's "we do all the things a cloud does without being the cloud" posture — his **hotel analogy**: the customer wants a room, then asks for cleaning, room service, and security, and eventually you discover that delivering the room means operating the hotel.
- **Earlier attempt to standardize compute contracts with the CFTC** (~first Latent Space appearance, c. 2024) stalled — Conrad's retrospective: "standardizing the contracts in general is still pretty far away," and what they learned was that operations weren't yet uniform enough to standardize — the lesson he summarizes as *you can't standardize before you operate* (e.g., two VM types from a single operator differing 40% in GPU kernel-launch performance).
- **Public presence.** Gave the keynote-style talk "How Compute Markets Work" at AI Engineer NYC 2026 (the conference's new Compute Trading track), and has appeared on Latent Space twice: "commoditizing compute" (~2024, https://latent.space/p/sfcompute/) and "The Programmable Data Center" (2026-10-20).
- **SF Compute milestones under his CEOship (2026)**: a **$245M compute sale** (TCV, Q3 2026), the **Abel** settlement ledger, **elastic InfiniBand partitions**, and a customer-realized-discount reselling model (reserved $3.00/GPU-hr realized at $4.07/GPU-hr via the scheduler's resale of idle capacity). Customers shown on the site include NVIDIA Brev, Nous Research, MIT, and HeyGen.

## Key ideas

- **Physical settlement first**: compute is not as fungible as financial markets assume; building financialization (cash-settled derivatives) before physical settlement infrastructure exists creates manipulable markets with basis risk — the CDS-vs-bonds (12x) and "made-up OpenAI shares" analogies. Cash settlement should be *derived from* physical settlement.
- **You can't standardize before you operate**: the path to standardized compute contracts runs through operating all the operations identically first (his earlier attempt to standardize contracts with the CFTC era failed because operations weren't yet uniform — e.g., two VM types from one operator differing 40% in GPU kernel-launch performance).
- **Neutrality requires giving up the money**: whoever runs the exchange must not own hardware or inference revenue, or they could manipulate the forwards market — which is why NVIDIA/clouds/inference companies structurally cannot build it.
- Markets framing from his derivatives-trading background: backwardation/contango of the compute forward curve, order-book dimensionality reduction, commodity-grade analogies (light sweet crude vs. "compute SKUs").

## Notable quotes

- On why incumbents can't run the exchange: *"you have to kill your business in order to make this"* — SF Compute must "be Switzerland," owning no hardware.
- On premature financialization: cash-settled compute derivatives without physical settlement are like "buying and selling a made-up share of OpenAI" — nothing to do with the actual share, and "lots of those go very poorly."
- On the market-structure moment: the industry's job is to make compute fungible; the operator's job is to make it tradeable *before* it is, at the cost of liquidity being spread across more SKU variants.

## Related

- [[entities/sf-compute]] — his company
- [[concepts/gpu-compute-market]] — market thesis

## Sources

- Latent Space: "The Programmable Data Center — Evan Conrad, SF Compute" (2026-10-20) — https://www.latent.space/p/sfcompute2
- Latent Space (first appearance): "Commoditizing Compute" — https://latent.space/p/sfcompute/
- AI Engineer NYC 2026 talk: "How Compute Markets Work" — https://ai.engineer/nyc/2026/talks/sf-compute
- SF Compute company site (products, customer logos, reselling economics) — https://sfcompute.com/ — scraped 2026-12-25
