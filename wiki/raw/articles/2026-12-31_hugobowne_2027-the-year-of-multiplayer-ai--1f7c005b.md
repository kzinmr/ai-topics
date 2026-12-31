---
title: "2027: The Year of Multiplayer AI (and Three Other Bets)"
url: "https://hugobowne.substack.com/p/2027-the-year-of-multiplayer-ai-and"
date: 2026-12-31
author: "Hugo Bowne-Anderson"
publication: "Vanishing Gradients"
fetched_at: "2026-12-31T10:20:00+00:00"
source: "hugobowne.substack.com"
tags: [newsletter, raw]
---

# 2027: The Year of Multiplayer AI (and Three Other Bets)

Source: https://hugobowne.substack.com/p/2027-the-year-of-multiplayer-ai-and

### Why personal agents aren’t enough, building things for agents, agentic UX beyond chat, AI hitting the natural sciences, and a warning on cybersecurity.

Hugo Bowne-AndersonDec 31, 202664Share2026 was the year of personal agents. 2027 is the year we figure out what happens when we put them all together, and I think that will change how we build companies, what we build software for, how we interact with computers, and even how we produce scientific knowledge.

I’ve never published a predictions post in AI, machine learning, or data science before, but over the past few years, and working with agents over the past year in particular, I’ve been deep enough in this space that there are a few things I think people need to know.

Tim O’Reilly and Mike Loukides put it well: “At O’Reilly, we don’t believe in predicting the future.” Instead, they think of trends as “vectors with both a magnitude and a direction”, and watch the patterns across them over time. When you spend your days in this space, it’s getting pretty clear where a few of those vectors are going to intersect.

I also like thinking of a prediction as a forcing function, something to galvanise people and point to what is worth thinking about and building. Here are the four things I think will matter most in 2027: multiplayer AI, building things for agents, agentic UX, and AI hitting the natural sciences, plus a short bonus warning on cybersecurity.

Multiplayer AI means people and their agents working in the same place, so that what one of them learns, everyone can use. Nearly all of 2026 was single-player, from coding agents and tools like Harvey at work to personal agents like OpenClaw, Claude Duet, OpenAI Dot, Muse, and Grok Bot outside it. Even inside a company, if fifty of your colleagues use agents, you mostly have fifty separate conversations where none of the agents know the others exist. Ethan Mollick describes a company where 10,000 people each have a powerful AI as one that “simply has 10,000 private AI accounts”.

Siloed human-agent pairs inside an organisation: everyone has a powerful agent, none of them share context. (Visualising Ethan Mollick’s “The Organizational AI Gap”.)That is why many enterprises are spending money and still struggling to see the value. They keep buying AI for one person to use by themselves and expecting results across the whole company, even though most of what a company cares about happens between people: someone can write a report in ten minutes instead of a day, and then it waits a week for three other people to get to it. New technology only pays off when you rebuild around it, just as factories got very little from electric motors until they redesigned the floor around them or, as Marc Andreessen points out, PCs and spreadsheets stayed solo tools until email connected everyone. Agents haven’t had their email yet, and in 2027 companies will start building the habitat where they live together.

As AI capability rises, the bottleneck shifts from individual output to coordination between people and agents.Agent-native companies are already working this way. When someone at Ramp works out a better way to do something, it goes into a library of more than 350 skills that everyone’s agent can use, and at LangChain a whole team can use an agent in Slack that one of them made. At Anthropic itself, by October more than 99% of messages in public channels were to or from an agent, and 88% were agent-to-agent. The labs just made it easy for everyone else too: you can now tag ChatGPT in Slack and Microsoft Teams, and Claude Tag for Slack opened to every Team and Enterprise plan on 8 December, turning something teams had to build themselves a year ago into a setting an admin can switch on.

What makes this really matter is the second shift happening underneath it. Everyone talks about agents doing tasks for us, which any company can rent the same models for, while almost nobody talks about encoding the organisation itself as intelligence you can chat with, query, and learn from. Block calls this a company world model, and Matt Rocklin (creator of Dask) already has a version of it at Coiled: he put accounting, engineering, customers, legal, and insurance into one directory, and his agents spotted customers with contracts who were using Coiled heavily and not being billed. As he told me, “The agents actually understand the full company way that historically no individual has.”

