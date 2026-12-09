---
title: "Context Portability Standards — The Interoperable Context Letter"
type: concept
created: 2026-12-09
updated: 2026-12-09
tags:
  - context-engineering
  - interoperability
  - agent-skills
  - agents-md
  - mcp
  - memory-standards
  - ai-agents
  - community-project
sources:
  - raw/articles/interoperable-context.org--letter.md
  - raw/newsletters/2026-12-08-i-dunno-why-i-make-some-things.md
related:
  - "[[concepts/context-engineering/context-lock-in]]"
  - "[[concepts/context-engineering/context-repositories]]"
  - "[[concepts/context-engineering/context-providers]]"
  - "[[concepts/mcp]]"
---

# Context Portability Standards — The Interoperable Context Letter

On **December 7, 2026** a commitment letter titled **"Interoperable Context"** went live at [interoperable-context.org/letter](https://interoperable-context.org/letter), tagged *"Promoting greater choice across the AI ecosystem."* It is the first visible industry-wide declaration that **agent context — instructions, skills, plugins, knowledge bases, and artifacts — should be portable across agents via shared standards**. Discovered via Ben's Bites (2026-12-08).

## The thesis

The letter frames context as the asset that makes agents useful — "our habits and preferences, the sources we trust, how we work, what a good email looks like" — and argues each era had its own context-store (ledgers, filing cabinets, documents, databases); agents are the latest way to *use* context. The commitment:

- **Reuse, not recreate**: "It lets businesses adopt a new agent or product without recreating their instructions, skills, documents, and artifacts." An engineering team adopts a new coding agent that already knows the codebase; a support team runs several agents off one knowledge base.
- **The existing foundations**: the letter explicitly names **MCP, AGENTS.md, Agent Skills, and Agent Plugins** as "widely adopted standards" that already make context reusable "just the start" — and commits signatories to *adopt and extend existing standards, and develop new ones jointly where none exist*.
- **An explicit privacy carve-out**: not everything must interoperate — conversation histories, memories, personalization, and internal states "may reasonably expect" to stay private within an agent, and providers may protect proprietary model/system information. This is the letter's concession to the counter-argument that "interoperable context" is partly marketing.

## Signatories

The page's collaborator logo wall (16 logos) includes **OpenAI, Microsoft, NVIDIA, and Notion** (confirmed by alt text at ingest); the remaining logos could not be read textually and are pending manual confirmation. Notably absent from the confirmed set: **Anthropic and Google** — worth re-checking on a later scrape before characterizing the letter's industry weight.

## Analysis: lock-in's mirror image

The letter is best read as the **industry-facing counterweight to [[concepts/context-engineering/context-lock-in|context lock-in]]**: precisely because context is becoming the moat (the "third phase of AI competition" thesis), the vendors most exposed to a context-portability norm are signing a letter endorsing it — while the privacy carve-out preserves exactly the state (memory, personalization) that constitutes real switching cost. The MCP / AGENTS.md / Agent Skills cluster it cites is the same substrate as [[concepts/mcp]], [[concepts/context-engineering/context-repositories]], and Willison's Agent Skills donation effort; the letter's contribution is not technical but **coalitional** — converting a set of de-facto formats into a named working group with an opt-in address (`join@interoperable-context.org`).

Open questions for follow-up:
1. Full signatory list (re-scrape the logo wall; browser-based capture needed).
2. What, if anything, does the working group ship — does "develop them together" produce new specifications beyond MCP/AGENTS.md/Skills?
3. Whether non-signatories (Anthropic, Google, OpenAI-adjacent agent products) adopt, ignore, or publish a competing framing.

## Sources

- Raw capture: `raw/articles/interoperable-context.org--letter.md` (fetched 2026-12-09)
- Curated in: Ben's Bites, "I dunno why I make some things" (2026-12-08) — `raw/newsletters/2026-12-08-i-dunno-why-i-make-some-things.md`
