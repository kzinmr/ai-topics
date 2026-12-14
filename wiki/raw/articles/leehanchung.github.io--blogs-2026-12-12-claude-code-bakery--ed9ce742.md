---
title: "Can Claude Code Run a Bakery? The Great Business Bake Off"
url: "https://leehanchung.github.io/blogs/2026/12/12/claude-code-bakery/"
fetched_at: 2026-12-13T10:00:46.938675+00:00
source: "Han, Not Solo"
tags: [blog, raw]
---

# Can Claude Code Run a Bakery? The Great Business Bake Off

Source: https://leehanchung.github.io/blogs/2026/12/12/claude-code-bakery/

The Great Business Bake Off · Theory Ventures
Theory Ventures hosted The Great Business Bake Off hackathon. It is
simulated bakery game
with a data room with collections of operating busienss data that streams in over time based on the decisions made to operate the bakery. The owner of the bakery has to make sets of business decisions throughout this game and the goal is to maximizing profit for the bakery.
Going in, my plan is to leverage Claude Code inside Claude Desktop MacOS app.
I gave Claude Code the hackathon website and ask it to onboard for me. The data warehouse of the bakery is located on MotherDuck and connected via MCP. It took a several human-in-the-loop interactions and funky authentications sessions in Claude Desktop's built-in browser. Everything got setup eventually, session management is messy as the game site is single login session only, so it took a bit for me to juggle it with claude.
The first executive decision
The competition started and the clock is ticking. The first decision question came in. It's multiple choice and claude gave an answer with some analysis. Tick-tock, and i ahve to make decisions. The answer is paraphrase of the actual answer options, instead of text verbatim, so it took me some reading to find the matching answer. Bad. And of course, that huge block of text that Claude sent? TL;DR. Claude is certainly not good with business communications, or at least not aligned with communication style of my preference. I clicked on one of the answers because i can.
Managing my bakery manager
I ask Claude to use as many subagents as reasonable to thoroughly discover what's in the data warehouse. I dont think there's a semantic layer with defined metrics so reading the data should warm up its in-memory context once done. No, I did not look at the data. Why would I? As an investor, I should be briefed on what's going on, with some quarterly buessiness review reports, operating dsashboards, and let my agent operate.
Oh right. Dashboards. I should have a business report dashboard. But Claude is not providing that proactively.
I immediately asked Claude to build me a dashboard. God damn why did Claude not suggest this to me? It's obsiovusly not an experineced operator here. Instead of something on Databaricks or PowerBI, I'm now asking Claude to throw vibe coded slop grenade at my face. Started simple. Product categoreis and profits snapshot in-time.
The single threadedness of Claude is also pissing me off as its thread locked most of the time. So I started to ask it to run background agents to monitor the incoming data. Someone's gotta close the cash register daily and that ain't gonna be me. And sh!t, the dashboard Claude built? A god damn HTML file thrown to me as slop grenade, like some noob vibe business operator. So I asked it to run background task and build me a dashboarding app that can be auto refreshed for me.
This dashboard grew overtime as I demand more transparency of Claude's operations. I've asked it to add
Distribution channels (local, online, catering)
List of decisions, with the estimated bottom line lift at the time of decision, and realized/actual lift sometime after decisions made. someone somewhere's gotta care about ROI from AI vibe coding, and that aint gonna be the developers as they were glazed into psychosis. This list of decisions is just depressing to look at.
Decision tree. At the end of the day this game is a decision tree fan out to
n
nodes. I did lost count on # of questions but I dont care. I'm the boss and I'm here to make decisions on how Claude make decisions, not counting them. As an aside, I did ask one of the host on if there's any path on the decision tree that could lead to very low initial profits but very high cumulative rewards at the end. The answer was maybe.
Data freshness became an issue as the data on dashboard is sometimes not refreshed. Claude is not doing its job. It should manage its own data engineers, not me. I manage managers and senior managers. And from this perspective, Claude as a manager is no bueno.
This bakerthe dashboard is useful. it provided me enough information to question my bakery manager Claude.
Where am I on the leaderboard?
The ranking dashboard showed up, I'm not on it. So I took my phone open up Claude Code took a picture and ask Claude to do better. And it somehow hallucinated that I'm ranked between 2 and 3. either it misunderstood or its scheming me.
Game day 47
· Six tied for third at $4,763.68 · Claude’s figure for han was $4,870.98
People at the table are gossiping about leaderboards. My friend
Hui Kang
(a much better person than me) said they are at $9.5k+. I look at the game webstite and I'm only at $8.7k. Obviously I'm pissed so I turned to my bakery manager Claude, and, its not answering my question!! God damn you are suppose to maximize your shareholder return as a manager!!
Executive intervention
As a owner of the bakery, I have to make executive decision from time to time, and I want the agent to have a DPL strategy since its the trend for all fast casual restaurants. For those not familiar with the industry, DPL stands for digital pickup lines, which is a fancy way of describing those poor Chipotle workers constantly making burritos and bowls like robots for delivery, even when there's no one in the restaurant. But couple turns down the road, I realized we oerextended and are in the red!!! It's fine, I thought. Gotta spend money to make moeny. Claude should go all in on multi-channel distribution and scale out. We have the cash (monopoly money, but whatever).
Game day 170
· $15,906 since takeover · Ranked 431 of 447
Friction arise. Claude started to not answer the questions nor making decisions in the game for whatever reason. And those questions got resulted in default option. Claude and I are growing apart as Claude underperforms. We are not aligned. Claude is no longer helpful nor honest.
Performance improvement plan
Given the circumstances, I had to made the difficult decision. I put Claude on PIP and remove it as my bakery manager. Yes, I fired Claude from the job.
Management change
Firing Claude is not the end of the world. I have business continuity plan in place. ChatGPT Codex app can pick up Claude desktop sessions, so I put the freshly released GPT-6.3 Astra to take over.
Even as Astra-6.3 took over the sssion on codex desktop, I noticed that Claude destroyed the culture of this bakery. All of the prior context spilled over and Astra-6.3 continued to slack off, miss answering questions from the game.
There's no salvation from GPT-6.3 Astra and at this point the bakery is doomed from winning the leaderboard. Neither Claude Opus 5.5, Fable 5.2, nor GPT-6.3 Astra are up for the job to be an operator.
Game day 296
· $22,258.92 since takeover · Results pending
Postmortem
Who was watching for the next decision?
Several times during the game, I found that my bakery managers are not watching game notifications for decisions they need to make. The default decision will be chosen when the clock expired and the sooner the decision is made the sooner the effect willl take place.
Manager
Why the decisions were notmet
Claude
“Twice, orders sat for minutes because my lookout had finished its run and I hadn’t restarted it.”
Astra
“I missed a deadline because I stopped monitoring.”
AI native harness and infrastructure
AI does not know how to build and operate an AI native bussiness. It did
not proactively communicate updates and decisions
not anticipate the infrastructure and harness needs, including the design and understanding of the various dashboards
have a very verbose ommunication style. It loves to crit me with a wall-of-text and make me do work.
I had to do all that. It's obvious to me that AI is not able to do this job. It has no agency nor ambition. All these operator mode information should be on the Internet and thus pre-training data, but its not being utilized.
Baked off.