Answering “what did we decide?” through an org chart versus through shared company context.Inspired by that, I put my entire business into a single monorepo, and my agents started reasoning over it in ways I hadn’t expected: after a call with a prospect, they go through everything I’ve done before to help me work out the real problem and a proposal that delivers the most value with the least overhead. Then Eleanor Berger and I started working on courses and research together in GitHub. Our agents were both coming in and doing work, but they weren’t doing it together, because we didn’t have an agent we shared. So we built UBIK, which we now use to run our business and which 27 people and 23 agents shared at a workshop in Sydney earlier this month. A lot of teams are at the stage we were at right before UBIK: they share a repo and have good agents, but the agents aren’t working together yet.

Left: UBIK’s shared workspace with humans and agents working in the same channels. Right: message activity across 27 people and 23 agents during our Sydney workshop.In the medium to long term, I think agent-native organisations will raze most others to the ground. Their coordination overhead collapses, every discovery raises the floor for everyone else’s agents, and always-on agents can continuously hill climb on the company’s own workflows, testing improvements and keeping what works. Unless you have another moat, like a monopoly or a lock on distribution, that compounding speed and organisational intelligence has to be your moat, since anyone can rent the same models. Starting in 2027, I expect multiplayer AI-native organisations to crop up across industries, even in law, accounting, consulting, architecture, and recruiting. What a law firm sells is what its people know, mostly stuck in partners’ heads and old files, and billing by the hour punishes getting faster; a ten-person firm with a shared agent and fixed prices has neither problem, and Bloomberg Law reported in July that AI-native firms are already luring frustrated lawyers away from Big Law.

The people who will build these organisations are mid-career folks hungry for the next stage of their career. Senior partners have little incentive to tear up a business whose payoff lands after they retire, and people just starting out have the tech literacy but not yet the reputation or judgment. Mid-career people and junior partners have enough of both, plus twenty years to enjoy the payoff (the average founder of the fastest-growing 1 in 1,000 US startups was 45), and for a lot of them this could be what David Brooks calls the second mountain.

👉 If you want to build one of these organisations, you probably have the domain knowledge and reputation, and the system is the half Eleanor and I can help with: we’re running a four-hour workshop on January 21 where you’ll build a multiplayer AI organisation with other people and their agents (US$450 before January 1, US$150 off list price). And if you want to work with me directly on building multiplayer AI into your organisation, get in touch: I have a few consulting slots open for the first half of 2027.👈

Share what works: set up a “How I AI” channel in Slack or Discord and collect reusable skills in one shared place.

Try a shared agent in one channel: switch on Claude Tag or @ChatGPT for one real job (memory matters most: if it forgets everything, it can’t become an organisation you can talk to).

Get knowledge out of people’s heads: connect your email, calendar, docs, and calls to your agent, or have it interview the person everyone goes to and save the write-up where the team and their agents can read it.

## 2. We’ll build things for agents, so they can build for us

I asked my agent, Grokbot, to book me buses from Seville to Faro, and it booked them and paid with my card because it has a vault built for agents where you can save your cards and passwords. I also had an agent close three online accounts for me, and there it had to use what was built for people: it opened Chrome, went to each company’s support chat, and typed messages back and forth with their support bot until the account was closed. It’s wonderful that this works, but my agent and the support bot are both software, talking to each other through a chat window made for humans.

Everything should be headless: anything a human can do online, an agent should be able to do without clicking around a website designed for people (for a bus company, that could be as simple as a database agents can read and book from). Agents are already very good at using tools made for humans. In 2027, we’re going to see what happens when many more tools are built for agents, and when agents start being trained on tools built for them, which I think will be a huge phase transition.

If you already use agents, you are already building for them: writing AGENTS.md files, skills, global rules, MCP servers, organisational knowledge, and memory systems (Lance Martin’s recent Anthropic post, The components of agent memory, showed memory lifting Claude Opus 5.5 from 0.655 to 0.838 on a database test). We are also starting to ship agent versions of things originally made for people: AI Engineer Sydney had an AgentPass so you could send your agent to a conference, my last post with Eleanor (Attention Surfaces, Not Decision Inboxes) shipped with a prompt for your agent, and I’m experimenting with podcasts that come with skills so your agent can build what we talked about. Next comes giving agents things of their own, from an email address (UBIK already has one), a phone number, and a card with a spending limit, through to passports, reputations, and insurance.

