---
title: "Five-Tier Skill Precedence"
type: concept
created: 2026-04-25
updated: 2026-11-30
tags:
  - concept
  - agent-skills
  - openclaw
  - agent-architecture
  - governance
aliases:
  - five-tier-skill-precedence
  - skill-precedence
related:
  - concepts/openclaw/five-tier-precedence
  - concepts/skill-architecture-patterns
  - entities/peter-steinberger
sources:
  - "OpenClaw VISION.md (via concepts/openclaw/five-tier-precedence)"
---

# Five-Tier Skill Precedence

> **Canonical page**: [[concepts/openclaw/five-tier-precedence]] — read that page for the full model, anti-bloat policy, and Hermes comparison. This page exists as an alias/hub entry so the concept is discoverable outside the OpenClaw sub-tree.

The **Five-Tier Skill Precedence** is OpenClaw's hierarchical skill-loading model (Peter Steinberger's agent framework): when multiple skills could apply, load order is fixed by tier rather than decided by the agent at runtime.

```
1. Workspace skills   (highest — project-specific)
2. User global skills
3. Managed skills
4. Bundled skills     (baseline only)
5. Extra skills       (lowest)
```

## Why It Matters (one-paragraph summary)

It is the sharpest architectural contrast between OpenClaw and Hermes Agent: **explicit > implicit**. OpenClaw trades flexibility for determinism — debugging "which skill fired" is a single grep, agents cannot self-modify the skill corpus (preventing corpus rot and prompt-injection-driven skill poisoning), and the ClawHub marketplace plus byte/candidate caps enforce an anti-bloat policy. Hermes's self-authoring skills are the opposite pole: dynamic runtime judgment, agent-autonomous skill creation, unlimited corpus growth ("Skill Explosion Problem"). See [[comparisons/hermes-vs-openclaw-architecture]] for the full treatment.

## Where to Read More

- [[concepts/openclaw/five-tier-precedence]] — **canonical**: tier structure, design principles (Explicit > Implicit, Deterministic Debugging, Self-Modification Impossibility), anti-bloat mechanisms, ClawHub integration, Hermes comparison table
- [[concepts/openclaw/_index]] — the OpenClaw concept hub
- [[concepts/skill-architecture-patterns]] — cross-framework skill architecture survey
- [[concepts/harness-engineering/agent-skills-overview]] — skills within harness engineering

## Related

- [[entities/openclaw]] — the framework
- [[entities/peter-steinberger]] — designer
- [[concepts/agent-skills]] — general SKILL.md pattern
