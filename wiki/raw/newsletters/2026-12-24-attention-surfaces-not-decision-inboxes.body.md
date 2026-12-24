Hugo Bowne-Anderson and Eleanor BergerDec 24, 2026631ShareDecision inboxes have been popping off over the past week or two, sparked by demos like Savannah Feder’s Dream replacing AI chat threads with a ranked queue of decisions. As agents take over more tasks and execution, people who use them heavily end up making an insane number of decisions. Structuring that work, including how items are brought to you, at what cadence, and in what UX, is a real problem. Our argument is that it isn’t just about decisions, and it doesn’t have to be an inbox. It is about where you direct your attention, and what disposable attention surface your agent builds for you. An attention surface is whatever your agent puts in front of you to show what needs you next: an inbox, a board, a page you can click through.

Decision inboxes are directionally right, and we’re glad the conversation is happening. Our main concern with these products is that they are UX built for humans, when your attention surface is something your agent should build for you. What we actually need are tools and infrastructure that help agents build the right interface for each of us, not another one-size-fits-all UX. The real question is what we should build for humans, and what we should build for agents.

Source: Savannah Feder on Twitter👉 If you want to build a multiplayer AI organization where your team and your agents work together, with each person getting their own attention surface, come join us for our 4-hour Maven workshop, Build Your First Multiplayer AI Organisation, on 21 January 2027 (Early Bird: $450 USD through 31 December, 25% off the full price). Bring your own agents and we’ll build it live together. You can also check out all our upcoming workshops and courses here. 👈

Vanishing Gradients is a reader-supported publication. To receive new posts and support my work, consider becoming a free or paid subscriber.

Chat was always going to hit a ceiling because it scales linearly with human time. On High Signal in February 2025, Hugo asked how much economic value AI can deliver if every exchange takes up a human’s time. A ten-minute conversation can save you days of work, but if you have to prompt the model, read its answer, and decide what to ask next every time the work moves forward, how many of those conversations can you have in a day?

Moving the work to background agents removes one bottleneck and creates another. Ask ten agents to investigate ten questions overnight, and by breakfast you have ten reports. Even if you set aside the whole morning to read them, by report seven can you still remember which assumption in the second report would change your mind about the recommendation in the fifth?

As we wrote in We Built the Smallest Possible Multiplayer AI Organisation:

“Agents execute in parallel while humans review in series, which makes human judgment and attention the real bottleneck.”

Source: Hugo Bowne-Anderson, Foo Camp 2026Consider Eugene Yan’s example of two agents that both score 70%. One gets the same 70% of tasks right every time; once you know which ones, you can leave it alone. The other has a 70% chance of getting any given task right, which means you have to check every answer. As Yan puts it, “cost per task is a misleading metric; the scarce resource is human attention, not token cost.”

We have made the production of intellectual work dramatically cheaper. What have we done to the cost of consuming it?

In Anthropic’s December 2026 report on scaling agents internally, over 99% of public messages now involve an agent, and reading one week of agent output would take more than ten workweeks. Outside the labs, people are hitting the same wall. As Shayan (@ImSh4yy) put it on Twitter, “I’m seriously tired of reading LLM outputs... These fuckers just want to yap and I can’t stand it.”

Source: Anthropic, Scaling Agents (December 2026)One way out is to stop consuming agent output as walls of text. Ask an agent to return an interactive HTML page instead of Markdown, as Thariq showed, and you can compare designs side by side, click through a diagram, or leave feedback right where you want a change. Andrej Karpathy traced the broader progression from raw text to Markdown to HTML to interactive simulations, arguing that audio is the human-preferred input to AIs while vision is the preferred output, the “10-lane superhighway” into the brain. On the input side, he noted that neither audio nor text alone is enough: he wants to point and gesture at things on screen, just like working next to someone at a computer.

Hugo already works this way: “voice in, visuals out” (VIVO!), using a gaming controller and an editable canvas. Even the research for this article started as a transcript full of links that an agent turned into an interactive page with inline tweets, photos, and tabs to compare outlines.

Source: Hugo Bowne-Anderson, Foo Camp 2026Eleanor also likes talking to agents, but she wants something completely different back:

“For me, give me text, lists, tables, numbers, yes/no or multiple choice questions. Show me a canvas and I just feel seasick.”

Chat is a terrible default for working with parallel agents. With AI, two people working on the same projects no longer need the same interface: each of us can have a personalized view over the same underlying information.

When the decision inbox debate blew up on Twitter, Maggie Appleton argued that making the pattern work is blocked on agents getting better at clear, concise writing, visual explanations, and graphic design (”hierarchy, vis comm, boiling info to its essence”).

We don’t think any of this is blocked, based on our own work and that of our friends, collaborators, clients, and students. Eleanor has been running her own attention inbox (Flashboard) for almost a year: her agents pull work from other apps into a single flat list, and when she wants new functionality, she asks her agent to add it. By the time Hugo wakes up, his chief-of-staff agent has already read his email, checked his priorities, and proposed how he might spend the day.

