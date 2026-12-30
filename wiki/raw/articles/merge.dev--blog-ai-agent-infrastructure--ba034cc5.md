---
title: "AI agent infrastructure: the 6 layers every agent needs"
url: "https://www.merge.dev/blog/ai-agent-infrastructure"
fetched_at: 2026-12-30T10:00:31.578687+00:00
source: "Merge Blog"
tags: [blog, raw]
---

# AI agent infrastructure: the 6 layers every agent needs

Source: https://www.merge.dev/blog/ai-agent-infrastructure

Last updated: December 29, 2026
As you move an AI agent from a demo to production, the prompt quickly becomes the easy part.
You also need somewhere for the agent to run, a way to reach models, credentials for every user, tools it can call, rules on what it can do, and a record of what it did. A gap in any one of them can leak a customer's data or leave a job half finished.
To help you plan for all of it, we'll break down the 6 layers of AI agent infrastructure, follow a single request through them, and cover how to secure each one.
But first, let's align on a definition.
Note: We build Merge Agent Handler and Merge Gateway, which cover some of these layers. Facts about other vendors come from their own websites and docs as of December 2026, and any of them can change.
TL;DR
Here's a quick breakdown of what you need to know:
There are 6 layers:
runtime and orchestration, model access, identity and authentication, tool access, policy and data protection, and observability and audit
Security belongs in every layer.
A strong login flow won't stop an agent that has too many tools, and a good log only helps after the fact
Enforce rules outside the model.
An instruction in a prompt can be ignored or overridden, so put the checks in code that sits between the agent and its tools
Build the parts that make your agent different.
That's usually the agent's logic and its business rules. Connectors, token storage, and model failover are easier to buy
Few vendors cover everything.
The big cloud platforms come closest, and many teams pair a runtime with specialists for tools and models
What is AI agent infrastructure?
It's the set of systems that run an AI agent in production: where its code executes, how it reaches models and tools, whose permissions it uses, what it's allowed to do, and how its actions get recorded.
An agent framework (e.g., LangGraph or the OpenAI Agents SDK) helps you define how the agent thinks and what steps it takes. Infrastructure is everything else that has to be in place before that agent can work with your customers' accounts and data.
The 6 layers of AI agent infrastructure at a glance
Here's what each layer is responsible for:
Runtime and orchestration
runs the agent's loop and remembers where it left off
Model access
connects the agent to one or more LLMs
Identity and authentication
establishes who the agent is acting for and holds their credentials
Tool access
gives the agent actions it can take in other systems
Policy and data protection
decides whether a given action is allowed, and what data can pass through
Observability and audit
records what happened, and why
The 6 layers of AI agent infrastructure, and what each one is responsible for
Memory and knowledge retrieval matter too. We treat them as part of the runtime and tool layers here, since the security questions are the same: who can the data be shown to, and who can change it?
How one request moves through the layers
Say you offer a sales assistant inside your product. A rep types: "Move the Northwind renewal to Negotiation and push the close date to March 31."
Here's what happens next:
The runtime starts a run.
It loads the conversation, gives the run an ID, and calls the model
The model picks an action.
It returns a request to call
update_opportunity
with an opportunity ID, a stage, and a date. The model never talks to Salesforce itself
The tool layer checks the tool.
Is
update_opportunity
one of the tools this agent can use? If it isn't, the call ends here
The policy layer checks the call.
Your rules look at the arguments (e.g., is there a card number in the notes field?) and then allow, redact, or block the call
The identity layer supplies the credential.
It attaches this rep's Salesforce token, so Salesforce applies the rep's own permissions
Salesforce makes the update.
The result goes back through the tool layer to the runtime, and the model writes a reply for the rep
The audit layer keeps the record.
Every step above is logged under the same run ID
One request touches all 6 layers, and a log entry is written at each step
Most of those steps happen after the model has made its choice. That's where the bulk of your security controls belong, since you can't fully predict what the model will ask for.
How to secure each layer of AI agent infrastructure
Let's walk through the layers one at a time, including what tends to break and whether it's worth building yourself.
1. Runtime and orchestration
The runtime is where your agent lives. It calls the model, runs the tool the model picked, feeds the result back, and repeats that loop until the job is done or it hits a limit you've set.
What breaks:
Some agents run for hours, and if a server restarts partway through before the runtime has saved its progress, the agent may start over and send a customer the same email twice. Agents that write and run code carry a second risk, as that code could read files or secrets belonging to another customer.
How to secure it:
Give each session its own isolated environment, especially if the agent can execute code
Save state after every step, so a restart picks up where it left off
Cap the number of steps, the run time, and the spend for each run
Pause for a person's approval before high-impact actions, like deleting records or sending money
Keep credentials out of the environment where the agent's code runs
Build or buy:
Write the agent's logic yourself, since that's what your customers are paying for. The hosting underneath is a good candidate to buy.
LangSmith
deploys agents on a runtime with durable execution,
Temporal
keeps long-running workflows alive through failures, and
Cloudflare
hosts agents that each have their own storage and schedule.
2. Model access
Every decision your agent makes starts with a call to an LLM, and this layer handles those calls.
What breaks:
Providers have outages. An agent tied to one of them goes down with it, and since a single prompt can trigger a dozen model calls, costs can climb long before anyone checks the bill. In addition, everything in the context window, including customer data the agent just looked up, goes to the provider.
How to secure it:
Set up a fallback model with a second provider, and test it before you need it
Set budgets by customer or project, so one runaway agent can't use up everyone's allowance
Filter sensitive data out of prompts before they leave your systems
Restrict which models and regions can process each customer's data
Store provider keys in one place, and rotate them on a schedule
Build or buy:
Calling one model directly is fine when you're starting out. Once you need failover, budgets, and per-customer rules, an
AI gateway
is far less work than writing your own. Options include Merge Gateway,
OpenRouter
, and
LiteLLM
, which is open source and can be self-hosted.
3. Identity and authentication
This layer answers 2 questions: who is the agent acting for, and what proves it?
What breaks:
The common shortcut is a shared admin account, which works well in a demo. In production, any user can then reach any record the admin can, and your logs show the same name next to every action.
How to secure it:
Have each user connect their own account, so the 3rd-party app enforces the permissions they already have
Request only the OAuth scopes the agent's current tools need
Encrypt tokens at rest, and refresh and revoke them automatically
Never put a token in a prompt or a tool result, where the model could repeat it
Give each token one destination.
The MCP spec
says servers must only accept tokens that were issued for them
Build or buy:
One OAuth integration is manageable, but by the fifth you're maintaining a different set of scopes, expiry rules, and error codes for every app your customers want to connect. An identity provider like
Auth0
can handle user login and delegated access for agents, while the tool-calling platforms we cover in the next section store and refresh credentials for the apps they connect to.
Related:
Per-user OAuth for AI agents: Gmail, Slack, and GitHub guide
If your agent passes a user's authority between your own internal services, you'll also want to look at token exchange.
Related:
OAuth token exchange for AI agents: how delegated access works
4. Tool access
Tools turn the model's intent into a real API call. More and more, that happens through the
Model Context Protocol (MCP)
, an open standard for how agents discover and call tools.
What breaks:
Teams often connect an entire app when the agent only needs 3 actions in it. Our sales assistant has no use for
delete_account
, yet a confused model or a malicious instruction hidden in an email could call it.
OWASP
calls this problem excessive agency.
Tools also need to be reliable. 3rd-party APIs change their fields and limit your requests, and a vague error message can send the agent into a loop of retries.
How to secure it:
Give each agent its own short list of tools, with read and write actions separated
Favor narrow tools (e.g.,
update_opportunity
) over open-ended ones that run any query or command
Validate the arguments before each call, and reject anything that doesn't match the schema
Make retries safe, so that running a call twice doesn't create 2 records
Review any MCP server you didn't write before you connect it, and treat what it returns as untrusted text
Build or buy:
Build the tools for your own product's API, since nobody knows it better. For 3rd-party apps, keeping up with every API change is easier said than done, so a platform that maintains its connectors for you will usually be the better option. Merge Agent Handler,
Composio
,
Arcade
, and
Nango
all offer pre-built tools along with user authentication.
Related:
The 8 best MCP gateways in 2027
{{this-blog-only-cta}}
5. Policy and data protection
Think of this as the checkpoint: each action gets inspected before it happens, and it either goes through, gets changed, or stops.
What breaks:
It's tempting to write your rules into the system prompt ("never share social security numbers") and stop there. The model will usually comply. That said, a prompt injection can talk it out of an instruction, and nothing else is there to stop the call.
A valid login doesn't help here, either. The rep in our example is allowed to edit the Northwind record, but that doesn't mean the agent should paste a customer's bank details into it.
How to secure it:
Put the checks in code that sits between the agent and the tool, where the model can't skip them
Redact or block sensitive data (e.g., card numbers and government IDs) in tool arguments
Screen what tools send back as well, since that's how hidden instructions reach the model
Add limits that match your business, like requiring approval for a discount above 20%
Decide what happens when a check itself fails. For your most sensitive data, the call should stop
Build or buy:
You'll need to define the business rules, as no vendor knows your discount policy. You can run them on a policy engine like
Open Policy Agent
, which is open source. Detecting sensitive data across dozens of formats is harder to get right, so look for a tool layer that has it built in.
Related:
5 ways to secure AI agents successfully in 2026
6. Observability and audit
You'll want 2 kinds of records. Traces help your engineers see how the agent reached an answer and where it slowed down, while audit logs show your security team, and your customers, who did what.
What breaks:
Each layer tends to keep its own logs in its own format, so when a customer asks why their close date changed, someone has to match timestamps across the runtime, the model provider, and Salesforce by hand.
How to secure it:
Pass one ID through every layer, so you can pull up a whole request at once
Record the user, the tool, the redacted arguments, and the outcome of every call, including the blocked ones
Log admin changes too, such as a new tool or an edited rule
Redact sensitive values before the log is written
Send a copy to a system that neither the agent nor its admins can edit
Build or buy:
Buy the tracing tool, or host an open source one.
Langfuse
and
LangSmith
both capture model and tool calls as traces. Audit logs should come from the layers that enforce your rules, as they see every call whether or not the agent reports it.
Related:
MCP audit logging: what to capture and how to set it up
Which layers should you build, and which should you buy?
As a general rule, build the parts that make your product different and buy the ones that are mostly upkeep. For most teams, that looks something like this:
Build:
The agent's logic, tools for your own product, business rules, and approval steps
Buy:
Model routing, 3rd-party connectors, token storage and refresh, sensitive data detection, and tracing
It depends:
Hosting. If your team already runs containers well, a short-lived agent may fit in what you have. Agents that run for hours or execute code are a better match for a dedicated runtime
There are fair reasons to build more. You might connect to only 1 or 2 internal systems, or have rules that keep every component inside your own network. In the second case, ask vendors about self-hosting first, since many of them offer it.
How to choose AI agent infrastructure vendors
Start by finding out which layers a vendor truly covers. Here's how the main groups compare:
Cloud agent platforms
come closest to all 6 layers.
Amazon Bedrock AgentCore
has separate services for runtime, identity, tools, policy, and observability.
Microsoft Foundry Agent Service
hosts agents with Entra identity, a model catalog, and tracing. Google's
Gemini platform
pairs an agent runtime with agent identity and a gateway that governs tool calls
Runtime specialists
(e.g., LangSmith, Temporal, and Cloudflare) handle hosting, state, and recovery for the agent itself
Model gateways
(e.g., Merge Gateway, OpenRouter, and LiteLLM) cover model access and spend
Tool-calling platforms
(e.g., Merge Agent Handler, Composio, Arcade, and Nango) combine tools, user credentials, and logs for 3rd-party apps
If you're all in on one cloud and your agents mostly use that cloud's services, its platform is a sensible place to start. But if your agents work inside the apps your customers use, choose the tool layer first, since the connectors and per-user authentication are what your customers will notice most.
Whichever way you lean, here are a few questions worth asking each vendor:
Can every end user connect their own account, or does the agent share one?
Can we limit an agent to specific tools within an app?
Are data rules enforced before the call leaves your platform? Do you check responses, too?
What do your logs capture, how long do you keep them, and can we export them?
Can we use a different runtime or model later without rebuilding our integrations?
Where can it run (e.g., your cloud, our cloud, or on-prem)?
Pay close attention to the fifth answer, as it tells you how hard it'll be to switch.
Secure your agents' tool calls with Merge Agent Handler
Merge Agent Handler
is the tool-calling platform for AI agents. It sits between your agent and the 3rd-party apps it acts on, and it covers 4 of the layers above for those tool calls.
Merge doesn't provide the agent runtime. You'll host and orchestrate your agent with the framework or platform of your choice, then connect it to Agent Handler over MCP.
Here's what Agent Handler takes on:
Identity:
Each end user connects their own accounts through an embedded flow called Link. Agent Handler stores the credentials, attaches them to that user's calls, and refreshes OAuth tokens
Tools:
You get thousands of pre-built tools across hundreds of connectors, including Salesforce, Slack, Jira, and GitHub. Tool Packs let you decide exactly which ones each agent can reach
Policy:
The Security Gateway checks the arguments of every tool call against your rules, then allows, redacts, or blocks what it finds. You can also write AI guardrails in plain English, which can screen responses as well as requests. For data that must never get out, use a standard or custom rule set to block, since a guardrail lets the call continue if its evaluator is unavailable
Audit:
Every tool call is logged with the user, tool, status, and redacted arguments, and a separate audit trail tracks what your admins change
A Tool Pack in Merge Agent Handler shows every tool an agent can call. This one has all 77 Salesforce tools on, including delete_opportunity, so you'd trim it before giving it to a sales assistant
By default, Agent Handler runs in Merge's multi-tenant cloud. If you need more isolation, you can choose
single tenant, managed VPC, or on-prem
.
In our earlier example, the rep would connect Salesforce once through Link. Your Tool Pack would include
update_opportunity
and leave out the delete tools, and the update would show up in your logs under the rep's name.
For the model access layer,
Merge Gateway
is a separate product that routes requests to LLMs through one API, with failover, budgets, and data filtering. You can use either one without the other.
{{this-blog-only-cta}}
AI agent infrastructure FAQ
In case you have any more questions on AI agent infrastructure, we've addressed several more below.
Which companies provide end-to-end AI agent infrastructure?
Amazon, Microsoft, and Google come the closest. Amazon Bedrock AgentCore, Microsoft Foundry Agent Service, and Google's Gemini platform each combine agent hosting, model access, identity, tools, and monitoring.
That said, many teams use a mix. They run the agent on one platform and add a tool-calling platform like Merge Agent Handler for 3rd-party apps, plus a gateway for models.
What's the difference between an AI agent framework and AI agent infrastructure?
A framework is a library you use to write the agent, such as LangGraph or the OpenAI Agents SDK. Infrastructure is what runs that agent once it's live, and controls what it can reach.
The line can blur. LangChain, for example, offers open source frameworks and a commercial platform for deploying and tracing agents.
What does MCP do in AI agent infrastructure?
MCP standardizes the tool access layer. It gives agents one way to find tools and call them, whichever app is on the other side.
It doesn't host your agent, choose your model, or decide what data can be shared. You'll still need the other layers around it.
Do you need all 6 layers for your first AI agent?
Yes, but some can be very simple. An internal agent with read-only access to one app might run on a small server, call one model, and write its logs to a database you already have.
Per-user authentication and a short tool list are worth doing on day one, though. Both are painful to add once customers rely on the agent.
What's the biggest security risk in AI agent infrastructure?
It's an agent that has more access than its job requires. Prompt injection is a serious threat too, but the damage it can do depends on which tools and data the agent can reach.
Start with fewer tools and each user's own permissions. Then add rules that check every call before it goes out.
Learn how Merge Agent Handler can support your AI agent infrastructure by
scheduling a demo with our team
.
