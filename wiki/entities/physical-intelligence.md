---
title: "Physical Intelligence"
created: 2026-12-25
updated: 2026-12-25
type: entity
aliases: ["Pi", "π", "Physical Intelligence Inc."]
tags:
  - company
  - ai-company
  - robotics
  - physical-ai
  - world-models
  - ai-infrastructure
  - real-time
  - embodied-ai
sources:
  - raw/articles/modal.com--customers-physical-intelligence-runs-real-time-remote-infere--32153e3f.md
---

# Physical Intelligence

**Physical Intelligence** (often abbreviated **Pi**) is a robotics-AI startup building a **general-purpose robotic intelligence system capable of operating any robot across any task**. Its core product is a **Visual-Language-Action (VLA)** foundation model family ([[concepts/vla-models|π0 / π0.5 / π0.7]]) that takes visual observations, natural-language instructions, and the robot's proprioceptive state, and outputs motor commands for the next fraction of a second. Every arm movement in Pi's system flows through this closed loop of continuous inference.

## Product & evaluation philosophy

- **VLA architecture**: vision + language + proprioception → motor commands, at control-loop rates (sub-second horizon per inference).
- **Real-robot validation, not just simulation**: every model revision must be validated on **real robots performing real tasks** — thousands of inference cycles running **24/7** across a growing fleet.
- Model lineage (π0, π0.5, π0.7 — flow-matching, compositional generalization) is documented at [[concepts/vla-models]]. This page was long a red link from that page; it is now the canonical entity.

## Remote inference on Modal (Dec 2026 case study)

Modal published a customer case study (Dec 2026) covering how Pi runs **real-time remote inference for robotic control**. It is one of the clearest public accounts of the networking problem in cloud-hosted robot control.

### Two deployment modes

| Mode | Description | Trade-off |
|---|---|---|
| **On-board** | Models trained in the cloud, downloaded to GPUs attached to each robot | Reliable, easy to debug, but requires a GPU on every robot |
| **Off-board (remote)** | Inference runs in Modal GPU containers; robot streams observations and receives actions | Lightweight robots without onboard GPUs; adds network latency |

### QUIC-over-UDP portal instead of TCP tunnels

For latency-sensitive services Modal's standard primitive is **Modal Tunnels** (live TCP ports exposed with TLS termination). But Pi's robots sit in a **continuous control loop**, where jitter or **head-of-line blocking** from TCP degrades behavior. So Pi worked with Modal to build a specialized transport:

- **QUIC over UDP** portal with automatic **NAT traversal** — built-in **STUN discovery + UDP hole punching**, rendezvous coordinated via **Modal Dict**.
- Robots connect **directly** to Modal containers even when both sides are behind NAT — no custom relay infrastructure on Pi's side.
- QUIC implemented **in Rust** for throughput and minimal latency.
- Result: the cloud adds only **~10–15 ms of network overhead**.

### Other infrastructure facts

- **Larger-than-onboard experiments**: data-center-class GPUs per deployment let Pi test model sizes that "couldn't even fit on the on-board GPUs" — experiment first, optimize later.
- **Modal Volumes for checkpoints**: mounted directly into GPU containers; checkpoint load **< 30 seconds**.
- **Region pinning**: inference deployments pinned to regions close to the robot fleet (the speed of light still binds); onboarding robots at a new site becomes "start the same container near the site, mount the same checkpoints, connect over the same transport" — no GPU towers or local clusters.

## Related

- [[concepts/vla-models]] — VLA model family page; π0 lineage table links here
- [[entities/modal-labs]] — inference infrastructure partner (QUIC portal, Volumes, region pinning)
- [[concepts/physical-ai]] — the broader physical-AI category

## Sources

- [Real-time inference for robots at Physical Intelligence — Modal case study](https://modal.com/customers/physical-intelligence-runs-real-time-remote-inference-for-robotic-control-on-modal) (raw: `raw/articles/modal.com--customers-physical-intelligence-runs-real-time-remote-infere--32153e3f.md`, Dec 2026)
