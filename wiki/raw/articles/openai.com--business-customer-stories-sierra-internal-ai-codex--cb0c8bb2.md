---
title: "Sierra completes 3 months of work in 2 days with Codex"
source: "https://openai.com/business/customer-stories/sierra-internal-ai-codex"
blog: "openai.com"
date: 2026-12-05
type: article
scrape_status: "manual-recovery (blog-ingest unsaved)"
---

# Sierra completes 3 months of work in 2 days with Codex

Source: https://openai.com/business/customer-stories/sierra-internal-ai-codex

Sierra
⁠
(opens in a new window)
builds AI agents that help companies like DIRECTV and Rocket Mortgage deliver better customer experiences and grow their businesses. To put the same technology to work internally, Sierra built an AI platform called Pinecone to help transform employees’ everyday work.
Allen Chen, an engineer on Sierra’s AI Acceleration team, and his colleagues used
Codex
⁠
both to build Pinecone and to handle employees’ tasks within it. Three months after Pinecone’s internal launch, more than 90% of Sierra was using it.
“Codex has been there the whole way for us.”
— Allen Chen, Engineer, AI Acceleration, Sierra
Sierra knew how much work goes into building an agent harness, the software around a model that manages how it uses tools and carries out tasks, because the company had spent its early years developing one for its customers.
Allen says building an agent harness can take entire teams months. His team wanted to move faster by using an existing harness, freeing up engineering capacity for Sierra-specific features. Those included ways to keep internal and customer data separate and custom tools for testing and evaluating agents.
The team connected Pinecone to Codex’s agent harness through the Codex app server. Pinecone relies on the app server to manage tools, MCP connections and skills, start and stop threads, create side threads, and steer work in progress.
“We knew that we didn’t want to invest most of our resources in building something that already existed in open source that Codex had already optimized and made available as a great product for us.”
— Allen Chen, Engineer, AI Acceleration, Sierra
The team mapped out much of the sandbox infrastructure and product in a couple of days. Using the Codex app server, it had an end-to-end cloud agent running in just one week. The team then used Pinecone to accelerate further development.
Teams across Sierra now rely on Pinecone, including go-to-market, HR, finance, and agent development. Beyond supporting open enrollment and answering internal product and data questions, Pinecone generates meeting notes and agendas, helping teams prepare and stay on track. It also helps employees stay on top of code reviews and Slack messages.
As adoption grew, requests for features and reliability improvements followed. Pinecone was becoming essential to daily operations, and its permissions needed to keep pace. “Our whole company now depends on it,” Allen says.
Building role-based access control for Pinecone was essential but would require major changes throughout the platform. Allen needed to define roles and permissions, apply them at each relevant point, give employees a way to request access, and let administrators manage users.
He estimates that this work would have taken at least a quarter without Codex. Refactoring the entire product and manually checking that nothing had been missed could itself have taken weeks, before accounting for the code changes.
But with Codex, Allen says he completed the role-based access-control overhaul in two days. Pinecone and Codex helped him draw architecture diagrams and lay out the hundreds of steps. Once he approved the plan, Codex delegated work to sub-agents that produced the pull requests in parallel.
Allen then asked the Codex orchestrator to verify each pull request using browser tools in Sierra’s development environment. It returned a report with a testing matrix showing the scenarios it had checked. Allen directed the workflow through planning, implementation, and verification.
The two-day overhaul covered 80 permissions, major code changes, access-request and administration tools, testing, and rollout across Sierra.
“With Codex, I was able to output over a hundred pull requests and 50,000 lines of code and have it agentically verified with browser use all within just two days.”
— Allen Chen, Engineer, AI Acceleration, Sierra
Codex helped Sierra get Pinecone running quickly, and then helped Allen deliver the changes it needed as adoption grew. “Pinecone and Codex have completely transformed the way that everybody at Sierra works,” Allen says. “So it’s hard to imagine what work used to be like before agents.”
Get OpenAI for Business updates
Product updates, practical guides, upcoming events, and more.
