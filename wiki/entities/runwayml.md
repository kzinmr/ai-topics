---
title: "Runway"
created: 2026-12-25
updated: 2026-12-25
type: entity
aliases: ["Runway", "RunwayML", "Runway AI"]
tags:
  - company
  - ai-company
  - video-generation
  - world-models
  - real-time
  - ai-infrastructure
  - generative-ai
sources:
  - raw/articles/modal.com--customers-runway-chooses-modal-to-power-real-time-inference---06976a16.md
---

# Runway

**Runway** is an AI company building **general world models** for video and interactive media. It is best known for the **Gen series** of video-generation models (see [[concepts/ai-video-generation-2026]] — Gen-4.5 "director mode" camera control) and for its **GWM-1** general world model, from which the **Runway Characters** real-time video-agent API is built.

## Runway Characters (real-time video agent API)

**Runway Characters** is a real-time video agent API that lets developers, startups, enterprises, and consumers build **fully custom conversational characters** — video agents with any appearance and visual style, with control over voice, personality, knowledge, and actions.

- **Built on GWM-1** (Runway's general world model): generates expressive digital personas **from a single image, with zero fine-tuning**.
- **Customers**: thousands of organizations including Fortune-10 technology companies, major Hollywood studios, global advertising agencies, and gaming companies.
- **Use cases**: customer support, internal training, experiential advertising, immersive game worlds.
- **Positioning**: "the first step toward a future of online interaction built around real-time video rather than text."
- **Availability**: developers/businesses at `dev.runwayml.com`, consumers at `runwayml.com` (as of Dec 2026).

## Infrastructure: Modal partnership (Dec 2026)

Modal's case study announcing the partnership (Dec 2026) is the main public account of the serving stack:

- **Real-time video ≠ batch generation**: "Runway Characters requires sustained low latency across the full duration of a conversation — expressions, lip-sync, gestures — without degradation." — **Kamil Sindi, CTO of Runway**.
- **Multi-node GPU with RDMA via one line of code**: on Modal, Runway turns containers into multi-node GPU clusters with **RDMA networking**, available instantly in every region — the high-bandwidth inter-node communication required to hold real-time latency.
- **Global unified pool**: Modal deploys workloads across geographies as a single pool, routing close to users and scaling on demand — no pre-provisioning of regional infrastructure.
- **PoC → production in under 30 days**, attributed to Modal's iteration speed.
- **Erik Bernhardsson (Modal CEO)** framing: "Real-time… world models require running complex models at large scale with very low latency."

## Related

- [[concepts/ai-video-generation-2026]] — Gen-4.5 pricing/director mode; Runway in the model landscape
- [[concepts/muse-video-2]] — Runway is one of the partner-distribution channels for Meta's Muse Video 2
- [[entities/modal-labs]] — inference infrastructure partner (RDMA multi-node, global pool)
- [[entities/odyssey-ml]] — fellow general-world-model lab

## Sources

- [Runway chooses Modal to power real-time inference for Runway Characters](https://modal.com/customers/runway-chooses-modal-to-power-real-time-inference-for-runway-characters) (raw: `raw/articles/modal.com--customers-runway-chooses-modal-to-power-real-time-inference---06976a16.md`, Dec 2026)
