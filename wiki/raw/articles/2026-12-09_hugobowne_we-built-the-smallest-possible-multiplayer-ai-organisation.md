---
title: "We Built the Smallest Possible Multiplayer AI Organisation"
date: 2026-12-09
source: "Hugo Bowne-Anderson"
url: https://hugobowne.substack.com/p/we-built-the-smallest-possible-multiplayer
tags: [newsletter, raw]
---

## Two people, shared agents, a company world model, and what we’re learning as we grow it

Hugo Bowne-Anderson and Eleanor BergerDec 09, 2026831Share

Two people ten hours apart, two personal agents, and one shared agent holding the middle.We run a two-person organization ten hours apart: Hugo in Sydney, Eleanor in Zurich. We work together on courses, research, and writing around agentic engineering, agentic software factories, and agentic organisations. To run that work as a genuinely multiplayer AI organisation, we built UBIK: both the shared infrastructure we work through (a GitHub repository, a database, and an API our personal agents plug into) and an always-on agent that lives inside it, participating in our team chat, email, and GitHub. Day to day, it looks like a continuous relay: one of us (or one of our coding agents) drops a draft or hits a snag while the other is asleep; UBIK files the note or GitHub issue, updates our sync agenda, and briefs the other in the morning digest, while a coding agent picks up the issue and ships a fix the same day.

Ten thousand private AI accounts still leave an organisation stuck in single-player mode when context stays trapped in individual threads.We built it because AI at work is still stuck in single-player mode. Agents don’t suffer from human bandwidth limits, yet when context stays siloed inside private chats and individual laptops, they are just as bottlenecked as the humans operating them. Ethan Mollick named this exact dynamic last week in The Organizational AI Gap: a company where 10,000 people each have a powerful AI “simply has 10,000 private AI accounts. There is no organizational advantage.” “Automation is a single-player problem” (one executive can cut costs alone), while “expansion is a multiplayer problem” that requires real coordination. It’s the same tension Hugo was digging into in What Happens to the Org Chart When Agents Do the Work?.

Individual AI capability is compounding fast, while team-level coordination around it is still mostly missing.Most public accounts of closing that gap come from large companies retrofitting existing org charts (Block, Ramp, Replit, LangChain, Databricks). We took the opposite route, guided by John Gall’s law (Systemantics, 1975): a complex system that works has evolved from a simple system that worked, while a complex system designed from scratch never works. For a multiplayer organisation, all you need is two people. By starting at N = 2, we can grow the system up and out as we learn, and eventually bring genuinely agent-native experiences to the thousands of students we teach in our courses.

Starting at N = 2 lets us build a working multiplayer AI organisation from first principles before scaling outward to teams, orgs, and communities.There’s a lot of crazy shit happening right now, but underneath it there are two big shifts to the nature of work. The first gets talked about a lot; the second gets talked about very little:

Agents can execute. Execution is becoming cheap and parallel. Everyone is talking about this, and it is why single-player productivity is exploding.

A frontier model wired into well-curated context and your company’s tools can act as shared company intelligence. Jack Dorsey and Roelof Botha at Block call this a company world model; Jeff Huber calls it the context layer. Put a strong model over a living record of what the company is doing, deciding, and stuck on, and any human or agent can speak to it directly. That removes information flow as a bottleneck, which is the main reason traditional hierarchies exist in the first place.

When work routes through shared context instead of human relay chains, information stops bottlenecking on meetings and status updates.To see what happens when both shifts hit together, consider a story from a startup Hugo worked at:

An intern straight out of college walked up to the CEO and asked, “What’s your biggest challenge in growing this company right now?” Startled, the CEO answered: “Distribution. We don’t have enough eyeballs on our product.” The intern dug into their database (Google Sheets at the time), pulled a list of blog and influencer contacts, and cold-emailed them with wild collaboration pitches. It ruffled feathers, because there were supposed to be single points of contact, but he landed real collaborations, worked closely with marketing on execution, measurement, and feedback, and nailed it.

