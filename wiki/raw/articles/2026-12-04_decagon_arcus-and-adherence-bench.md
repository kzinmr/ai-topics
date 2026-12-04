---
title: "Introducing Arcus, a new frontier model for customer conversations, and adherence-bench"
source: "Decagon Blog"
url: "https://decagon.ai/blog/arcus-and-adherence-bench"
scraped: "2026-12-04T06:00:41.254963+00:00"
lastmod: "2026-12-03T19:42:36.164Z"
type: "sitemap"
---

# Introducing Arcus, a new frontier model for customer conversations, and adherence-bench

**Source**: [https://decagon.ai/blog/arcus-and-adherence-bench](https://decagon.ai/blog/arcus-and-adherence-bench)

Introducing Voice 3, our most advanced voice agent yet.
Hear it for yourself.
Product
Product overview
Channels
Voice
Human-like conversation
Chat
Safe, on-brand replies
Emails
Contextual resolutions
Duet
AI partner to build self-improving agents
Build
AOPs
Workflows for AI agents
Integrations
Pre-built connectors
Missions
Long-horizon execution
Optimize
Experiments
Live A/B testing
Testing & QA
Simulations at scale
Scale
Insights & reporting
Voice of the customer
Watchtower
Always on QA
Suggestions
AI powered knowledge
Personal agents are here. Meet them on your terms.
Detection of personal agents and a dedicated channel to serve them, with permissions you control.
See what it can do
Industries
Financial services
Trust in every interaction
Travel & hospitality
Smoother trips and stays
Healthcare
Simpler access to care
Technology
Better experiences at scale
Retail
Personalized shopping journeys
Telecommunications
Effortless service and connection
Insurance
Claims without the complexity
Customers
Resources
Resource Hub
Blog
Product news and research
Decagon University
Platform courses and training
Videos
Conversations with AI leaders
Glossary
AI and CX terms
Guides
Insights and best practices
Explore launches at Dialogues
Voice 3, Modules, and Duet Apprentice.
Company
About
Our mission and team
Trust Center
Security and compliance
Careers
Open roles
Partnerships
Who we’re working with
LinkedIn
X
Sign in
Get a demo
Sign in
Get a demo
Product
Introducing Arcus, a new frontier model for customer conversations, and adherence-bench
Posted on
December 3, 2026
Decagon Labs
Article
Table of contents
Introduction
What is an Agent Engineer?
Subscribe to our Newsletter
Get monthly updates with our latest articles, podcasts, videos, and more.
Must be a valid company email (i.e. example@companydomain.com)
Submit
Done!
Oops! Something went wrong while submitting the form.
Today, we're introducing Arcus, a new orchestration model from
Decagon Labs
that executes business procedures as reliably as GPT-6.2 Sol and Claude Opus 5.5 at high effort, and responds 2-3x faster. On adherence-bench, the open benchmark we're releasing alongside it, Arcus passes 76% of tasks, ahead of Sol (74%) and Opus (69%), with a median response time of 1.5 seconds.
The full results are published on
adherencebench.com.
This combination of reliability and speed is essential for customer-facing AI. Businesses in industries like financial services and healthcare are trusting AI agents with longer, higher-stakes workflows. Frontier models are remarkably capable, but an agent in a live conversation has to follow the business’s procedures exactly and respond quickly enough to keep the conversation moving. Skipping a single step can lead to a compliance violation. On the phone, even a few seconds of silence can prompt a customer to hang up or ask for a human.
We built Arcus to meet both demands. It powers the
Agent Operating Procedures
(AOPs) that Decagon agents follow across chat, email, voice, and every other channel. With Arcus, models we train ourselves continue to handle the vast majority of our agents’ model traffic.
“Enterprise clients Tremendous works with have their own rules for how their recipients are supported, and those rules have to be followed exactly. With AOPs, we spell out what the agent can do, like verifying the owner of a reward before resending it or only cancelling payouts that have the client’s prior authorization, and it follows those rules across chat, email and voice. That’s why we trust Decagon to be the first point of contact for our recipients.”
- Emily Russell, Director of Support at Tremendous
‍
Why following a procedure is harder than it looks
Written down, a procedure reads like a checklist: verify the customer, confirm they're eligible, make the change. In reality, agents tend to fail in several ways:
Missing steps.
A task can look complete even when the agent skips a required step. Before removing someone else’s device from a shared family account, for example, the agent needs to verify that the customer is the account manager and get their confirmation.
Misreading intent.
Customers may make several requests at once, give incorrect information, or push back on an answer. When they correct a detail or change their mind, the agent needs to understand what changed and which parts of the original request still stand.
Overstepping.
Customer-facing agents usually work without a person reviewing each step, so they need to stay within the limits the business sets. They can’t take unauthorized actions, reveal internal procedures or IDs, make false claims, or promise something the business can’t deliver.
adherence-bench: an open standard for following procedures
Most benchmarks for customer-facing agents grade only the final outcome of a conversation. An agent could earn full credit for refunding exactly the right amount, even if it overlooked a separate policy requiring the customer’s approval first. In production, businesses need to know whether a model can find and follow all the procedures that apply. They also need to know how quickly it responds and what it costs to run.
We created adherence-bench to fill that gap. It runs 100 tasks across five simulated businesses and grades every step against each business's procedures. The agent has to find the procedures that apply on its own, and the leaderboard reports response time and cost next to pass rate. Opus 5.5 grades every model, including Arcus.
For research labs, it's a public way to show how a model performs on one of the largest use cases of AI agents, and how much it improves when trained for that work. The tasks and evaluation code are open on
GitHub
, so any lab can run its models on adherence-bench. Email your results to
research@decagon.ai
, and we'll add them to the leaderboard.
How we built Arcus
Arcus reads a business's AOPs, the plain-language instructions teams write for their agent, and decides what the agent does next. Decagon Labs post-trained it using reinforcement learning in simulated businesses built from the failure patterns we see in production. Each training conversation was graded the way adherence-bench grades: on the entire procedure, not just the end result.
adherence-bench was held out from training entirely, so every task Arcus is scored on is one it has never seen. Over the course of training, Arcus’s score on adherence-bench doubled.
On adherence-bench, Arcus has an estimated median response time of 1.5 seconds. We use OpenRouter’s latency benchmarks to calculate that estimate for every model. In production, we serve Arcus ourselves, using custom-trained speculative decoding models to bring its response time under a second.
Because we also train Arcus ourselves, we can address new failure patterns as we see them. When agents make a new kind of mistake in production, we can train Arcus to avoid it and measure the impact on adherence-bench.
To learn more, read the technical blog
here
.
Reliability you can validate
Arcus is the latest model from
Decagon Labs
and our most central yet. As the default orchestration model, it decides what every Decagon agent does next. It joins
Chord
, which shapes how an agent speaks, and
Alto
, which manages the flow of a conversation. We post-train each model for its role in customer conversations because we’ve found that models trained for a specific job outperform general-purpose models adapted to it.
Frontier models will keep getting more capable. But a business deciding whether to trust an agent with its customers needs a different number: how often the agent does exactly what it was told. adherence-bench measures that for any model, and we'll keep adding new tasks, industries, and models to the leaderboard.
Learn more about adherence-bench
here
, or
get a demo
to see Arcus on your own procedures.
Acknowledgements
We partnered with several teams and providers to bring this work to release. Arcus training used Modal for compute and Miles and SGLang for training tooling. adherence-bench leveraged Harbor for agent evaluation tooling. Snorkel advised us on the customer simulator. We’re grateful for their collaboration.
Written by Shae Selix, Regina Cai, Cyrus Asgari, Gaurav Kumar, Rohan Sanjay, Rui Sun and Tianyi Yao
“With Decagon Voice, we’re able to combine high performance and seamless brand customization with cross-channel memory, ensuring every interaction is connected and true to Chime’s member-first values.”
Janelle Sallenave
Chief Operating Officer
Start improving your workflow with Decagon
With Decagon, CX teams don’t have to guess whether a change will improve CSAT or deflection. They can move quickly, measure what matters, and act on what works.
Get a demo
Your browser does not support the video tag.
Join us
There are very few places where you can prototype with frontier LLMs, ship to production in days, and watch users engage with the systems you built—all while owning the entire stack, from intent parsing and tool usage to API integration and observability. This role at Decagon is one of those places.
From my own experience working across both agent development and broader engineering initiatives at Decagon, I’ve seen firsthand how uniquely impactful this work can be. Whether I’m building intelligent workflows for customers or designing infrastructure that supports our agent platform, it’s rare to find an environment where the work transitions from concept to production within days, actively powering user experiences and transforming how businesses operate.
If you’re looking for a role where you can:
Build at the frontier of LLMs, automation, and user interaction
Deploy AI agents that solve high-value business use cases across industries including retail, travel and hospitality, fintech, edtech, and more
Work directly with customers on high-impact use cases
Ship fast, iterate constantly, and own your work from idea to production
Join a fast-moving, collaborative team solving real-world challenges with AI
We’d love to hear from you!
Explore careers
Related posts
Product
Introducing Missions: Own end-to-end outcomes
Posted on
November 12, 2026
Product
Introducing Alto: the voice model driving a 5+ point lift in resolution
Posted on
November 11, 2026
Product
How we taught our agents to recognize other agents
Posted on
November 10, 2026
Explore more topics
AI agent building
Test & experimentation
Analytics & Voice of Customer
Voice & omnichannel support
Guardrails, security, & governance
Use cases & experiences
Workplace
The AI concierge for every customer.
Get a demo
Footer
Product
Overview
AOPs
Chat
Email
Voice
Integrations
Experiments
Insights & Reporting
Testing & QA
Watchtower
Suggestions
Trust Center
Industries
Retail
Travel & Hospitality
Technology
Financial Services
Healthcare
Telecommunications
Insurance
Resources
Customers
Resources Hub
Glossary
Company
About
Careers
Partnerships
Privacy Policy
Security
Contact Sales
Contact Support
©
0000
Decagon. All rights reserved.
