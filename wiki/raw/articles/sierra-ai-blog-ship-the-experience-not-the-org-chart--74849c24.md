---
title: "Ship the experience, not the org chart: The challenge with multi-agent systems"
url: https://sierra.ai/blog/ship-the-experience-not-the-org-chart
fetched_at: 2026-12-11T10:02:50Z
source: Sierra Blog
tags: [blog, raw]
---

News & Blog Ship the experience, not the org chart: The challenge with multi-agent systems Ship the experience, not the org chart: The challenge with multi-agent systems Pol Peiffer

 Ranna Zendon

 Share December 10, 2026 Subscribe to the Sierra blog Get notified about new product features, customer updates, and more.

 Departments were one of the great inventions of the twentieth century, helping companies scale to a size that was not possible before. Operations took the orders, finance handled billing, and support processed refunds, with each becoming more expert and efficient at its part of the business. Then specialized software was developed to make them more productive.

 But most customer experiences don’t fit neatly with one department or system, and that’s where friction creeps in. In tech, you hear about companies that “ship the org chart”, with each engineering team having its own tab in the product. Now some companies are building AI agents the same way: an agent for billing, an agent for refunds, an agent for orders.

 This raises three questions. How do you create one experience for the customer when the work and knowledge are split across teams? How do the teams behind a unified agent keep ownership of the policies and workflows they know best? And how does that agent finish the job when much of the work happens in systems that were never built for it? This post about multi-agent systems takes on the first question. 

 Multi-agent architectures Most architecture proposals look something like this:

 A central orchestrator takes the customer’s input, breaks it into specific tasks, and assigns those tasks to sub-agents. The sub-agents do the work with their own tools, knowledge, and guardrails. The orchestrator then combines the results and replies to the customer.

 This is a tempting architecture because it maps to what people already know, with each sub-agent responsible for one area of expertise, much like a team today, with its own roadmap, tools, and operating procedures. In theory, this gives you clear ownership and lets you scale each part of the system independently — a valuable goal. In reality, though, systems built this way can be surprisingly brittle.

 The agent swivel chair Say you’re building an agent for a retailer, and a customer reaches out to check on their order. The website shows it as delivered, but the customer says it’s missing.

 The orchestrator sends this to an “order management” sub-agent, which looks up the order and confirms it was marked delivered. It asks whether the customer checked with their neighbors. The customer says yes, they checked everywhere and now they just want a refund. This is usually where the problems start.

 Depending on how the work is divided, the orchestrator could send the request to a refunds sub-agent, which is a reasonable choice given the customer’s request. That agent checks eligibility and finds that the order qualifies for a refund only after it has been returned, which confuses the customer as they just said the order never arrived.

 So the orchestrator sends the issue back to the order management agent, which confirms the package was marked delivered. And so it goes on. This is what we call the agent swivel chair: on each turn of the conversation, an expert agent is asked for the answer, but no single expert has the full context to solve the problem.

 The microservices parallel It’s the microservices debate all over again. How far can you split up work before the cost of coordination exceeds the benefit of specialization? Sub-agents are to the orchestrator like microservices are to a workflow engine. A customer conversation becomes a distributed transaction across many loosely connected components. But with agents, the problem gets worse as any orchestrator will inevitably route some requests to the wrong place. Because no single agent has full context, a customer will get a confident response that’s subtly wrong.

 Why this happens In our experience building agents for large, complex businesses, the root problem is that customer conversations can’t be neatly broken into independent tasks. People ask multiple questions at once, they change their minds, they describe problems differently from the business. What each message means depends on what came before.

 So what looks like a refund request on one turn may turn out to be a delivery issue, a fraud concern, or a policy exception on the next. OK, you might say, just pass the full context and history to every sub-agent. In practice, that doesn’t fully solve the problem either because sub-agents don’t know about each other. A sub-agent can read the whole conversation and still have no idea what another agent checked, which rules it applied, or why it made the decision it did. Small differences in prompts, tools, or constraints can lead different sub-agents to read the same history in different ways. In one Anthropic experiment , groups of agents often reached the wrong conclusion when each agent had only part of the evidence.

 Context engineering: an alternate approach At Sierra, we take a different approach. Instead of splitting the work across agents, we build one agent and use context engineering to control what it knows at each point in the conversation.

 Think of a well-designed website or app. You open different pages as you go: product details, your cart, checkout. Each page shows you only what matters for that step but you never leave the website. You stay signed in, your cart comes with you, and nothing you did on one page is lost when you open the next.

 A Sierra agent works the same way. Each part of the business, such as orders, refunds, or payments, has its own journey, with its own rules, policies, and tools. The agent sees a journey’s content only when it becomes relevant, so it stays focused. Once the agent has seen something, it keeps it for the rest of the conversation.

 Here is the missing package again. The agent looks up the order and sees it was marked delivered. The customer says they checked with the neighbors. When the customer asks for a refund, the agent brings in the refund policy, but it still knows everything that came before. So it understands this isn’t a return. It’s a lost delivery, which the retailer handles differently. It checks whether the customer qualifies for a reship or a refund, offers one, and takes care of it.

 One agent does all the reasoning. It knows what it already checked, what it promised, and why.

 This matters most where the work is hardest In a bank, a question about a declined card can turn into a fraud check, a late fee waiver, and a payment from savings within three turns. In healthcare, a question about a bill is often a question about coverage, and sometimes about care. These moments need deep knowledge of each area at once: the rules, the systems, and the exceptions, all applied in one line of reasoning.

 That doesn’t mean giving up team ownership, which is the main reason companies reach for multi-agent systems. The returns team owns the returns journeys, the payments team owns payments, and a core team owns what every conversation shares: brand voice, safety rules, and identity checks. With Sierra, Sessions enable teams to build in parallel, with a teammate approving things before they change the customer experience. Before anything ships, Simulations let each team test its own journeys and ensure conversations that cross many teams’ journeys pass as expected. Every team gets the ownership a multi-agent system promises, and the customer never has to move between agents.

 If you already have multiple agents Most large companies don’t start from scratch. The fraud team built one agent, a delivery partner runs another, and the contact center has its own AI. No company replaces them all at once, and they shouldn’t have to.

 Sierra is built to work with those agents. It supports A2A (Agent2Agent) , the open standard Google started and the Linux Foundation now runs. Agents built on Sierra can ask other agents for answers, and agents on other platforms can ask them for answers or hand customers to them. For example, an Amazon Connect contact center’s AI agent can connect a phone call directly to a Sierra voice agent. That lets one agent own the conversation today, with the others answering behind it, while you bring their journeys in one at a time.

 A2A connects the agents businesses run. For the personal agents that people send on their behalf, Sierra and Meta are developing Poppy , the Personal Agent Protocol, with more than 100 design partners.

 Build for the conversation Multi-agent systems look like progress because they look like how companies are organized. But customers don’t experience your org chart. They experience one conversation at a time. Build for that, keep team ownership inside the agent, split the work only where there’s a real boundary, and connect the agents you already have so they answer behind the one that owns the conversation. In a world where anyone can rent intelligence, you win by owning the relationship, and what you know about each customer grows with every conversation your unified agent holds.

 Which brings us back to the second question. How do the teams behind a unified agent keep ownership of the policies and workflows they know best? In our next post, we’ll show how Unity lets every team build one agent together, without giving any of that up.