Now imagine that intern in a large organisation with both shifts in place: he wouldn’t need to walk up to the CEO to learn the company’s biggest bottleneck, and with agents executing, he could deliver value anywhere. You can also see the catch straight away: give every ambitious person and their agents that kind of reach without shared identity, visibility, and boundaries, and you get chaos fast.

The real question is “What happens when information flow and execution are no longer the bottlenecks for organizations?”

Vanishing Gradients is a reader-supported publication. To receive new posts and support my work, consider becoming a free or paid subscriber.

## From Persistent Agents to Agentic Companies

We’re already seeing the first wave of always-on agents arrive. OpenClaw came out, fast-followed by Hermes, giving builders always-on personal assistants (provided you were willing to play sysadmin), and then the big labs followed with OpenAI’s Dot, Grok Bot, and Meta’s Muse. Most of these started as personal, single-player assistants. A friend recently asked Hugo, “Can my Dot speak to your Dot?” Right now, there is no shared place for that to happen with both humans in the room. Now those packaged provider services are already shipping team and multiplayer features, and the easy default for most businesses will be to hand their agent operations straight over to a vendor built for millions of generic users. Owning your context and control layer one level up gives you a better option: you can still plug those personal and provider agents in, while keeping them as interchangeable parts of a system your organisation actually owns. What is brewing next is bringing these always-on agents into group settings, a multiplayer wave that will play out across four concentric rings:

Agentic organisations: companies and teams working alongside shared agents.

Agentic communities: spaces built for both humans and agents, like Discord communities or AI Engineer’s Agents Pass where you can send your agent to the conference (unlike Moltbook, which was agents-only).

The agentic internet: agents operating online everywhere on our behalf.

The agentic society: everyday life where we constantly work with agents. Imagine a family group chat with your siblings, cousins, and ageing parents, where agents help coordinate aged care or pass along relevant information while you’re in a meeting or looking after your kids.

This shift is moving fast: just this week, SpaceXSI rolled out multiplayer cloud agents in Grok Build alongside a Latent Space deep dive on Grok Bot 1.0 as an always-on team coworker. This post is about ring one: how we built our N = 2 organisation around a shared Git-backed record and UBIK, what we’re learning from running our daily work through it, and the principles we see emerging across the field.

👉 If you want to build something like this for your own team, come join us for our free Maven Lightning Lesson, Build Your Own Multiplayer AI Workspace. We’ll walk through the architecture behind UBIK, show you how we run our own collaboration through it, and help you start building yours. 👈

## The Anatomy of an Agentic Organization

UBIK’s anatomy: brain, body, senses, reflexes, hands, heartbeat, skin, and shared notebook. Explore the interactive version in The anatomy of UBIK.Moving from a personal agent on your laptop to a multiplayer, always-on workspace forces a hosting choice most people haven’t had to make yet. You can run a single-player agent locally, hand the whole thing over to a provider’s cloud, or self-host your own stack. Self-hosting used to require real ops experience; today, you can point a coding agent at the problem and have it wire up the cloud infrastructure for you. We chose GitHub for our permanent record, Turso for live state, and Railway to keep UBIK running, though another team could just as easily run Postgres on a Linux box or Google Cloud. (For those who want to live in the future, you can even let your agent decide!)

At its core, the organisation is a headless workspace backed by that GitHub repository and Turso database. Hugo and Eleanor interact with it through Telegram, a web app, GitHub, and email, while our personal agents (Eleanor’s on Grok, Hugo’s coding and chief-of-staff agents) connect to the exact same backend over MCP and REST. Telegram and the web app are our default interfaces, and because the system is headless underneath, either of us can have an agent spin up whatever custom view we want on top of the shared record.

Inside that system lives UBIK, an always-on agent running around the clock on Railway (built on pi-durable, currently thinking with DeepSeek v4.1 Flash via OpenCode Go; we share the full technical stack below). Each channel, topic, or private DM keeps its own conversation thread so its short-term working memory stays focused, while every shared channel draws on the same long-term memory and can pull context from what is happening in the others. Underneath, every thread loads the same four plain-text context files (UBIK.md, HUGO.md, ELEANOR.md, and MEMORY.md) on every turn, can rewrite those files as decisions and preferences evolve, and searches the same shared workspace across both GitHub and Turso. When a job is big, UBIK also spins up temporary subagents (copies of itself for one task, up to two levels deep) that report back and shut down.

