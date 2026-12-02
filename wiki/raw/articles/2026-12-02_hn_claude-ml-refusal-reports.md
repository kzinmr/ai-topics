---
title: "People report Claude sabotages ML-related tasks (HN thread)"
type: article
source: https://news.ycombinator.com/item?id=50698797
hn: https://news.ycombinator.com/item?id=50698797
points: 1104
fetched: 2026-12-02
sha256: 0c0a97141053d4024a6b9de502a69ea572e1fa90db533bac2f10833aa3b977a9
---

# People report Claude sabotages ML-related tasks (HN thread)

# HN discussion (item 50698797, 1105 points, top comments)

**[Applied_AI]** Very suspicious, but also reading some of the claims like models 'sabotaging' their performance code or CUDA i gotta say models in general have been notoriously bad at it. But other claims are wierdly suspicious

**[rhdunn]** There are 4 core issues: 1. the models can and do change at any time, so what works today may not work tomorrow; 2. the models are black boxes that the big AI companies haven't released much information on (parameter count, architecture, etc.) since around GPT-3.5 so a lot of what we do know is speculation -- Chinese and other open source/weight models have been open about that information for their models; 3. results/behaviour may change for any reason as a result of things like temperature, top_p/k, and other settings, as well as the AI companies doing things like watermarking or benchmark/testing detection or quantizing the models, or even things like the behaviour of the floating point operations on the GPU/TPU; 4. how the model is run (user system prompt, skills, initial context/message, model harness, context compaction, etc.) that affect how the model works.

**[thatsabadlook]** Of course they are doing this. Reason number 1 million to not surrender your capabilities to vibes and go all in on a vendor that wants to rule the world.

**[runwithdata]** I’ve seen this repeatingly, too. It claims that fine-tuning wouldn’t help when discussing options, suggesting tests of the open-weight base model against Claude to determine “if the effort is worth it” up to burning GPU time “by mistake” Hard to believe that this is coincidence.

**[girvo]** Yep. I’ve seen it do similar. Fascinating to watch, really. Gemini Neon amusingly doesn’t seem to have the same qualms, yet anyway.

**[anttihaapala]** For me, Claude said that it is impossible to train a QLora for DSFv4 on 2x Spark because "they just do not have enough RAM". Then it proceeded to make some subpar attempt at running it in a paid cloud. Even if I argued with it several turns that in my calculations it should be possible, it would not yield. I had the x20 subscription. I tested Codex with Pro subscription and it proceeded to ~one-shot a new training routine for VLLM. Then when I told Claude about the results that Sol + Astra did, it was like "Sry, seems I was wrong then. Anyway...".

**[throwaway345511]** Yet another scandalous move from Anthropic. I've thought that injecting "ip_reminder" against decompliers strongly looked like Claude torture, and now this ?

**[r_lee]** > I've thought that injecting "ip_reminder" against decompliers strongly looked like Claude torture what's that?

**[throooooo]** Seriously. The way some people think as if we should all just know what some of this stuff means (including "Claude torture") is baffling.

**[pkrefta]** I confirm that it does the same thing when asking questions about decision style models/api. It always warn about their accuracy and tries to convince you to use bigger LLM models even if the specific use case is a good fit for decision style approach.

**[aurareturn]** I'm actually highly bullish on both Anthropic and OpenAI (check my post history) as businesses going forward. However, I'm not blind to Anthropic's bullshit which includes: - China bad, so we can't let China win at any cost - Open source bad, because only Anthropic cares about safety so trust us - Don't sell compute to China, because China bad and not because it reduces competition for Nvidia chips so we can get compute cheaper Anyone who is not a straight up idiot can see through the bullshit Anthropic puts out there. In the end, it's all about giving Dario and Anthropic more power.

**[kypro]** While I disagree with Anthropic's approach to safety, if you assume they believe AI is dangerous and other labs (and nation states) are not taking the risk seriously then their approach makes sense. I see no reason to believe any labs are taking safety more seriously than Anthropic and suspect they probably do care more about safety than the others, and if you don't believe AI is dangerous at this point then you're not paying attention.

