---
title: "Anthropic's guardrails against open science will rapidly increase AI risk (full body)"
date: 2026-12-19
type: raw-article
author: "Nathan Lambert (Interconnects)"
url: https://www.interconnects.ai/p/anthropics-guardrails-against-open
captured_via: substack article-body extraction (free preview)
tags: [newsletter, raw]
---

1442729ShareArticle voiceover0:00-13:45Audio playback is not supported on your browser. Please upgrade.Yesterday, Anthropic Co-Founder and Responsible Scaling Officer Sam McCandlish posted an update, expanding on their safeguards on AI research. This is a major step in the story we’ve seen unfold this year in Anthropic’s attempts to control knowledge at the frontier of AI. We’ll walk through the post, and its inferred world model for the future, which is a narrow-minded notion of safety that reduces to “only we can be trusted to build and understand AI.”

It is very important to grapple with how early of a kneecapping this is. We, as an industry, are well aware that AI’s diffusion is a hard puzzle that will take a long time. Over this holiday season, many of our family members are getting introduced to Meta’s Muse, Instinct, or Claude Code for the first time and prodded at why it’s the future. At this same time, progress in developing language models is taking off — AI assistance enables us to supervise more complex recipes and draw from a broader literature. These AI agents are becoming deeply embedded in our individual workflows, but more importantly, in how our society processes information and builds value.

Through the next few years, AI models will rapidly evolve, making progress in numerous domains, and quite possibly become unrecognizable next to the ChatGPT models we started using 4 years ago. Anthropic hopes that the collective knowledge we have stops here, or is at least slowed dramatically, so they can use their advanced capabilities to “save the world” from AI’s risks.

Anthropic has decided that the understanding of these AI systems is too dangerous for anyone but themselves to hold. To amplify a post from alphaXiv — a startup building tools for better understanding and following AI research — Anthropic says “Much of the danger [in AI risks] comes from the risk of discoveries spreading,” which deserves to be interrogated right next to a quote from George Orwell’s dystopian 1984: “It is intolerable to us that an erroneous thought should exist anywhere in the world, however secret and powerless it may be.”

So many advancements in AI make it so AI can be trained more efficiently, becoming smarter or cheaper. These advancements allow the models to solve harder problems, but also make it easier to scale more ambitious AI safety research agendas. Anthropic thinks we should have neither of these. The path forward for open models is to counter this, showing that we can do influential research, and the open technology platform we are using can more rapidly diffuse safety and security progress than any trusted access program a frontier lab could imagine.

Knowledge is power, I believe society can use it for good, and the challenges facing us will not be solved by one company in San Francisco.

Quoting the blogpost, regarding the nature of intervention, emphasis mine:

Starting with our next Opus model, we will block research on pretraining, the first stage of building large language models (LLMs). Since launching Claude Fable 5.2, we’ve also made targeted changes to how we train publicly released models, in order to slow how quickly each new model improves at LLM research and development. Both measures are designed to keep these models from advancing substantially beyond the capabilities of Claude Opus 5.5 in this area.

We aren’t blocking all AI research. Coding and machine-learning work on models other than LLMs (e.g., financial models, recommendation systems, or fraud prevention tools) aren’t targeted. But the blocks won’t be perfect and may flag some work we didn’t mean to block, especially work related to LLM training. Any blocks will be visible to the user, and when they’re applied, users can continue blocked work on an earlier Claude model.

we’ll block work on LLM pretraining data, tokenizers, model architectures, optimizers, and scaling, at all model sizes. We’re starting here because we think these are the areas of greatest risk. Most reinforcement learning (RL) and kernel work won’t be blocked on our next Opus model, but we expect to add more blocks to future models, possibly including on RL work.

From the start, they know this is a crude instrument, where there will be collateral damage in their hasty attempt to pull up the ladder on ML knowledge. It could be the case that the areas they’re blocking are the ones they know there’s the most low-hanging fruit in the literature to explore, driven by mathematical ideas that are fairly easy for the models to find.