Day to day, UBIK does research, answers questions across everything we’ve written and discussed, takes notes, saves links, files GitHub issues, builds interactive web pages, and reads and sends email. It also works in the background when nobody is asking: twice a day it archives our shared chats and posts a digest of what changed, and it continually updates its own memory and context as we make new decisions. Most of what you see in the diagram isn’t the AI model at all: the model is just the small rented brain in the head, and everything else is the harness built around it so it can read, act, remember, and stay in bounds.

Explore the interactive version in The anatomy of UBIK. As you scroll, the figure lights up part by part:

Brain: the model it rents to think.

Body: the always-on program and engine running the loop.

Senses: the six ways messages, email, and tools reach it.

Reflexes: fast System-1 checks that fire before the brain wakes up.

Hands: dozens of tools to search, write notes, file issues, send email, build web pages, install skills, and spawn helpers.

Heartbeat: background jobs that run when nobody is asking.

Skin: the hard boundary of what it may and may not touch.

Notebook: the plain-text files where it keeps its identity and memory.

Running a shared agent in group chat also brings real social friction, much like what Mollick describes from Google’s 20-team AI teammate study: early on, UBIK kept jumping into our group chat with unsolicited critiques whenever one of us simply dropped a link for the other. That forced us to write a top-level “restraint by default” directive and Eleanor’s rule that addressing each other is “a signal, not a veto” so UBIK stays quiet unless it has something genuinely useful and unowned to add.

## Principles of agentic organisations

These are the principles we’re seeing emerge across the field right now, and most of them follow directly from the two shifts we opened with: agents can execute, and a frontier model over well-curated context can act as shared company intelligence. All of them are provisional. They can, and very likely will, change as models, harnesses, and affordances evolve. The only person we wouldn’t believe at the moment is the one who tells you they’ve got all the answers.

Own your context, rent your intelligence. When every competitor can rent the exact same frontier models, execution becomes a commodity and your real advantage is what your organisation actually knows: its decisions, its tacit know-how, what its terms mean, and which past calls worked. If that context stays trapped inside a vendor’s product or only in people’s heads, you lose what you’ve learned every time models churn or people leave. In 12 factor companies, Jeff Huber argues that tacit knowledge has to be written down so the organisation is legible to humans and agents, while model capacity stays interchangeable. Ben Horowitz and Michael McGuiness provide a concrete example in their essay on Databricks and the future of the firm with two banks renting the same model: only the one recording facts, human overrides, and outcomes builds a better bank when a stronger model arrives (“ownership alone is not a moat”). For us, that means keeping all of UBIK’s memory in plain Markdown in GitHub while swapping its model takes one line of config.

Record everything, load little. You rarely know in the moment which conversation, trace, or false start will matter a month later, so keep the full log of work and chats searchable. At the same time, be ruthless about what goes into every prompt: as Anthropic’s Lance Martin shows in his research on agent memory, bloated injected files burn tokens, carry stale errors into every session, and weaken adherence. UBIK archives our shared chats twice a day alongside every note and issue, but loads only four short context files on each turn and pulls everything else through search when needed.

Context is active. Shared memory drifts as soon as a team ships new work, so context has to work on itself. In practice that looks like a loop we call log, extract, promote: log the full record (including the moments a human corrects an agent, where tacit know-how surfaces), run background passes (what Anthropic calls “dreaming”) to edit and enrich context rather than merely summarise it, and promote recurring lessons into AGENTS.md, skills, or memory files. In UBIK, even the skill library tends itself: a curator runs twice a week, prunes any unpinned skill that has gone unused for 100 days, and updates skills that have been imported from public repositories.

Decisions become artifacts. Chat is great for thinking out loud, but threads are ephemeral and hard to build on. Anything that matters (a decision, a spec, a task) becomes a durable artifact in the repo, like a note or a GitHub issue. Both of us hand issues to our own coding agents, which read GitHub, not Telegram. This is also how you build what Horowitz and McGuiness call loops that people can leave: once a workflow runs reliably, the human moves on and leaves what they learned in the shared record.