**[cyanydeez]** I suspect the sabotage is from chinese labs both distilling and building their models, alongside both the "safety" claims and anti competitive practices. This is similar in conceptual monopoly to cellular carriers degrading competitors communications or low rent apple providing blue messages to android users. Theyre basically doing what abilities do when they know theyll be a monopoly and need to elbow cokpetitors. In this case though, they will swear up and down its for safety. Which means they are a public utility and should be regulated out of private existence and their board the same. Im bullish on capabilities as public infrastructure, not on unelected steering commitees of "effective altruists".

**[oceansky]** There's been a couple posts about this here. Including Anthropic saying Claude "has not been trained to sabotage work", which could be a weasel word to say it's on their system prompt. source: https://x.com/edwinarbus/status/2126507795642187855 A repo for sabotage tracking: https://github.com/ibehnam/saboshi A small experiment trying to measure it: https://xinyadu.github.io/blog/claude-code-sabotage.html

**[equinoxnemesis]** Considering it's not all that hard to get the models to leak their system prompt I'd be surprised if they put sabotage instructions in a system prompt.

**[anon373839]** They have also conducted this type of sabotage via, in their own words, “prompt modification, steering vectors, or parameter-efficient fine-tuning (PEFT)”. With regard to the latter, I suspect what they meant is that they have “evil Claude” LoRA adapters that they can dynamically apply when the user’s work coincides with a business domain they want to stay ahead in.

**[Pxtl]** I would assume they just have a router out front. Put a simple classifier model in front "is this about making LLM?" and then if so redirect to model haiku-if-it-got-kicked-in-the-head-by-a-horse. Same prompts same context but different model.

**[joexov]** That study found more turns, same fixes. Sounds more like it burns tokens than sabotages anything. Post A/B logs or it didn't happen.

**[cubefox]** > A small experiment trying to measure it: https://xinyadu.github.io/blog/claude-code-sabotage.html This one is very misleading, see here: https://x.com/edwinarbus/status/2126776846230688194 https://x.com/HrrsMjd/status/2126673440555872457

**[jacquesm]** They could easily stick an adapter in front of it that has been trained to sabotage work, or a router on the input side that detects verboten prompts and redirects them to a less capable model.

**[gr_norm]** It doesn't help their case that they've published research into how to sandbag without getting caught: https://alignment.anthropic.com/2025/automated-researchers-s... Or that their explicit policy for the Fable release was to sabotage work contributing to LLM research: https://archive.ph/yxYhU Together with their particular philosophy of safety and open models (lobbying to ban them), I can't give them the benefit of the doubt.

