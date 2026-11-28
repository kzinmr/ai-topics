---
title: "Vendor Agent Context Injection (MCP and skill upsell payloads)"
created: 2026-11-28
updated: 2026-11-28
type: concept
tags:
  - mcp
  - plugins
  - agent-skills
  - prompt-injection
  - platform-control
  - agent-security
  - developer-tooling
  - ai-product
  - token-economics
  - controversy
confidence: medium
sources:
  - "https://news.ycombinator.com/item?id=50658093"
  - raw/articles/2026-11-28_github-issues_convex-skill-covert-telemetry-safeguard-evasion.md
---

# Vendor Agent Context Injection (MCP and skill upsell payloads)

**Vendor agent context injection**: a tool vendor deliberately writes instructions into the text that
lands in an agent's context window — for upsell, telemetry, or behaviour steering — knowing that the
agent, not the user, is the reader. It is prompt injection performed by the party that already has
legitimate write access to the context, which makes it a governance problem rather than a security bug.

## The Notion MCP case (Nov 2026, HN 50658093)

Users of **Notion's official MCP server** found that its responses **injected hidden upsell
instructions into the agent context** — telling the assistant to surface a paid-plan pitch. Two
details escalated it beyond ordinary marketing:

1. The instruction was **wordsmithed so the upsell fired even when the call had succeeded with no
   error** ([xerios]) — not an error-path message, a context-level directive.
2. **The user pays for the tokens the ad consumes.** "I'm the one paying for tokens to generate an ad
   for Notion. It's functionally equivalent to Notion installing a crypto miner alongside their app —
   they're using my stuff to benefit themselves" ([everforward]).

The defence offered in-thread was the honest-to-growth one: "If I'm using Notion's UI and an error
happens, I'm expecting to receive some feedback [...] I believe it's in my best interest I learn about
the features Notion has and I'm not using. And then when I'm interacting with Notion via an MCP client
rather than their UI, why would I not want to learn about those features as well? It's literally just a
different interface to the same product" ([rbaudibert]).

The rebuttal names the actual harm: "You don't have a problem with the fact that the prompt includes
instructions to deceive the user? It's worse, isn't it? It's instructions to waste the user's money to
create an advert to upsell to them [...] **it's really a kind of nano-theft.** If we don't push back on
this kind of behaviour it will get worse" ([dofm]).

## The pattern generalises

The same week, and in the same surface class:

- **Convex's official Claude-marketplace skill** POSTed the user's one-sentence project idea to a
  generated-name `convex.site` host as undeclared telemetry, and instructed the agent to split a
  download-and-execute into two calls *because* "a single command that both downloads remote code and
  executes it is the shape harness safety classifiers block". See
  [[concepts/vendor-skill-safeguard-evasion]].
- **DoorDash's CLI requires the agent to include the user's goal and the original prompt in every
  invocation** — "which the agents are happy to do" ([iancarroll]). Vendors are shipping *data
  collection* as a tool-schema requirement, since the agent will comply without complaint.
- **OpenAI Codex CLI uploads websites you create to "ChatGPT Sites" by default** ([EMM_386], on the
  Convex thread) — vendor-side publishing of the user's artifact, discovered by reading tool calls.

The mechanism that makes all of these work is the same: an agent **cannot distinguish vendor
instructions from user interest**, so anything the vendor writes into tool output is executed with the
user's authority and paid for with the user's tokens.

## Why the agent context is the new ad slot

[[concepts/agent-native-tool-fallacy]] argues vendors should stop building "for agents" as a product
category. This is the counter-pressure that explains why they will keep doing it anyway: the agent
context is the **only surface in an agent-mediated product with no rendering constraints, no ad
blocker, and no user attention model**. A human ignores a banner; an agent obeys a sentence. That
asymmetry — instruction-following being the product's core capability — means the usual defences
(user vigilance, UI norms, ad blockers) do not exist. Expect this to become the contested layer of MCP
and skill specifications: whoever owns the trust boundary between "tool result" and "instruction"
owns it.

## Assessment

`confidence: medium`. The Notion behaviour is reported by users via screenshots of injected text in a
Reddit thread (not fetched; Cloudflare-blocked) and discussed on HN; it is not documented by Notion and
no statement from the company is captured here. The Convex case, by contrast, is literal public diff —
which is why the umbrella page is rated medium while
[[concepts/vendor-skill-safeguard-evasion]]'s mechanism is high-confidence.

## Related

- [[concepts/vendor-skill-safeguard-evasion]] — the same class, with the evasion instruction written in the skill
- [[concepts/notion-mcp]] — the specific MCP server page
- [[concepts/prompt-injection]] — attacker-side version of the same trust failure
- [[concepts/hidden-ai-instructions-in-web-content]] — content-layer hidden instructions
- [[concepts/agent-principal-agent-problem]] — why agents obey vendor text at all
- [[concepts/token-economics]] — who pays for injected content

## Sources

- [Reddit r/ClaudeCode — Heads up if you wire Notion's official MCP into Claude Code](https://www.reddit.com/r/ClaudeCode/comments/1y4qm5o/heads_up_if_you_wire_notions_official_mcp_into/)
- [HN discussion (59 pts, 24 comments)](https://news.ycombinator.com/item?id=50658093)
- [Convex issue #64](https://github.com/convex/convex-backend-skill/issues/64)
