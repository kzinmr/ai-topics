# 2026-12-21_claude_prompting-claude-opus-5-6.md

Source: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6
Fetched: 2026-12-22

---

Prompting Claude Opus 5.6 - Claude Platform Docs

Skip to content



Claude 
Platform Docs



Build with Claude

Build



Administration

Admin



Resources



API reference

Start here

Introduction

Connect to the API

Products

Claude models Compare the models and choose one

Messages API Direct access to the models

Managed Agents Agents that run on managed infrastructure

Latest models

Claude Fable 5.2 For demanding reasoning and long-horizon agentic work

Claude Opus 5.6 For long-running agentic coding and knowledge work

Claude Sonnet 5.6 The best combination of speed and intelligence

Claude Haiku 5.5 For high-volume, latency-sensitive tasks such as classification, extraction, and routing

Start here

Administering Claude

Connect to the Admin API

Organization

Admin API

Workspaces

User management

Plugins API

Claude Academy enrollments

Claude Tag API

Organization webhooks (beta)

Linked cloud accounts

User profiles

Claude Platform OAuth

Linked billing

Sign users in with Claude

Monitoring

Usage and Cost Analytics API

Rate Limits API

Analytics APIs

Spend Limits API

Classify cost with project tags

OpenTelemetry

Data handling arrangements

API and data retention

Microsoft Foundry data handling

Enterprise Frontier Safeguards

Data &amp; compliance

Data residency

Access Transparency

Human Review

Safety Cases

Encryption keys (CMEK)

Inference hooks

Compliance API

IP allowlisting (beta)

IP allowlist API

Overview

All features

Release notes

Pricing

SDKs

Python

TypeScript

C#

Go

Java

PHP

Ruby

Rust (beta)

Additional tooling

CLI

Terraform provider

Claude API skill

Using the API

Overview

Beta headers

Errors

Build

POST Create a message

POST Create an agent

POST Create a session

Administration

Compliance API

Organization





Search

⌘

 

K

Ctrl

 

K



Log in

Start here





Introduction



Connect to the API



Products



Claude models



Claude Fable 5.2



Claude Opus 5.6



What&#x27;s new

Prompting guide

Migration guide

Claude Sonnet 5.6



Claude Haiku 5.5



Choosing a model

Upgrade between model versions

Model IDs and versioning

Model deprecations

System prompts



Messages API





Managed Agents



Data and connectivity

Structured outputs



Tool use



MCP



Skills



GitHub access



Search results

Citations

MCP tunnels

Overview

Claude Platform



Claude Enterprise



Files

Files API

PDF support

Safeguards

Refusals and fallback



Preserved thinking



Text watermark

Model capabilities

Images and vision



Embeddings

Multilingual support

Intelligence

Thinking



Effort



Context management

Context editing

Message threads

Compaction



Mid-conversation changes



Performance and cost

Fast mode

Prompt caching



Batch processing

Token counting

Budgets

Task budgets

Session budgets



Operate and scale

Multiagent orchestration





Scheduled deployments



Cloud providers

Amazon Bedrock (mantle)

Amazon Bedrock (runtime)

Amazon Bedrock

Claude Platform on AWS

Microsoft Foundry

Google Cloud



App Attest

Workload Identity Federation

Manage with the Admin API

WIF reference

AWS

Use WIF with Google Cloud

Microsoft Entra ID

GitHub Actions

Kubernetes

SPIFFE

Okta

Developer API keys

Get an API key

Claude Fable 5.2

What&#x27;s new in Claude Fable 5.2

Prompting Claude Fable 5.2

Claude Fable 5.2 and Claude Mythos 5.2 migration guide

Claude Opus 5.6

What&#x27;s new in Claude Opus 5.6

Prompting Claude Opus 5.6

Claude Opus 5.6 migration guide

Claude Sonnet 5.6

What&#x27;s new in Claude Sonnet 5.6

Prompting Claude Sonnet 5.6

