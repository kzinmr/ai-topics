---
type: article
source: https://github.com/google-antigravity/antigravity-cli/issues/1890
title: "Google Antigravity ACP using custom-agent consumes 4x quota per token"
hn: https://news.ycombinator.com/item?id=50686688
fetched: 2026-11-30
sha256: a6c67701b15ead70320337cd2ee936b30ba195634378cfcdd557fe937dbbd52a
---

# Google Antigravity ACP using custom-agent consumes 4x quota per token

> Note: Google response in-thread: 'This is intentional, not a regression.' No public documentation of the multiplier.

Skip to content 

 Navigation Menu

 Sign in 

 Products Platform GitHub Repository hosting, code review, and collaboration 
 Copilot AI coding agent for tasks, projects, and automated work 

 Build & Ship Actions CI/CD and automation 
 Code Quality Quality analysis, fixes, and enforcement 
 Codespaces Cloud development environments 

 Secure Code Security Vulnerability detection and remediation 
 Secret Protection Secret scanning and leak prevention 

 All Features 

 Developers Learn Documentation 
 Training 
 Certifications 

 Build Build with Copilot 
 Customize Copilot 
 Integrations 

 Explore Trending repos 
 GitHub Sponsors 
 Developer articles 

 Changelog Changelog Your source for the latest features, improvements, and fixes across GitHub products, all in one place. 

 Businesses By Stage Enterprises 
 Team 
 Startups 
 Nonprofits 

 By Industry Healthcare 
 Financial services 
 Manufacturing 
 Government 
 See all industries 

 Evaluate GitHub Why GitHub 
 Customer Stories 
 Business insights 
 Trust Center 

 Add-ons GitHub Advanced Security Enterprise-grade code security 
 Copilot for business Enterprise-grade AI features 
 Premium Support Enterprise-grade 24/7 support 

 Resources Learn & Connect Documentation 
 Resource center 
 Blog 
 Events & webinars 
 Community Forum 
 Customer Stories 
 Integrations 

 Support Customer support 
 Training 
 GitHub Status 

 Company About 
 Partners 
 Changelog 

 GitHub Universe GitHub Universe The event for developers, by developers — talks, workshops, and what’s next for GitHub. 

 Pricing 
 Search / 

 Sign in 
 Sign up Appearance settings

 You signed in with another tab or window. Reload to refresh your session. 
 You signed out in another tab or window. Reload to refresh your session. 
 You switched accounts on another tab or window. Reload to refresh your session. 

 Dismiss alert 

 {{ message }}

 google-antigravity 
 antigravity-cli 

 Repository navigation
 
 Code 
 Issues 1.3k  ( 1.3k ) 
 Pull requests 27  ( 27 ) 
 Actions 
 Projects 
 Security and quality 
 Insights 
 
 More items 

 [Bug]: agy acp --agent <custom-agent> consumes 4x Gemini quota per token in 1.5.17 vs 1.5.16   #1890 

 New issue 
 Copy link 

 New issue 
 Copy link 

 Done 

 Done 
 [Bug]: agy acp --agent <custom-agent> consumes 4x Gemini quota per token in 1.5.17 vs 1.5.16 #1890 

 Copy link 

 Labels
 1.5.17 ACP bug Something isn't working comp:agent capabilities Background Tasks & Subagents, Permissions, Sandbox comp:billing/quota Live quota, credit reporting, SMS eligibility checks comp:customizations Plugins & Skills, MCP, Status Line, Window Title regression issue To spot regression issues from previous updates subtype:ubuntu/Linux Ubuntu/Linux build, execution, or keybinding issues 

 Description
 
 mascarenhas 
 opened on Nov 26, 2026 

 Issue body actions 

 Antigravity CLI Version

 1.5.17 (regressed vs 1.5.16)

 Environment Context

 OS: Linux x86_64 (Fedora 45)

 Shell: bash

 Terminal Emulator: not applicable (reproduced via headless agy acp stdio client)

 Runtime Version: Antigravity CLI 1.5.16 vs 1.5.17 (consumer OAuth plan, Gemini Models)

 Hardware Details: x86_64 desktop, single isolated process per run (no concurrent sessions)

 Steps to Reproduce

 Summary 

 Starting in agy 1.5.17 , running agy acp --agent <custom-agent> consumes exactly 4.00× Gemini weekly and 5-hour quota per token compared to 1.5.16 on the exact same custom agent, model, and prompt. On the default agent ( agy acp without --agent ), 1.5.16 and 1.5.17 consume the exact same quota per token. Nothing in the 1.5.17 release notes mentions a 4× multiplier for custom agents.

 Minimal reproduction 

 Create an empty directory with a .git/ folder and a minimal custom agent (no tools, minimal 1-line prompt) at .agents/agents/notools-custom.md :
 --- 
 name : notools-custom 
 description : Minimal custom agent with no tools 
 mainAgent : true 
 subagent : false 
 tools : [] 
 inheritCustomizations : false 
 excludeDefaultComponents : true 
 --- 