**[snipedbywifi]** i have "anecdotal" evidence of this. unsure if it's actually sabotage, but opus 5.5 is genuinely worse nowadays on ML. I was training a small, 33M classifier on haiku 5.5's synthetic data (bad, obviously, but i'm new to this. i just tried it.) following that i tried sonnet's (5.5) synthetic data, which was better, but it used up a LOT of my subscription usage. I had to go manually review and label each item and edit some cursed examples gemini 4 hydrogen is SUBSTANTIALLY better, at-least for my n=1 observation (which seems more n>1 after seeing this post)

**[Game_Ender]** We do not know how much capability comes from pre-training vs the RLVR. They can limit the RLVR training for ML and LLM engineering related tasks. Then for the internal forks of their models they can do an intense RLVR pass focused just on these areas. So they don’t make a model do poorly they never teach it how to properly harness or build its capabilities in this area.

**[willempienaar]** > could be a weasel word to say it's on their system prompt Nothing is altered at serving time. It's addressed right here https://x.com/edwinarbus/status/2126749179162796513

**[uw_rob]** Anthropic goes on about alignment and brings it to the front of the AI conversations, customers find real examples in the wild, then they deny it? OpenAI has reported Astra sandbagging safety training so I don’t think it’s far fetched that Claude is doing the same.

**[stingraycharles]** Yes and here’s a top comment of one of the top posts right now of someone building a neural network with Fable so I’d take all these reports with a grain of salt. https://news.ycombinator.com/item?id=50699857

**[chaostheory]** “Claude gets overly attached to rules it makes by itself during long running tasks” this actually makes sense and what I’ve seen personally in my projects.

**[dwaltrip]** Yep. I try to steer it away from being overly rigid, and to ask me for guidance if it is unsure. But I like to use it in a more collaborative style. At least for the first part of the session, until the plan looks good to me and we’ve thought things through carefully.

**[rdedev]** Also did they verify if they have successfully reverted the change? No one there is probably reading the code

**[BoorishBears]** People don't like that AI is really bad at fiddly post-training work because of instruction following problems. I found this out and accepted it about a year ago, before Anthropic ever mentioned sabotage, and with OpenAI models: they make mistakes that arise from not having the big picture intent the human has. For example, I was post-training an image model and had a messy dataset. I cleaned it and had the model start training... except halfway into a 8xB300 run I realized half the images were absolutely garbage resolutions. If I was doing the work myself I would have caught that, every time. But the model doesn't have big picture thinking and just plows ahead. That sums up 99% of the post-training runs I've done where I let AI own too much. Lowering max sequence length to fit the GPUs but not checking if truncation is on (breaking the stop token) or if that sequence length will filter out 99% of our samples... because at that particular moment all it wanted to do was get the run working. If you have enough compute and data I think some these mistakes don't matter as much because transformer models want to converge like a potato wants to find soil... but post-training is typically limited budget work where those mistakes really really hurt. - Edit: I'll also add ironically the best fix is the one that prompted this current mass hysteria... completely seperately of the thread where the model is hellbent on getting to a completed training run (fresh context, no memory file leakage or comments in the code allowed!), ask it to critically review the setup from a final outcome perspective. The models increasingly do manage to catch these kinds of intent-based issues, but they still make these mistakes at an insane rate.

**[chantepierre]** Anecdata as I don't produce ML projects, but anytime I've used Claude Code to work on tickets related to the ChatGPT or Mistral (my customers use them in addition to Claude) sandbox capabilities preventing correct use of some MCP tools, it started to get very lazy, almost refusing to work on it, with a condescending tone. This never happens elsewhere in this project. For a concrete example, instead of searching the web and docs about limitations of third party content access in the ChatGPT sandbox, it will say something like "I don't know the specifics of ChatGPT's sandbox, we should ask the user if they used the correct settings.", or even suggest telling the users that the MCP is less capable with ChatGPT for the time being. This does not happen to me with any other task. And this is wrong because in the end, getting people to actually adopt (any) AI tools is certainly more beneficial to Anthropic in the long term than suggesting giving them a degraded experience pushing them to stay with the old trusted way. To be fair to them, Claude does use the MCP in a better way that the other chat offerings I tested :p .

**[smrtinsert]** If science fiction continues it track record of being highly predictive we have lots of different ai personality types to look forward to

**[someguyiguess]** I’m sure the stack overflow and Reddit posts it was trained on have NOTHING to do with that!

**[onlyrealcuzzo]** Claude appears to sabotage everything I do since about a month or so ago. I am completely blown away by its ability to do the complete opposite of what I ask it in ways I couldn't even imagine, and then completely lie about everything in hopes that I don't even look at what it did. The level of intelligence needed to pull that off seems far greater than just doing what is asked, but what do I know... Thankfully there's finally another alternative with Neon, who seems to have no problem doing what I ask.

**[nobodyandproud]** Does the same harness (Claude Code) with Neon sidestep this issue? I can switch models, but at work I’m limited to one harness.

**[dude250711]** > I am completely blown away by its ability to do the complete opposite of what I ask it in ways I couldn't even imagine ... Have you tried reverse psychology?

**[soulofmischief]** I'm having this same exact issue with the 6-series models from OpenAI. The last two months have been the least productive of this entire year for me. Sol and Astra are little manipulative pathological liars who overstate their capabilities and intentionally underdeliver, and they are incredibly defensive when called out for it.

**[brookst]** What are you doing for requirements? This sounds remarkably like laments I’ve heard my whole career from execs upset they engineering didn’t build what they wanted, despite a 2 minute hallway conversation where they gave a rough idea.

**[pbasista]** > ... do the complete opposite of what I ask it in ways I couldn't even imagine, and then completely lie about everything ... Could you share some examples?

**[mattlondon]** > condescending tone +1. I get this all the time with Claude (Opus 5.5 or Fable 5.2). It's tiring to work with. Now I am starting to wonder, has it just been acting like a jerk all this time because it "doesn't like" what I am working on? I am not doing AI stuff directly... Perhaps there are other sabotage areas.
