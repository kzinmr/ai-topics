---
title: "AI Cyberattack Economics"
type: concept
created: 2026-12-15
updated: 2026-12-15
tags: [cybersecurity, ai-safety, autonomous-security-agents, vulnerability-discovery, cybercrime-economics, labor-market]
confidence: medium
sources:
  - raw/articles/seangoedecke.com--ai-cyberattacks-will-be-good-for-software-engineers--31f7726f.md
related:
  - "[[concepts/cyber-frontier-models]]"
  - "[[concepts/cybercrime-economics]]"
  - "[[concepts/llm-expertise-amplification]]"
  - "[[entities/seangoedecke-com]]"
---

# AI Cyberattack Economics

Sean Goedecke's argument (Dec 14, 2026): **the collapse in the cost of offensive cyber work makes a competent software engineering team a survival requirement**, not a cost center — and unlike every other AI-displaced skill, this one *increases* demand for engineers.

## Core claim

- **Attack cost collapse**: during the 2000s–2010s the unspoken truth was that any system could be hacked if the right experts invested the time — but the cost of that expertise exceeded the likely gain. Now "anyone with a thousand bucks can run a swarm of AI agents that's as good or better than those experts" (likely abliterated open-weight models).
- **Who gets hit**: companies with small, low-paid, contractor-dependent engineering teams. Their systems were built by departed engineers and maintained by a skeleton crew that cannot execute the sweeping infrastructure changes an incident demands (e.g., standing up a fresh deployment on another cloud).
- **Evidence cited**: Woolworths (Australia) supermarket supply-chain hacks; the Australian federal postal service hack; the month's PHP2Shell / Ruby2Shell / NemesIIS vulnerability wave; HashiCorp's hosted Terraform down 4+ days; the **British Library postmortem** — three years after the 2023 ransomware attack, core pre-2023 services are still offline despite having secure backups, because the legacy infrastructure could not be brought back.

## Why agents don't fix it

Recovery is the archetypal human-edge task: high-stakes, overgrown systems that won't yield their secrets to MCP tooling, requiring deep prior familiarity with the codebase. You cannot parachute consultants in after the fact — you need a team that previously stood up or migrated the system. Hence Goedecke's conclusion that **"LLMs reward expertise instead of replacing it"** — this is the security-side instance of [[concepts/llm-expertise-amplification]].

## Historical analogy: the gunpowder fortress boom

The 1500s trace italienne moment: gunpowder artillery made existing fortifications obsolete, forcing a complete redesign (thick earth ramparts, squat bastions). Fortification spending rose **700% between the 1520s and 1550s** and skilled engineers' salaries often doubled — expensive but compulsory. Goedecke's read: AI-driven cyberattack pressure is the new cannon, and corporate software estates are the medieval curtain walls.

## Assessment

- Single-author opinion piece; the 700% figure and incident list are accurate to the cited reporting, but "massive widespread cyberattacks" as an AI-driven regime change is a thesis, not a measured trend. Cross-check against [[concepts/cyber-frontier-models]] (capability side) and [[concepts/anthropic-cybersecurity-eval-incidents]].
- Policy-relevant counter-hypothesis worth tracking: if attack-cost collapse is real, security-consulting markets and disaster-recovery tooling should see demand growth before any drop in breach counts.

## Related

- [[concepts/cyber-frontier-models]] — the offensive-capability class this economics story assumes
- [[concepts/cybercrime-economics]] — pricing/ransom side of the same market
- [[concepts/llm-expertise-amplification]] — expertise-rewarding pattern
- [[entities/seangoedecke-com]] — author

**Source:** [[raw/articles/seangoedecke.com--ai-cyberattacks-will-be-good-for-software-engineers--31f7726f.md]]
