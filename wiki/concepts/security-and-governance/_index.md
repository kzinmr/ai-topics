---
title: "Agent Security and Governance"
type: concept
created: 2026-11-21
updated: 2026-11-21
tags:
  - agent-safety
  - governance
  - security
  - ai-agents
sources: []
status: active
---

# Agent Security and Governance

Sub-index of pages covering AI safety, alignment, security, containment, governance, and identity.
Part of the broader [[concepts/agent-engineering-guide-2026|Agent Engineering]] landscape.

> **Historical shift**: The field evolved from **Safety & Alignment** (2024-25: "will the model do what we intend?") toward **Security & Governance** (2026: "how do we control access and manage risk at scale?"). Both concerns coexist, but the center of gravity moved as frontier models became capable enough that inner alignment faded while outer control became paramount.
>
> Related: [[concepts/evaluation/_index|Evaluation]] covers reward hacking, reward engineering, and alignment metrics.

---

## Safety & Alignment (2024-25 Focus)

Inner alignment, model behavior, and existential risk concerns. These pages address "does the model do what we intend?"

### Core Safety

- [[concepts/security-and-governance/ai-safety]] — AI safety overview
- [[concepts/security-and-governance/ai-safety-and-alignment]] — Alias → the alignment/RLHF/oversight hub
- [[concepts/security-and-governance/ai-safety-alignment-rlhf-scalable-oversight-interpretability]] — Hub: 6 canonical safety pages + alignment/control/oversight/interpretability frame
- [[concepts/security-and-governance/open-model-safety]] — Open model safety

### Military and Policy

- [[concepts/security-and-governance/ai-safety-military-governance-claude]] — Cluster index: Claude wargame win ↔ "any lawful use" refusal & blacklist

### Alignment Techniques (→ evaluation/)

Reward hacking, reward engineering, and alignment metrics live in [[concepts/evaluation/_index|Evaluation]]:
- [[concepts/evaluation/reward-hacking]] — Reward hacking
- [[concepts/evaluation/reward-engineering]] — Reward engineering
- [[concepts/evaluation/sociohack-reward-hacking]] — Societal reward hacking

---

## Security & Governance (2026 Focus)

Outer control, access management, and enterprise governance. These pages address "how do we control, contain, and govern agents in production?"

### Agent Containment and Sandboxing

- [[concepts/security-and-governance/agent-containment]] — Agent containment strategies
- [[concepts/security-and-governance/agent-safety-interventions]] — Safety intervention mechanisms
- [[concepts/security-and-governance/agent-sandbox-patterns]] — Sandboxing architectural approaches
- [[concepts/security-and-governance/agent-sandboxing]] — Isolation technologies for agent code execution
- [[concepts/security-and-governance/agent-sandboxing-patterns]] — Agent sandbox architecture patterns

### Governance and Control

- [[concepts/agent-safety-incidents-open-source]] — AI agent safety incidents in open-source communities (Fedora incident, insecure code completions)
- [[concepts/security-and-governance/agent-control-plane]] — Agent control plane architecture
- [[concepts/security-and-governance/agent-governance]] — Agent governance frameworks
- [[concepts/security-and-governance/agentic-ai-governance]] — Agentic AI governance
- [[concepts/security-and-governance/model-cards-system-cards]] — Model cards and system cards

### Identity and Security

- [[concepts/security-and-governance/agent-iam]] — Non-human identity security (IAM)
- [[concepts/security-and-governance/agent-identity-verification]] — Identity and verification (A2A signed agent cards)
- [[concepts/security-and-governance/agentic-identity]] — Modeling AI agents as financial actors
- [[concepts/security-and-governance/agentic-security]] — Agentic security patterns
- [[concepts/security-and-governance/agent-security-landscape-2026]] — Security landscape overview (2026)

### Privacy and Surveillance

- [[concepts/os-agent-capture-privacy]] — OS-level AI agents vs app-layer privacy (Signal screenshot blocking, Recall precedent)