Neither of us has run out of work to do ourselves. What has shifted over the past year is the balance: less time executing tasks, more time deciding which work is worth doing.

Most people don’t know what they can even ask their agent to build. Here is a menu of patterns people are already using today:

A single attention inbox: Agents push items from across your apps into one prioritized queue you work down to zero.

A multi-column project board: One column per project so you can weigh competing priorities side by side.

Generated HTML responses: Ask your agent to return an interactive page instead of Markdown (as Thariq showed) when you need to compare options, inspect data, or click through a diagram.

An interactive canvas: Collaborate with your agent directly on editable HTML or a marimo notebook (see Vincent Warmerdam’s guest dossier on Show Us Your Agent Skills).

In-context AI HUDs: Geoffrey Litt’s spellcheck analogy, where help and decisions appear right inside the document or tool you are already working in.

Source: Geoffrey Litt, Enough AI Copilots! We Need AI HUDsA spatial or game-like map: Harj Taggar found that traditional queues and to-do lists didn’t work for tracking all the open loops from his OpenClaw setup, so he had an agent turn them into a 3D Civilization-style game.

A world you can fly around: When Opus 5.6 came out, Hugo used it to build 37 apps and games in one night, then asked it to put them all on an island he could explore.

An LLM wiki: A structured, agent-maintained knowledge base for people who like browsing linked pages (see Andrej Karpathy’s LLM Wiki).

Which of these would you try first, and what have you already built that we haven’t thought of?

Hugo flying around the island his agent built to hold the 37 apps and games he made in one night. Explore it yourself and click anything to play it ☝️

Source: Eleanor Berger, Orchestrating Real Work with Always-On Agents (December 2026)The inbox-zero or attention inbox pattern is useful because it strips away cognitive load and gives you and your agents a simple loop to adapt. Compare it to an LLM wiki or a deeply structured workspace: for some people, anything with a lot of internal structure adds cognitive load, because you have to mirror that structure in your mind. The board UX helps because you leave the deep structure to the agents, and you just need to look at the next thing to do or decide.

Eleanor works her single inbox down to zero and snoozes anything she can’t deal with right now, forgetting about it until it comes back.

But a single inbox isn’t the only way, because we all process information and make decisions differently. Eleanor tried project swimlanes and dropped them because she can only think about one thing at a time. Hugo prefers a column per project so he can weigh competing priorities side by side.

“In how we work with information, we’re like different species, almost. We don’t need the same surface. We need the same information, we need the same context, but in a different presentation and different interaction pattern.”

Source: Eleanor Berger, Orchestrating Real Work with Always-On Agents (December 2026)Traditional software forces everyone in an organisation into the same rigid interface. With agents, you can split the two layers: keep the underlying context shared and durable in markdown files, Git repositories, and databases, where both humans and agents can read and write to it, and let the interface on top be ephemeral and personalized to each person’s brain. As Eleanor puts it, the context is the head of the organization. Both of our views read from the same underlying model with parity between what we see and what our agents access via APIs, MCP, and GitHub, and when a decision needs both of us, our agent puts it on the meeting agenda in UBIK, the shared workspace and agent we built for the two of us, so we can settle it together.

Source: Hugo Bowne-Anderson and Eleanor Berger, We Built the Smallest Possible Multiplayer AI OrganisationA common objection to attention surfaces is that they just become another focus-depriving notification stream, and that AI can’t reliably rank what matters. In practice, an inbox doesn’t have to ping you at all. Hugo’s setup stays quiet unless something is critically urgent; he checks it when he is ready. With shared context (his business lives in a monorepo the agent can reason over) and regularly updated skills, agents learn quickly what matters and can attach evidence for why one decision sits above another. And when the nature of Hugo’s work changed, his old inbox stopped fitting, which is the reason to keep the surface disposable.

Over time, the goal isn’t just to clear the queue faster, but to shrink it. Every time you settle a recurring call and write down the principle behind it, you extract yourself from one more loop. As our agents become more capable, which decisions should we even be making anymore?

Source: Hugo Bowne-Anderson, Foo Camp 20264. Teaching agents how to work with you“Move the work to the agents. It shouldn’t be part of the product. It should be part of how your agents learn to work with you.”

Eleanor’s motto is “stupid surface, smart agents”: keep the app plain and push all the adaptation to the agents. When an item lands on her board that takes too much effort to unpack, she doesn’t fiddle with app settings. She tells the agent that sent it: “Next time, give me this information in a slightly different format, or give it less frequently, or break it down for me.” The interface stays simple while the agents adapt to how she thinks.

That is why standalone decision-inbox products miss the point, and why the real question is what we build for humans versus what we build for agents. These apps are building UX for humans instead of building tools and infrastructure that help agents build UX for each human. It maps onto Grady Booch’s split between disposable and durable software and Jeff Huber’s 12-Factor Companies:

