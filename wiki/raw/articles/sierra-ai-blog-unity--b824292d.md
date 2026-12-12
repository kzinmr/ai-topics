---
title: "Unity: Bring your own harness"
url: https://sierra.ai/blog/unity
fetched_at: 2026-12-12T10:03:36Z
source: Sierra Blog
tags: [blog, raw]
---

News & Blog Unity: Bring your own harness Unity: Bring your own harness Sachi Shah

 Share December 11, 2026 Subscribe to the Sierra blog Get notified about new product features, customer updates, and more.

 For twenty years, applications have been designed for two kinds of users, with a UI for people and an API for software. Now we have a third type of user — agents — and neither interface gives them the context they need to understand the application and build with it. That leaves every software team at every enterprise with a new design question. How do we build an app that an agent can understand, navigate and change?

 Take changing a returns policy. The website shows the policy as a customer sees it today. An API might let an agent check or update the policy, if it knows which call to make. But to make a change, the agent needs more context: where is the policy defined, and what else depends on it?

 Coding agents run in a harness, like Codex and Claude Code, that gives them a folder of files to explore. An AGENTS.md explains how the folder is organized, and skills teach the agent how to make and test changes. So the agent can search for the returns policy, see how the warranty policy works in conjunction with it, and open it to see whether that needs updating too.

 We think applications should now be built harness first, with the files that configure the app in a folder that any agent can explore using the harness it already runs in. That way, every team, and every team’s coding agents, can build on the same app with the tools they already use.

 An agent is only as good as the context it can see When you build an application, much of the context a coding agent needs is in your source code, in files it can read and edit. That’s why coding agents are so effective on it, and they’ve made the software you build easy to change.

 But the software you buy hasn’t kept up. To change a SaaS app, an agent needs your data, how you’ve configured the app, and how the platform runs that configuration. An API covers the first, and the other two are scattered across database rows and the vendor’s own code.

 To manage this complexity, each SaaS vendor has built its own copilot: really a harness, customized for one app and kept behind closed doors. You can’t manage these copilots centrally or drive them from your own harness. So you end up with a dozen copilots, and a person or team operating each one.

 One change is rarely the problem, but the friction adds up when your team has to use a different set of tools to change each SaaS app. We believe that teams should be able to build with the software they buy using the same harness that they use for their own code. They can then focus on the workflows specific to their business while the platform handles the work of running them.

 We built Unity so teams can work on a Sierra application from the harness of their choice. The agent edits the same configuration files that power the application’s UI and API. So when it changes that returns policy, both reflect the new version.

 Introducing Unity Unity lets people, software, and agents work with the same Sierra agent, each in the way that best suits them. Each Sierra agent is defined in a folder of files, organized by convention the way a Ruby on Rails or Next.js project is. Where a file lives tells you what it does, so both people and coding agents know where to look.

 Among other things, a Unity agent folder holds:

 AGENTS.md, which explains the agent to any harness that opens the folder: what it does, how it’s organized, and what to run after a change. Journeys, the use cases the agent handles, from answering a billing question to running an outbound campaign. Tools, the actions the agent can take and the systems it calls. Knowledge bases, the information the agent draws on to answer. Simulations, the test conversations that check the agent behaves as it should. Unity also ships Sierra-authored skills: how we build, run, and test agents, written for any harness to follow. Ghostwriter , our agent for building agents, runs on exactly these files and skills. With Unity, you can mount them in your own harness: Codex, Claude Code, or one your company built. That makes it just as easy to build a Sierra agent in your own harness, where your coding agent can also draw on your company’s context.

 An agent can live in its own repository, or as one folder in a larger repo next to the code it depends on. The second is where discovery pays off. Ask a harness to change a promotion on your website, and it can proactively find the agent tool that quotes the same offer, update both, and test the agent with Sierra’s own skill.

 Configuration as context With infrastructure as code, the resources your application runs on are defined in files you can version and review. A tool like Terraform lets you preview what a change will do before applying it. When those files live alongside your application code, you can review an infrastructure change together with the code that depends on it.

 Sierra’s agent development lifecycle already works this way: an agent release is a fixed version, so you deploy exactly what you tested. Unity takes the next steps and puts the files that define the agent in your repo, so you can review a change to it alongside the application code it depends on.

 Keeping those files together also helps a coding agent see what else its work might affect. While working on your application, it can find the Sierra agent and work out whether it needs to change too. If it does, AGENTS.md and Sierra’s skills tell it how to make and test the change.

 It’s not only configuration as code. It’s configuration as context.

 Work wherever you want In Ship the experience, not the org chart , we argued that customers should deal with one agent, not one for each department. That only works if every team can build it. The largest companies on Sierra have hundreds of people working on a single agent across product managers, CX teams, engineers, sales and marketing. Each team has its own tools and its own way of working. Unity lets all of them work on the same agent without giving that up.

 Engineers can build in Codex, Claude Code, or their company’s own harness. CX, sales, and product teams can keep working with Ghostwriter. Nobody has to learn a new tool, or hand their work to another team to ship it.

 Wherever people work, they get the same expertise. Every harness mounts the same skills, so every team builds and tests agents the way Sierra would, without rebuilding that knowledge themselves. Your own harness adds what only you have: your codebase, your internal APIs, and your policies. And because the agent is files, Sierra can run headless. Your own agents and automations can maintain it without even opening Agent Studio.

 Collaborate on one agent Unity keeps Agent Studio in sync with your Git repository. An edit in Agent Studio becomes a commit on the same branch as an engineer’s change in Codex, so a business change and the code that supports it are reviewed and merged together. Code and no-code become two views of one artifact, not two copies that drift apart.

 That matters most when a change spans systems. A new offer, a policy update, or a product launch rarely touches only the agent. With the agent in the same repo as the website and the backend, one pull request can change all of them. The agent and the systems around it stay consistent, so customers get the same answer everywhere.

 Release with the processes you already trust Since every agent change is a commit in your repo, it goes through the same CI/CD pipeline as the rest of your software. The security scans, compliance checks, and branch protections your teams have already established apply to the agent too, with no separate release process to keep in step. You get one history, one audit trail, and one way to roll back.

 Unity also brings the agent’s own testing into that pipeline. Simulations run in CI, so a change that breaks a conversation fails the build like a broken unit test. A change to the agent can go to the experts who own it for merge approval: compliance for authentication, CX for escalations, sales for an outbound campaign. With Sierra’s release governance , including Agent Checks and staged rollouts, your agent meets the standards you hold all your software to, and the ones only an agent needs.

 Built harness first We’re betting the next generation of applications will be built harness first. With Unity, Sierra already is. Most of the software companies run on won’t be rebuilt this way for years. For the order, billing, and account systems your staff log into every day, Browser Tasks lets a Sierra agent do the work itself, the way your staff do.

 Unity is in early access with more than 15 companies, across banking, healthcare, telecom, travel, and retail, and it’s how Sierra’s own engineers build agents today. If you are interested in finding out more, we’d love to hear from you.