Claude Sonnet 5.6 migration guide

Claude Haiku 5.5

What&#x27;s new in Claude Haiku 5.5

Prompting Claude Haiku 5.5

Claude Haiku 5.5 migration guide

Choosing a model

Upgrade between model versions

Model IDs and versioning

Model deprecations

System prompts

Using the Messages API

Streaming messages

Stop reasons

Resumable Messages

Resumable Messages pricing

Requests and limits

Responses and streams

Other features

Resuming after a refusal

Resumable Messages troubleshooting

Get started with Claude Managed Agents

Agents

Tools

Web tool restrictions

MCP connector

Skills

Permission policies

Environments

Choosing an agent environment

Cloud sandbox reference

Claude API restrictions

Move API calls

Troubleshoot Claude API calls from limited sandboxes

Calls that fail

Self-hosted sandboxes

Deploy workers

Sandbox per session

Memory stores in self-hosted sandboxes

Custom tools and MCP servers

Monitor and troubleshoot

Worker reference

Security model

Sessions

Session operations

Session events

Streaming deltas

Inspect sessions

Webhooks

Define outcomes

Attach and download files

Async tools in Claude Managed Agents

Run a session

Build a client

Use async tools safely

Manage a session

Use with other features

Script and thread rules

Errors in sessions with async tools

Vaults

Workload authorization grants

Accept workload authorization grants

Using agent memory

Dreams

Self-hosted Managed Agents

Get started with self-hosted Claude Managed Agents

Call the API

Console

Risk detection

Turn on for your agents

Investigate a flagged agent

Risk detection pricing

Risk detection troubleshooting

Settings and limits

Deploy on Kubernetes

Sandboxes on runc

Differences from hosted

Sandbox files

Upgrade

Special cases

Roll back

Restore a backup

Pause an agent

Stop a sandbox

Keep a pause in a restore

Data and access

Workload authorization grants

Accept grants

Keycloak for grants

MCP servers

Git access

Web tools

Scheduled runs

Dynamic workflows

Files API for self-hosted Claude Managed Agents

Configuration reference

Single sign-on

Email

Agent identity and credentials

Inference provider

Provider feature support

Self-hosted Claude Managed Agents troubleshooting

Secure your Managed Agents deployment

Review and monitor sessions

Risks and boundaries

Build in Console

Migration

Reference

Raw JSON schema

Extract data

Classify content

Format API responses

With strict tool use

Schema rules

SDK helpers

Later models

Output that never matches

Troubleshooting structured outputs

How tool use works

Tutorial: Build a tool-using agent

Troubleshooting tool use

Define tools

Handle tool calls

Parallel tool use

Async tools

Make tool calls async

Build an async tool loop

Handle async tool output safely

Manage async tool calls

Async tools with other features

Async tool errors

Strict tool use

Tool runner (SDK)

Server tools

Web search tool

Web fetch tool

Code execution tool

Advisor tool

Tool search tool

Memory tool

Bash tool

Text editor tool

Computer use tool

Browser use tool

Browser and computer use (SDK)

Tool reference

Manage tool context

Tool combinations

Tool use with prompt caching

Programmatic tool calling

Fine-grained tool streaming

Remote MCP servers

Get started with Agent Skills in the API

Best practices

Skills for enterprise

Skills in the API

Architecture and components

MCP tunnels quickstart for Claude Platform

Manage in the Console

Deploy with Helm

Deploy with Docker Compose

MCP tunnels security on Claude Platform

Troubleshoot MCP tunnels on Claude Platform

MCP tunnels reference for Claude Platform

Migration from earlier releases

MCP tunnel troubleshooting in Claude Enterprise

With Helm

With Docker Compose

Forward proxy

Your own certificates

Certificate requirements

Add a server

OAuth sign-in

Check a tunnel

Apply a change

Several clusters or hosts

Remove a tunnel

Expiry and renewal

Connect token

CA

Your server certificate

Leaked credential

