---
title: "Niels Provos"
type: entity
created: 2027-01-01
updated: 2027-01-01
tags: [security-research, ai-security, open-source, security-audit, researcher]
sources:
  - raw/articles/2027-01-01_github-blog_niels-provos-bcrypt-honeypots-ai-agents.md
---

# Niels Provos

Niels Provos is a Dutch software engineer and security researcher, best known as the co-creator of **bcrypt** (the password hashing function) and **HoneyD** (a honeypot daemon). He joined GitHub as Head of Security and has become a prominent voice on how AI agents change the threat landscape for software security.

## Key Contributions

| Work | Year | Domain |
|------|------|--------|
| **bcrypt** | 1999 | Password hashing (adaptive cost function, salt, designed to be slow) |
| **HoneyD** | ~2002 | Honeypot daemon simulating vulnerable network services |
| **Monkeysphere** | 2009 | OpenPGP web-of-trust applied to TLS/HTTPS |
| **OpenAI/Cisco security work** | 2023–2026 | AI-assisted security tooling |
| **GitHub Head of Security** | 2026– | GitHub security infrastructure |

## On AI Agents and Security

In a January 2027 GitHub blog interview, Provos drew a direct line from his honeypot research to AI agent security:

- **Honeypots as deception**: HoneyD simulated vulnerable services to waste attacker time and gather intelligence. Provos sees an analogous role for AI — agents that can "imagine how things go wrong" and generate adversarial scenarios before an attacker does.
- **The bcrypt design lesson**: bcrypt was designed around a specific threat model (GPU-accelerated brute-force). Provos argues that AI-era security needs the same adversarial creativity — imagining novel failure modes rather than patching known CVEs.
- **Safe Browsing**: His Google-era work on Chrome's Safe Browsing (URL reputation, malware/phishing detection) evolved into thinking about how AI agents can be poisoned by adversarial web content.
- **The forge**: Provos describes a security-focused environment for AI agent evaluation — testing how agents behave when they encounter malicious inputs, poisoned repositories, or compromised dependencies.

## Notable Quotes

> "The hardest part of security is imagining how things go wrong — that's why honeypots were so valuable. You don't need to be attacked to learn; you need to put yourself in the attacker's position."

> "AI agents amplify both sides of security. The same creativity that makes them good at finding vulnerabilities makes them vulnerable to creative attacks."

## Related

- [[concepts/llm-honeypot-network-findings]] — Modern LLM honeypot networks expose inference-plane attack surfaces, extending the deception paradigm Provos pioneered
- [[concepts/sandbox]] — Agent sandboxing is the runtime-security analogue of HoneyD's network isolation
- [[concepts/ai-supply-chain-security]] — Poisoned dependencies and compromised repos are the AI-era honeypot scenario

## Sources

- [GitHub Security Blog: Niels Provos on bcrypt, honeypots, AI agents, and imagining how things go wrong](https://blog.github.com/security/niels-provos-on-bcrypt-honeypots-ai-agents-and-imagining-how-things-go-wrong/) — January 2027. Interview by Pamela Fox.