You are a terse assistant. Answer directly. 

 Check baseline quota until two consecutive reads agree:
 AGY_CLI_DISABLE_AUTO_UPDATE=1 agy -p " /usage " --output-format json 

Record remaining_fraction for gemini-weekly and gemini-5h under Gemini Models .

 Run one turn against agy acp --agent notools-custom with Gemini 4 Neon (XHigh) using a minimal stdio ACP client ( initialize → authenticate → session/new with mcpServers: [] and no _meta → session/set_model → session/prompt , then exit):
 import json , os , subprocess , sys , threading 

 binary , work , prompt = sys . argv [ 1 ], sys . argv [ 2 ], sys . argv [ 3 ]
 extra = sys . argv [ 4 :] # e.g. ["--agent", "notools-custom"] 
 proc = subprocess . Popen (
 [ binary , "acp" , * extra ], cwd = work ,
 env = { ** os . environ , "AGY_CLI_DISABLE_AUTO_UPDATE" : "1" },
 stdin = subprocess . PIPE , stdout = subprocess . PIPE , stderr = subprocess . DEVNULL ,
 text = True , bufsize = 1 ,
)
 results , lock , nid = {}, threading . Condition (), [ 0 ]

 def send ( obj ):
 proc . stdin . write ( json . dumps ( obj ) + " \n " )
 proc . stdin . flush ()

 def req ( method , params ):
 nid [ 0 ] += 1 
 rid = nid [ 0 ]
 send ({ "jsonrpc" : "2.0" , "id" : rid , "method" : method , "params" : params })
 with lock :
 while rid not in results :
 lock . wait ( timeout = 300 )
 return results . pop ( rid )

 def reader ():
 for line in proc . stdout :
 msg = json . loads ( line )
 if "method" in msg and "id" in msg :
 send ({ "jsonrpc" : "2.0" , "id" : msg [ "id" ], "error" : { "code" : - 32601 , "message" : "unsupported" }})
 elif "id" in msg :
 with lock :
 results [ msg [ "id" ]] = msg 
 lock . notify_all ()

 threading . Thread ( target = reader , daemon = True ). start ()
 try :
 init = req ( "initialize" , { "protocolVersion" : 1 , "clientCapabilities" : { "fs" : { "readTextFile" : False , "writeTextFile" : False }, "terminal" : False }})
 methods = ( init . get ( "result" ) or {}). get ( "authMethods" ) or []
 if methods :
 req ( "authenticate" , { "methodId" : methods [ 0 ][ "id" ]})
 res = req ( "session/new" , { "cwd" : work , "mcpServers" : []})[ "result" ]
 sid = res [ "sessionId" ]
 pick = next ( m [ "modelId" ] for m in res [ "models" ][ "availableModels" ] if "Neon (XHigh)" in m [ "name" ])
 req ( "session/set_model" , { "sessionId" : sid , "modelId" : pick })
 req ( "session/prompt" , { "sessionId" : sid , "prompt" : [{ "type" : "text" , "text" : prompt }]})
 print ( "session:" , sid )
 finally :
 proc . terminate ()
 proc . wait ( timeout = 10 ) 