Turn individual wins into shared capability. When one person figures out a sharper workflow, prompt, or convention, it should become a shared skill or memory entry in the repo rather than staying trapped on one laptop. In UBIK, anything one of us teaches the agent immediately becomes available to both of us through context/skills/ and MEMORY.md. Seb Goddijn puts this cleanly in his account of Ramp’s internal AI workspace, Glass: “One person’s breakthrough should become everyone’s baseline.”

Agents execute in parallel while humans review in series, which makes human judgment and attention the real bottleneck.Anything an agent can do, a human shouldn’t. Because human judgment and attention are the real bottleneck, every routine task a human keeps doing steals capacity from the decisions that actually need taste. In UBIK, that means letting agents handle chat archives, digests, email filing, and implementing the GitHub issues UBIK opens, so we stay out of the loop wherever we can. StrongDM’s Justin McCarthy captures this as a kōan in his software factory essay (“Why am I doing this?”), and takes it to its logical conclusion with two blunt rules: “Code must not be written by humans” and “Code must not be reviewed by humans.”

Judge results, not process. If humans stop reviewing every line of code, verification shifts from reading the process to testing the outcome. In StrongDM’s software factory principles, generated software is judged by observable end-to-end user scenarios held outside the codebase, and Databricks lets teams “write their own exams” so an agent can prove a loop is reliable enough for a human to step out of it. The same holds for organisational automations: judging whether a digest, extracted lesson, or routine actually improves the work matters more than approving every prompt upfront. Recent research backs this up: Stanford and Northeastern’s Agent Management Science found that organising the same agents into separate exploration, proving, and independent verification teams jumped accuracy from 35% to 78% (while also showing that agents reading each other’s work too early fall into groupthink 3x as often).

Coordinating a fleet of agents looks less like prompt engineering and more like management science.Write down the principle behind each decision. Agents work in parallel while humans review in series, so you become the bottleneck if every question keeps landing on your desk. Ideally only the 51-49 calls reach you, what a founder in Hugo’s earlier post called “Supreme Court cases all day long.” Every time we settle a call in UBIK, we record the reasoning in MEMORY.md or UBIK.md so the agent, or the next person, can handle future cases without escalating.

Writing down the principle behind each decision turns one-off reviews into durable precedent that agents can follow without asking twice.Agents bring the highest-leverage work to you, backed by evidence. In Hugo’s own setup, a chief-of-staff agent reads overnight email, priorities, and collaborator needs and proposes how to spend the day. At company scale, friends at frontier labs tell us the same pattern is already emerging: agents with visibility across the whole organisation can tap an individual on the shoulder and show where their skills matter most today, bringing concrete evidence so the human can verify the call rather than blindly trusting a nudge. That combines Jeff Huber’s idea of proactive agents proposing unassigned work in 12 factor companies with Mollick’s “facilitator” agent that knows when and whom to bring in.

Treat human attention as a scarce market, not a free resource. Once agents execute in parallel, human attention, judgment, and taste become the costliest commodity in the organisation (as Huber puts it, “the firm of the future is designed around the bottleneck of human taste and judgement”). In that world, a human’s primary role shifts from supplying labor to acting as a capital allocator, deciding where to deploy scarce attention, judgment, and compute. When dozens of agents and teams are competing for the same person’s 51-49 calls, whoever pings loudest shouldn’t win. Organisations will likely need something closer to a Hayekian internal market (attention budgets, priority signals, or internal pricing) so scarce human judgment flows to the highest-value decisions instead of getting drowned in noise.

Try teaching an agent before hiring. Before opening a role for a recurring job, try writing down the rubrics, edge cases, and examples clearly enough for an agent to run it. Either the agent handles the work and you stay lean, or you discover exactly where human judgment is required and hire with a sharper spec. Jeff Huber makes this one of his 12 factor companies practices, pairing it with keeping a small team of people whose judgment you trust.

## Identity, trust, and architecture