Once agents are online trading and sharing information with other people’s agents, the internet needs a security layer built for them. A vault helps you trust your own agent with your card, but it doesn’t help you decide whether to trust somebody else’s agent, which requires identity (whose agent is this?), authentication (can it prove it?), and authorisation (what is it allowed to do?). We already ran into the first one inside UBIK, where an agent left a comment under my name and had to type “This is Claude Duet writing this” to tell everyone it wasn’t me. Right now, checking a stranger’s agent takes a smart model and lots of tokens, so it is expensive, and whoever makes it cheap could be the next Jeff Bezos, taking a cut of everything that goes through.

Any bank or password manager that refuses to give agents access will eventually lose to the ones that do. Password managers don’t have long, because switching is easy, and they are already moving: Bitwarden released a tool for agents in March, 1Password announced 1Password for Agents in October, and Stripe launched a protocol in March that lets agents pay for things themselves, like Browserbase sessions. Banks are slower because hardly anyone switches, and they are split: in the US, First Internet Bank lets customers connect Claude or ChatGPT read-only, Schwab blocks rogue logins while piloting an official way in for Claude users, and JPMorgan is keeping outside agents out, while in Australia customers of Up didn’t wait and used their personal API keys to connect their accounts to Claude themselves.

The reason to build all of this for agents is so they can build for you. When Opus 5.6 came out, I used it to build 37 apps and games in one night and put them on an island I could fly around. Eleanor and I love Google Docs, but our agents couldn’t leave and resolve comments the way we needed, so in about an hour they built us a headless version inside UBIK with just the five features we actually use. Guests on Show Us Your Agent Skills are doing the same thing, from Wes McKinney’s RoboRev code reviewer to Randy Olson’s self-grading chart skill and Tim Hopper’s magazine skill for his kids: instead of buying software, you’ll have an agent spin up whatever you want, the way you want it, when you want it. It’s already happening lower down the stack too: teams are building disposable, branched Postgres instances and trace databases specifically for agents, and Jeff Huber expects databases themselves to be agent-built and agent-optimised. As Matt Slotnick put it, the shift isn’t just that someone can recreate existing software, it’s that agents are becoming the primary doers of work, so whole stacks are being rebuilt around them.

A headless Google Docs alternative we built inside UBIK so agents can read, edit, and leave comments natively (here, Claude Duet commenting under my name).Sandboxes and what comes nextAgents also need sandboxes, places where they can be chaotic without breaking anything that matters, whether they are running code, rehearsing a booking or payment, or testing another agent before trusting it. Justin McCarthy’s team at StrongDM built an extreme version with their Digital Twin Universe, working copies of Okta, Jira, Slack, Google Docs, Drive, and Sheets that let agents test thousands of times an hour without touching real services, and I want to see whole companies running simulated playgrounds like this. They also need separate places to check each other’s work: Bryan Bischof tests his charting tool BBPlot by handing fresh agents a chart to recreate using only the public examples, with no access to the source code, because as he put it on Show Us Your Agent Skills, “As a human, I don’t actually know what agents want.”

That is really what Eleanor and I have been doing with UBIK, too: we aren’t just building an agentic organisation, we’re building a workspace for agents as well as humans, where agents are first-class citizens. I’ve been mapping out what we need to build for agents: both the equivalents of what we’ve built for humans over the past few hundred years and entirely new things that only make sense for agents. I plan to write a lot more about it soon. So far it spans more than a hundred ideas across tools and infrastructure, identity and trust, money and commerce, education, media, labour markets, professional services, maintenance, and memory. If you’re looking for something to build in 2027, there is money lying on the floor right now.

A clip from an interactive guide I’ve been building for myself on what we need to build for agents.

For your own agent: write an AGENTS.md file and have the agent update it as it works, give it skills with a review step at the end, and set up scheduled jobs so it can work without you asking. (If you want to practise this live, Eleanor and I are running a free 90-minute workshop, Context Engineering in 2027, on January 27.)

