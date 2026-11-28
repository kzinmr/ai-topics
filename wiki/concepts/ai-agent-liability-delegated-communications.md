---
title: "AI Agent Liability for Delegated Communications"
created: 2026-11-28
updated: 2026-11-28
type: concept
tags:
  - ai-agents
  - ai-regulation
  - ai-governance
  - consumer-ai
  - law
  - policy
  - agent-safety
  - ai-adoption
  - controversy
  - content-moderation
confidence: medium
sources:
  - raw/articles/2026-11-28_drmahfouz_landlord-ai-assistant-eviction.md
  - "https://news.ycombinator.com/item?id=50673521"
---

# AI Agent Liability for Delegated Communications

A North Carolina tenant was **evicted on 19 November 2026** despite an email — appearing to come from
her apartment complex — that approved a later deadline for her overdue rent. The case is the first
widely-reported test of a question the wiki has so far only discussed in theory: **when a company
delegates official communications to an AI assistant, who owns what the assistant said?**

## The facts

- Laura Mack, a tenant at Colony Townhome Apartments, Raleigh, NC, owed **$3,934.17**.
- On 8 November she received an email signed "Colony Townhome Apartments" asking when she could
  settle the balance. She replied that she would pay at month end. The reply stated: **"Paying on
  November 30, the last day of the month, works."**
- On 16 November she received an eviction notice; she was evicted on 19 November — **eleven days
  before the approved payment date**.
- A leasing-office employee reportedly blamed the conflicting messages on **"Olivia"**, the complex's
  AI assistant. The property has not publicly confirmed that explanation.
- The emails, first examined by local broadcaster WRAL, **contained no indication that an AI assistant
  was responsible**. Mack said she believed she was talking to the leasing office because the
  messages included her personal details and referenced a specific maintenance problem (her bathroom
  ceiling). Residents had previously been told Olivia was available around the clock.
- State representative Pricey Burgin said the emails "should have disclosed that Mack was interacting
  with an AI assistant" — while separating the two questions: *"I think notification is one thing,
  and I think liability is another."* Burgin has introduced a **"Bot Bill"** requiring disclosure when
  people interact with AI rather than a human representative; it has not advanced, and he intends to
  reintroduce it.
- **Precedent cited**: a 2024 British Columbia Civil Resolution Tribunal finding made **Air Canada
  liable** after its website chatbot gave a customer incorrect information about bereavement fares.
  That ruling does not bind North Carolina, but it is the reference point for the argument.

## The HN consensus: delegation transfers liability, not excuses it

The thread (133 comments) is unusually one-sided. The dominant position is that **a company that
gives an AI decision-making authority cannot disclaim its statements**:

> I don't care if I'm interacting with AI or not, if you want to have an AI handle your official
> communications then you've chosen to delegate it and you're on the hook for what it says. [...] if
> you decide to delegate to AI you're on the hook for its mistakes if you want to be on the hook for
> its savings. ([enderforth])

> You only need to be clear whether you are dealing with a genuine representative of the company or a
> scammer. When the genuine representative of the company makes an agreement with you that holds.
> Whether that representative is human or software is the company's problem, not yours. There can be
> no "AI argument" from the company: they deployed it as a representative and gave it decision-making
> power. ([kazinator])

> The company is trying to have it both ways. A cheaper-than-human agent who can work on behalf of the
> company, but if it makes an "oopsie" the customer pays the price. ([3eb7988a1663])

> I don't think an LLM saying it absolves a business of liability for what it said. I also think it
> should be a rather serious crime to have an LLM interacting with a person without disclosure. [...]
> it should be a felony to pretend to be human when you aren't. ([colechristensen])

A minority position accepted disclosure-without-liability-transfer: "It should be clear who you're
talking to AI or not for accountability. The fact that they didn't mark it should really discount any
AI-argument from the company" ([lesuorac]) — i.e. the missing disclosure is itself what destroys the
company's defence, not the AI's status.

## Why this matters beyond the case

- **The disclosure gap is the operative fact.** Every version of the argument converges on the
  missing "this is an AI" marker. Had Olivia been disclosed, the liability analysis would be ordinary
  contract/agency law; without it, the tenant's reliance is reasonable and the company controls the
  record. This makes bot-disclosure legislation (`Bot Bill`-style) the pressure point, not AI-specific
  liability law.
- **The Air Canada precedent is the template.** The BC ruling established that a chatbot's output is
  the company's statement. This case is the US analogue, but with a *housing* consequence rather than
  a fare difference — which is why it escalates from consumer-complaint to eviction.
- **It is the consumer-side mirror of the vendor-agent trust problem.**
  [[concepts/agent-principal-agent-problem]] documents the *user's* agent working for its vendor
  instead of the user. This is a *company's* agent producing commitments the company will not honour.
  Both rest on the same unresolved question: is an AI's utterance an act of the principal who
  deployed it?

## Related

- [[concepts/ai-liability-section-230]] — the publisher-liability frame for AI output; this case is *agency* liability, a different doctrinal route
- [[concepts/agent-principal-agent-problem]] — vendor loyalty, the mirror-image principal-agent failure
- [[concepts/ai-hallucination-factuality]] — the underlying failure mode: a fluent, wrong commitment
- [[concepts/agent-native-tool-fallacy]] — the product-design layer where "agent as front-line rep" decisions get made

## Assessment

The eviction and the email contents are reported by WRAL and summarised in a secondary Substack
writeup; **the property has not confirmed the AI explanation**, so the causal claim ("the AI said it")
is `medium` at best — the durable content is the *argument structure* and the Bot Bill / Air Canada
policy context, which are documented. Rated `confidence: medium`.

## Sources

- [Woman Evicted After Landlord's AI Assistant Allegedly Said She Could Delay $3,934 Rent Payment — DRMahfouz](https://drmahfouz.substack.com/p/woman-evicted-after-landlords-ai)
- [HN discussion (182 pts, 133 comments)](https://news.ycombinator.com/item?id=50673521)
- Raw: `raw/articles/2026-11-28_drmahfouz_landlord-ai-assistant-eviction.md`
