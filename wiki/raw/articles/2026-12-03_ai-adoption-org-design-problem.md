---
title: "AI Adoption is an Org Design Problem"
url: "https://cottageindustry.ai/p/ai-adoption-is-an-org-design-problem"
fetched_at: 2026-12-03T11:30:00+00:00
source: "Cottage Industry (Kevin Mannix)"
tags: [blog, raw]
---

# AI Adoption is an Org Design Problem

By **Kevin Mannix**, Cottage Industry. Nov 03, 2026. (Hacker News front page 2026-12-02, ~168 points.)

> Familiar strategies can make rollouts smoother, even when the technology is unprecedented.

## The Proton flashpoint

Last week, Proton (known for Proton Mail) got into hot water internally and externally. Reporting by **404 Media** revealed the CEO was parachuting into the front lines to call out AI skepticism — specifically an employee's suggestion to keep manually testing security processes instead of using AI. His language was brusque ("that's bullshit and loser thinking" was the headline quote). That this is reportable news — an internal quarrel within a niche company — indicates how much hunger there is for stories about how AI at work goes wrong.

## AI adoption halting problems

Like many companies, Proton is trying to figure out how to successfully adopt AI. AI has the possibility of being an existential threat for most companies — particularly software companies — sparking an arms race to equip and deploy it internally.

"There seem to be many more horror stories than success stories": in addition to Proton, there's been **Meta's tokenmaxxing leaderboard reversal** and very recently **Goldman Sachs banning AI coding tools**, even as they lead Anthropic's IPO. The strange irony of AI: its power is obvious but it can't be domesticated to fit into existing company structures. Companies start and stop — yanked into the future by these tools but pulled back into the status quo by inertia.

## Forced compliance

Nearly all these stories revolve around a **top-down directive to use AI** — the carrot of public celebration of token consumption, the stick of being bullied by senior management, or some other coercion. When these fail, some conclude AI is overhyped; instead the focus should be on the cudgel approach of management forcing immediate change. These mandates would likely fail even if AI were swapped for any other new technology.

Software companies put a premium on agency and self-sufficiency for individual employees, creating org structures around a culture of empowerment. Top-level mandates feel foreign here — autocratic and orthogonal to the existing structure.

The Meta variation appeared to succeed; the incentives were just wrong. AI applied without discretion leads to slop. It breaks systems built for a non-AI world, shifting bottlenecks to new unoptimized stages — the overwhelming increase in code reviews now that AI code generation is common is a salient example.

Both failure modes arise from a **mismatch between an existing structure and the structure needed to support an AI-powered organization**. Like any new powerful technology, constraints shift: pressure relieved in some areas, increased in others; processes and teams may become vestigial; new capabilities unlocked. Along with releasing AI tooling, there must be corresponding changes to reform the nodes and edges into a new organizational shape.

## Clouds and silver linings: the cloud transition as the analogy

Strip away AI's specific powers and treat it as a generic new technology. That reduces its implementation to a classic org design problem. There's a recent, broadly successful transformation to learn from: the transition to cloud computing.

AWS grew out of Amazon's internal infrastructure struggles supporting high-agency product teams, eventually releasing S3 and EC2. This abstraction layer enabled dev teams to own their components via IaaS. Similar to AI, it accelerated each team's velocity, eliminated bottlenecks, and expanded scope. Responsibilities moved from centralized IT into dev teams; new platform, DevEx, and infrastructure functions spun up. The organization reformed into a new shape.

Rollout wasn't smooth: Netflix (early adopter) took 2008–2016 to fully migrate; Capital One completed its AWS migration in 2020 after an 8-year stint. These weren't lift-and-shift but required rethinking architecture, engineering processes, and organizational responsibilities.

The connective tissue that emerged: **DevOps** (embedding IT knowledge/responsibilities into dev teams rather than isolating the two), and **SRE** (pioneered by Google) — a team fully owns and operates every aspect of their deployed service.

Cloud migration and the new connective tissue were not schemed up beforehand or implemented big-bang — impossible. It was methodical and intentional, iteratively carving a path, letting the right structural scaffolding emerge. **The technology and the organizational structure coevolved.**

## Patterns to apply

Goal: cultivate AI adoption rather than enforce compliance. If done right, AI usage naturally germinates and expands across the org. Nominal adoption does not imply meaningful adoption (employees actually achieving improvements in delivery speed, quality, business value). Incentives must be aligned — shift from the *how* to the *impact*: instead of racing on tokens, expect more velocity or different outputs only enabled by AI.

**Martin Fowler's Strangler Fig pattern** (isolate a component, define strong interfaces, migrate internals, identify the next candidate, repeat) can be repeated for microservices, infrastructure, and even organizations. **Will Larson** addresses program rollout / "systemic change" — safely introducing large org changes while maintaining velocity. Shared practical steps:

1. **Isolate changes to a localized area** — start with a few good-candidate teams to go AI-native (early adopters as proof-of-concept), demonstrating before/after grounded in business value without yet impacting the rest of the org.
2. **Allow thrashing/experimentation** to learn what works; document and share lessons so other teams avoid missteps. Prove impact before spreading.
3. **Ensure alignment** — for people, the team can still deliver what it's depended on to do. If reliability weakens or assumptions change, the rollout has "broken containment."

At each step evaluate: what metrics measure AI impact and are they moving in the expected direction? What common theme/tool/process can be factored out? What bottleneck was eliminated and which new one emerged? Are teams structured right, or can they be split/consolidated?

## Goalposts on wheels

The most common AI truism: "This is the worst the models will ever be." Like Moore's law in the 90s/00s, we should build not for present capabilities but for those guaranteed to appear six months from now. A mandate might brutishly solve today but calcifies a hardened structure that may not adapt without another top-level interference. Treat organization design as an organic creature, not a finish line — set up atomic units and their relationships so pieces can be moved and rearranged easily.

> The technology is unprecedented, but the organizational challenges aren't. We've done this before, and the same rules and lessons apply.
