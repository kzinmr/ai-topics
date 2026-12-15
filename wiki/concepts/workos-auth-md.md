---
title: "WorkOS Auth.md — Open Protocol for Agent Registration"
created: 2026-06-16
updated: 2026-12-15
type: concept
tags:
  - concept
  - ai-agents
  - architecture
  - security
  - protocol
  - company
  - mcp
  - agent-native
  - agent-identity
sources:
  - https://workos.com/auth-md
  - https://daringfireball.net/2026/06/workos_launches_auth-md_an_open_protocol_for_agent_registration
  - raw/articles/agentauth.com----f0e748ea.md
---

# WorkOS Auth.md — Open Protocol for Agent Registration

**Auth.md** is an open protocol launched by WorkOS (June 2026) that enables AI agents to register users on behalf of their customers, bypassing traditional sign-up forms. It's designed for services that want agents to act as intermediaries for user authentication.

## Overview

Traditional authentication relies on users manually signing up for services. Auth.md recognizes that AI agents increasingly act as intermediaries — creating accounts, managing permissions, and performing actions on behalf of users. The protocol provides a standardized way for agents to:

1. **Register users** without human sign-up forms
2. **Verify agent identity** before granting access
3. **Manage permissions** for agent-mediated interactions
4. **Support identity provider patterns** where platforms' agents act on behalf of users

## Key Design Principles

- **Agent-first authentication**: The protocol treats agents as first-class citizens, not just automated scripts using user credentials
- **Open standard**: Designed for broad adoption across AI agent frameworks and platforms
- **Security model**: Maintains trust boundaries between agents, users, and services
- **Interoperability**: Works with existing identity infrastructure while enabling new agent-centric patterns

## Adoption Signals

- Featured on [Daring Fireball](https://daringfireball.net/2026/06/workos_launches_auth-md_an_open_protocol_for_agent_registration) (John Gruber, June 15, 2026)
- Positioning as the authentication standard for the agent era
- Competes with existing agent authentication patterns in MCP (Model Context Protocol) ecosystems

## WorkOS Agent Auth (December 2026)

WorkOS launched **Agent Auth** (agentauth.com), a commercial productisation of the same problem space its June 2026 **Auth.md** open protocol addressed. Launch positioning is three sentences and worth quoting in full because the second one is the whole product:

> **Introducing WorkOS Agent Auth — One front door for agents.** WorkOS Agent Auth handles every way agents connect to your app. **You decide which agents get in and what they can do.**

The segmentation implied by that sentence is the product thesis: agent access splits into an **admission decision** (which agents are allowed to connect at all — the registration/identity problem Auth.md standardised) and an **authorization decision** (what an admitted agent may do — the scoped-permission problem). WorkOS's pitch is that app developers want one integration covering both, rather than wiring an agent-registration protocol, an OAuth/MCP stack, and an authorization layer separately.

**Adoption signal:** the product was promoted as a **Daring Fireball newsletter sponsor** in Q4 2026 (the `utm_campaign=q42026` on the tracked URL), the same channel Gruber carried for the Auth.md launch in June 2026 — i.e. WorkOS is marketing agent identity to the Apple/indie-developer audience rather than only to enterprise platform teams.

**Relationship to the rest of the field:** Agent Auth is the vendor-managed counterpart to the protocol-level approaches already in the wiki — [[concepts/aauth]] (Hardt's client-identity protocol for HTTP clients), [[concepts/mcp-enterprise-oauth]], and the [[concepts/agent-identity-and-reputation]] literature, where the open question is *who issues and verifies the agent's credential*. Commercial "front door" products answer it with platform authority; TessIndex-style systems answer it with verifiable claims. The tension between those two answers is unresolved.

*Coverage caveat:* sourced from the product landing page only (a marketing page; no documentation, protocol spec, or pricing was reachable). Treat feature claims as vendor statements; "handles every way agents connect" is unverified. Update once the docs or a technical write-up arrive.

Source: raw/articles/agentauth.com----f0e748ea.md

## Related Concepts

- [[concepts/mcp|MCP (Model Context Protocol)]] — Agent tool-calling protocol
- [[concepts/agent-identity]] — Agent authentication and verification
- [[concepts/security-and-governance/agent-iam]] — Agent identity and access management
