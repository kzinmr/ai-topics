---
title: "Qodo reviews code 1.5x as fast with 50% fewer tokens"
url: "https://openai.com/business/customer-stories/qodo"
fetched_at: 2026-12-20T10:02:51.700268+00:00
source: "OpenAI News"
tags: [blog, raw]
---

# Qodo reviews code 1.5x as fast with 50% fewer tokens

Source: https://openai.com/business/customer-stories/qodo

As AI has transformed software development, code generation is happening faster than traditional review processes can scale, particularly in enterprises, where changes must align with complex systems, internal standards, and years of institutional knowledge.
Qodo
⁠
(opens in a new window)
was created to close that gap. Qodo’s first product, PR-Agent, was one of the earliest AI code review agents on the market. Four years later, Qodo has grown into a governance platform that helps enterprises adopt AI-driven development with confidence.
Qodo brings organizational context, codebase standards, and independent review to developers with the Qodo for
Codex
⁠
plugin. It also uses OpenAI models, including the
GPT‑6 family
⁠
, to investigate code issues. In its tests, GPT‑6 Sol had the best recall for finding bugs and rule violations, while GPT‑6 Luna had the best precision and lowest cost.
“When we moved from GPT-5.6 Sol to GPT-6 Sol, we saw an increase in the share of bug findings that our users acted on by about 20%.”
— Dedy Kredo, Co-founder and CPO, Qodo
For Qodo’s customers, the outcome that matters most is review accuracy, measured through precision and recall. High precision ensures that the issues Qodo flags are relevant and actionable, and high recall ensures that Qodo catches as many real issues as possible before they reach production.
To deliver both, Qodo continuously benchmarks new models on realistic pull requests with validated bugs and rule violations. Its evaluations check that a finding identifies both the issue and its location, and they record latency and cost for each review.
One such evaluation compared GPT‑5.6 with GPT‑5.5. “On our benchmark, OpenAI’s GPT‑5.6 cut token usage per review by roughly half and delivered reviews 1.5 times as fast as GPT‑5.5, while improving precision,” says Itamar Friedman, co-founder and CEO of Qodo.
Qodo also uses GPT‑6 Astra, GPT‑6 Sol, and GPT‑6 Luna to find bugs and identify violations of engineering rules during code review. GPT‑6 Sol and GPT‑6 Luna are its most-used production models, blended across fast, deep, and balanced review levels.
For enterprise code review, OpenAI’s availability through Azure alongside the direct API helps Qodo serve customers with existing Microsoft commitments and regional requirements. Qodo also cites OpenAI’s zero-data-retention terms as helping it meet the data-handling guarantees it makes to enterprise customers. Extended prompt caching helps Qodo manage the cost of reviews that repeatedly send large amounts of codebase context.
Qodo reviews millions of pull requests a month. To understand how useful those reviews are, it tracks whether developers act on its findings. After moving from GPT‑5.6 to GPT‑6, it saw a 20% relative increase in the share of bug findings that developers or reviewers acted on.
Enterprises using Qodo are saving engineering time and catching issues before production. Qodo reports that one of the world’s largest retailers uses its platform to save 450,000 hours a year, while a global financial software company saves more than 100,000 hours a year with Qodo. At a leading work management company, Qodo is used to catch more than 800 potential issues each month before they reach production.
Giving OpenAI models the context to review code
To review a change, Qodo examines the changed code alongside the surrounding system and engineering history. It checks whether the change meets its requirements, follows the team’s architecture, duplicates functionality, or affects other code that depends on it.
Qodo combines GPT‑5.6 and GPT‑6 models with its multi-agent architecture and Context Engine. “OpenAI provides the reasoning, and Qodo provides the orchestration, context, tools, verification, standards, and evaluation needed to apply that reasoning reliably across an enterprise,” says Itamar.
Each change is assessed for scope and risk, and then routed to specialist agents for context gathering, issue detection, security analysis, requirements validation, and standards compliance. Qodo adjusts models and reasoning effort so small changes stay fast, and riskier changes get deeper review. Redundancy and fallbacks keep reviews running through provider outages or load spikes.
The Qodo Context Engine gives agents access to code, dependencies, tests, pull request history, specifications, tickets, and engineering decisions through controlled, read-only tools. The agents investigate independently, and a judging layer verifies their findings and filters duplicate, low-confidence, or low-value comments. Qodo validates file paths, line references, and supporting evidence before findings reach developers, helping them trust and act on the feedback.
Bringing Qodo’s context and reviews into Codex
Qodo also brings its review capabilities into the coding workflow with the Qodo for Codex plugin. The plugin connects Codex to Qodo’s Agentic Toolbox, bringing organizational context, codebase standards, and independent review tools, so developers can use them in the same session in which they write code.
Before writing code, Codex can retrieve the rules relevant to a task and use codebase and pull request history to understand how the change fits into the wider system. Qodo can also review the plan Codex proposes, giving developers a chance to change course before Codex writes any code.
Once the implementation is ready, Qodo can review local changes and return actionable findings within the same session. Qodo’s PR Resolver can also bring pull request findings into Codex, where the agent can investigate issues, implement fixes, and run the relevant tests.
Qodo expects software development to increasingly involve specialized agents that write, test, review, secure, and deploy code. It aims to provide the independent review and governance layer between those agents and production, with shared context, engineering standards, and quality controls that determine what can proceed autonomously and what needs human review.
“I believe developers are essentially becoming managers and orchestrators of agents,” says Dedy Kredo, Qodo’s co-founder and chief product officer. As agents produce more code, he sees developers focusing on architectural decisions, potential risks, and the trade-offs that require human judgment.
Qodo aims to help enterprises scale review and governance alongside AI development, so they can move faster without sacrificing quality, security, or control.
Get OpenAI for Business updates
Product updates, practical guides, upcoming events, and more.