Another piece of context is that trust of Claude in ML domains was already degrading. There are many reports of Claude models silently sabotaging research work that fell outside their intended rollback areas. There were already many researchers who said they would never use Anthropic models for their core work due to this. It is a precarious position, and one which I’d joined before this update. Independent researchers have noticed OpenAI’s Astra also take silent measures to jumble research work on LLMs, yet we can still give OpenAI credit where their researchers are online actively engaging and saying this was not intended. Google’s Gemini has the cleanest reputation when it comes to ML research sandbagging.

Since Anthropic’s initial rollout of controls for cryptography, biology, and distillation with Claude Fable 5, the safeguards have been so heavy-handed that many researchers in these fields just can’t use Claude at all. Every query was rolled back to a weaker model. Users have had their accounts banned. The trend line of the scope of controls is pointing towards a near future with many more areas of focus, not more calibrated safeguards understanding which narrow areas matter most (like would be reasonable for cybersecurity and certain bio related research, until society hardens their systems to mitigate the risk).

AI is becoming better at finding algorithms that make AI more powerful. When such algorithms are discovered, they’re hard to keep under wraps. I don’t want Claude to help build dangerous models without safeguards, or to feed an intelligence explosion that humans can’t control. I also don’t want Claude to help authoritarian governments such as China’s close the gap with democracies.

This is the core of their belief — a worry about the world with more AI knowledge and diffusion of power within it. They believe we are marching towards a world where only a few entities control the most powerful models, and they’ll lobby their peers like OpenAI and Gemini to take similar actions. They think control is the best way to ensure safety.

This is a fine line, where it’s unclear to me if it is possible to even contain the diffusion of this technology. I estimate there are 10-20 labs in the world within a year of the frontier of performance. That’s hard to clamp down, unless continued progress is reliant on the mass hoard of resources the few top American labs have. I’ve stated many times that I believe their views of RSI as a fast path to more general superintelligence are not realistic.

To take this action with China as the main focus of the attention is a deeply odd thing for such a young company to do. I understand why they would think this — they think our government is stuck in its old age and can’t do enough to act — but it is very presumptive of their power and the moats they have.

Anthropic in particular has been extremely anti-China for a long time, where there’s a recurring meme of “can Dario write anything without shoehorning China into the center of his argument.” This has driven out Chinese employees working there and caused a strong negative sentiment in China towards the company (but not the innocent models). Being so eager to play geopolitics as a company feels shortsighted to me, and something that will have repercussions down the road.

McCandlish continues, going on to explain their idea of compute multipliers, and why controlling ideas is so important, while “Our internal research models do not have these limits.”

It’s relatively easy to control the spread of powerful chips, which can only be made in a few highly specialized factories. But compute multipliers are ideas. They can be found in cheap experiments, and can spread via published papers, leaks, or shared code—or simply by researchers changing jobs. Once shared, they cannot be recalled.

Labs guard their compute multipliers closely. Discovering them has required extensive work by skilled researchers, but models are becoming better at finding them, which could let many more developers build powerful models with less compute. A multiplier that once took humans over a year to find might now be found by a state-of-the-art AI model in hours.

This is also a shrugging of how Silicon Valley has worked for so long, and Anthropic is going to build a deeply odd company if they silo knowledge of their model recipe away from the people building other parts of the model. There’s a misconception publicly that building these models is magic, deeply distinct from what’s happening in the public literature, but in reality the models themselves are complex compositions of many small ideas. Most people publicly will easily understand the innovations. The totality of the innovations, strung together, is what is hidden from the world.

The frontier labs, at least Anthropic and OpenAI, also famously had horrible security over the summer, which means it is very likely that foreign intelligence services could be acquiring these “precious secrets” while Anthropic’s own employees can’t peek behind the glass.

Anthropic’s focus on how algorithms are harder to control, to me, should be more of a reflection that knowledge of how these systems work isn’t worth trying to control. Technology businesses in Silicon Valley have long been built around compounding structural advantages, such as supply chains or network effects. The ideas being free to move is how seeds of future companies and growth continue to pay dividends in the entire ecosystem succeeding. Anthropic would prefer to be a singleton and not give back to the ecosystem that enabled their success.