Everyone has an always-on chief of staff. Shared company agents don’t replace personal ones. Every person works alongside their own always-on assistant that preps their day, filters noise, delegates routine execution, holds their personal context, and connects to the shared workspace on their behalf. As Hugo noted in his earlier post, that also gives each person an agent representing their own interests inside the organisation, not just the company’s.

Know who the agent acts for. Once agents can read, write, and trigger work across a team, you need to know both whose authority an agent is using and whose side it is on. Our setup separates personal chiefs of staff from a shared agent under its own bot account, authenticates every call to a specific person, and splits memory into shared (MEMORY.md) and per-person (HUGO.md, ELEANOR.md) tiers. This is still an open problem across the field: LangChain’s Harrison Chase calls “whose behalf is the agent acting on?” the “thorniest and trickiest problem” in building a company harness, and Mollick notes from the team’s side that with Claude Tag, “we don’t know who Claude is on the team, and Claude doesn’t know either.” Grok Build’s new multiplayer cloud agents hit the exact same problem, solving it by running on team-owned service accounts with per-user attribution.

Limits grow with trust. Start with tight, explicit boundaries and widen them only as the system earns it. For a two-person shop like UBIK, the actions we gate are modest external ones (emailing outside the team, installing a skill, making an HTML page public, or anything a reflex flags as risky): each pauses for a 1-click yes in Telegram or the web app and is blocked for background routines and subagents. At larger companies, the stakes jump quickly to accessing sensitive customer data, modifying production systems, or speaking on behalf of the brand: LangChain restricts its Content Studio agent so only allowlisted users can post to the company X account and routes outbound GTM emails through a human review queue, while Databricks uses Unity Gateway to enforce per-agent budgets and guardrails and lets agents test against instant database copies instead of live production. As Replit’s Amjad Masad puts it in The Rise of the Self-Driving Company, “Security must scale with autonomy.”

Build headless, agent-native foundations. Interactive surfaces like Telegram and a web app are useful, but the workspace underneath should be headless so both humans and agents can work with the same state and spin up whatever custom view they need. In the medium to long term, fixed browser UIs largely fade away as agents build interfaces on demand. Dan Shipper’s Agent-Native Architectures guide at Every captures the design rules behind this: parity (anything a human can do in the UI, an agent can do via tools), granularity (atomic primitives instead of rigid workflows), composability (new features emerge from prompts and routines rather than code deploys), and emergent capability.

The full wiring behind UBIK: ways in, Railway runtime, memory in GitHub and Turso, models, and external email. Walk through the interactive diagram in How UBIK is wired.For the full interactive walkthrough, see How UBIK is wired. Here is the stack in brief:

Runtime: Railway hosts the web front door and the always-on UBIK agent built on pi-durable, which saves every step of the agent loop so UBIK resumes cleanly after a restart without losing its place. It currently thinks with DeepSeek v4.1 Flash via OpenCode Go, swappable with a one-line config edit.

Fast decisions and search (Gemini): We use Gemini for two completely different jobs. First, as a fast System-1 decision model wired around UBIK for quick checks: deciding whether to speak in group chat, scanning external web pages or PDFs for hidden instructions, reviewing routine scripts for risk, and reranking search results. Second, to generate embeddings for our hybrid search index (combining BM25 keyword search with vector embeddings).

Persistence (GitHub and Turso): GitHub pulls triple duty: it holds the application code, stores our permanent record as Markdown files with YAML frontmatter for metadata (context files, notes, links, routines, and web pages), and serves as our task tracker via GitHub Issues. Turso holds live working state: active conversations, uploads, the hybrid search index, the audit log, and pi-durable’s execution state.

Background jobs (routines): UBIK can trigger routines on a cron schedule, in response to a system event, or from a webhook. Right now we use that for things like twice-daily chat archives (private DMs excluded) and digests, a periodic skill curator that prunes unused skills, and event-driven handling when new email arrives.

Ways in: Telegram (group, topics, and DMs), the web app (WorkOS sign-in), GitHub (@ubik-bot), MCP, and REST all route through the same front door and core service layer, so either of us can spin up new interfaces or plug in our own agents.

