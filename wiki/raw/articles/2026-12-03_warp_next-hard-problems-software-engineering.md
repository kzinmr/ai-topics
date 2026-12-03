---
title: "The next hard problems in software engineering"
source: "Warp Blog"
url: "https://www.warp.dev/blog/next-hard-problems-software-engineering"
scraped: "2026-12-03T06:00:10.145235+00:00"
lastmod: "2026-12-02T18:13:46.000Z"
type: "sitemap"
---

# The next hard problems in software engineering

**Source**: [https://www.warp.dev/blog/next-hard-problems-software-engineering](https://www.warp.dev/blog/next-hard-problems-software-engineering)

Company
The next hard problems in software engineering
Zach Lloyd
|
December 2, 2026
Warp, the company I founded and lead, is now six years into building for developers. During this time our mission - empowering developers to ship better software more quickly - has remained steadfast even as the world around us has changed. The shape of our product, however, has gone from a re-imagined terminal, to the first agentic development environment (ADE), to an
open infrastructure platform for building software factories
.
These were all adaptations brought on by what we’ve seen happen over the last six years. At each iteration, the company has been successful, but I’d be lying if I said it has not been a roller coaster.
What defines a useful developer platform will continue to change, and we need to keep looking ahead in order to deliver on our mission.
In this post I’ll explore the next set of unsolved problems and where I think development is going in 2027. It’s a crazy time to be a developer, but also an exciting one if your goal is to build the most useful software as quickly as possible.
TL;DR
These are the big problems developers will need to solve in 2027 to let AI coding agents do more of the work without compromising on quality:
Code review and verification:
Let agents merge low-risk changes on their own. Use videos and screenshots to show the work and agent-generated harnesses with formal verification to prove it.
Long horizon tasks:
Developers give agents whole projects, not small steps. Add checkpoints where a human signs off.
“Value” metrics:
Move beyond PRs shipped to measuring business impact of shipped software, and tune your software factory to maximize it.
Self-improvement:
Agent systems learn from their mistakes and get better on their own.
Security and safety:
Run agents in locked-down cloud sandboxes, and use agents to continuously check and improve security.
Team-centric:
Coding agents become shared team systems instead of each developer's personal setup.
Determinism vs. orchestration:
Teams set basic rules and checkpoints, then give agents room to figure out the rest.
Expanding into the product and business cycle:
Agents start to help decide what to build, not just building it.
Big picture: increasing automation and optimizing coding agent ROI
The ultimate goal for 2027 is moving to a world of more automation and higher throughput, while still building useful, high-quality software and not shipping slop. The paradigm for achieving this will be some combination of software factories and agent teams. Companies that do this best – that truly become AI-pilled and maximize coding agent ROI – will have a competitive advantage over everyone else.
Code review and verification
Arguably the biggest blocker to more automation and throughput right now is a lack of trust in the quality of agentic work. We are rightly concerned that without oversight agents produce sloppy code and buggy products, potentially introduce security and scalability issues, and so on. This results in a pileup of agent PRs blocked on human review. This bottleneck needs to be solved before we can automate more.
The two solutions I see coming in 2027 are
risk-graded agentic code review
and
better verification techniques
.
On the code review side, the key change for this year will be deploying agentic risk-assessment and allowing for different merge policies based on risk-scoring. For low risk changes, companies will relax their policies and allow agents to merge without human review. For medium risk, a single reviewer will be required, etc.
The key to the risk analysis is measuring success and failure (measurement will be a recurring theme in this post) and adjusting based on results. You want to eval your agent’s risk assessments, confirm they were right post-hoc, and adjust the risk-grader over time as models and context improve. Conversely, you want to make sure that sensitive areas of code continue to have human review, but that review is as streamlined as possible. Note that “risk” is very much business dependent, so there is no universal solution here; the best you can do is adopt a framework that easily allows for you to define your own business risk and improve the assessment over time.
I expect even more progress on the verification side. Agents will continue to write tests to prove their work, but increasingly they will provide other evidence like
computer-use driven videos and screenshots
for humans to check in lieu of code review.
This is possible today and if you haven’t set it up
, I recommend doing so now. At Warp, for instance, every user facing change now comes with an agent-generated video showing the feature in action.
In addition, teams should invest in new harnesses that do QA that would have been infeasible in the past, e.g. having agents write bespoke programs to stress test new features by running them through every possible type of input, or simulating different failure modes. The right mindset here is “what would I do to ensure quality if I had no limits on writing test harnesses? Or using smart agents to do QA?”
Long horizon tasks
The next area to figure out is how to have agents do long horizon tasks more effectively. I expect more harnesses to help break down complex projects into tractable subtasks that agents can tackle in parallel. Rather than steering agents to work “one bite at a time,” developers will increasingly guide them at the project level, and leave the decomposition of “bites” to an agent orchestrator.
Getting this right is a combination of DX improvements and factory engineering. On the DX side, developers will increasingly work in something that looks like a project management interface (it literally could be a task tracker, although I’m skeptical that’s exactly right). On the factory engineering side, there will need to be increased focus on providing the right context and in measuring the effectiveness of these long-horizon tasks. The more you let an agent work without oversight, the more costly it is when it builds the wrong thing, so you’ll want to carefully measure, eval and factory engineer how these long horizon tasks work.
Setting up the right
human gates and checkpoints
(whether through an inbox or other notification mechanism) is going to be a big part of the solution because agents need to loop you in when async work needs review.
Value metrics
As early as possible in 2027, every team should have a closed loop system in place where they have complete visibility into how their coding agents are performing and the ability to tune those agents and their underlying context based on data. The key primitives here are recording all agent conversations along with
defining your agent factory as code
so that you know the state of the factory at the time each conversation was run. If you don’t have this set up today,
you should set it up now
.
These metrics should cover all aspects of agentic development, from throughput to cost to defect rate and all the standard DORA metrics. I predict innovation on the “value” side of the ledger, trying to understand if the software that your factory is shipping is actually adding business value, and how much. This means going beyond “PRs shipped” as the success metric that agents hill-climb against, to agents being able to assess how much customer value a particular change added (or removed). This will require agents moving further outside of just building software to understand the entire product lifecycle (more on this below).
Moreover, the best teams will be data-driven when it comes to factory engineering, constantly
running benchmarks on the newest models
, harnesses and changing skills. Increasingly this benchmarking itself will be automated, which brings me to the next topic: self-improvement.
Self-improvement
By the end of 2027, software factories will be self-improving. They will be able to identify failure modes and change the way they work to avoid them going forward. For example, for every defect they push, they will automatically do a retro and identify areas to improve so as to not repeat that class of defect (e.g. was there some hole in their testing and verification that could have been improved for next time?) Whenever a new model or harness comes out they will automatically benchmark against it and change how they route requests to get the most bang for the buck.
To get to this, there are a few prerequisites. The first is defining your software factory as code. This allows for branching, testing, and using coding agents to change how your agents work. The second is what I mentioned above, recording all of your prior agent runs. The third is online evals and benchmarks; namely you need both the tools for measuring and improving.
Once you have these prerequisites in place, you can build
self-improvement loops
on top of them. Rather than having human engineers solely responsible for improving your factory, agents can share the responsibility, suggest changes to factory code, a/b test whether those changes are positive, and so on.
Security and safety
Making coding agents and agentic systems more secure is a huge problem to solve this year.
The first part of this solution is moving them off of laptops to
cloud sandboxes
where their environment can be more closely controlled. Again, you should start the work on this now if you haven’t already.
The second piece is actually making those sandboxes secure by limiting what an agent can do in them. Agents in sandboxes should not have access to long-lived secrets, should not be able to exfiltrate data to the open internet, they should be completely audited and have a series of human gates to escalate privileges. It should always be clear whether an agent is taking an action of its own volition, or if it's a human making a change (the “attribution” problem).
The second piece is less about sandboxing, and more about using agents for security response and hardening. Every company should set up agents that are doing constant security review of new code that is written. Agents should be scanning systems and doing blue teaming. They should be tracking CVEs and helping manage dependencies and the software supply chain. This security scanning should be part of your software factory and built directly into the process of automating development.
Team-centric
In 2027, coding agents will move from being individual tools in a developer’s personal cockpit to systems engineered by the team. The reason is that when everyone chooses their own setup, skills, etc. it becomes too hard to measure, improve, and secure agent use at scale. The eventual system will look more like infrastructure, one layer on top of CI/CD, running in the cloud, defined in code, with built-in measurement and self-improvement.
That necessarily means that engineers will not be rolling their own setups by the end of next year. This change has been a long time coming, but it will take some adjustment because developers are not used to working completely in public with a shared team system rather than local tools.
I expect growing pains here
, but ultimately I would be very surprised if coding agents were viewed as individual devtools rather than team-owned agentic systems by the end of 2027.
Determinism vs. orchestration
One of the trickier things to figure out with coding agent systems is how much to try for deterministic guardrails vs. allowing for pure agentic orchestration, especially on long, hard tasks. For example, say you want an agent to build a significant feature into a complex brownfield project. At one extreme this could be done in a totally ad hoc way, with a single “orchestrator” agent deciding for that particular feature how to decompose, build, ship it and then launch an agent swarm to do the work. On the other hand, you could try to put in place a very rigid waterfall model, where agents first plan, then humans review, then agents build, then humans and agents QA, and so on.
The downside of the totally orchestrated model is that agents are likely to invent different ways of doing it on different projects which becomes hard to track, measure, and iteratively improve.
The downside of the waterfall approach is that it gets in the way of the intelligence of the models by forcing them into a standard workflow that might be suboptimal for the project at hand.
I predict the outcome here will be something in-between full determinism and pure orchestration, where teams declare rough guardrails and human-in-the-loop points, but with the idea of allowing as much agentic intelligence as possible into the process. This mimics how the best human teams work: there’s a default process everyone roughly follows, but if there is good reason to deviate from it, that should override blindly following it.
Teams might achieve this by describing in skills and files how agentic work should flow, but I think there’s an advantage to a schema based approach,
which is the approach we’ve taken at Warp
. The schema should describe guardrails, gates, and the overall workflow in a way that makes it consistent and comprehensible, but doesn’t fully constrain it and get in the way of a model using its intelligence.
Expanding into the product and business cycle
Finally, coding agent automation in 2027 is going to expand beyond the software lifecycle into the full product and business lifecycle. That means agents not just building features, but suggesting, defining and
testing them based on customer signals
.
I believe this will happen gradually, through an expansion of the software loop to take in more signals (e.g. customer feedback, company business context, and so on).
How well this works depends heavily on whether we can get reliable value metrics beyond “PRs shipped” for agents to optimize against. In order for agents to autonomously do useful product and business work, they need a deeper understanding of the problems to be solved with the software they are building. They need to understand whether the code they have shipped actually solves them. They need some aspect of taste and more user empathy.
This is a tricky problem to solve. I think some of it will end up baked into models, but much of it needs to be solved by adding more business context to your factory, and then putting in place the right measurement and improvement loops to hill climb against your value metrics.
How fast will this all happen?
All of these problems will be solved in 2027. For all I know they could be solved in a matter of months, but some of the pieces here require culture and process changes that I suspect will take a bit longer. Regardless, one thing I am confident in is that by the end of next year software development will once again look radically different.
Start your software factory
Book a demo and we’ll walk you through the workflows that map to your stack.
Get Started
Related articles
Nov 19, 2026
|
Company
2
min
Introducing Warp Learn: Build your first software factory
2
min
Nov 4, 2026
|
Company
1
min
Updated GPG Signing key for Warp Linux Releases
1
min
Oct 3, 2026
|
Company
1
min
Build the factory. Let it run. Go kayaking.
1
min
Sep 28, 2026
|
Company
8
min
Adapting for a world of software factories
8
min
Jun 18, 2026
|
Company
7
min
We are now factory engineers, not product engineers
7
min
View all articles