• Disposable software (build your tools): Your personal attention surfaces: inboxes, boards, canvases, and custom interfaces. Let your agent build and reshape these to fit how you think, rather than buying rigid off-the-shelf SaaS.

• Durable software (buy your infrastructure, own your context): The databases, cloud primitives, Git repositories, and shared context underneath. Buy the infrastructure, own your context so you avoid SaaS “data jails,” and rent your intelligence.

Han Chung Lee summed up Booch’s split as product engineering versus platform engineering. As product engineering turns into personal, agent-built surfaces, the UI stops being a moat. The lasting value shifts to platform and infrastructure engineering, and to the context you own underneath. You can already see this shift in infrastructure like Mitchell Hashimoto’s Rex, where blocks advertise multiple UI paradigms so the user chooses whether to view the same underlying state as a terminal or a native GUI.

We saw this firsthand while writing this post. Hugo loves Google Docs and assumed it was one of the few products he would keep using for years. The snag was that our agents could edit Google Docs, but couldn’t leave and resolve comments the way we needed. So in about an hour, we (our agents) built a headless version inside UBIK (one our agents can work in directly, not only through a screen), with just the top five features we actually use, where both of us and our agents work on the same draft together. As Eleanor put it, we didn’t build a minimal clone of Google Docs; we built the version of Google Docs we actually wanted.

Source: UBIK Doc Studio (co-writing this draft with agents)There is a real catch here: when you get your agent to build custom software for you, you can easily end up becoming your own sysadmin, and maintenance can be a real pain. That happens a lot less if you stick to KISS (”Keep It Simple, Stupid”): buy durable infrastructure, keep your personal surfaces simple and disposable, and avoid over-engineering them.

Source: Ink &amp; Switch, Malleable SoftwareThat also means what your agents learn about working with you cannot live inside one vendor’s product. When Hugo moved from Dot to Grokbot and then to Claude Duet, and when Eleanor moved from Hermes to Grokbot, neither of us had to start over. Because our assistants share context through our own GitHub repositories, the switching cost was negligible: Eleanor pointed Grokbot at her repo and was up and running in an hour or two. Ephemeral interfaces only work when the preferences, skills, and context behind them are portable and belong to you.

And this won’t stop at boards and canvases. As Hamel Husain noted on live multimodal models, people won’t be using a keyboard for many tasks. Aaron Ng is already testing invisible keyboards where a model infers what you meant to type even with your fingers in the wrong place. Hugo has been exploring bringing existing headless agents into mixed reality: keeping the agent and repositories on a server while interacting through voice, hand gestures, floating spatial panels, or even an embodied agent standing in the room (via projects like Incarna and ismail), with haptic gloves and augmented reality further out. You don’t need a new agent platform for any of that. The interface layer is going to keep mutating, which is one more reason to own your context and keep your surfaces disposable.

You can test this right now. Hand this prompt to your agent, have it interview you about the decisions you make and what gets in your way, and let it build a first version of your own attention surface. The full prompt is also at the bottom of this post.

Build things for agents, so they can build for you.

If your agent can build software that fits the way you think, why are you still adapting the way you think to fit someone else’s software?

👉 If you want to build a multiplayer AI organization where your team and your agents work together, with each person getting their own attention surface, come join us for our 4-hour Maven workshop, Build Your First Multiplayer AI Organisation, on 21 January 2027 (Early Bird: $450 USD through 31 December, 25% off the full price). Bring your own agents and we’ll build it live together. You can also check out all our upcoming workshops and courses here. 👈

Vanishing Gradients is a podcast, workshop series, blog, and newsletter focused on what you can build with AI right now.

Share this post with a friend or colleague who would find it useful.

Subscribe to the Vanishing Gradients YouTube channel.

Thanks for reading Vanishing Gradients! This post is public so feel free to share it.

Aaaaand here’s the prompt for your agent right here:

Build me a personal attention surface where my AI agents and apps can send updates, alerts, digests, and items that need my attention, and where I can review what matters, respond or act, and hand work back to an agent.

The goal is an owned, low-upkeep surface outside any single chat thread or vendor. Do not start coding right away. Work through the four phases below in order.

Before asking any questions, run a fast, lightweight, read-only scan of what you already know about me and my environment:

Stay within normal accessible paths, skip deep home-directory crawls, and never display secrets, tokens, or private message contents. If some areas are inaccessible or sparse, simply note that and rely more on the interview.

Share a concise summary (5–8 bullets) of what you observed right before your first round of questions, and invite me to correct any wrong assumptions.

Design the surface with me in short, adaptive rounds (2–4 related questions per round) until there are no material ambiguities left. Follow these rules on every round:

Once everything is clear, present a concise Build Plan summarizing the UX concept, data model, integrations, stack, hosting/auth, and an explicit v1 scope vs deferred ideas. Close with a confirmation question ((Recommended) to build it now, or adjust first) before writing code.

End with a concise, practical getting-started guide grounded in what you actually built (exact URLs, paths, and commands; never print secret values):