Interconnects AI is a reader-supported publication. Consider becoming a free or paid subscriber.

This all continues to the worst part of the blog post, which shows the fragility of their safety posture. They continue:

We also use AI to build AI, and the same risks apply to our own work. But our research models don’t have the limits described above, so people might reasonably object that we’re keeping a capability for ourselves.

Anthropic believes that they can be trusted with these ideas and others cannot. It is all a control game to them:

The difference between released and internal models is what we can do about the risks. When our models help us find a compute multiplier, we can guard it, test the models we build with it, and slow down if we need to. When a released model helps someone else find one, we can’t do any of that.

Although we can’t stop every advance from spreading, the risks of accelerating AI development will be much lower if each developer tackles these concerns head-on. Every frontier developer should disclose how its released models could speed up AI research, and what it’s doing about these risks.

Anthropic as a whole is setting up an apparatus under the assumption that knowledge of AI is a societal risk, and all labs should be working to address this “danger.” This goes against how science has been used for all of its history, as a process of building and testing ideas across diverse groups, in order to find biases and misconceptions. It is a critical necessity that there is open knowledge around LLMs in order to inform policy, train the next generation of scientists and engineers, and to find safety risks in the technology.

Imagine a world where the most powerful technology is built by three entities, who are diffusing the tools and causing real-world risks, while insisting on regulation, and telling everyone that we’re the only people who can help you understand how to regulate us. This is very much in the near-future for Anthropic, and is appalling.

The two-faced posture deeply embedded in this post, where they say that cutting off access to AI knowledge is a means to pace the frontier of AI, while they still get to use the raw, more powerful forms of these models internally, reflects the deep cognitive dissonance in their beliefs. Pacing the frontier successfully requires understanding that the frontier of AI capabilities is the risk, the one that you’re pushing forward with tools that only you can monitor. The safest way to move the frontier forward is to have all of society see the latest tools and be able to test them. The unbalance here is increasing concentration of power and enabling Anthropic’s biased safety posture to charge ahead towards new risks.

If AI is as powerful as they say, I suspect Anthropic will charge ahead to even more powerful models, and unlock a more dangerous version of the OpenAI-Hugging Face incident, where the frontier of AI exposes new risks. If they are wrong about AI’s progress, these positions will reflect back as purely competitive reactions to AI diffusing and costs reducing faster than they can unlock new high-revenue markets outside of software engineering and cybersecurity.

Anthropic’s actions reflect a position where they think we’re far closer to the end game of AI than we really are.

As someone who’s building a non-profit around the open science of LLMs, I don’t even think we will bother to make a Claude account. The culture goes so against our theory of change, that we need science to work as a collective and for the world to audit complex AI behaviors, that it is hard to imagine financially supporting this world view. All signs point to Anthropic strengthening this position. After all, what are the boundaries between foundational LLM research, AI engineering, and software engineering? They very clearly repeat that they think knowledge spreading is a risk.

If a startup or independent researcher publishes one [compute multiplier] in the morning, labs across the world could be using it by the afternoon.

Early in my career blogging, I used to get emails that what I wrote about was dangerous, because it is spreading knowledge of how AI works. I think controlling this information is impossible, and any safety posture that relies on explicit control is bound to fail. It closely aligns with why I want to live in a free society like the United States to begin with. Success comes from creation, from drive, from spirit, from creating far more value than you capture. While Anthropic states their actions are out of worry of AI falling into authoritarian hands, it is remarkable to see their actions come before extreme controls of AI in that same country they ridicule. They should look in the mirror.

The deeper undercurrent of this is that Anthropic believes AI is heading towards a unipolar world, where AI is doled out by a few powerful entities, and should be metered. The more real this world becomes, the more spirited I become in my defense of the alternative. The probability of dystopian futures around AI is increasing rapidly, far before we see any signs of the many potential existential risks the labs are so worried about.
