---
title: Copilot Fusion: #1 among coding agents at one-third the cost (GitHub blog)
source: https://blog.github.com/ai-and-ml/copilot-fusion-1-among-coding-agents-at-one-third-the-cost/
date: 2026-12-09
type: raw
sha256: e71256298fab185824364a35c5bc777bd189e22fc3afb6864de5f4232f2888d8
---

Copilot Fusion chooses the models, workflow, and reasoning effort for every turn of an agentic coding task. Here's how we built it, and how it ranked first on the Artificial Analysis Coding Agent Index. GitHub Staff ( @github ) December 7, 2026 | 9 minutes Share: One workflow per turn An hour-long coding task can take hundreds of model calls. Most of them are routine: read a file, run a test, fix an import. A few decide whether the task succeeds. Send every call to the most capable model and you overpay for the routine ones. Send every call to an efficient model and the hard ones may fail. The engineering problem is telling them apart, turn by turn, without the decision costing more than it saves. 
 That's the problem GitHub Copilot Fusion is built to solve. On the independent Artificial Analysis Coding Agent Index, Copilot Fusion Max ranks first, at about a third of the cost per task of Claude Code with Claude Opus 5.5 (max). On Terminal-Bench 4.1, Copilot Fusion Max achieved a 71.2% resolution rate, 5.4 percentage points ahead of leading frontier models Opus 5.5 and Fable 5.2, while costing 88% less than Fable 5.2 and 57% less than Opus 5.5. 
 Copilot Fusion grew out of Project HydraFusion , our research preview, and is now generally available on all Copilot plans. You pick an effort level (Standard, High, or Max). For every turn, Copilot Fusion decides which models to use, how they work together, and how hard each one should think. 
 Which level should you choose? Use Fusion Standard for everyday edits, questions, and quick fixes. Use Fusion High for most feature work and debugging. Save Fusion Max for long, multi-step work such as large refactors, migrations, or hard terminal tasks, where getting it right matters more than cost. Whichever level you pick, Copilot Fusion still adapts turn by turn, so easy steps stay cheap. 
 One workflow per turn 
 With agentic coding, the best answer to your problem may involve more than one model. Instead of picking a single model for each prompt, Copilot Fusion picks a plan: a workflow pattern, plus a model and a reasoning effort for each role in it. 
 
 Single: one model handles the turn. Most turns end here. 
 Cascade: an efficient model attempts the task, then a read-only judge scores the result from 1 to 5. A score of 3 or more accepts the draft. Anything lower sends the work to a stronger model to repair. 
 Critique: one model drafts, up to three critics from a different model family review the draft, and the original model revises. 
 
 Counting models and reasoning efforts per role, there are tens of thousands of possible plans. Effort levels make that space tractable. Each level is a cost weight plus a set of allowed plans: Fusion Standard allows a handful of efficient plans, Fusion High is a good middle ground, while Fusion Max opens up more than 150, including the strongest models at their highest reasoning effort. Within a level, Copilot Fusion scores the turn's requirements and walks an ordered decision table to pick the plan. 
 
 Figure 1. How Copilot Fusion works: routing scores what the turn needs, and the effort level's decision table picks the workflow, models, and reasoning effort for each role. 
 Switching models has a price 
 Providers cache each model's processed conversation and bill cached reads at about a tenth of the fresh price. Moving a long session to a different model re-bills its entire history. 
 The hidden cost in multi-model systems is the prompt cache. Our early telemetry showed that only about one in 10 same-model turns for one model family started with a full cache hit, against nearly nine in 10 when that model ran on its own. This was caused by the conversation prefix changing as work moved between roles. That made cache stability a design constraint: 
 
 One root model owns the conversation. Judges and critics read the work and return feedback. They don't take over the main context. 
 Keep by default. For a follow-up turn, Copilot Fusion prefers the closest plan that keeps the current root model and workflow shape. In an online experiment, keeping the root by default cut root-model changes from 52% to 37% of turns. 
 Switch only when it pays. The cost of a switch grows with the length of the history and the warmth of the current model's cache. Copilot Fusion re-routes when the task has genuinely changed, for example from a quick fix to a cross-cutting refactor, and otherwise stays put. 
 
 Routing on the conversation, not just the last message, makes a difference. In an online routing experiment in Copilot CLI, re-checking the task during a session with the user's recent messages reduced user churn by 10.5% compared with routing once per session, at 7% higher cost. 
 Copilot Fusion Max's 95% cache hit rate on the Artificial Analysis index ties the best among the top five agents, even though it moves work between models. 
 Built for production 
 A routing policy has to hold up on real work, at scale. A few choices keep Copilot Fusion dependable: 
 
 Policies are data. Each effort level's decision table is a versioned file, validated at startup against known capability dimensions, thresholds, patterns, and models. We ship and roll back policy changes without code changes, and every routing decision is labeled, so we can see which rule fired. 
 Health-aware plans. Before a plan is issued, every model in it is checked against the user's access, endpoint availability, and live health signals such as error rate and capacity. If a model in a cascade or critique plan is unhealthy, the request falls back to a single healthy model chosen by a fine-tuned ranker that weighs what the task needs against each model's strengths and cost, instead of failing. 
 Admin control. Administrators decide which models Copilot Fusion can use, and every plan respects that list. 
 Observable fallbacks. Every skipped model and every fallback is logged and counted, so degradations are visible to us even when users never notice them. 
 
 What we learned building Copilot Fusion 
 Each design decision was grounded in measurement. We based them on tens of thousands of agent runs on coding tasks under different plans. Each run recorded whether the task was solved and what it cost. We also used replays of real Copilot traffic to understand cost at scale. Every effort level had to improve on the previous policy for both quality and cost. Three lessons stood out: 
 
 Workflows win where tasks are long and verifiable. On long, multi-step terminal tasks, every cost-quality-optimal configuration we measured was a multi-model workflow. On multi-turn conversational tasks, no workflow beat the best single model. So Copilot Fusion runs most turns as Single, and saves cascade and critique for work where a check changes the outcome. 
 Learning helps most where rules under-provision. Learned planners beat our hand-written rules mainly on tasks the rules sent to models that were too weak. That showed us where to fix the rules, and where learning will pay off next. 
 Optimize for what users experience. One learned router that looked strong offline lost engagement online, because its reward ignored quota effects. Every candidate policy now has to hold up on real traffic. 
 
 The independent numbers 
 Artificial Analysis evaluates complete coding agents (model plus harness) on its own infrastructure, using each agent's public client. Its Coding Agent Index v2.1 weights Terminal-Bench 4.1, FrontierCode-AA 2.0, and SWE-Atlas-QnA-AA equally, and reports cost per task (at list API prices, including caching), tokens, and time next to the score. That matters for an orchestrator: a system that calls several models could easily buy quality with extra spend. 
 Copilot Fusion Max ranks first of 17 agents with a score of 60, at the lowest cost per task of the top five. 

 Agent Index Cost per task Tokens per task Time per task GitHub Copilot Fusion Max 60 $4.13 7.7M 30 min Antigravity CLI, Gemini 4 Neon (xhigh) 59 $6.86 13.8M 31 min Claude Code, Claude Fable 5.2 (xhigh) 58 $15.47 9.8M 53 min Devin Fusion, Claude Opus 5.5 (max) + GPT-6 Luna (high) 58 $8.75 12.4M 55 min Claude Code, Claude Opus 5.5 (max) 58 $12.61 15.9M 66 min 
 Table 1. Top five agents on the Artificial Analysis Coding Agent Index v2.1. Source: Artificial Analysis, December 4, 2026. 
 
 Figure 2. Coding Agent Index vs. cost per task. Copilot Fusion Max is the highest-scoring agent and sits on the Pareto frontier. Source: Artificial Analysis, December 4, 2026. 
 Compared with Claude Code with Claude Opus 5.5 (max), Copilot Fusion Max costs 67% less per task, uses about half the tokens, and finishes in less than half the time. Its edge comes from terminal work, the long, multi-step, verifiable tasks the design targets. 
 On the official Terminal-Bench 4.1 leaderboard, it ranks first at 71.2%, 5.4 points ahead of Claude Code with either Claude Opus 5.5 (max) or Claude Fable 5.2 (max), for $2.0k in total evaluation cost versus $4.7k and $16.5k. 
 
 The efficiency carries over to production: 
 
 "GitHub Copilot Fusion Standard has improved token efficiency across AT&#x26;T by automatically selecting the right model for the task, reducing unnecessary spend and preserving capacity for higher-value work." 
 – Hari Pokhrel, Principal Software Engineer, AT&#x26;T 
 
 Try Copilot Fusion 
 Copilot Fusion is available on all Copilot plans. Update your Copilot client , select Copilot Fusion in the model picker, and choose an effort level. For your hardest tasks, try Fusion Max. 
 You're billed for each model Copilot Fusion uses, at that model's standard rate. Until December 31, 2026, paid Copilot plans get 30% off those model costs. 
 Administrators control which models Copilot Fusion can use and can make it the default. See the Copilot Fusion documentation for details. 
 Share your experience with Copilot Fusion in the GitHub Community discussion . 
 Artificial Analysis results reflect the Coding Agent Index v2.1 as of December 4, 2026, evaluated on Copilot Fusion Max in GitHub Copilot CLI. Terminal-Bench 4.1 results reflect the tbench.ai leaderboard as of December 4, 2026. Costs use list API pricing and exclude promotional discounts and subscription plans. Online experiment results come from controlled experiments on GitHub Copilot. Results, models, and product behavior may change as we keep improving Copilot Fusion. 
 Acknowledgments 
 Thank you to Artificial Analysis for their independent evaluation, to the Terminal-Bench team for maintaining an open leaderboard, and to the researchers, engineers, product managers, and designers across GitHub and Microsoft who took Copilot Fusion from research preview to general availability. 
 Meet the team 
 Aashna Garg , Principal Applied Scientist, Code AI 
 Shengyu Fu , Partner Applied Science Manager, Code AI 
 Carlos Castro , Partner Architect, GitHub Copilot 
 Siddharth Singha Roy , Research Scientist II, Code AI  
 Andy Salerno , Principal Software Engineer, GitHub Copilot Explore more from GitHub Docs Everything you need to master GitHub, all in one place. Go to Docs GitHub Build what's next on GitHub, the place for anyone from anywhere to build anything. Start building Customer stories Meet the companies and engineering teams that build with GitHub. Learn more GitHub Podcast Tune in to the GitHub Podcast for insights, stories, and updates from the world of open source. Listen now We do newsletters, too Discover tips, technical guides, and best practices in our biweekly newsletter just for devs. Your email address * Subscribe › Yes please, I&rsquo;d like GitHub and affiliates to use my information for personalized communications, targeted advertising and campaign effectiveness. See the GitHub Privacy Statement for more details.