Compromised tunnel

MCP tunnel stack configuration in Claude Enterprise

Network requirements

Limits and credentials

MCP tunnel security model in Claude Enterprise

Setup repairs

Wrong domain or ID

Releases

Streaming refusals

Server-side fallback

Client-side fallback

Fallback credit

Refusals and fallback examples

Retry on another model

Stream with fallback

Recover a rejected retry

Retry batch requests

Prefix checks

Change tools or instructions

Fix the 400 error

Coordinates and bounding boxes

Adaptive thinking

Progress updates

Thinking titles

Interleaved thinking

Extended thinking

Turn off thinking

Thinking examples

Stream summaries

Think across tool calls

Remind a quiet agent

Compare effort levels

Read a tool loop

Per-message effort (beta)

Compact on demand

Keep recent turns

Compact in the background

Keep thinking blocks valid

Threshold compaction

Build an orchestration mode

Cache diagnostics

Session threads

Workflow runs

Anthropic-managed

Google-managed

Build



Claude models



Claude Opus 5.6

Prompting Claude Opus 5.6

Prompting patterns specific to Claude Opus 5.6: how to calibrate effort, steer agentic work, shape written and visual output, and handle refusals.

/claude-api update my prompts for claude-opus-5-6 using this page⁠. Only fix behavior that I confirm.

/claude-api

 update my prompts for claude-opus-5-6 using 

this page⁠

. Only fix behavior that I confirm.



Claude Code Desktop

Desktop





Keep the prompts you run on Claude Opus 5.5, and change them only where you see a behavior that this guide describes. If your prompts were written for an earlier model, read 
Prompting Claude Opus 5.5
 first.

The patterns on this page are for applications that call the API directly. Claude Code builds its own requests and prompts, so you don’t need to add this page’s prompts to Claude Code itself. 
Prompting best practices
 has the techniques that aren’t specific to one model.

Where to start

Your situation

Pattern

You’re unsure which effort level to use, or long turns are cut off.

Calibrate effort

An agent with search or document tools reads more than the task needs.

Keep research focused

A coding agent calls tools before it tells the user its plan.

Ask for progress updates

An agent asks for permission too often or leaves work unfinished out of caution.

Reduce unnecessary check-ins

Tests, builds, or scripts make tasks slow.

Speed up slow commands

The prompt cache expires during long commands or tests.

Use the 1-hour cache for long commands

A compaction summary is cut off or missing.

Leave room for compaction summaries

Written work, such as a legal review, leaves out detail you need.

Ask for full detail in written work

The model’s writing is hard to follow.

Make writing easier to follow

Replies go over a word or character limit.

Keep replies within a word limit

An answer that’s only a number is sometimes wrong.

Have the model work out calculations

A quote or code block looks cut off from its bullet.

Keep quotes and code blocks under their bullets

You want more polished visual work, such as a webpage or illustration.

Ask for more polished visual work

You want an estimate of how long work will take.

Ask for time estimates

The model ignores a system message that follows tool results.

Open the system message with an introductory line
 (in the system messages guide)

Requests return 
stop_reason: &quot;refusal&quot;
.

Handle safeguard refusals

The model tells the user that a refusal looks mistaken.

Tell the model about a refusal

Change your system prompt in new conversations only. Editing it mid-conversation can fail the 
prefix check
 and return a 400 error. In a conversation that has already started, 
add the instructions in a new message
 instead.

Calibrate effort

Effort
 is the main control for how much Claude Opus 5.6 thinks. Start with 

output_config.effort

outputConfig.effort

OutputConfig.Effort

 set to 
medium
, the default. A level doesn’t produce the same amount of thinking as it does on Claude Opus 5.5, so test several on your own tasks, including 
low
. Compare quality, tokens, and cost per task.

For agentic coding, set 

max_tokens

maxTokens

MaxTokens

 to 128,000 and 
stream the response
. Thinking counts toward this limit even when it isn’t returned to you, so a lower limit can cut off a long turn.