Prompt used (with a fresh UUID nonce per run to avoid caching):
 
 Nonce <uuid>. List the first 25 prime numbers, give their sum, and state in one sentence why 1 is not prime. Then stop. 

 Re-read AGY_CLI_DISABLE_AUTO_UPDATE=1 agy -p "/usage" --output-format json until two consecutive reads agree, and compare the quota delta against the token usage recorded in ~/.gemini/antigravity-cli/conversations/<session>.db ( gen_metadata ).

 Repeat step 2–4 with agy 1.5.16 vs 1.5.17 , and as a control without --agent (default agent).

 Expected Behavior

 A custom agent with no tools and a minimal prompt should draw Gemini quota at the same per-token rate in 1.5.17 as in 1.5.16 and as the default agent (~$6.00 API-equivalent per weekly percentage point on Gemini 4 Neon).

 Actual Behavior / Error Screenshots

 In 1.5.17, --agent notools-custom draws exactly 4.00× the Gemini weekly and 5-hour quota per token compared to 1.5.16 and compared to the default agent in 1.5.17.

 Normalizing each run by native Neon token usage at API rates ($3/M uncached input, $15/M output; 0 cached tokens on fresh sessions):

 Run 
 agy version 
 agentScript 
 streamGenerateContent calls 
 Native Neon tokens (in / out) 
 API equiv. ($) 
 Weekly Δ (pp) 
 5h Δ (pp) 
 $/weekly pp 
 Relative burn 

 agy acp --agent notools-custom 
 1.5.16 
 true 
 2 
 740 / 2,441 (2,307 thinking + 134 resp.) 
 $0.038835 
 0.006470 pp 
 0.025886 pp 
 $6.0022 
 1.00× 

 agy acp --agent notools-custom 
 1.5.17 
 true 
 2 
 737 / 3,066 (2,924 thinking + 142 resp.) 
 $0.048201 
 0.032133 pp 
 0.128532 pp 
 $1.5001 
 4.001× 

 agy acp (default agent, run 1) 
 1.5.16 
 false 
 2 
 12,007 / 2,868 
 $0.079041 
 0.013173 pp 
 0.052696 pp 
 $6.0004 
 1.00× 

 agy acp (default agent, run 2) 
 1.5.16 
 false 
 2 
 12,009 / 2,741 
 $0.077142 
 0.012857 pp 
 0.051421 pp 
 $6.0001 
 1.00× 

 agy acp (default agent, run 1) 
 1.5.17 
 false 
 2 
 12,001 / 3,317 
 $0.085758 
 0.014293 pp 
 0.057173 pp 
 $5.9999 
 1.00× 

 agy acp (default agent, run 2) 
 1.5.17 
 false 
 2 
 12,003 / 3,014 
 $0.081219 
 0.013536 pp 
 0.054145 pp 
 $6.0001 
 1.00× 

 Notes:

 This is unrelated to [Bug]: agy CLI: when the background safety pre-check hits HTTP 429, every tool call is re-reviewed by a larger model and silently drains the plan's 5-hour and weekly quota (about 2.6x normal burn rate)  #1886 (safety monitor 429 escalation) and [Bug]: agy acp 1.5.17 resumes another live process's conversation at startup, and a new session can get that conversation's MCP server  #1872 / [Bug]: 1.5.17 print-mode / concurrent CLI startup auto-resumes live conversations (server.go:5311), causing exponential fork-bomb and runaway spend  #1884 (startup conversation resume): every run used zero tools, made zero safety-monitor calls, logged zero 429s and zero conversation resumes, and made exactly 2 streamGenerateContent calls (title generation + main turn).

 Is this 4× quota weighting for custom agents an unintended regression in 1.5.17, or an intentional (currently undocumented) change?

 Logs & Configurations

 Relevant lines from ~/.gemini/antigravity-cli/log/acp-server-*.log for the two --agent notools-custom runs:

 1.5.16: 

 Language server version: 1.5.16