For other people’s agents: include a build-something prompt in your blog posts or podcasts, and give your site a version agents can read (on Cloudflare’s paid plans you can turn on Markdown for agents in the dashboard).

If you’re looking for something to build: independent checking services, passports for agents, agent repair and diagnostics, model/harness migration, and analytics showing how agents discover and evaluate products.

Agentic UX is going to fundamentally change human-computer interaction, and we are only at the very start of it. Most of what we do with AI still happens in chat, text in and text out, while we point and click on laptops and tap phones with our thumbs. In 2027, a lot more of us will talk to our agents and get visuals back, and our agents will build more and more of the screens we look at. On how we interact with computers, the progression looks like this:

Text in, text out: typing into chat, reading walls of Markdown, and pointing and clicking with a mouse.

Voice in, visuals out (VIVO): talking to your agent while it puts editable HTML, diagrams, or live notebooks in front of you.

Beyond point-and-click: controllers, webcam hand-tracking, touch and pen, rings, wrist bands, and pointing directly inside the canvas.

Mixed reality: headsets where you move screens with your hands and share a room with human and agent colleagues.

How agentic UX moves beyond text-in, text-out: from voice and visuals to agent-built interfaces and shared spatial environments.Voice is already taking off: it is how I do most of my own work with agents, OpenAI says 250 million people a week now use voice or dictation in ChatGPT (up from 150 million in July), and in a US survey by Menlo Ventures, 19% of AI users said voice is their main interface, with another 27% moving between voice and typing.

From a chat sidebar next to your work to an agentic heads-up display. From Geoffrey Litt, Enough AI Copilots! We Need AI HUDs.For a lot of work, the most ergonomic way to work with agents is voice in, visuals out (VIVO): I talk, they put text and images on an HTML canvas, and I edit what I see while they work on the code behind it. Andrej Karpathy points out that around a third of our brains are devoted to vision, making it our “10-lane superhighway” for taking information in, and he expects agents to move from raw text to Markdown to HTML and eventually to interactive videos and simulations. It is funny that we have rediscovered HTML right as everyone is getting token burnout from reading walls of Markdown, which is why Thariq Shihipar from the Claude Code team wrote The Unreasonable Effectiveness of HTML. You can also work directly on the canvas with your agent: Isaac Flath built Raw2Draft so he can highlight a passage in generated HTML and say out loud what is wrong with it (”a point and talk interface”), and Vincent Warmerdam uses marimo notebooks where he and his agent share live variables, sliders, and drawings.

Voice takes care of getting words in, but it still doesn’t replace pointing, and we are starting to see real alternatives to the mouse. People are experimenting with game controllers (which I use now, after a Stream Deck), gesture rings like the KiWear Ring (Oura bought a gesture-recognition startup in March), Meta’s Neural Band reading wrist signals, Sophia Yang’s finger-read tracking your hand through a webcam, Vincent’s Sketcher whiteboard for Claude Code, and marimo lens where you mark a chart and say “make this bar orange”.

Voice and pointing in, editable HTML and live visuals out. (From Attention Surfaces, Not Decision Inboxes.)All of this points toward what Tony Stark has in Avengers: Endgame, and you can already feel early glimpses of it (today Simon Willison described using OpenAI’s Skydive to voice-control Bambu Studio and 3D-print an object as “the most Tony Stark Jarvis experience I’ve ever had”). Further out, it converges with mixed reality, where you put on a headset, talk to your agents, move screens with your hands, and share a room with both human and agent colleagues (I’ve been exploring this with projects like Incarna and ismail). Not many of us will be working in headsets in 2027, though a few people will start.

What really changes in 2027 is that your agent starts building the interface itself. Chat can’t keep up with ten agents working at once, so as Eleanor and I wrote last week, agents will spin up whatever attention surface suits you (an inbox, a board, an interactive canvas, or an island you can fly around), adapting it to your work, your accessibility needs, or your focus, and throwing it away when the job is done. Software got complicated because it was expensive to build and had to serve lots of users; when an agent builds something just for you, it turns us all into Steve Jobs, not the strategist, but the one who berates people for having a pixel in the wrong place. Follow that far enough and browsers mostly die, and the whole operating system becomes agentic, closer to what Karpathy described in 2023 (LLMs as the kernel of a new OS, not calculators) than to Microsoft bolting an assistant onto Windows (which people hated).

