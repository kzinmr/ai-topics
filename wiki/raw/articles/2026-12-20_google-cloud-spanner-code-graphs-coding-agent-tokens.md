---
title: "Cut AI coding agent token costs with code graphs on Spanner"
url: https://cloud.google.com/blog/products/databases/cut-ai-coding-agent-token-costs-with-code-graphs-on-spanner
date: 2026-12-19
fetched_at: 2026-12-20
source: cloud.google.com
tags: [raw-article, ai]
capture_status: ok
---

# Cut AI coding agent token costs with code graphs on Spanner

> Source: https://cloud.google.com/blog/products/databases/cut-ai-coding-agent-token-costs-with-code-graphs-on-spanner

- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- Cut AI coding agent token costs with code graphs on Spanner | Google Cloud Blog 
- 

Databases 

# 
 Reduce your AI spend and accelerate coding agent development with Spanner Graph 

December 19, 2026 

- 
- 
- 
- 

##### Charlie Qian

Software Engineer 

##### Piyush Mathur

Group Product Manager 

##### Try Gemini today

The front door to AI in the workplace Try now 

 As AI coding agents become more central to software development, enterprise teams scaling them across large codebases face rising token costs. AI agents aren’t always spending tokens to do valuable work. Too often, agents spend tokens on inefficient, multi-turn file scanning just to find the right code. To address this, we are introducing Spanner code graph (SpannerCG), an open-source code-graph indexer and MCP tool. Based on benchmarks with large multi-file repositories, SpannerCG allows AI coding agents to use up to 50% fewer tokens and make up to 65% fewer tool calls. 

 SpannerCG builds code graphs of your repositories on Spanner, providing agents with precise code navigation and impact analysis through deterministic search and graph traversals. It connects natively via Model Context Protocol (MCP) to tools like Claude Code, Google Antigravity, and OpenAI Codex, keeping your source files entirely in your environment while storing graph metadata in your private Spanner instance. Setting up your code graphs only once provides token savings to every developer on your team, creating a significant compounding effect on token usage efficiency.  

### Why enterprise AI coding rollouts hit a token wall 

 Engineering leaders across the industry are equipping their teams with AI coding agents like Claude Code, Google Antigravity, and OpenAI Codex to accelerate software delivery. While results can look magical in small prototype repositories, when pointed at production enterprise codebases with hundreds of thousands of lines across microservices, organizations often hit their quota limits. To make a single safe change, an agent must first understand how the code is wired together. Using traditional file-search tools like grep, find , and full-file reads , agents often spend 40% to 60% of their conversation turns and token budgets just searching for code. This creates critical operational and financial bottlenecks: 

- 

 Premature token exhaustion and stalled workflows: Agents burn through tens of thousands of tokens just finding the right code, causing developers to hit usage caps, rate limits, or context ceilings mid-task, often before writing any working code.  

- 

 Compounding multi-turn token costs: LLM coding sessions are stateful. When an agent loads 50,000 tokens of raw files during early exploration, those tokens don't just cost you once, they are re-sent and re-billed on every subsequent conversational turn for the rest of the task (cached token cost). For an organization of hundreds of developers and thousands of agents, exploratory file scans can turn into massive, runaway token bills. 

- 

 Context dilution and blind edits: Flooding the context window with irrelevant files degrades model reasoning accuracy while still leaving the agent unable to see the true downstream "blast radius" or affected test suites across microservices before modifying code. 

### From file scans to graph queries 

 SpannerCG indexes repository syntax structures, symbol definitions, call paths, and cross-repo dependencies, and builds a queryable graph within Spanner. This provides AI coding agents with an interactive map of codebases. 

 When tracing execution flow, coding agents execute targeted queries against SpannerCG to retrieve precise code slices, caller chains, and impact paths, eliminating redundant file reads and reducing token consumption, tool calls, and non-deterministic responses. 

 Adopting SpannerCG provides six core advantages: 