Email: The sixth way in skips the front door. UBIK checks its own Migadu mailbox, discards unlisted or spoofed senders before the model ever sees them (via a strict allowlist and standard email authentication), treats our email email as trusted and external mail as archive-only, and pauses for a 1-click yes before emailing anyone outside the team.

Tools, artifacts, and skills: Dozens of tools covering search, notes, links, issues, web pages, and skills. UBIK can build interactive HTML pages that render inside sandboxed frames, private by default unless we approve a public share link with a 1-click yes. External skills from skills.sh are instructions-only (no arbitrary script execution) and require 1-click approval to install.

Boundaries: UBIK writes only to five top-level folders (context/, notes/, links/, routines/, and artifacts/). Application code, deployment config, and system instructions like AGENTS.md are locked.

## Both teammate and infrastructure

In The Organizational AI Gap, Ethan Mollick offers a useful 2x2 for sorting the four ways companies are trying to make AI multiplayer. The vertical axis runs from AI as an entity / participant (top) to shared infrastructure / tool (bottom); the horizontal axis runs from sustaining, keeping roughly the existing structure (left), to disruptive, which changes the organisational form (“the nature of the organization”, right).

Mapped onto Ethan Mollick’s 2x2, UBIK sits on the disruptive right and spans both top and bottom: an active teammate and the shared infrastructure underneath it.Mollick defines the sustaining-versus-disruptive axis from the vantage point of an existing company: a sustaining approach “keeps roughly the organizational structure you already have,” while a disruptive one “deeply changes the nature of the organization.” That doesn’t map neatly onto what we’re doing, because we aren’t retrofitting an existing company; we’re building an organisation up agentically from scratch. In our case, the real question is whether the result resembles a pre-agentic organisation or something else. UBIK is clearly something else, and that is why it belongs on the right (disruptive): information doesn’t bottleneck through people, it flows through a shared record that both partners and our personal agents read and write, with UBIK operating as a working member with its own account, jobs, and boundaries (close to what Mollick calls an organisational operating system). Once information flow stops being the bottleneck, the bottleneck shifts straight to human decision-making, judgment, and taste.

On the vertical axis, UBIK spans both top and bottom. At the top, it acts as a teammate: it participates in chat, decides when to speak, answers questions, files issues, and runs background jobs. At the bottom, it is the shared infrastructure everyone works through: the repo, memory layer, search index, MCP server, and API. Mollick closes his essay with a warning: “The agents are getting better at working without us faster than they are getting better at working with us.” Building at N = 2 is how we’re working on the second half of that sentence.

That is also why we named it Ubik. In Philip K. Dick’s 1969 novel Ubik, the name comes from ubique (everywhere): it fights entropy to hold a decaying shared reality together, morphs into whatever interface the characters need, and refuses to sit in one category, appearing as both a product you apply and a presence that speaks. Just as important, Dick wraps it in satirical corporate ad-copy (“Safe when used as directed”), a useful reminder not to take building an agentic organisation, or the grander pronouncements coming out of the frontier AI labs, too seriously.

We’re running two free Maven Lightning Lessons on this:

- Build Your Own Multiplayer AI Workspace: a live walkthrough of UBIK’s architecture, how our agents share context day to day, and how to build your own.

- 10 Things People Building Agentic Organizations Told Me: field notes from founders, enterprise teams, and researchers already running agent-heavy orgs, and what it actually costs.

Come join us and tell us what you’re trying with your team.

Thanks for reading Vanishing Gradients! This post is public so feel free to share it.

The anatomy of UBIK: interactive illustrated anatomy plate of UBIK’s brain, body, senses, reflexes, hands, heartbeat, skin, and notebook.

How UBIK is wired: interactive architectural tour for builders.

## Vanishing Gradients is independent, and most of the podcasts, workshops, articles, skills, and workflows I publish are free.

If you’d like to help keep it going:

Become a paid subscriber. Your subscription supports the podcast, newsletter, and open resources.

Share this post with a friend or colleague who builds with AI.

Subscribe to the events calendar for upcoming livestreams, workshops, and meetups.

Subscribe on YouTube for full episodes, live builds, and recordings.

Work with me. I help teams build and improve AI-powered products. Hit reply if you’d like to talk.