Creating new cascade trajectory (agentScript=true)
# Exactly 2 streamGenerateContent calls in the log; 0 monitor calls; 0 resumes.

 1.5.17: 

 Language server version: 1.5.17
Creating new cascade trajectory (agentScript=true)
# Exactly 2 streamGenerateContent calls in the log; 0 monitor calls; 0 resumes.

 Agent file ( .agents/agents/notools-custom.md ):

 --- 
 name : notools-custom 
 description : Minimal custom agent with no tools 
 mainAgent : true 
 subagent : false 
 tools : [] 
 inheritCustomizations : false 
 excludeDefaultComponents : true 
 --- 
You are a terse assistant. Answer directly. 

 👍 React with 👍 50 Reacted by Brian Grablin, Frank Vitale, sywd1118, sssysy, Lasse Räty, mary, Ievgen Pyrogov, Matias Iseas, Stanisław Pitucha, Erol Ozcan and 40 more 
 👀 React with 👀 10 Reacted by Frank Denis, Abraham Ingersoll, Ibrahim Al-Alali, el-schneider, Emiliyan Vasilev, Certeza, 超级驼鹿, Aleksandr Ippatev, Merlin and Yuta110972 

 Activity
 Next 

 manirajc 
added bug Something isn't working 
 subtype:ubuntu/Linux Ubuntu/Linux build, execution, or keybinding issues 
 comp:agent capabilities Background Tasks & Subagents, Permissions, Sandbox 
 comp:customizations Plugins & Skills, MCP, Status Line, Window Title 
 comp:billing/quota Live quota, credit reporting, SMS eligibility checks 
 regression issue To spot regression issues from previous updates 
 ACP 
 1.5.17 
 on Nov 26, 2026 

 lolmatikx commented on Nov 26, 2026 
 
 lolmatikx 
 on Nov 26, 2026 

 More actions 

 Experiencing this too. 5-hour Usage limits drained in 45 minutes Vs 4-5 hours before.

 👍 React with 👍 7 Reacted by Erol Ozcan, Mateo Lafalce, Abraham Ingersoll, Vadim Kuznetsov, Lucas Schwalm Silva, Yachin76 and 超级驼鹿 

 Pgooone commented on Nov 27, 2026 
 
 Pgooone 
 on Nov 27, 2026 

 More actions 

 Experiencing this too. 5-hour Usage limits drained in 10 minutes Vs 4-5 hours before.

 👍 React with 👍 5 Reacted by Aleksandar Puharic [Rolfs], Yixuan, Abraham Ingersoll, sltc-huangzhenyu (Hu Fan (Ko)) and Yachin76 

 uni1k commented on Nov 27, 2026 
 
 uni1k 
 on Nov 27, 2026 

 More actions 

 我是使用了一个完整的五小时配额，然后周配额也清空了，我记得在五小时配额使用之前当时周配额还有一半以上的。

 👍 React with 👍 8 Reacted by Yixuan, kaku717813694, Lunar Dev, uni1k, z121245017-ai, Theo_1893, Yachin76 and eden 

 EricGao-Byte commented on Nov 27, 2026 
 
 EricGao-Byte 
 on Nov 27, 2026 

 More actions 

 Experiencing this too。

 dbrenzis commented on Nov 27, 2026 
 
 dbrenzis 
 on Nov 27, 2026 

 More actions 

 same

 yaoshengzhe commented on Nov 27, 2026 
 
 yaoshengzhe 
 on Nov 27, 2026 

 Collaborator 
 More actions 

 This is intentional, not a regression. Conversations run by a custom agent ( .agents/agents/* , plugin agents, and their subagents) are billed as custom-agent requests, which draw quota at a higher rate than the default agent. The default agent and built-in agents are unchanged.

 For the standard rate, run without --agent and put your instructions in rules ( AGENTS.md / GEMINI.md ) or skills.

 👍 React with 👍 1 Reacted by yiruxiao262 
 👎 React with 👎 571 Reacted by Aleksandar Puharic, Luna, qvsix, lolmatikx, juziguai, wsw3939, xiaoyiru92-cmd, shinkimea, many bear, tsukumi and 561 more 
 😄 React with 😄 9 Reacted by Emilia296, Dolutech, IA20201, yiruxiao262, Human, Aurélien Rouëné, Ahmet, Xav1erSue and ang_yang 
 🎉 React with 🎉 2 Reacted by yiruxiao262 and Hen Greville 
 😕 React with 😕 12 Reacted by Si1entroom, yiruxiao262, safwan6363, Matias Iseas, Human, Bill Hedworth, Thomas, David Marcos, leocura, Lewin Kelly and 2 more 
 ❤️ React with ❤️ 1 Reacted by yiruxiao262 
 🚀 React with 🚀 1 Reacted by yiruxiao262 
 👀 React with 👀 5 Reacted by SourceCodeplz, Fabison Andrea de Souza, zuiailaoda, Matt and Mateo Lafalce 

 yaoshengzhe 
closed this as completed on Nov 27, 2026 

 43 remaining items 

 Load more

 zeyangl commented on Nov 29, 2026 
 
 zeyangl 
 on Nov 29, 2026 

 More actions 

 这啥畜生行为？ Got possesed by that misanthropic virus?

 😄 React with 😄 7 Reacted by Li Zeyang, lysanderboomer, SerSmile, Agon Noga, BeyondToBe, Yaadata (Yadi) and Theo_1893 

 aberoham commented on Nov 29, 2026 
 
 aberoham 
 on Nov 29, 2026 

 More actions 

 I checked for the reported 4x difference on one Gemini Enterprise Plus project and didn't see it.

 I ran agy 1.5.20 six times on Gemini 4 Neon (Medium), with about 150 seconds between runs. I alternated the default agent with a minimal custom agent ( tools: [] , mainAgent: true , subagent: false ) selected with --agent . The custom runs sent about 7,000 fewer prompt tokens. The request logs omit the system prompt, so that drop is my only server-side sign of which agent ran.

 The project exports its pooled Antigravity allowance to Cloud Monitoring as discoveryengine.googleapis.com/quota/ratev2/agentic_wtu_tier_enterprise_plus_pp_weekly_regional/net_usage . From the console total, one unit is about $0.000002. I matched each logged response to the counter's rise in that minute. I left out the first run, because the counter was still rising from the minute before and I couldn't separate it.

 Invocation 
 Uncached input 
 Cached input 
 Output + thinking 
 Response-minute rise (units) 
 Token-based estimate (units) 

 custom 
 11,233 
 0 
 198 
 17,142 
 18,335 

 default 
 2,057 
 16,141 
 110 
 4,788 
 5,121 

 custom 
 11,241 
 0 
 236 
 17,420 
 18,632 

 default 
 10,004 
 8,192 
 154 
 15,684 
 16,775 

 custom 
 11,242 
 0 
 280 
 17,730 
 18,963 

 The estimates assume $3 per million uncached input tokens, $0.15 per million cached input tokens and $15 per million output tokens, including thinking. Every run, default or custom, came in at 0.935 of its estimate. In the following minute the counter rose another 845 to 3,074 units, with no logged response, after both kinds of run. All six responses were logged as quotaType: REGULAR_QUOTA .

 So on this Enterprise Plus project, custom-agent requests drew the same allowance per token as default-agent requests. The counter is pooled, so this is a small sample rather than an exact charge per request, and I can't say anything about consumer plans. It would help if the docs said which plans the higher rate applies to.

 I checked because my Claude Code plugin runs agy without --agent ( https://github.com/aberoham/contained-antigravity ).

 wbkepler commented on Nov 29, 2026 
 
 wbkepler 
 on Nov 29, 2026 

 Last edited by wbkepler 

 More actions 

 Confirming on agy 1.5.17 (Windows x86_64, Gemini pool) that running workers via headless agy -p (no --agent / --agents , role loaded via SKILL.md ) avoids the 4× quota bug and tracks cleanly at ~1.0× normal consumption.

 1. Quota Check (33-minute headless agy -p run, +$17.67 spend)

 Metric 
 Expected at 1× 
 Would be at 4× 
 Actual Observed 
 vs. 1× Baseline 

 5-hour quota used 
 ~2.95% 
 ~11.8% 
 3.1% ( 93.0% → 89.9% ) 
 1.05× (~74% lower than 4× ) 

 Weekly quota used 
 ~0.74% 
 ~2.95% 
 1.0% ( 25.6% → 24.6% )* 
 Normal (~66% lower than 4× ) 

 *Includes coordinator turns and normal active-lease reservation jitter. 

 2. Built-in Subagents vs. Headless agy -p + SKILL 

 Metric 
 Built-in Subagents (5 workers, stopped early) 
 Headless agy -p + SKILL (4 workers) 
 Difference 

 Total tokens 
 86.69M 
 38.18M 
 -56.0% 

 Avg tokens / step 
 258.0K ( 336 steps) 
 168.2K ( 227 steps) 
 -34.8% 

 Peak tokens / step 
 532.3K 
 424.3K 
 -20.3% 

 Prompt cache hit rate 
 97.3% 
 96.8% 
 -0.5 pp (healthy) 

 3. Simple Per-Worker Breakdown (Headless agy -p , no --agent )

 Smoke check ( gemini-4-hydrogen-low , 1 turn, 5.9s): 15.8K total tokens ( 70.3% cache hit)

 Worker 1 ( gemini-4-neon-medium , done): 22 steps · 2.19M tokens ( 5.7% of run) · 99.4K /step

 Worker 2 ( gemini-4-neon-medium , done): 54 steps · 4.30M tokens ( 11.3% of run) · 79.7K /step

 Worker 3 ( gemini-4-neon-high , done): 72 steps · 9.59M tokens ( 25.1% of run) · 133.2K /step

 Worker 4 ( gemini-4-neon-high , step 79 running tests): 79 steps · 22.10M tokens ( 57.9% of run) · 279.8K /step

 Bottom line: Headless agy -p + SKILL.md keeps quota burn at 1.05× (~1× normal) , cuts total token volume by 56% , and preserves ~97% prompt caching.

 anxkhn commented on Nov 29, 2026 
 
 anxkhn 
 on Nov 29, 2026 

 Last edited by anxkhn 

 More actions 

 i wrote an open letter to google covering this issue along with the gemini cli shutdown and the third-party rules. the ask on this one is simple: announce quota changes in the release notes before they bill people. letter with sources: https://labs.anaskhan.me/open-letter/ (video thread: https://x.com/AnxKhn/status/2127112418094641219 )

 MetcalfSolutions commented on Nov 29, 2026 
 
 MetcalfSolutions 
 on Nov 29, 2026 

 Last edited by MetcalfSolutions 

 More actions 

 Seeing the same issue on 1.5.17, and it's a serious step in the wrong direction. One carbon and four hydrogens make methane. That's fitting, because this 4× quota burn stinks of it.

 Charging 4× quota for third-party tools or external harnesses is one thing, assuming it's actually announced. Silently burning 4× quota just for running a named agent inside the native harness is hard to justify, and slipping it into a minor release without a single mention in the changelog is worse. That's core, first-party functionality getting penalized out of nowhere.

 Can the team give a straight answer on whether this agentScript=true weighting is a bug or an intentional change? If it's intentional, why is native --agent functionality being charged 4×?

 👍 React with 👍 10 Reacted by Akshay Budhiraja, thisiskicker, Nikita Ladyzhnikov, Dany M, biscober, Lucas Schwalm Silva, Xav1erSue, Jason Axelson, Daniel Omusula and Alper TÖR 

 MrAres259 
added a commit that references this issue on Nov 29, 2026 Olas con el agente por defecto: los agentes personalizados cuestan ~4…

 ... 
 
 3cd7658 

 Eneasf commented on Nov 29, 2026 
 
 Eneasf 
 on Nov 29, 2026 

 More actions 

 Same here. Quota burned without any notice...

 epiphanizer commented on Nov 29, 2026 
 
 epiphanizer 
 on Nov 29, 2026 

 More actions 

 This is intentional, not a regression. Conversations run by a custom agent ( .agents/agents/* , plugin agents, and their subagents) are billed as custom-agent requests, which draw quota at a higher rate than the default agent. The default agent and built-in agents are unchanged.

 For the standard rate, run without --agent and put your instructions in rules ( AGENTS.md / GEMINI.md ) or skills.

 You guys are getting ratioed, and deserve it.

 🚀 React with 🚀 7 Reacted by Dany M, biscober, BeyondToBe, Lucas Schwalm Silva, Kvxin, Theo_1893 and 김윤우 

 LeoNatan commented on Nov 30, 2026 
 
 LeoNatan 
 on Nov 30, 2026 

 More actions 

 Yall be careful not to get your entire Google accounts banned for having opinions! 🤣

 😄 React with 😄 17 Reacted by Nightchamp, Taki, Theo_1893, Yuto Nakamura, sbs818, nuuritas, tsukumi, Nandana Prabaswara, xrh0905, canxin and 7 more 

 wsauret 
added a commit that references this issue on Nov 30, 2026 chore(antigravity): refuse agy 1.5.17 and later as a bump candidate

 ... 
 
 8587c51 

 leandrob13 commented on Nov 30, 2026 
 
 leandrob13 
 on Nov 30, 2026 

 More actions 

 What about if we want to use bots in ORCA:

 The grey area to watch (systemPrompt.append / agentScript=true)

In google-antigravity/antigravity-cli#1890 , maintainer @yaoshengzhe confirmed the higher custom-agent quota burn is intentional:

 "Conversations run by a custom agent (.agents/agents/*, plugin agents, and their subagents) are billed as custom-agent requests, which draw quota at a higher rate than the default agent... For the standard rate, run without --agent and put your instructions in rules ( AGENTS.md /GEMINI.md) or skills."

 In that issue's reproduction table, the 4× custom-agent runs logged agentScript=true, while the 1× default agy acp runs logged agentScript=false.

 Looking at your local ACP server logs for this session:

 In acp-server-20261129_222807-99220.log , agy acp advertises _meta.antigravity.systemPrompt.append: true (which Orca uses to append bot context like SOUL.md , MEMORY.md , and Orca rules/tools).

At trajectory creation in acp-server-20261129_222807-99220.log , this session logged:

Creating new cascade trajectory (agentScript=true)

By comparison, a bare agy acp session without an appended prompt in acp-server-20261129_222750-97118.log logged agentScript=false.

What isn't confirmed: Neither the logs nor #1890 confirm whether agentScript=true triggered by ACP systemPrompt.append (without --agent) receives the 4× backend multiplier or the standard 1× default rate.

 yaoshengzhe commented on Nov 30, 2026 
 
 yaoshengzhe 
 on Nov 30, 2026 

 Collaborator 
 More actions 

 Thank you for the detailed reports and measurements on custom agent quota usage. As context, we initially made this change to combat abuse and the analytics suggested this would not have a meaningful impact to what our users could get done, but analytics don't replace user feedback. We have reverted this change, no update required on your end. We will look into additional ways to curtail abuse, and continue to invite feedback.

 👍 React with 👍 17 Reacted by Xav1erSue, xrh0905, canxin, Sy03, BiggerdreamStudioDavid, Alper TÖR, Viktor Penelski, Improb, NoRainCity, Soichi Sumi and 7 more 

 erikdemarco commented on Nov 30, 2026 
 
 erikdemarco 
 on Nov 30, 2026 

 More actions 

 Thank you for the detailed reports and measurements on custom agent quota usage. As context, we initially made this change to combat abuse and the analytics suggested this would not have a meaningful impact to what our users could get done, but analytics don't replace user feedback. We have reverted this change, no update required on your end. We will look into additional ways to curtail abuse, and continue to invite feedback.

 This explains why this past few days gemini response in ultra subscription feels so fast. Now it will be slow again. I will stop my sub

 canxin121 commented on Nov 30, 2026 
 
 canxin121 
 on Nov 30, 2026 

 Last edited by canxin121 

 More actions 

 Thank you for the detailed reports and measurements on custom agent quota usage. As context, we initially made this change to combat abuse and the analytics suggested this would not have a meaningful impact to what our users could get done, but analytics don't replace user feedback. We have reverted this change, no update required on your end. We will look into additional ways to curtail abuse, and continue to invite feedback.

 Could you check #1886 ? I think this is the most serious and significant problem that agy currently has.

 We understand that agy_tool_safety → sir_flash_lite → severe_internal_risks_agy is platform-level cyber-abuse / severe-risk monitoring (separate from user tool-approval permissions and auto_run_safety_gate , which --dangerously-skip-permissions disables). However, both Anthropic (server-side Constitutional Classifiers++ / probes) and OpenAI (server-side Responses API moderation & safety_buffering ) run mandatory platform safeguards inside the server-side inference pipeline —with minimal latency overhead, zero extra client-side RPCs, and zero hidden deductions from users' personal subscription quotas.

 By contrast, Antigravity runs mandatory experimental_only monitors as synchronous, blocking client-side streamGenerateContent calls billed directly to users' 5-hour/weekly quotas (hidden from /usage ), making normal sessions both drastically slower and far more expensive:

 The client already tags requestType: "agent_monitoring" , yet the backend bills user quota : Just like this server-side revert, exempting requestType == "agent_monitoring" from users' 5h/weekly quotas and personal 429 buckets (also fixing #1660 ) can be done server-side immediately without waiting for a client update.

 Severe blocking latency + uncached 300K Stage 3 amplification : agy_tool_safety flags routine edit_file / write_file , orchestration tools, shell pipelines, and 100% of MCP tools as unsupported_tool /unsafe, funneling 40%–60% of tool calls into serialized cloud Stage 2 checks (~1.5–8s each, turning batched parallel tool turns into tens of seconds of waiting, cf. #1823 ). Any Stage 2 failure (429/5xx/timeout/cancel, due to missing skip_on_parent_failure ) or sticky false positive (~99.9–100% triggered=false ) then blocks another ~5–10s in Stage 3 ( gemini-4-hydrogen-sonar ) while resending ~300K chars of uncached trajectory (ignoring compaction)—often burning more quota and wall time than the actual work.

 👎 React with 👎 4 Reacted by canxin, Neodon, Mohammad Shamma and egorlepa 
 😕 React with 😕 4 Reacted by canxin, jin2lv, Neodon and KardRi 

 xian0x5a 
added a commit that references this issue on Nov 30, 2026 chore(antigravity): drop GEMINI.md after Google reverted 4x custom-ag…

 ... 
 
 f167ef1 

 Sign up for free to join this conversation on GitHub. Already have an account? Sign in to comment 

 Metadata
 Metadata
 Assignees

 No one assigned 

 Labels

 1.5.17 ACP bug Something isn't working comp:agent capabilities Background Tasks & Subagents, Permissions, Sandbox comp:billing/quota Live quota, credit reporting, SMS eligibility checks comp:customizations Plugins & Skills, MCP, Status Line, Window Title regression issue To spot regression issues from previous updates subtype:ubuntu/Linux Ubuntu/Linux build, execution, or keybinding issues 

 Type

 No type 

 Projects

 No projects 

 Milestone

 No milestone 

 Relationships

 None yet 

 Development

 No branches or pull requests 

 Issue actions
 Open in GitHub Copilot app 

 Footer

 © 2026 GitHub, Inc.

 Footer navigation

 Terms 

 Privacy 

 Security 

 Status 

 Community 

 Docs 

 Contact 

 Manage cookies

 Do not share my personal information

 You can’t perform that action at this time.