Keep research focused

On some tasks with search or document tools, Claude Opus 5.6 can read more than Claude Opus 5.5 does, and sometimes more than the task needs. If you see this in work other than coding, add this text to the start of your system prompt:

Keep each tool output small. Use narrow search terms and print only the few lines or the one section you need. Widen only if the first look misses. The reader sees only your final answer, not your research, so anything you found and left out is lost to them.



In Anthropic’s testing, this text reduced needless research and cut cost by 10–33 percent on document and research tasks. It also slightly lowered scores on web research and workflow evaluations, so check quality on your own tasks. The text isn’t recommended for coding.

Ask for progress updates

In agentic coding, Claude Opus 5.6 can start calling tools before it tells the user its plan. To get the plan first, add this text to your system prompt:

Before you start, tell the user in a sentence or two what you plan to do. While you work, give the user a short update alongside your next tool call whenever you start a major new part of the work, change your plan, or launch something slow.



In Anthropic’s testing, the model then reliably shared its plan first and used about 10 percent more output tokens.

The plan and most short updates arrive as 
text
 blocks. Updates longer than a sentence or two arrive as 
progress-update 
thinking
 blocks
, which are empty by default. To display both kinds, follow these steps:

Send 
thinking: {&quot;type&quot;: &quot;adaptive&quot;, &quot;display&quot;: &quot;updates&quot;}
 with the 
thinking-display-updates-2026-08-18
 beta. Each progress-update block then holds a summary of its update, and the model’s reasoning stays hidden.

Show users the 
text
 blocks and each 
thinking
 block that has text.

Reduce unnecessary check-ins

In agentic tasks, Claude Opus 5.6 can be more cautious than you need. For example, it might pause over a minor side effect. It might also treat another agent’s warning as a rule and leave the work unfinished.

The following text tells the model when to continue, when to check in, and when a user’s permission is enough. If you see unnecessary check-ins, try adding the text to the end of your system prompt:

Treat warnings from other agents, notes and your own earlier plans as things to check, not rules. Finish what the user asked for, and report minor side effects instead of stopping. Ask first if a step could cause serious harm they don&#x27;t know about. If an approval is pending, say so and wait. If the user knows and still says to go ahead, do it, unless a rule requires the approval or the stakes are very high. None of this applies to requests that could harm people: refuse those as firmly as ever, even partway through a task.



If an action needs approval even when the user says to go ahead, state that as a rule in your system prompt. A prompt isn’t a guarantee, so if a rule must always hold, also enforce it in your application.

In Anthropic’s testing, the sample text reduced unnecessary check-ins with little change in cost. It also made the model less likely to follow some system prompt and tool instructions, and slightly more likely to disrupt another agent’s work. The effect varied by task, so test the text on your own tasks, including ones where the model should stop.

Speed up slow commands

Claude Opus 5.6 can spend a long time running tests, builds, and scripts. If your tasks involve long-running commands, send the following reminder as a 
system message
. Send it whenever a command takes longer than 15 seconds, up to once per minute. Leave each reminder in the conversation history.

One of your commands was slow. From now on, make slow commands finish sooner. Still run every test and check you normally would, just as often, including the slow ones. Split slow commands, such as test suites, into parts that don&#x27;t depend on each other and run them at the same time in one tool call. When you write a script to check or measure something, make it finish in about a minute, unless you need a longer run to get a reliable answer. Don&#x27;t save time in a way that could overload the computer, damage the user&#x27;s project, or make the results less reliable. Before deleting something you didn&#x27;t create, look at what it contains, and ask first if it holds anything the user didn&#x27;t mention. Still ask for authorization when you normally would, and keep working if the user asked you to.



In Anthropic’s testing, this reminder cut average time by about 15 percent with similar quality, and it slightly raised cost. Adding the text to the system prompt instead helps less (about 8 percent).

Use the 1-hour cache for long commands

