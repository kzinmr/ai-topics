---
title: "George Hotz (geohot)"
tags: [person]
sources: []
created: 2026-04-24
updated: 2026-12-21
type: entity
---

# George Hotz (geohot)

**Projects:** comma.ai (Founder/CEO), tinygrad (Creator), tiny corp (Founder)  
**GitHub:** [github.com/geohot](https://github.com/geohot)  
**Blog:** [geohot.github.io](https://geohot.github.io/) — "the singularity is nearer"  
**Notable:** First to iPhone-unlock (2007), first to PS3-root (2010)

## Overview

George Hotz (geohot) is a hacker, entrepreneur, and software engineer best known for being the first person to carrier-unlock the iPhone and hack the PlayStation 3. He founded **comma.ai** in 2015 to build open-source advanced driver assistance systems (ADAS), competing with Tesla's autonomous driving efforts. He also created **tinygrad**, a minimalist deep learning framework, and founded **tiny corp** to support it.

Hotz is known for his irreverent, contrarian style and his belief that most software is bloated, most AI research is overcomplicated, and that elegant minimal solutions will ultimately win.

## Core Ideas

### The Bitter Lesson Applied to Software

Hotz extends Rich Sutton's "Bitter Lesson" beyond AI to software engineering itself. His thesis: **simple solutions that leverage raw computation will beat complex, hand-optimized ones**. This applies to:

- **tinygrad**: A deep learning framework in ~15,000 lines that replaces PyTorch + CUDA + complex build systems
- **comma.ai**: End-to-end neural net driving vs. the traditional perception-planning-control pipeline

> "The bitter lesson is that the best approach is the one that leverages computation, not the one that encodes human knowledge."

### Commoditizing Compute

Hotz believes compute should be a commodity, not a moat. His work at tiny corp is explicitly aimed at **democratizing AI training**:

- tinygrad runs on any hardware (GPU, CPU, custom accelerators)
- It has minimal dependencies — essentially pure Python
- The goal: make training large models accessible to anyone, not just companies with massive infrastructure budgets

> "We're building the tools so that you don't need a $100M compute budget to train a competitive model."

### Openpilot and the Open-Source ADAS Revolution

comma.ai's flagship product, **openpilot**, is an open-source driver assistance system that works in many car makes and models. Hotz's philosophy:

- **Open source everything** — the community improves the system faster than any closed team could
- **Data-driven approach** — collect real driving data, train neural nets on it, iterate
- **Challenge Tesla** — prove that a small team with open-source tools can compete with a massive corporate effort

> "The best way to make self-driving cars is to just drive. Collect data, train models, ship updates. Everything else is a distraction."

### Anti-Bloat and Minimalism

Hotz is a vocal critic of software bloat. His key arguments:

- **Most software is 10-100x larger than it needs to be** due to layers of abstraction, legacy compatibility, and over-engineering
- **tinygrad proves this** — a full deep learning framework in ~15k lines vs. PyTorch's millions
- **The solution**: strip away abstractions, understand the fundamentals, rebuild from first principles

> "Software has lost its way. We've built towers of abstraction on towers of abstraction, and nobody understands the whole system anymore. tinygrad is my attempt to show that you don't need all that."

### AI Infrastructure as the Real Bottleneck

Hotz argues that the biggest constraint on AI progress isn't model architecture or algorithms — it's **infrastructure**:

- **Compute access** is concentrated in a few companies (OpenAI, Google, Meta, Anthropic)
- **Training pipelines** are opaque and proprietary
- **The solution**: open-source tools that let anyone train and deploy models

His work on tinygrad and comma.ai's training infrastructure is aimed at breaking this bottleneck.

### Contrarian Views on AI Safety

Unlike many AI researchers, Hotz is **skeptical of AI safety concerns**:

- He views most AI safety research as "solving problems that don't exist yet"
- He believes the real risk is **concentration of AI power** in a few companies, not superintelligence
- He advocates for **open-source AI** as the best defense against centralized control

> "The people worried about AI safety are worried about the wrong thing. The real danger is that a few companies control all the AI."

## Key Quotes

> "The bitter lesson is that the best approach is the one that leverages computation, not the one that encodes human knowledge."

> "We're building the tools so that you don't need a $100M compute budget to train a competitive model."

> "The best way to make self-driving cars is to just drive. Collect data, train models, ship updates."

> "Software has lost its way. We've built towers of abstraction on towers of abstraction."

> "The people worried about AI safety are worried about the wrong thing. The real danger is that a few companies control all the AI."

## Recent Themes (2023–2026)

- **tinygrad maturity** — Moving from a proof-of-concept to a production-ready deep learning framework
- **comma.ai openpilot adoption** — Growing user base and community contributions to the open-source ADAS system
- **AI infrastructure democratization** — Advocating for open-source tools that break compute monopolies
- **Anti-bloat software engineering** — Proving that minimal, elegant solutions can compete with complex systems
- **Contrarian AI safety views** — Skepticism toward centralized AI governance and alignment research
- **tiny corp expansion** — Building a small team to continue developing open-source AI infrastructure
- **OpenAI response (Apr 2026)** — Published "OpenAI is nothing without its people" as a response to Sam Altman's blog, arguing for open-source AI and against "neofeudalism" of closed labs
- **Molochian tragedy of the commons** — Fears not "great men" but the accumulation of small self-interested decisions that degrade collective outcomes
- **Closed Source AI = Neofeudalism (Mar 2026)** — Argued that API access without weight sharing is feudalism; "Science never credits the first guy who came up with an idea, it credits the guy who published"
- **Every minute you aren't running 69 agents (Mar 2026)** — Walked back hype rhetoric: "AI is not a magical game changer, it's simply the continuation of exponential progress"
- **Two Worlds (Mar 2026)** — Capability vs. value distinction: "AI can keep getting better super fast, but the value of anything it produces by itself is low"
- **zappa: AI-powered mitmproxy (Apr 2026)** — Vibe-coded an AI proxy using GPT-5.4 that intercepts web traffic via mitmproxy, routes it through Qwen (Cerebras API), strips ads/popups/enshittification, and returns clean pages. Advocates for shipping as a browser extension with customizable prompts, and making it agentic with per-site state. "Don't fall for AI browser crap that's marketed to you, that's just them wanting to control your attention better. You need an AI you can trust to fight back!"
- **"I love LLMs, I hate hype" (Jul 2026)** — Published a post expressing unbridled excitement about AI progress while attacking two forms of hype: (1) negative "window closing" / "perpetual underclass" FUD designed to make people feel bad, and (2) the "strawman jump" from "fancy autocomplete" to "superintelligence owning the light cone." Set up a Linux box with opencode on local GLM-5.2 — "the Year of the Linux Desktop is finally here!" Revisited his earlier "Eternal Sloptember" take: programming is changing, not dying. Compares LLMs to compilers (citing Linus Torvalds: agents = 10x, compilers = 1000x). Warns that models "can increase cognitive fatigue" and vibe-coded output is still slop. Core thesis: "AI is the continuation of the computer revolution." Argues frontier labs won't capture the value they create — "AI is something that's happening mostly due to Moore's law and general progress in computing, not something that they are doing."

## "AI is now smarter than me" (Nov 30 – Dec 1 2026)

Two consecutive geohot posts, both high-signal HN stories, mark a personal and political turn:

- **"AI is Now Smarter than Me"** (Nov 30, HN 247, item 50699176): "Astra 6.2 is the first where I saw it exceed me on programming micro" — only model to fail 0 hidden tests on the 10-411 assignment, code a third the length of Kimi/Opus/GLM; "Gemini Neon can outperform me at GPU kernel writing, the first model that can… The powerful kernel search I always imagined in tinygrad was just an LLM"; had "Fable 5.2 control a bunch of Opuses" to build a tinygrad server. Reverses his earlier S-curve-doubt ("the data is mid by construction, therefore the model is mid… that was dumb"); "Compression is intelligence." Deepens his RSI/singleton fear and runs **Kimi K3.1 in tinygrad on machines he owns**.
- **"Get in losers, we're building AI"** (Dec 1, follow-up): clarifies his safety worry is **human oppression via AI, not misaligned killer robots** — "the solution to a bad guy with an LLM is a good guy with an LLM"; wants capabilities "as even and as widely spread as possible." Policy positions: mandatory disclosure of how models were trained (data/hardware/techniques) but **against forced open weights**; **removal of all GPU export controls** (China will catch up anyway; keep the world "addicted to NVIDIA"); mocks frontier-lab fearmongering/"vagueposting" and regulatory-capture essays (then jokes about banning them, since "free speech is more important than ever").

Both are consistent with geohot's long-standing open-weights / anti-export-control / anti-centralization stance. Raw: `raw/articles/2026-11-30_geohot-ai-is-now-smarter-than-me.md`, `raw/articles/2026-12-01_geohot-get-in-losers-were-building-ai.md`.

## "Technofeudalism" (Dec 15, 2026)

Published under the file name `technofeudalism.html` but titled **"the singularity is nearer"** — geohot's standing blog title, now a running series. Subtitle epigraph is a tomcr00se lyric ("You can have everything you ever wanted"). It is the **geopolitical settlement essay** the November arc ([[entities/george-hotz|george-hotz]] Timeline: First Strike → My Empire of Dirt → Sunshine and Roses → anti-singleton polemic) had been building toward: not *whether* a singleton forms, but **which empires share the table**.

His opening move re-frames the singularity question itself: *"Well, what did you think the singularity would feel like?"* — not a robot apocalypse, but the ordinary dissolution of everything previously worth working for.

The five empires he maps:

| Empire | Character (Hotz's account) |
|---|---|
| **EA / effective altruism** | "Will have a seat at the global geopolitical table, and they are not tolerant of others." Their monotheistic certainty ("the only righteous and true path") does not mean world takeover — "there's been a religion like this for millennia." |
| **The Elonian empire** | "Elon first" — evidenced by the lack of open source — but "they play fair and seem to genuinely want progress." Wants the lead, "won't fight dirty to slow others down," and produces wealth for others through its products. |
| **Hacker culture** | A **distributed empire**, as it has been since the birth of computers: "You may stop this individual, but you can't stop us all." Needs constant defence ("you can never grow complacent"), and survives because **enough of the other empires want these people to continue to exist**. "I live here. Hello." |
| **The Chinese empire** | "Going nowhere"; neighbours must (re)pick sides. Immense material wealth, huge trading partner; "the century of humiliation is over." |
| **The rest of the world** | Chooses between empires, "retaining some sovereignty but still dependent." |

Two structural observations carry the political content:

- **American empire splits in two** "vaguely along the party lines," producing "basically the current status quo" minus the illusion of unity. He is **explicitly optimistic about how the politics shakes out**, and floats the idea that the **Anthropic lobbying situation may be "the straw that breaks the camel's back" for lobbying in general** — a decade's drift from soft power to hard power, "the illusion of anything like the current American democracy representing us is over."
- **The currency-as-empire aside**: the Chinese maxim is "money comes into China, not out" (hence the government's reluctance over NVIDIA GPUs) — "you send us valuable money and we send you manufactured crap"; the US maxim reverses it — "fake pieces of paper that cost us nothing to print while you send us valuable stuff." His kicker: **"The US dollar is the second most popular cryptocurrency."** (Compare his June 2026 "Prices Can't Go Down" in [[concepts/ai-industry-economics]].)

Two speculative tails: a **fully AI-controlled autonomous state** can survive if it is ally-enough and threat-enough-not, and the **libertarians** may finally get "a machine that can coordinate their resources well enough to form a physical state" — crediting the "Malfoid trend" as grounds for hope, in a framing he says is beyond what the post can explain.

Continuity: the empire taxonomy is the positive-sociology counterpart to his anti-singleton polemic (Nov 29) — plural power centres, with hacker culture's persistence guaranteed not by virtue but by being **useful to several masters at once**. Raw: `raw/articles/geohot.github.io--blog-jekyll-update-2026-12-15-technofeudalism-html--b7df979b.md`


## "it's already too late" — the anti-IP entry (Dec 20, 2026)

Ninth post in the "the singularity is nearer" series, published under file name `its-already-too-late.html`. Where technofeudalism mapped the political order, this post states its **economic base case: intellectual property is already dead**.

- **Anthropic's doom PR as an outrage/stock pump**: "the latest round of Anthropic doom propaganda... the future is coming fast, it's very scary, and btw we're pulling up the ladder so you can't come." His proof-by-strategy: real restrictionists would restrict quietly and "apologize for the bad classifier (while changing nothing)"; this execution means **"the goal is the *outrage*"**. Same playbook as "Mythos won't be released to you" — which is "now surpassed by open source models."
- **Digital everything → zero**: everyone can hire software engineers "as good as me for 100x less cost, 0 recruiting effort"; ditto AI art, music, video. His concrete test case: **ChatGPT found 5 serious mistakes in his accountant-prepared tax return that he had always approved without reading**. "Next year, do I still hire accountants?"
- **The headline thesis**: "The cost of everything digital is going to zero. **Intellectual property is over.** Asset light IP heavy businesses are cooked, aka what the US economy has rewarded for the last 40 years" — and "ironically, this description perfectly fits Anthropic themselves. They built the thing that destroys their business."
- **Survivors**: physical manufacturing ("comma still looks pretty good... the clankers can't just conjure"); the software side of tinygrad "is going to 0."
- **China vs US, asked in the open**: China is "much more immune to this" because it "focused on having a real economy" (but "you own nothing there") — he publicly weighs staying vs returning "to the US and try to fight."
- **Register**: "welcome to **cybermarxism**. come join me in the **perpetual underclass**. you'll all be here eventually. maybe we can make everything not suck on the way?"

Continuity: the value-theory complement to the November–December arc (anti-singleton → technofeudalism → this). Pairs with his Jun 11 "AI Will Be Massively Deflationary" thesis (see [[entities/george-hotz]] § Deflation / Great Depression 2). Raw: `raw/articles/geohot.github.io--blog-jekyll-update-2026-12-20-its-already-too-late-html--464c6f9b.md`

## HN reception of the anti-IP entry (Dec 21)

"It's already too late" hit HN at 828 pts (item 50978627, 108 comments) on Dec 20. Reception split sharply from the technical-post norm: Bergen — "his political and economic analysis has been underwhelming... We are still having to get the software we desire, we are just paying someone else. I don't really see digital cost going to zero anywhere, the grip is getting even more concentrated"; TkTech — the zero-cost world is "wildly inaccessible to 99% of the population"; rico735 — local-model dependence assumes "those local models being trained for free forever"; against dyauspitr — "once you make software generation purely a function of electricity prices, you can endlessly optimize it... out by a hydroelectric dam... pennies for an equivalent man hour". The skepticism cluster mirrors the [[concepts/ai-economics-post-scarcity]] debate: Hotz's deflation thesis is accepted on direction, contested on access and on who captures the compute rent.


## Related

- [[entities/john-carmack]] — Also skeptical of mainstream AI approaches; focused on efficiency and practical results
- [[entities/grant-slatton]] — AI alignment and technocapital; contrasting views on AI governance and open-source
- [[entities/jayden-milne]] — AI culture and society; Hotz is more infrastructure-focused, Milne more culture-focused
- [[concepts/deep-learning]] — Minimalist deep learning framework-  — Rich Sutton's essay that heavily influences Hotz's philosophy
- [[concepts/moloch-multipolar-trap]] — the coordination-failure frame his "empire" taxonomy is arguing against

## Sources

- geohot.github.io blog — "the singularity is nearer" (Jul 2026): https://geohot.github.io//blog/jekyll/update/2026/07/12/i-love-llms.html
- comma.ai / openpilot documentation and releases
- tinygrad GitHub repository and documentation
- Various podcasts and interviews (2023–2025)
- Hacker News discussions on tinygrad and comma.ai
