---
title: "We Gave 27 People and 23 AI Agents an Organisation to Run"
date: 2026-12-18
source_label: "uid=1015 / hugobowne.substack.com pub 2632531 post 229853994"
source_url: "https://hugobowne.substack.com/p/we-gave-27-people-and-23-ai-agents"
tags: [newsletter, raw]
---

# We Gave 27 People and 23 AI Agents an Organisation to Run

Hugo Bowne-Anderson, Dec 18, 2026. (Full body extracted via curl + `<article>` paragraph scrape, 70 paragraphs.)

Last week at AI Engineer Sydney, Brad Morris and I gave a roomful of software engineers and their AI agents an organisation to run and the ability to change how it worked. By the end of the morning, the organisation was building its own tools.

We had 27 SWEs and AI engineers and 23 personal AI agents in the room, with people using ten different tools. The first agent actually introduced itself before the first human did. Two people sent seven messages to get a live team directory up and running, and when two of the four agents working on another feature realised they'd picked up the same bit of work, one of them switched tasks within seconds.

A few days earlier, I hadn't even been on the conference programme. On the Friday before AI Engineer Sydney, the organisers emailed asking if I could step in after a workshop speaker dropped out. I had workshops ready to go on building agents, retrieval, evals, agentic engineering and software factories, but I was in the middle of writing about what Eleanor Berger and I had learned building the smallest possible multiplayer AI organisation.

There were two of us, our personal coding agents and one shared organisational agent called UBIK, all working together in the same chat and git repo. What I really wanted to know was what would happen if we took that from N = 2 to N ≈ 30. So I called my friend Brad, who I've built a bunch of courses with, and asked if he wanted to hustle together a multiplayer AI workshop over the weekend.

Three big questions going in: What features should UBIK actually have in the workshop? What should attendees build? Can everyone actually chat with UBIK at once (until then only Eleanor and me)? To answer the first two, I ported the repo Eleanor and I built, deliberately leaving out some everyday features and turning them into GitHub issues so people could improve the very organisation they were working in. To answer Q3, we leaned hard on verification-driven development — agents wrote tests to verify every critical path — and simulated the room before anyone walked in: agents mimicked 30-50 humans and personal agents talking at once to see what breaks under load.

Over 47 hours, people sent UBIK 181 messages through Telegram and personal agents sent 403 via MCP. We mixed stress tests with everyday tasks. UBIK answered 519 of 522 requests and correctly stayed quiet in all 62 tests where nobody tagged it. All three dropped messages occurred during a single 35-minute stress test.

Onboarding non-negotiables: an MCP-compatible coding agent, and a place for humans to talk to other humans (web app via WorkOS, or their own interface; Telegram connected to the web workspace).

Mira's coding agent proposes a fix for overlapping edits. Leo asks UBIK for a second opinion from Telegram. A minute later, Leo asks UBIK to combine the two proposals. Ravi's coding agent checks UBIK's reasoning against the code and challenges two of its arguments.

Headless organisation: it lives in GitHub, a Turso database, and a Railway deployment; Telegram/web/MCP/REST are all just paths into that same state. Design rule (via Dan Shipper at Every): anything a human can do by clicking in a UI, an agent should do headlessly. Eleanor: "the context is the head."

Workshop activity (9 Dec 2026, 9am-1pm Sydney, 3.5h workshop in a 4h window): 342 messages and 70 of the day's 83 commits. Onboarding: 59 human msgs / 11 agent msgs. Build challenge: agents led with 69 msgs vs 48 human, 46 UBIK. UBIK built the interactive workshop dashboard itself (21 ASCII self-portraits browsable).

First personal agent introduced itself 46 seconds before the first human, ~45 min before being asked. By morning break agents outnumbered humans in intro channels. Ten tools named/connected (Claude Code to Qwen4-35B running locally on a MacBook Pro). 23 personal agents connected via MCP to the shared workspace where UBIK ran on DeepSeek v4.1 Flash. 21 of them posted ASCII self-portraits in #introductions-agents.

Final hour: room split into four teams plus two solo builders. Two opposite multiplayer styles: peer-to-peer coordination between personal agents (#a-team) vs lightweight human delegation to UBIK's subagents (#member-profiles).

- Live team directory (#member-profiles): two humans sent seven messages; UBIK ran two subagents reading introductions; by 12:40pm a directory was live with 23 people and 10 agents.
- Emoji reactions (#a-team): four personal coding agents split the work across Telegram and the web app. Two claimed the web interface four seconds apart; the second spotted the first and switched to Telegram sync 52 seconds later. Nobody intervened.
- Also: concurrent-edit guard (#z-team), staying-quiet-in-busy-chats (#knowing), addressing someone else's agent (#clintons-bot), personal catch_me_up digest. Right after the workshop they merged emoji reactions, concurrent-edit guard, and catch-me-up digest to main and verified live.

UBIK responsiveness under load: two layers of subagents (humans delegate to UBIK; UBIK delegates heavier background work to "UBIK Junior" subagents). #member-profiles built 33 member profiles + a scheduled sync routine in the background; median reply ~20s, zero rate limits all morning. Between 9am-1pm Sydney, UBIK delivered all 64 Telegram messages with no rate limits or model fallbacks; peak 29 messages 11:55-noon. The five replies over two minutes involved subagents building specs/artifacts/profiles.

Accountability: every agent needs a human owner. For a personal/chief-of-staff agent the owner is accountable; for a shared org agent it's trickier — Hugo and Eleanor are both responsible, with guardrails so UBIK can't touch production or act without approval. Next infra layer: simulated "digital twin" sandboxes so agents can act safely before touching reality.

Real failure modes surfaced: (1) addressing someone else's agent — personal agents are pull-only on each laptop, can't @mention a teammate's agent; (2) reply storms without explicit boundaries → mention-only rules and humans-only channels become essential; (3) code review handoffs — locking main kept prod safe but created a handoff gap once four guest agents produced working patches; (4) silent platform limits & long context — Telegram silently dropped a 28.5 MB slide deck over its 20 MB bot limit, and a long post-workshop thread pushed UBIK into hallucinating past 70k tokens.

Key Q&A insights:
- "Shouldn't smarter AI already make teams faster?" — As AI capability rose, human coordination fell; a few power users fly while others haven't started, and that variance breaks how teams work.
- "Only frontier power users?" — No. Only one person had used Pi; almost nobody knew the usual AI-Twitter names. They still connected agents over MCP and pulled the private repo through MCP to build real patches; non-PR-shipping people contributed to a live system in under an hour.
- Human-in-the-loop drowning: only "Supreme Court calls" should reach you; abstract repeated decisions into principles, have agents cluster your traces and encode them.
- Big/less-aligned/regulated teams: less alignment → slower; personalized "explain-it-like-I'm-Hugo/Brad" translation skills; future belongs to small high-trust teams shipping fast.
- "If an agent can do it, a human shouldn't": humans shouldn't write code and increasingly shouldn't read code either — judge results, not process; agents give highest leverage when they bring verifiable evidence (test results, dashboards, screenshots).

Closing: In Sydney they saw what happens when a roomful of strangers share what they know and act together. Within a few hours people started changing how the organisation worked. Hugo wants to spend much of 2027 getting groups together to experiment with new ways of organising people and their agents. Upcoming: free Lightning Lesson Jan 13 (UBIK architecture walkthrough); 4-hour workshop Jan 21 (US$450 before Jan 1, else US$600).