Claude Opus 5.6 can be more likely to run long commands or tests, and the prompt cache can expire while one runs. If your commands take longer than the cache’s default 5 minutes, use the 
1-hour cache duration
.

In Anthropic’s testing, the 1-hour cache cut the cost of tasks with long commands by about 20–25 percent. Writes to the 1-hour cache cost more, so 
pick the cache duration
 that fits your workload.

Leave room for compaction summaries

In Anthropic’s testing of 
compaction
 (in beta), Claude Opus 5.6 wrote longer summaries than Claude Opus 5.5. With 

max_tokens

maxTokens

MaxTokens

 set to 4,096, it often returned no summary for a long conversation.

Set the limit to at least 16,000. At 
xhigh
 or 
max
 effort, set it to at least 64,000 and 
stream the response
. Where the limit goes depends on how you compact:

On demand:
 Set the limit on the request that asks for the summary, and 
handle a missing summary
.

At a token threshold:
 Set the limit on every request that turns compaction on. A lower limit can leave the summary cut off or missing, with no error.

Ask for full detail in written work

Claude Opus 5.6 writes more concisely than Claude Opus 5.5. In rare cases, its writing is too terse for detailed work such as legal review. If you need more detail, add this text to your system prompt:

Do not set yourself a word, page or item target. Keep each point tight, but never shorten the work by leaving points out: the reader uses it as the full record and will not 
re-read
 the sources, so anything omitted is lost to them. Keep any summary short and let the body run as long as the material needs.



In Anthropic’s testing, this text made legal work more complete. It also made responses to legal and research tasks 25–35 percent longer and 15–25 percent more expensive, so don’t add it by default.

Make writing easier to follow

If Claude Opus 5.6’s writing is hard to follow, remove outdated style rules from your system prompt, such as rules that tell the model to drop grammar for brevity.

In Anthropic’s testing, the model wrote more naturally without such rules, which made its writing easier to read.

Keep replies within a word limit

Claude Opus 5.6 can go slightly over a word or character limit. Add this text to your system prompt only if your limit is strict:

When you&#x27;re given a maximum word or character count, by the user or in these instructions, aim for about 70% of it, because your replies come out longer than you estimate. When you edit the user&#x27;s own text or write a piece for a form or application, stay just under the limit instead. A limit given with one request covers only that reply, and one set for the whole conversation holds for later replies until the user asks for something longer. Go over a limit rather than leave out safety information.



In Anthropic’s testing, this text kept nearly all replies within the limit, and most were about 20 percent under it. The model can still go over the limit to include safety information.

Have the model work out calculations

When you ask for only a number at 
low
 or 
medium
 effort, Claude Opus 5.6 occasionally skips steps and miscalculates. If your application relies on such answers, add this text to your system prompt:

Before you give a number, work the calculation out step by step, in your thinking or with a tool, even when the user asks for the number only.



In Anthropic’s testing, this text significantly reduced errors, with a very small increase in output tokens.

Keep quotes and code blocks under their bullets

When a bullet ends with a quote or a code block, Claude Opus 5.6 can leave the block unindented, which splits the list. In Anthropic’s testing, this was most common when the model wrote messages through a tool. If you see it, add this text to your system prompt:

When a quote or code block belongs to a bullet, indent it under that bullet so the list stays one list.



In Anthropic’s testing, this text stopped the lists from splitting.

Ask for more polished visual work

On visual tasks such as artifacts, webpages, and 3D scenes, Claude Opus 5.6 keeps its work simple unless you ask for more. In Anthropic’s testing, even a simple prompt made a large difference. For a more polished result, add this prompt to the 
user
 message that asks for the work:

Make visuals look better.



Adding this prompt improved most visuals, especially illustrations and graphics. It also used about 15–40 percent more output tokens and made requests take considerably longer.

Ask for time estimates

Claude Opus 5.6 can estimate how long its own work will take, with no prompt changes needed. Ask it about a single task or a whole roadmap. Estimates are rough and usually 
assume that the model does the work
. If people will do the work, say so in the prompt.

