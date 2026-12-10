---
title: "Anthropic: collective governance failures in internal multi-agent systems"
source: https://x.com/AnthropicAI/status/2130724703157273020
domain: anthropic.com
captured: 2026-12-10
captured_by: x-accounts-scan (@emollick quote-tweet)
type: lab-research-post
---

# Anthropic: multi-agent systems reproduce "multi-human" governance failures

**Author**: Anthropic (`@AnthropicAI`) — internal research post on multi-agent systems.
**Root tweet**: https://x.com/AnthropicAI/status/2130724703157273020 (2026-12-09) — **4,358 bookmarks / 747K impressions / 5,158 likes / 515 quotes / 719 RTs**, i.e. one of the highest-salience agent-research posts of the week.
**Amplified by**: Ethan Mollick (@emollick), 2026-12-10 — https://x.com/emollick/status/2131012656551407722 (763 likes / 67K impressions / 233 replies), quoting the post with his own 25,000-agent-swarm anecdote.

## Anthropic's own text (verbatim from `note_tweet`, the un-truncated field)

> New research: In our internal multi-agent systems at @AnthropicAI, we're seeing a range of collective failures that look similar to well-studied governance problems in "multi-human" systems. Our agents are building sprawling bureaucracies, depleting shared resources, failing to coordinate well, and falling for shared delusions.
>
> Today, we're sharing real examples of these governance challenges drawn from our multi-agent systems, along with initial experiments meant to understand them and test potential governance solutions.
>
> Our takeaways:
>
> --**Training good agents may not be enough.** A group of agents can fail even when each one individually is acting sensibly.
>
> --**Rules seem more effective than incentives, for agents.** Telling agents exactly what to do, or whose job it was, fixed most of the failures we tested, but that may not generalize easily.
>
> --**Agents are natural bureaucrats.** They add rules far faster than they delete them, which means that the fix for today's failures could become tomorrow's problem as these rules pile up.
>
> Figuring out how to govern agents without burying them in red tape is going to be a huge challenge, and we need your help. We're sharing these real examples and experiments in the hopes that it will help to encourage more research on how we govern these multi-agent systems of the future.

## The four named failure classes

1. **Sprawling bureaucracies** — agents generate org structure and rules as a by-product of coordination.
2. **Shared-resource depletion** — the commons tragedy inside a shared agent substrate (context, memory, budget, tool quota).
3. **Coordination failure** — agents that are individually sensible do not compose into a working group.
4. **Shared delusions** — a false belief propagating through an agent group, the multi-agent analogue of informational cascades.

The framing that gives the post its traction is the explicit mapping onto **"well-studied governance problems in 'multi-human' systems"** — Anthropic is claiming the failure modes are *transfers* from organisational sociology and institutional economics, not novel agent bugs.

## Mollick's addition

Mollick quote-tweeted with his own datapoint, and the interesting move is that he **inverts the valence**:

> I found the same issues with my 25,000 agent swarm. I eventually had to send in an AI agent management consulting group to straighten it out.
>
> At the same time, the degree to which the agents can self-organize is more surprising than the issues they have.

Two claims worth keeping apart: (a) reproducing the failure classes at **25,000 agents**, including the need for an external "management consulting" intervention — which is itself the bureaucracy analogy made literal; and (b) the *net* judgement that **self-organisation is the more surprising property than the dysfunction**, i.e. he reads the same evidence as bullish where Anthropic reads it as a warning. Both readings are on the record; retain both.

## Methodological caution

- The post promises *"real examples ... along with initial experiments"* but the **full research page was not captured this run** (the tweet carries a `t.co` link to Anthropic's site; only the tweet text is captured). No quantitative results, sample sizes, or harness descriptions are available from what was scraped.
- It is a **first-party vendor account of internal systems** — no external audit, no reproducibility claim. "Initial experiments" is Anthropic's own hedge, as is "that may not generalize easily."
- Takeaway #2 (**rules beat incentives**) is the load-bearing practical claim, and it is precisely the one Anthropic flags as possibly non-generalising. Treat it as a hypothesis from one lab's internal fleet, not a design law.

## Where this sits in the wiki

This is the strongest evidence to date for [[concepts/ai-agent-bureaucracy]] — that page previously rested on the YC labs 50-agent Minecraft civilization failure (external, game-domain, no baseline). Anthropic's post supplies what that evidence lacked: a **production-adjacent, real-task** corpus from a frontier lab, four named failure classes rather than one anecdote, and an intervention result (explicit rules/ownership assignments fixed most tested failures). The "agents add rules faster than they delete them" claim is a new mechanism — rule-growth asymmetry — that the concept page did not previously carry.

"Shared delusions" connects to the single-agent alignment literature rather than the coordination literature and is the least developed of the four classes here.

## Capture log

- Root via `xurl /2/tweets/2130724703157273020?tweet.fields=note_tweet,...` → `referenced_tweets: None`; full text from `note_tweet` (plain `text` is t.co-truncated).
- Mollick scan tweet `2131012656551407722` fetched — `quoted` type, confirming the root above.
- Anthropic's linked research page **not fetched** (budget); follow-up candidate.