- 

 Lower token consumption : By replacing multi-turn file scanning with targeted, graph-driven context retrieval, SpannerCG reduces input token volume across multi-turn sessions. In internal A/B tests comparing standard agent file search against SpannerCG across open-source repositories, SpannerCG allows AI coding agents to use up to 50% fewer tokens and make up to 65% fewer tool calls. (Savings varied based on codebase structure, language, model reasoning effort, and agent harness output limits.) 

- 

 Team-wide compounding savings : Once enabled for your repositories, every developer and all their agents benefit from the shared, indexed code graph, allowing organizations to scale development output within existing quota limits. 

- 

 Safer changes via blast-radius analysis : Identifies call chains, references, and test suites across multiple hops using compiler-verified bindings, providing clear visibility into change impact prior to modification. 

- 

 Zero-checkout cross-repository navigation : Scales across multi-repository architectures, allowing agents to analyze cross-microservice relationships without requiring local checkouts of large codebases. 

- 

 Enterprise code privacy and data sovereignty : Source code remains strictly within your perimeter. Parsing occurs locally or in your CI/CD pipelines, storing structural graph metadata inside customer-managed Spanner instances governed by existing security policies, encryption keys (CMEK), and regional residency configurations. 

- 

 Incremental indexing and centralized governance : Platform teams index repositories once in CI/CD. Incremental syncs ensure all agents consistently query the up-to-date repository state. 

### How it works  

 Getting your organization started takes just two steps: indexing your repositories in CI/CD, and connecting your developers' AI coding tools.  

#### 1. For DevOps and platform teams: Index and sync in CI/CD 

 Install the open-source CLI and point it to your Spanner instance as below. In this step, you can optionally pass SCIP files as well to benefit from compiler verified accuracy for graph construction. 

Loading... 

 # Install the official CLI
npm install -g @google-cloud/spannercg

# Sign in and configure your Spanner Enterprise instance.
gcloud auth application-default login
spannercg setup

# Onboard and index a repository (optionally pass --scip for compiler-verified references)
cd /path/to/your-repo
spannercg census
spannercg index --scip path/to/index.scip

# Commit spannercg.json config for the repo
git add spannercg.json && git commit -m "spannercg: onboard to shared graph" 

 To keep the code graph up to date automatically as pull requests merge, run spannercg sync in your CI/CD pipeline: 

Loading... 

 export SPANNERCG_SPANNER_PROJECT=your-gcp-project-id
export SPANNERCG_SPANNER_INSTANCE=your-spanner-instance-id
spannercg sync --scip path/to/index.scip 

 You can also configure these directly using the Terraform template . 

#### 2. For developers: Connect your AI coding agent 

 Once indexed, developers install the plugin in their coding agents: 

Loading... 

 # Google Antigravity
agy plugin install https://github.com/cloudspannerecosystem/spannercg/plugin

# Claude Code
claude plugin marketplace add cloudspannerecosystem/spannercg
claude plugin install spannercg@spannercg

# OpenAI Codex
codex plugin marketplace add cloudspannerecosystem/spannercg
codex plugin add spannercg@spannercg 

 Then open your agent and ask it to "Set up SpannerCG" to connect to your team's instance. Developers using other MCP-compatible coding agents can install the CLI via npm install -g @google-cloud/spannercg and run spannercg connect . 

### Get started today 

 Using SpannerCG you can help reduce your token costs, improve coding efficiency, and improve developer productivity while keeping complete sovereignty over your code. You can get started by installing the CLI/ plugin for your harness or trying out the codelab . Or you can explore the code by checking out the architecture, documentation, and contributing on GitHub . For individual developers, you can explore SpannerCG locally using the SpannerOmni Developer edition for 90 days. Posted in 
- Databases 
- Application Development 
- Spanner 

##### Related articles

Databases 

### What’s new in PostgreSQL 19, now available in Cloud SQL

By Naresh Gandi • 6-minute read 

Data Analytics 

### What’s new with Google Data Cloud

By The Google Cloud Data Analytics, BI, and Database teams • 42-minute read 

Databases 

### Optimizing token usage with semantic caching

By Chris Mague • 5-minute read 

Media & Entertainment 

### Why “fast wrong answers” break autonomous AI — and the right approach to fix it

By John Abel • 10-minute read