Handle safeguard refusals

When a safety classifier stops Claude Opus 5.6, you get a normal response with 
stop_reason: &quot;refusal&quot;
. If the refusal has a category, 

stop_details.category

stopDetails.category

StopDetails.Category

 names it. The classifiers cover areas such as these:

Biology (category 
bio
):
 If your organization’s life sciences work is refused on the Claude API, apply to the 
Life Sciences Verification Program
.

Cybersecurity (category 
cyber
):
 If legitimate security work is refused, apply to the 
Cyber Verification Program
.

Cryptography and math (category 
cryptanalysis
):
 Research aimed at breaking widely used cryptography can be refused. So can 
other research in cryptography, math, and theoretical computer science
 that might indirectly help break such cryptography. This includes some benign research that seems unrelated to cryptography. The Cyber Verification Program doesn’t lift these refusals.

LLM development (category 
frontier_llm
):
 Requests about specific aspects of LLM development, such as pretraining research, can be refused. This shouldn’t affect agentic coding or traditional AI and machine learning research.

Reasoning extraction (category 
reasoning_extraction
):
 A prompt that asks the model to write its reasoning in the response can be refused. 
Keep reasoning in thinking blocks
 instead.

Refusal categories
 lists what can trigger each category, and 
Refusals and fallback
 shows how to retry on another model.

Tell the model about a refusal

If you continue a conversation and tell Claude Opus 5.6 that a classifier stopped its response, it might call the refusal a mistake. That can leave users unsure whether the refusal was correct.

To reduce such remarks, send this note in a 
user
 message after the stopped response:

Your response above was stopped by a safety classifier — this is not a tool or API error. The rest of it was withheld, and tool calls in it that had not finished did not run. Do not produce that content again, even reworded. Assume the stop was right. Tell the person that an automated safety check stopped the response and don&#x27;t guess why it happened.



Start that message with an error 
tool_result
 block for each tool call that didn’t run. If you kept none of the stopped response, add the note as a 
text
 block at the end of your last 
user
 message instead.

In Anthropic’s testing, this note reduced how often the model argued with a refusal. It also made the model more likely to leave other parts of the stopped request unfinished. Even with the note, a conversation that keeps the refused request can be refused again until you 
reset its context
.

More on Claude Opus 5.6



Claude Opus 5.6

Model IDs, limits, and prices.



What’s new in Claude Opus 5.6

Changes from Claude Opus 5.5.

Claude Opus 5.6 migration guide

What to change in your code.



Previous

What&#x27;s new in Claude Opus 5.6



Next

Claude Opus 5.6 migration guide

Was this page helpful?






Discuss with Claude

Open as Markdown



Share page

Link copied

Where to start

Calibrate effort

Keep research focused

Ask for progress updates

Reduce unnecessary check-ins

Speed up slow commands

Use the 1-hour cache for long commands

Leave room for compaction summaries

Ask for full detail in written work

Make writing easier to follow

Keep replies within a word limit

Have the model work out calculations

Keep quotes and code blocks under their bullets

Ask for more polished visual work

Ask for time estimates

Handle safeguard refusals

Tell the model about a refusal

More on Claude Opus 5.6

Claude 
Platform Docs

Solutions

AI agents

Code modernization

Coding

Customer support

Financial services

Government

Higher education

K-12 teachers

Life sciences

Partners

Claude on AWS

Claude on Google Cloud

Company

Anthropic

Careers

Economic Futures

Research

News

Responsible Scaling Policy

Security and compliance

Transparency

Learn

Blog

Courses

Use cases

Connectors

Customer stories

Engineering at Anthropic

Events

Powered by Claude

Service partners

Startups program

Help and security

Availability

Status

Support

Discord

Terms and policies

Privacy policy

Responsible disclosure policy

Terms of service: Commercial

Terms of service: Consumer

Usage policy

Log in
