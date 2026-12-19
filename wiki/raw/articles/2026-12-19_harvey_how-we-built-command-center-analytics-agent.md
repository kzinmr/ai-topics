---
title: "How We Built Command Center’s Analytics Agent"
source: "Harvey Blog"
url: "https://www.harvey.ai/blog/how-we-built-command-center-analytics-agent"
scraped: "2026-12-19T06:00:49.460844+00:00"
lastmod: "2026-12-18T17:00:00.000Z"
type: "sitemap"
---

# How We Built Command Center’s Analytics Agent

**Source**: [https://www.harvey.ai/blog/how-we-built-command-center-analytics-agent](https://www.harvey.ai/blog/how-we-built-command-center-analytics-agent)

:Harvey:
Products
Platform
Overview
→
One platform for all legal AI work
Agents
→
AI agents designed for legal work
Vault
→
Store and analyze legal documents
Knowledge
→
Legal, regulatory, and tax research
Spaces
→
Secure, shared legal workspaces
Command Center
→
Analytics to lead AI transformation
Memory
→
AI that remembers your preferences
Review Tables
→
Connected, cited tables your team builds on
Legal Work Orchestration
→
Orchestrate legal work with agents
Apps
Contract Intelligence
→
AI contract review and negotiation
Horizon Scanning
→
Track and act on regulatory changes
Intake
→
Capture and resolve legal requests
Facts & Chronologies
New
→
Connect facts, strengthen your case
Connect
Connector Library
New
→
Connect your tools to Harvey via MCP
Ecosystem
→
Use Harvey wherever you work
Solutions
Overview
For In-House Teams
→
For Law Firms
→
For Mid-Size Firms
→
Industries
Healthcare & Life Sciences
→
Energy & Utilities
→
Technology
→
Media, Entertainment & Telecom
→
Public Sector
→
Aviation and Aerospace
→
Financial Services
→
Practice Area & Teams
Litigation
→
Transactional
→
Innovation
→
Compliance
→
Featured
A New Era of Collaboration for Legal and Professional Services
→
Law firms and professional service networks have been using Harvey to build new service models and add value collaboratively.
Customers
Security
Resources
Blog
→
Product updates, insights, and behind-the-scenes from the Harvey team
Resources Hub
→
The latest videos, webinars, guides, and reports from Harvey
Research
→
Research on the frontier of legal AI
FORUM
→
Harvey’s signature event
Press Kit
→
Official logos and brand guidelines
Support Hub
→
Product documentation and trainings
Services
→
Harvey’s experts, working alongside your team
Featured
Four Legal AI Workflows to Help Mid-Sized Firms Take on More
→
Explore four practical legal AI workflows that help mid-sized law firms expand capacity, improve matter economics, and take on more complex work.
Company
About
→
Who we are and what we're building.
Careers
→
Join our team and help Harvey shape the future of professional services.
Newsroom
→
Press releases and partnership announcements.
Featured
Harvey Raises $550M at a $15.5B Valuation to Help Legal Teams Own Their Intelligence
→
Login
Request a Demo
Products
Platform
Overview
One platform for all legal AI work
Agents
AI agents designed for legal work
Vault
Store and analyze legal documents
Knowledge
Legal, regulatory, and tax research
Spaces
Secure, shared legal workspaces
Command Center
Analytics to lead AI transformation
Memory
AI that remembers your preferences
Review Tables
Connected, cited tables your team builds on
Legal Work Orchestration
Orchestrate legal work with agents
Apps
Contract Intelligence
AI contract review and negotiation
Horizon Scanning
Track and act on regulatory changes
Intake
Capture and resolve legal requests
Facts & Chronologies
New
Connect facts, strengthen your case
Connect
Connector Library
New
Connect your tools to Harvey via MCP
Ecosystem
Use Harvey wherever you work
Solutions
Overview
For In-House Teams
For Law Firms
For Mid-Size Firms
Industries
Healthcare & Life Sciences
Energy & Utilities
Technology
Media, Entertainment & Telecom
Public Sector
Aviation and Aerospace
Financial Services
Practice Area & Teams
Litigation
Transactional
Innovation
Compliance
Featured
A New Era of Collaboration for Legal and Professional Services
Law firms and professional service networks have been using Harvey to build new service models and add value collaboratively.
Customers
Security
Resources
Blog
Product updates, insights, and behind-the-scenes from the Harvey team
Resources Hub
The latest videos, webinars, guides, and reports from Harvey
Research
Research on the frontier of legal AI
FORUM
Harvey’s signature event
Press Kit
Official logos and brand guidelines
Support Hub
Product documentation and trainings
Services
Harvey’s experts, working alongside your team
Featured
Four Legal AI Workflows to Help Mid-Sized Firms Take on More
Explore four practical legal AI workflows that help mid-sized law firms expand capacity, improve matter economics, and take on more complex work.
Company
About
Who we are and what we're building.
Careers
Join our team and help Harvey shape the future of professional services.
Newsroom
Press releases and partnership announcements.
Featured
Harvey Raises $550M at a $15.5B Valuation to Help Legal Teams Own Their Intelligence
Request a Demo
Login
US
EU
AU
Technical
How We Built Command Center’s Analytics Agent
Harvey’s engineers explain how they built the Analytics Agent in Command Center to analyze workspace usage, find patterns in what teams ask, and create reports admins can share with leadership.
by
Kael Greco
and
Xiangzhou Xia
•
Dec 18, 2026
Understanding how an organization uses Harvey used to take a lot of manual work. Admins exported usage data, analyzed it in Excel, and translated the results into reports for leadership. We could see the demand in our own data: about a third of users who viewed the Analytics page in a 30-day period exported data.
Command Center
is our solution. It combines dashboards on usage, recommended actions for capabilities a workspace hasn’t yet enabled, and the Command Center Analytics Agent, which can take a question beyond a chart and turn the result into a report for leadership.
The Analytics Agent was the hardest part to build. Admins needed to ask questions beyond the dashboards, including ones we couldn’t predict in advance. To support that, we had to decide how the agent would access data, run analysis, and keep each workspace’s data isolated.
In the rest of this post, we’ll walk through the design decisions behind the agent, the challenges we encountered, and what we’ve learned since launch.
What the Analytics Agent Had to Get Right
When we set out to design the Command Center Analytics Agent, we knew four things:
We wanted to support open-ended questions
We wanted every workspace's data isolated and scoped to what the admin was allowed to see
We wanted the data to be fresh without putting load on the production database
We didn't want another data store to stand up and maintain
Open-ended
meant running real queries and producing real files; we had an idea of what admins would ask, but couldn’t guess everything.
Isolation
meant the agent could only touch the workspaces an admin was already allowed to see. We're dealing with highly sensitive material, so protected access was non-negotiable.
Fresh
meant useful for week-over-week comparison: a few hours old was fine, days old wasn't.
Keeping load off production
also meant a model-written query could never touch it, however the model was prompted. And we didn't want to stand up or harden a new internal data store for one feature. We wanted to keep things simple.
We built the agent around three components: a sandbox where the agent runs code, a pipeline that prepares each workspace's usage data for it, and a search index over workspace history. Permissions apply to all three and are checked every time a tool runs.
Running the Analysis
The Analytics Agent needs to write and run real code. It has to query, look at the result, and try again, and a constrained query tool limits what can be expressed at each step. But model-written code is only acceptable in an isolated environment, so we decided to give the agent a sandbox.
Inside it, the agent runs DuckDB over data we prepared ahead of time, mounted read-only. That gives it room for free-form exploration, and it can turn what it finds into a spreadsheet, chart, or deck. The sandbox has no network access. Query execution is capped on memory, and when a query hits the cap, the agent gets an error it can use to narrow the query and retry. Admin-only tools are mounted on this agent alone, behind the Command Center permission, so the general Harvey Agent never sees them. Every one of those tools re-checks the caller's permissions when it runs, not only when it's mounted.
The sandbox analyzes the files it receives and can't talk to anything else. So the question becomes how we prepare those files.
Preparing Usage Data for Analysis
Every few hours, we export each workspace's usage events from our data warehouse, joined with user profile data (title, practice area), into a Parquet file in blob storage that holds only that workspace's rows. Isolation comes from the file layout. The agent never sees a file it shouldn't, so there's no workspace filter for the model to forget. Doing the work ahead of time also keeps analytics load off production. When an admin asks a question, the agent picks the months it needs and hands those files to the sandbox.
Adding columns doesn't require rebuilding older files. The current month is written with the latest schema, older months keep theirs, and DuckDB stitches them together at read time, filling any missing columns with nulls.
The Command Center agent fetches the relevant monthly Parquet files and queries them with DuckDB in a sandbox.
We looked at other ways to give the agent data. A constrained query tool over Postgres was fresh and safe, but it couldn't express percentiles, window functions, or CTEs, and it would have put analytics load on the production database. Querying Snowflake directly had the richness, but isolating tenants in a shared warehouse meant real security work, and we had concurrency concerns when released at scale. ClickHouse and Azure Synapse each meant a new engine to run, and since we needed the sandbox anyway to produce files, a separate query engine added a hop without removing one. Parquet and DuckDB gave us the richness and the isolation without a new database to operate.
Finding Patterns in What Users Ask Harvey
Usage data can show how much people use Harvey, but not what kinds of work they use it for. To explore requests by topic, we would have had to define categories in advance — a challenge when people describe similar tasks in different ways. So we built semantic search over workspace history, with embeddings indexed in Turbopuffer, and the agent retrieves by meaning. A search for contract review, for example, surfaces "Redline this MSA against our standard terms" and "Compare the termination provisions in these agreements," even though neither says "contract review." The agent reads those results, summarizes the recurring tasks, and points admins to workflows other teams could use.
In this first version, we index only the prompts, not the responses. Responses are five to 10 times larger and add little about intent, so leaving them out cut storage and embedding cost by about an order of magnitude. Every workspace gets its own namespace, so one workspace's search can never return another's history. And permissions are checked at read time again here: every hit is re-checked against the caller's history permission and ethical-wall clearance, and retention and deletion rules apply before anything is returned.
Discovery is not measurement. Search results are ranked by relevance. They show how teams approach contract review, not what share of usage it is. That question needs a defined population and systematic sampling, and the agent has tools for that path too.
Challenges Along the Way
Memory
was the first challenge. As questions got more complex, queries started running out of memory. We had started with a 1 GB limit and quickly saw through monitoring that it wasn't enough. Fixing it meant giving the Analytics Agent its own pool of larger sandboxes. Each has 8 GB of memory, eight times where we started and about double a standard sandbox, so its heavier queries don't compete with ordinary assistant runs.
Then we faced a
latency
challenge. When we first rolled out, admins waited minutes for a substantial answer. Our first version was two agents: one held the conversation and handed the analysis to a second agent in the sandbox, which wrote the SQL, inspected the results, produced files, and handed everything back. Every hop was model calls, and more model calls meant more waiting.
Harvey's new sandbox runtime
let a single agent do all of that in one loop with no handoff. We also let the agent batch independent queries into one call instead of a round trip per query. With cold-start work on top of this,
median response time went from five minutes to one minute
, and the 90th percentile from 13 minutes to five.
This speed raised the next question: Did the answer quality stay just as good? We watched the signals that tell us whether an answer was useful: how often admins export the result, how often they follow up with a negative sentiment, and whether they come back. All three held up or improved after the switch. Exports stayed steady, negative follow-ups stayed below what we see in Harvey generally, and more admins returned and asked more questions. We added online query classification to tell us where to improve next.
Early Results Since Launch
Command Center went to early access in July and GA in August, with the dashboards, recommended actions, and Analytics Agent shipping together. Since then:
The share of weekly active admins who visit Command Center rose from 38% before launch to 42%.
When an admin asks the Analytics Agent for something that produces an artifact, they export it about 63% of the time, indicating that admins got value from those threads. Most of the time, the output leaves the conversation and goes somewhere else, like an email to practice group leaders or a slide in a board deck.
Admin-related support tickets fell 44% after launch.
Expanding What the Analytics Agent Can Do
We're using query classification and answer evaluations to find where the Analytics Agent needs better tools or more data. On the data side, it can now read users, roles, permissions, and connectors alongside usage, with groups and enabled features next.
We're also building a shared semantic layer so the dashboards and the Analytics Agent use the same metric definitions. Without it, differences in date ranges, filters, and counting rules can produce slightly different answers to the same question.
Admins have also been asking for the same report on a schedule: a monthly usage deck for regional leads, a weekly summary before a team meeting. We're building scheduled runs of the Analytics Agent now, set to release in the new year.
Beyond answering questions, we're exploring how the agent could act on its findings, such as enabling a relevant capability. With permission checks and confirmation before any change, it could help admins move from understanding their usage data to responding to what they learn.
–
Thanks to Hannah Koopman, Chloe Li, Daniel Chau, Mohammad Chavoshian, and JY Wang, who built Command Center with us.
Request a Demo
Thank you!
We'll be in touch shortly.
Next Up
Introducing Legal Agent Benchmark 2.0
How We Built Excel Understanding for Harvey's Agents
Fine-Tuning Retrieval Models for Legal Research
Unlock Professional Class AI for Your Organization
Request a Demo
Copyright © 2026 Harvey AI Corporation. All rights reserved.
Products
Overview
→
Agents
→
Vault
→
Review Tables
→
Knowledge
→
Spaces
→
Command Center
→
Contract Intelligence
→
Horizon Scanning
→
Ecosystem
→
Intake
→
Partnerships
→
Memory
→
Legal Work Orchestration
→
Facts & Chronologies
→
Solutions
Innovation
→
Transactional
→
Litigation
→
In-House
→
Law Firms
→
Mid-Sized Firms
→
Healthcare & Life Sciences
→
Energy & Utilities
→
Technology
→
Media, Entertainment & Telecom
→
Aviation and Aerospace
→
Financial Services
→
Compliance
→
Company
Customers
→
Security
→
About
→
Careers
→
Newsroom
→
Law Schools
→
Resources
Blog
→
Resources Hub
→
FORUM
→
Harvey Academy
→
Help Center
→
Legal
→
Privacy Policy
→
Press Kit
→
Your Privacy Choices
→
Follow
X
→
LinkedIn
→
YouTube
→
Instagram
→
Copyright © 2026 Harvey AI Corporation. All rights reserved.