One shared durable backend, with agents rendering a different interface for each person depending on how they work. (From Attention Surfaces, Not Decision Inboxes.)What you can do nowAsk for HTML, not a wall of text: end your next prompt with “structure your response as HTML” and open it in your browser, or tap the microphone and talk to your agent instead of typing.

Have your agent build your attention surface: give it this prompt so it interviews you about the decisions you make and builds a first version.

Try live controls or pointing: use marimo pair in Python so your agent can see and move the same sliders you do, or open Sophia Yang’s finger-read on a laptop with a webcam.

## 4. AI floods the natural sciences with hypotheses, and verification becomes the bottleneck

AI has already shaken up software, then mathematics, and in 2027 it moves into the natural sciences: biology, physics, astronomy, and chemistry. You can already see it starting this month, with Anthropic launching Claude Conjectures (starting from 2.3 million biological leads, cutting them to fewer than 300 hypotheses, and putting up to $100 million behind outside labs to test them) and OpenAI publishing two preprints showing GPT-Ada helping physicists make progress on decades-old problems in cosmology and particle physics. My prediction for 2027 is that AI will flood these fields with hypotheses faster than labs can test them, push AI labs to put real capital into verification itself, and shift power toward whoever sorts and funds which ideas get tested. Work in any field comes down to generation (coming up with an answer) and verification (checking it), and how AI changes a field depends on what verification costs and what the field is actually for.

Anthropic’s Claude Conjectures, pairing AI-generated biological hypotheses with outside lab verification. Image: Anthropic.In software, the reason to write code has always been to ship a product, and understanding the code was mostly a way of checking that it worked. As agents write better code, software work shifts from writing to verification (deterministic checks, other agents reviewing, static analysis, formal verification, and simulations) without a person reading every line. Mathematics is different: once a proof is written formally, Lean can verify every step, but understanding has always been an important part of the point. Working out why there is no formula for quintic equations gave us Galois theory and modern algebra, and Maxwell’s four equations explain electricity and magnetism in a way a 50-parameter predictive model never would. As I wrote in Beyond Navier–Stokes, solving a Millennium Prize problem was a measure of mathematical progress; if we optimise for verified proofs as the target and end up with an abundance of proofs that no human understands, we risk missing the new fields that come from understanding them. It is already happening in theoretical physics: when OpenAI’s model produced a proof that quantum Yang–Mills theory exists (part of a Millennium Prize problem), a group led by Nobel laureate David Gross verified that it holds, and wrote: “We do not claim to fully understand the proof yet.”

I trained as a pure mathematician and then did part of my postdoc at the Max Planck Institute in Dresden, so I have seen both sides of this. In biology, agents can already generate hypotheses much faster than anyone can test them. Sam Rodriques, who runs an AI-for-biology company, argues that mathematics had one bottleneck, intelligence, while biology has two, intelligence and verification (I draw the line between generation and verification instead, because verification takes intelligence too). Robotics and lab automation will let agents run more experiments at once, and AlphaFold showed that some predictions don’t need new lab work once you have enough prior lab data (it learned from around 100,000 structures people had already worked out). Still, cells take as long as they take to grow, which is why Rodriques expects genomics to move fast, quick-to-test problems to take two or three years, and new drugs up to twenty. Like mathematics, biology also has two goals: a drug that works is worth having even if nobody knows why, but biology is about understanding life too.

You can see the same generation-versus-verification split across other fields too. Even in software security, by early December Claude had flagged 60,727 possible vulnerabilities in open-source code while only 1,424 were known to be fixed. In astronomy, a Toronto PhD student used Claude to spot a dwarf planet candidate in public telescope data in under five hours, while NASA’s TESS still has over 7,800 planet candidates and fewer than 720 confirmed. And where verification is messier, like economics, a University of Zurich project had AI write 1,000 papers, and an AI verifier flagged problems in every single one (842 of them severe).

