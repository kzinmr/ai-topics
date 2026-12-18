---
title: "Naughty, Nice, and Next: 2026 recap and 2027 predictions"
source: "Pinecone Blog"
url: "https://www.pinecone.io/blog/naughty-nice-next-2026/"
scraped: "2026-12-18T06:00:05.555334+00:00"
lastmod: "2026-12-17T18:00:00Z"
type: "sitemap"
---

# Naughty, Nice, and Next: 2026 recap and 2027 predictions

**Source**: [https://www.pinecone.io/blog/naughty-nice-next-2026/](https://www.pinecone.io/blog/naughty-nice-next-2026/)

←
Blog
Naughty, Nice, and Next: 2026 recap and 2027 predictions
Ash Ashutosh
,
Joerg Schad
,
Jeff Zhu
Dec 17, 2026
Company
Share:
Jump to section:
Nice: what worked in 2026
Naughty: what went wrong in 2026
Next: predictions for 2027
Your knowledge decides which AI projects return value
Share:
Subscribe to Pinecone
Get the latest updates via email when they're published:
Get Updates
New models arrived every few weeks in 2026, each one more capable than the last. Context windows grew, prices fell, and agents moved from demos into production. Many AI projects still stalled after the pilot, and the tools that made developers faster made attackers faster too.
To close the year, we sorted 2026 into what worked, what went wrong, and what comes next. One theme ran through all three lists. Every company can buy the same models, so a company's own knowledge sets its AI apart.
Watch "
Youtube Video Player
" on YouTube
Watch
Naughty, Nice, and Next: 2026 recap and 2027 predictions
Nice: what worked in 2026
Context windows grew, and curation still matters
The bet a year ago was that context windows would get so large that teams could point a model at their data and be done. Windows did get much larger. Teams still have to choose what goes into them, for two reasons.
The first is precise, reproducible output. An overloaded context window leads to context rot, where answer quality drops as the window fills. The second is cost. Frontier models suit frontier tasks, but they are often too expensive for routine knowledge work, so teams now route different tasks to different models.
Context stuffing works in a demo because the demo corpus is small. We watched it fall apart as teams moved to production workloads measured on ROI. In a large corpus, most of the material is noise, and the job is finding the good material inside it.
Context engineering
is the discipline of making that choice.
Knowledge is the durable differentiator
If every company adopts the same frontier model, what is left that belongs to one company? Everyone can buy the same model, the same agent harness (the code that runs the model's loop and tools), and the same compute. A company owns how it runs its business, its own perspective, and its relationships with its customers. We call that knowledge.
Agents reached production, and coding agents led
Starting in late 2025, we saw a sharp rise in agents calling our APIs. That pushed our engineering team to design for agents as API consumers: clear error codes, sound security, and fewer turns for each task. Agents tolerate less inconsistency than human developers, and one mismatch in an API can send an agent down the wrong path. We wrote up what we learned in
Designing Agent-Friendly APIs
.
Models made a big leap this year, and the systems around them are catching up. Both have to be ready before agents run in production, so we put agents halfway on the nice list and halfway on next year's.
Coding is where agents clearly left the sandbox. In November 2025, Anthropic
released Opus 4.5 alongside updates to Claude Code
. At Pinecone, agents now drive coding and many everyday knowledge-work tasks outside engineering. They gave us a faster release pace in 2026 than in 2025, once we worked out how to use them without putting production reliability at risk.
Chatbots spread further across companies than coding agents
Chatbots were the year's other clear success. They put information within reach of people whose only option used to be ten blue links. Coding agents mostly reach developers, while chatbots now run across whole companies, and even we were surprised by how far they had spread.
Naughty: what went wrong in 2026
AI made attacks cheap and widely available
AI-powered cyberattacks top the naughty list. Attackers even redirect tokens meant for coding to attacks.
The classes of attack are largely the same as before, and far more people can now launch them. Attacks that once took an advanced team now take one person with a model. Those attacks hit software built before coding agents were any good at secure design, and early coding agents left large security holes of their own. We hope 2027 is the year defenders, also using agents for secure development, catch up with attackers.
One more risk for 2027 is breakthroughs in cryptanalysis. Much of today's security rests on assumptions that certain problems stay hard to solve, and the industry is moving to post-quantum cryptography. A breakthrough there would defeat protections that systems already rely on, even without new classes of attack.
LLMjacking turns stolen tokens into more attacks
Attackers also changed targets. In LLMjacking, they steal model access and spend the stolen tokens on more attacks, so the problem compounds like a snowball.
The answer is to design security in from the start. Most of the fixes are established practice, such as OAuth tokens in place of API keys. Product teams have long deferred security until an idea proved itself. Now security and the product have to ship side by side, because attackers have better tools than ever and an insecure launch loses trust fast.
Secure scaffolding gives coding agents a standard to follow
How does a team keep security first when product calls on a Saturday asking for something by Sunday? Our answer has two parts.
First, standard systems. We keep a starter project for new agent-built work that includes our security best practices. New projects can start from it, and the platform can enforce it. Second, that standard is knowledge we give the coding agent: this is how we do security, so don't invent a new token mechanism.
Starting every project from the standard makes agent-built code more secure and cheaper, because the coding agent doesn't evaluate every option on its own.
Many AI projects still fail to return value
The arc is familiar: a company launches an AI initiative, and four months later the project hallucinates, produces junk, and returns no ROI.
Models keep improving, and benchmark scores with them. Given the right information and the right task, they do remarkable work. Projects fail because organizations have no structured way to give a model the right slices of their knowledge. That knowledge doesn't fit in one context window, even a million-token one, because it spans too many sources, decisions, and levels of detail. Many projects ask the model to figure it out alone, when they need governed, structured context delivered at the right time for the right task.
Delivering the right context is hard because organizations change constantly. They record new decisions, update sources, and shift relationships with customers. With that much churn, models struggle to tell what is current and correct.
Cheap building produced AI slop and new security holes
Not long ago, the wish was for a tool that turned a PPTX into an EXE, because building was the hard part. Building is now cheap. Models produce whole websites and campaigns, and the output looks polished, but much of it is poor content.
The moment looks like the websites of 1998 and 1999. Everyone became a website developer, and the industry spent 2000 to 2003 fixing SQL injection holes. AI slop widens the security surface the same way, and its volume makes the slop harder to clean up.
The SaaS apocalypse and total cost of outcome
February brought the "SaaS apocalypse," when investors decided agents would take the whole SaaS market. We disagree. Good SaaS includes secure design, operations, uptime, and response to issues and feature requests, along with the code. Agents can't yet produce enterprise features such as federated identity securely on demand, and someone still has to operate the platform. Agents cut the cost of building a lot. They cut the cost of operating much less.
The user is becoming the agent, though, and work is getting more personal. SaaS built for everyone makes customers pay for features they never use. As AI moves into production, buyers ask what an outcome costs them.
Production workloads show why. They read and write at the same time, and they need stable latency and scaling that takes little effort. A latency spike pulls site reliability engineers in to scale and manage the system, and that adds labor cost on top of infrastructure cost. All of it counts toward total cost of ownership (TCO). For 2027, we'd like teams to read TCO differently: as total cost of outcome.
Next: predictions for 2027
Agents need more than one knowledge representation
Agents are taking on more varied tasks, and no single format will serve them all. Vector search and full-text search are effective and general. A recorded decision works better as something easy to parse, like the markdown memory file a coding agent keeps locally. In 2027, we expect agents to need different representations: raw files, search indexes, memory structures, and derived artifacts such as ontologies and graphs. Memory is one of those representations, covering recency and a record of activity.
The consumers of that knowledge keep changing: mostly people in early 2025, agents by late 2025, and swarms of agents by late 2026, with line-of-business users still in the mix. Agents will need a knowledge platform that holds these representations and gives different agents access to different ones.
Pinecone Nexus
, our knowledge engine for agents, compiles data into typed, grounded artifacts and serves cited answers.
Knowledge lives everywhere
AI now runs in cars, on laptops, on factory floors, and inside databases, and knowledge lives in all of those places. Some is generated locally, from how one person works. Some sits at the organizational level, as a shared understanding of the business. Our job in 2027 is to be wherever that knowledge is.
Knowledge spread across devices and teams needs formats that interoperate. One example is the Open Knowledge Format that Google proposed, and Pinecone Nexus
imports and exports knowledge in Open Knowledge Format
. Episodic memory is another open question: how should a company manage the knowledge of an agent that starts as an intern and stays for a 40-year career?
People will control their own knowledge
We expect teams to pick different models for different tasks, for efficiency, to the point that the choice of model stops mattering to the user. We also expect personal systems for knowledge. Someone could mark some of their knowledge as their employer's and some as another company's, then choose what to share with a colleague, with other people, and with agents.
Agent swarms will take on knowledge work
Software factories run by agent swarms already exist for coding. In 2027, swarms will do classic knowledge work as well, in legal, HR, and product teams. Whatever the industry ends up calling this work, the knowledge those swarms receive, and how it is shared and coordinated, will decide how well they work.
Your knowledge decides which AI projects return value
Models got smarter and cheaper for everyone in 2026, and projects still stalled without the right knowledge behind them. As agents move from individual coding tasks to company-wide knowledge work, every team has access to the same frontier models. In 2027, returns will go to organizations that turn their own knowledge into governed representations agents can read, keep it current as the business changes, and measure AI by total cost of outcome.
Share:
Was this article helpful?
Yes
No
Recommended for you
Further Reading
