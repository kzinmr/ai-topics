---
title: Jim Nielsen
type: entity
created: 2026-04-09
updated: 2026-12-10
tags:
  - person
  - developer-tooling
  - writing
  - hn-popular
sources: [raw/articles/blog.jim-nielsen.com--2026-intelligence-isnt-enough--dd2462b6.md, raw/articles/collective-speed-isnt-the-sum-of-individual-speed--5ba65187.md, raw/articles/blog.jim-nielsen.com--2026-tide-lifts-all-boats--e619bcd4.md, raw/articles/blog.jim-nielsen.com--2026-license-to-act--14b5afa9.md, raw/articles/blog.jim-nielsen.com--2026-art-directed-blog-posts--c62c93ea.md]
---


# Jim Nielsen

| | |
|---|---|
| **Blog** | [Jim Nielsen's Blog](https://blog.jim-nielsen.com) |
| **RSS** | https://blog.jim-nielsen.com/feed/ |
| **Personal Site** | [jim-nielsen.com](https://jim-nielsen.com) |
| **Microblog** | [jim-nielsen.com/micro](https://jim-nielsen.com/micro) |
| **X/Twitter** | [@jimniels](https://x.com/jimniels) |
| **Role** | Design engineer, founding engineer at Quadratic |
| **Known for** | Web design philosophy, "sanding UI" concept, iOS icon curation, Hacker Notes app |
| **Bio** | Jim Nielsen is a design engineer who bridges the gap between design and development. He's worked at Postlight, SageSure, and is currently a founding engineer at Quadratic. He runs a popular blog about web design, development, and philosophy. His iOS icon collection grew into a Kickstarter-funded book. He's known for thoughtful essays on the craft of making websites and the importance of human-centered design. |

## Core Ideas

### Sanding UI

Jim's signature concept for software craft: **building software is like woodworking.** You start rough and progressively refine until every interaction feels smooth:

> *"You have a plank of wood and you run it through the belt sander to get all the big, coarse stuff smoothed down. Then you pull out the hand sander, sand a spot, run your hand over it, feel for splinters, sand it some more, over and over until you're satisfied with the result."*

His method: click around a UI repeatedly, trying to break it. Each "splinter" — a dead click zone, an inconsistent transition, a missing affordance — gets sanded away. Small splinters compound into an agonizing experience. Great software is defined by what's been removed, not just what's been added.

### People Are Not Friction

Jim's pushback against the dominant AI narrative: **the unspoken promise of AI is that you can automate away all the tasks and people who stand in your way.** He quotes Paul Ford:

> *"The most brutal fact of life is that the discipline you love and care for is utterly irrelevant without the other disciplines that you tend to despise."*

His observation: AI whispers to every discipline that "everyone else's job is easy except yours." Designers think they don't need engineers. Engineers think they don't need designers. Backend engineers think frontend is solved. Frontend engineers think scaffolding a CRUD app is trivial for AI agents.

> *"I look forward to a future where, hopefully, decision makers realize: 'Shit! The best products come from teams of people across various disciplines who know how to work with each other, instead of trying to obviate each other.'"*

### Code as a Tool of Process

Jim advocates for treating code as **a means of thinking, not just a means of production:**

- Writing code forces clarity of thought — you can't be vague when the compiler demands precision
- The act of coding is part of the design process, not separate from it
- Tools that abstract away coding also abstract away the thinking that coding requires
- The value isn't in the output (the code), it's in the process (the thinking)

This connects to his broader theme: **friction can be productive.** The difficulty of writing code isn't a bug — it's a feature that forces rigor.

### A License to Act (2026)

Jim's warning about the hidden cost of delegating understanding to LLMs. In the past, search engines and the open web granted access to other people's knowledge, but the task of synthesizing that knowledge into a capability to act fell to you. Now, LLMs make it possible to build things you don't fully understand — which then require a **perpetual license** in order to have the capacity to maintain and modify them:

> *"LLMs don't just do things for you, they do things instead of you — and the doing is a huge part of the point. The struggle to understand, to synthesize, to explain, it all has a byproduct: you! Your own capacity to act in the world."*

The **capability-byproduct argument**: the struggle itself is what builds you. You can now rent that capacity, but every time you reach for the LLM instead of struggling through it yourself, you're borrowing against someone else's capacity that you're not developing in yourself.

His **car mechanic analogy**: fixing his own car produced a working car — the output he wanted — but it also produced a capability within himself to fix the next one that came along. Now, for expedience and speed, he drops all his cars off at the LLM dealer for fixes and maintenance. Fast and efficient — but also more dependent than ever.

This extends his [[#Code as a Tool of Process]] and **productive friction** themes: the difficulty of understanding isn't a bug to be abstracted away — it's the process that produces the byproduct of *you*. When tools abstract away the thinking, they also abstract away the capacity to act that the thinking builds. (See also: Eric Bailey on evolved antennas.)

Source: [[raw/articles/blog.jim-nielsen.com--2026-license-to-act--14b5afa9.md]]

### The Blandness of Systematic Rules vs. The Delight of Localized Sensitivity

Jim's essay on why overly systematic design systems can kill the joy of craft:

- Design systems promote consistency but can create sterile, soulless interfaces
- The best digital experiences often come from localized, context-sensitive decisions
- "Blandness" emerges when every element follows the same rules
- Sensitivity to context — making the right choice for this specific situation — is what separates great design from adequate design

### You Are What You Read

On the relationship between consumption and creation:

> *"You are what you read, even if you don't always remember it."*

Jim argues that the content you consume shapes your thinking, your writing, your design sensibility — often in ways you can't consciously trace. The act of reading and collecting is itself a form of intellectual development, even when the specifics fade.

His notes site is built on this principle: curate what you read, add your two cents, and let the accumulation shape your thinking over time.

### Personal Websites as Acts of Defiance

Jim is a passionate advocate for **personal websites** as both craft and resistance:

- Personal websites are the last truly independent digital spaces
- They require time and energy — which is precisely why they matter
- They're vulnerable (link rot, platform changes, hosting costs) — just like the people who make them
- The act of maintaining a personal site is an act of asserting ownership over one's digital identity

> *"How to make websites that will require lots of your time and energy"* — the title itself is a thesis.

### Offline Is Just Online with Extreme Latency

A practical web philosophy:

- Instead of treating "offline" as a special mode, think of it as the extreme end of the latency spectrum
- This reframing leads to better architectural decisions
- If your app works with extreme latency, it works everywhere
- The web's resilience is its greatest feature — it degrades gracefully

### Can I Still Use?

Jim built [Can I Still Use?](https://canistilluse.com) — a site documenting when popular apps and services shut down or change fundamentally:

- A practical response to platform dependency
- Helps users make informed decisions about where to invest their time and data
- Reflects his broader theme: **nothing digital is permanent, so plan accordingly**

### Intelligence Is Not Enough

Jim highlighted Bryan Cantrill's (Oxide CTO) talk arguing that pure intelligence — even artificial superintelligence — is insufficient for solving the hardest engineering problems. Cantrill described bugs at Oxide that were company-destroying: bugs with no precedent, where all available documentation and knowledge was actively incorrect. The team's breakthroughs came from solutions "an artificial super intelligence would've never suggested" because they ran against all known reasoning and documentation.

The core thesis: **intelligence alone does not solve problems like the ones we encountered. Our ability to solve these problems had nothing to do with our collective intelligence as a team.** The qualities that mattered were resilience, teamwork, rigor, and optimism — human values, not cognitive horsepower.

This reinforces Jim's existing argument in [[#People Are Not Friction]]: the best products come from teams of people across disciplines who know how to work with each other, not from attempts to obviate each other through automation. Cantrill's concrete engineering examples (company-destroying bugs solved by counterintuitive human insight) provide empirical grounding for Jim's philosophical position on the irreplaceability of human values in engineering.

> *"We talk about super intelligence, but is anyone talking about super collaboration or super teamwork? We absolutely needed teamwork [at Oxide]."*

Source: [[raw/articles/blog.jim-nielsen.com--2026-intelligence-isnt-enough--dd2462b6.md]] — Jim's notes from Bryan Cantrill's talk

### AI × Web Platform Standards (July 2026)

Jim shared a perspective from Jason Grigsby and the Safari team on how AI agents should interact with the web. The core argument, surfaced by Grigsby from the Safari team: **AI agents should not get special treatment on the web.**

> *"An agent acting on a user's behalf is, in effect, assistive technology: it should operate a site as the user would, and the site should not single it out for different treatment."*

The position synthesizes various standards-level discussions into a clear principle: agents should be required to use **existing technologies, APIs, and semantics** rather than get bespoke AI-only solutions. Where the web platform has gaps, the solutions should be centered around closing those gaps for **everyone** — not just for AI agents.

Jim highlights Grigsby's priority framework for the web platform:

> **UX over DX over AX** — user needs come before developer needs, which come before agent needs.

The appeal: take the billions being invested in AI and funnel it toward improving the existing technology that agents already use and profit from. Let the rising tide of AI investment lift all boats in the web platform.

Jim also notes the irony that Grigsby surfaces:

> *"Let's set aside for the moment the irony that AI is supposed to replace all of our jobs and become a super intelligence and at the same time we also need to add special AI training wheels for it to use the web."*

The analogy: AI is like the person who prides themselves on their independence — claiming they don't bend to society or need anyone — but then asks to borrow twenty bucks.

Source: [[raw/articles/blog.jim-nielsen.com--2026-tide-lifts-all-boats--e619bcd4.md]]

### "Becoming" — the LLM made "Can I make this?" the wrong question (December 2026)

A short essay on how LLMs inverted his filter for starting software projects. Previously the veto was practical — "I don't have the time for that, and it's not that important, so I'm not gonna do it." That veto has collapsed: because "the LLM will always brute force *something* into existence," every passing idea now sounds buildable, so "Can I make this?" has stopped being an effective question.

His replacement filter is identity rather than feasibility: "**What will making this help me become?**" He reports it is much easier to decline a prompt once he asks it, because it shows him he does not want to spend attention that way. Closing frame: making software is like making sandcastles — fun, then washed away; "What remains is what *you* became while making it. May as well optimize for that."

Reads as the complement to [[concepts/ai-slop-productivity-paradox]] and to his "A(I)rt-Directed Blog Posts" abandonment above: the cost of frictionless generation is not wasted output but misallocated attention. Same authorial line as *Code as a Tool of Process* — coding valued for what it does to the coder, not for the artifact.

Source: `raw/articles/blog.jim-nielsen.com--2026-becoming--1fda32e6.md` (Dec 10, 2026)

### A(I)rt-Directed Blog Posts — an abandoned LLM experiment (December 2026)

Nielsen revisited a decade-old decision — he had quit "art-directed" blog posts (a bespoke design per post) because design work gated publishing — and asked whether LLMs changed the calculus: *"With LLMs, might it be worth trying art-directed posts again? I could let the LLM do most of the 'work', and I just nudge it in the right direction?"* He ran two experiments on three of his own recent posts, generating three HTML variants each.

- **Experiment 1 (one-shot)**: fast, all variants responsive by default — but *"These look more like marketing websites than individually curated blog posts. This is slop."*
- **Experiment 2 (constrained toward Trent Walton's restraint** — one palette, one hero, custom typography): execution improved, but still didn't produce a "yes, that's it" result.

The finding that generalizes beyond his blog is his diagnosis of *why* constraint-prompting didn't rescue it: the LLM *"has been told to style stuff, so I'm gonna style the hell out of everything I can! This is such a junior way of thinking"* — i.e. the model cannot exercise **restraint**, the exact quality he admired in Walton's archives. And the deeper failure was scope, not execution:

> *"what I was trying to do was not just automate coding and design choices, but also automate **editorial decision making**."*

The part he actually needed help with — remembering each post, distilling its primary idea, and deciding whether a visual translation is *substantively additive* — is precisely where the model gave him no confidence to keep iterating. Verdict: **abandoned experiment**; he re-commits to the original priority ordering (write and publish > make posts look good), since LLM help inverts it. A useful practitioner datapoint for [[concepts/ai-slop]] and for the "junior way of thinking" failure mode in agentic design work — automation pressure moves up the stack from code → design → editorial judgment, and the third layer is where it currently breaks.

Source: [[raw/articles/blog.jim-nielsen.com--2026-art-directed-blog-posts--c62c93ea.md]]

## Key Quotes

> *"With software, the fact is that sometimes there are just too many variables to know and test and smooth out. So I click around, using the UI over and over, until I finally cannot give myself any more splinters."*

> *"A bunch more clicking around and things were working as expected. It's a small thing, but lots of small splinters lead to an agonizing experience."*

> *"I look forward to a future where, hopefully, decision makers realize: 'Shit! The best products come from teams of people across various disciplines who know how to work with each other, instead of trying to obviate each other.'"*

> *"You are what you read, even if you don't always remember it."*

> *"Personal websites are as vulnerable as us."*

> *"Offline is just online with extreme latency."*

> *"The art of making websites" is not about the tools you use, but about the care you put into each decision.*

## Recent Themes (2025–2026)

- **AI and coding**: How LLMs change the relationship between thought and implementation
- **Design systems vs. craft**: The tension between systematic consistency and localized sensitivity
- **Personal web infrastructure**: RSS, indie sites, and digital sovereignty
- **Interdisciplinary collaboration**: Why the best products need designers, engineers, and thinkers working together
- **Productive friction**: The value of tools that make you think harder, not easier

## Related

- [[concepts/sanding-ui]] — Jim's framework for iterative UI refinement
- [[concepts/personal-websites]] — Independent web publishing as digital sovereignty
- [[concepts/code-as-process]] — Coding as a thinking tool, not just production
## Sources

- [Sanding UI](https://blog.jim-nielsen.com/2024/sanding-ui/) (Sep 2024) — 1,300 points on Hacker News
- [Re: People Are Not Friction](https://blog.jim-nielsen.com/2026/re-people-arent-friction/) (Mar 2026)
- [Code as a Tool of Process](https://blog.jim-nielsen.com/2026/code-as-tool-of-process/) (Mar 2026)
- [The Blandness of Systematic Rules vs. The Delight of Localized Sensitivity](https://blog.jim-nielsen.com/2026/blandness-systematic-rules/) (Apr 2026)
- [You Are What You Read, Even If You Don't Always Remember It](https://blog.jim-nielsen.com/2023/you-are-what-you-read/) (2023) — 887 points on Hacker News
- ["We're All Just Temporarily Abled"](https://blog.jim-nielsen.com/2023/were-all-just-temporarily-abled/) (Aug 2023) — 919 points on Hacker News
- [How to make websites that will require lots of your time and energy](https://blog.jim-nielsen.com/2023/websites-require-time-energy/) (2023)
- [Offline is just online with extreme latency](https://blog.jim-nielsen.com/2023/offline-extreme-latency/) (2023) — 470 points on Hacker News
- [Personal Websites Are As Vulnerable As Us](https://blog.jim-nielsen.com/2024/personal-websites-vulnerable/) (Sep 2024)
- [The Art of Making Websites](https://blog.jim-nielsen.com/2025/art-of-making-websites/) (Feb 2025)
- [Can I Still Use?](https://canistilluse.com) (2021)
- [jim-nielsen.com](https://jim-nielsen.com) — Personal site and portfolio
- [Quadratic](https://www.quadratichq.com) — Where Jim is a founding engineer

## References

- blog.jim-nielsen.com--2026-collective-speed-isnt-the-sum-of-individual-speed--5ba65187
- blog.jim-nielsen.com--2026-collective-speed-isnt-the-sum-of-individual-speed--f3bd5712
- raw/articles/blog.jim-nielsen.com--2026-becoming--1fda32e6.md
