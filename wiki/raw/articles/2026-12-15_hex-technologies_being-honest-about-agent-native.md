---
title: "Being honest about "agent native""
source: "Hex Technologies Blog"
url: "https://hex.tech/blog/being-honest-about-agent-native/"
scraped: "2026-12-15T06:00:32.650686+00:00"
lastmod: "2026-11-19"
type: "sitemap"
---

# Being honest about "agent native"

**Source**: [https://hex.tech/blog/being-honest-about-agent-native/](https://hex.tech/blog/being-honest-about-agent-native/)

Skip to main content
📈
A new era for Hex and data:
Announcing Hex 4.0 and a $100m fundraise building toward the agent-native future for analytics.
Blog
Being honest about "agent native"
"An agent can use our product" and "our product was built around agents" are categorically different things.
Barry McCardel
Data teams
November 19, 2026
Share:
twitter
linkedin
You've seen it, I've seen it, everyone has seen it: the "agent native" marketing line.
It's everywhere
There's just one problem:
many, if not most, of the products adopting this moniker are emphatically not "agent native"
. They may have bolted on agents or added an MCP server, but unless they were built after the fall of 2024, it's not credible to claim agent-nativity – agents weren't even working before then!
Instead what they're doing is a kind of "retconning" – trying to project a sense of modernity. Youth. Hipness. We're not one of
those
stodgy SaaS products; we are built for what comes next.
We're still relevant, goddamn it!
But as many are realizing, it's not enough.
"An agent can use our product" and "our product was built around agents" are categorically different things,
and customers will realize that sooner or later.
And I say this as someone who should know: we, at Hex, had done a
really good job
incorporating agents into our product, but had to confront the fact that there was a point of diminishing returns, because we ourselves weren't actually agent-native – and took the plunge to
re-architect the product from the ground up with Hex 4.0
.
It may seem like the abuse of "agent native" is a harmless marketing fad – but I actually think it matters, in the sense that
customers should care about products that are truly built from first principles for agents
. These are products that are going to be more performant, efficient, interoperable – and ultimately better investments. And so I want to take a moment to talk about
what it means to be agent native, and how you can separate hype from reality.
Agents like code
Agents have been brutally RL'd on coding – and so have seen a
lot
of syntax, files, and command-line tools. Giving them these familiar patterns, you give them a head start, and they can use their intelligence more efficiently and productively.
By bolting an agent onto a pre-AI platform, however, you're forcing them to navigate a proprietary tangle of UI objects, esoteric data models, and out-of-distribution representations – making them learn a new world before they can do anything useful.
For example: in Hex's previous architecture, changing a SQL cell's data connection required a purpose-built tool to mutate a specific database field on our "cells" table, with instructions for the agent explaining the objects involved.
In 4.0, it edits a parameter in a SQL file. That's it!
The agent still needs to be given some guidance, but it's much more ergonomic.
In essence: we changed the representation, instead of creating a tool to explain the old one.
Agent native shouldn't mean native only to your agent
A helpful litmus test:
does your product work well with an agent you didn't build?
Your own agent can hide a lot of architectural awkwardness, because you control its instructions, context, and tools. You can teach it all the quirks!
Having your product be legible to an external agent, however, is a different and much harder test. It needs to find context, inspect work, change it, run it, and check the result. Can it do that – or only ask
your
agent to do something?
This is something we had to confront and think about at Hex as we built
our own
agent surfaces over the last two years. We did a really good job! We built some really great stuff into our agent to use our platform.
But in some senses that actually made it harder for Claude or Codex or Cursor to work with Hex... In the agent-native world, however, you think of those products as first-class consumers of your platform, not just your own agents.
Agents don't like to wait
More precisely: the people footing the bill don't like paying for agents to wait.
A couple of seconds between actions can feel okay to a human, but multiply that by dozens of iterations, across multiple branches, and it starts to feel terrible, and expensive!
Can an agent get the context it needs in one request, instead of twenty? Can operations run in parallel? Do results and errors give it enough information to keep going, or does it have to make a round trip every time?
These questions matter so much more when agents are the primary users.
The measure isn't only how quickly an API responds; it's how long – and how much money! – it takes to actually finish the work.
You can become agent-native!
Navigating this stuff is hard – especially for incumbents whose businesses were built around pre-agent platforms. And just saying "agent-native" a lot is
so much easier
than actually confronting what it'd take to make it real.
But confront it you must.
A big re-architecture is scary – but the slow slide into oblivion is far scarier.
Yet you may take heart: a re-platform doesn't mean discarding everything that made your platform valuable. Domain knowledge, governance, and collaboration can matter – and matter even more, perhaps, when agents are doing the work.
The calculus on what it takes to re-platform has shifted
enormously
and we're proof-positive that you can pull this off.
Hex 4.0 would have been an
insane
idea a year or two ago – but in 2026 we were able to do this in 5 months
, because our incredible, expert engineering team had LLM Iron Man suits helping them move super quickly.
You don't have to pretend you started with agents. But you do have to do the work to get there. And
fast.
Share:
twitter
linkedin
This is something we think a lot about at Hex, where we're creating a platform that makes it easy to build and share interactive data products which can help teams be more impactful.
If this is is interesting, click below to get started, or to check out opportunities to join our team.
✨
Get started for free
👩‍💻
Open roles
Made with
🍩
☕
🥟
🍺
🍰
🔮
🔒
🥖
🍷
🛌
💜
🥨
🛹
🍤
🧄
🍞
🥥
⛳
🤞
✨
🔊
🎧
🌊
🍀
🤠
🎷
on
🌎
.
Platform
AI and agents
Agentic notebooks
Conversational analytics
Context Studio
Data apps
Hex CLI
Business intelligence
Exploratory analysis
Embedded analytics
Integrations
Changelog
Resources
Pricing
Switching to Hex
Enterprise
Docs
Blog
Events
Templates
Compare
Trust Center
Status
Company
About
Careers
Customers
Solutions
Media kit
Newsroom
Connect
Request a demo
Technical support
Contact us
LinkedIn
X (Twitter)
YouTube
©
2026
Hex Technologies Inc.
Privacy policy
Terms & conditions
Modern slavery statement
You have opted out of data tracking