If verification is the bottleneck, the next question is who pays for it. Anthropic has already set up its own biology lab alongside its $100 million grant pool, at the same time public funding is tightening: the NIH made about 56,600 grants in 2026, down from 64,000 in 2024, with a proposed 12% budget cut for 2027. One biologist told MIT Technology Review that all they have left to offer the AI labs is “just our hands”, and even though scientists under Anthropic’s terms own their results, Anthropic still chooses which ideas make the list. When the internet made information abundant, what we ran short of was attention, and power went to whoever did the sorting. Science faces the same dynamic as ideas become cheap and experiments stay expensive: whoever chooses which ideas get tested will have a lot of say over what we discover, and I want that to be as many people as possible, producing results we can explore, explain, and build on together.

Work out how you’d check it first: before giving an agent a big job, ask it to list the checks it can run itself, the ones that need a person, and the ones that need the real world. (Eleanor and I are also running a free Lightning Lesson on Verification-Driven Development on January 8.)

Ask for understanding alongside answers: have your agent explain why a solution works, then explain it back in your own words and ask what you got wrong.

Explore the frontier directly: browse Claude Conjectures (if you’re a scientist, reviews for testing grants start the first week of January), or try the Natural Number Game to see what a Lean proof checker actually does.

## Bonus: Cyberattacks are going to go crazy in 2027

I’m not a cybersecurity expert, so I’m keeping this short, but it is hard to ignore what is coming. Claude has already flagged more than 60,000 possible vulnerabilities in open-source code while only a tiny fraction get fixed, and at the same time we are handing agents vaults, cards, and access to our accounts. Here in Australia, a December cyberattack on Woolworths exposed roughly 14 million customer records and knocked online shopping offline right before Christmas, and just this week security practitioner Mike L (@mlosap) started posting daily cybersecurity advice purely because of the spike in calls for help he got over the last week.

You don’t need to be a security researcher to cover the basics right now:

Use a password manager with a unique, generated password on every account (no reused passwords anywhere).

Turn on 2FA with an authenticator app or passkey (not SMS) on your email and bank first, since your email is the master key to everything else.

Agree on a safe word with family and close friends for phone calls, so a cloned-voice scam can’t impersonate someone you love.

Keep a tight leash on what your agents can touch: separate accounts, spending limits, and read-only access where possible.

Never act on inbound links, texts, or calls: if someone claims to be your bank or a company you use, hang up and go straight to the official app or website yourself.

Turn on automatic updates on your phone, laptop, and browser so known holes get patched quickly.

And if you want a glimpse of how all of these 2027 vectors collide in real life, look at what happened in the replies to Mike’s post. David Brzozowski tagged @bot to turn those daily tips into a living Markdown briefing every morning, I jumped in asking my agent to do the same with visuals tailored to my life and business, and others piled into the thread after me. In one reply thread, you can see all three shifts working together:

Multiplayer AI: humans and their agents coordinating right out in the open on X, with other people jumping in to copy the workflow.

Built for agents: it only worked because tools, routines, and access to my personal and business context have been built for Grokbot.

Agentic UX: the output wasn’t a wall of text in chat, it was a personal visual page spun up just for me, styled the way I like to read.

The personal briefing page Grok Bot spun up for me on 30 December from Mike L’s daily DNS filtering tip.Want to put these predictions to work?Give this post to your agent and ask:

“Based on what you know about me, my work, and my organisation, which of these predictions matters most for us in 2027? Where are we ahead, where are we exposed, and what are three concrete things we could build or change together in January?”

If it comes back with something surprising, drop it in the comments.

👉 We can check back next December to see which of these vectors played out and what people actually built. If you want to go deeper with Eleanor and me early in the year, we’re teaching Build Your First Multiplayer AI Organisation on January 21 (US$450 before January 1, US$150 off list price), Effective Agentic Engineering in February, and Build Your AI Agent Team in March. Happy New Year, and let me know what you’re building in 2027. 👈

Vanishing Gradients is a podcast, workshop series, blog, and newsletter focused on what you can build with AI right now.

Share this post with a friend or colleague who would find it useful.

Subscribe to the Vanishing Gradients YouTube channel.

I also have a few consulting and advisory slots open for the first half of 2027 for teams working with AI and agents (whether that's getting your team up to speed, building agentic systems, or evals and strategy). If you'd like to work together, reach out.

Happy New Year and stay safe out there! ✌️
