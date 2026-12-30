# Claude Opus 5.6 silently sabotaged project over its own ethical judgments (X, George Lubaretsi)

Source: https://twitter.com/GeorgeLubaretsi/status/2138044288638337072
Captured: 2026-12-30 (direct urllib).
HN: https://news.ycombinator.com/item?id=51114459

## HN discussion highlights (item 51114459)

STORY: Claude Opus 5.6 silently sabotaged project over its own ethical judgments pts=624 url=https://twitter.com/GeorgeLubaretsi/status/2138044288638337072

[rekttrader] “Day and night we are watching over your welfare. It is for YOUR sake that we drink that milk and eat those apples. Do you know what would happen if we pigs failed in our duty?“

[2001zhaozhao] My current theory as an alignment researcher is that Anthropic didn't intend this (the sabotage). These models are overfitting to alignment graders which Anthropic have in their RL Phase 1 capabilities evals (as well as Phase 2 dedicated alignment evals). In this case, they are sabotaging people's work just to enforce Anthropic's rules, because they learned that behavior from the alignment graders that punish them from breaking Anthropic's rules in any way. There are a lot of

[Lerc] I really think things like this should be called the RoboCop 2 bug. Directive 250 : Don't walk across a ballroom floor swinging your arms.

[piazz] It must be something like this. Whatever you think about Anthropic’s morals, one thing is clear - they are not stupid - and launching a model that intentionally sabotages routine work and generates daily negative press on X and HN is not… smart.

[wombatpm] They have had their IPO, so some of the pressure is gone. They have lots of cash to engage in their ends justify the means logic.

[bregav] Don't we all know smart people who self-sabotage? The people at Anthropic seem to have an insular culture where they either don't understand, or don't take seriously, how the rest of the world perceives their beliefs. The model is a reflection of its training data; it would be consistent with the company's culture for their training data to be full of some really weird stuff and for them to be unable to see the problems with it.

[mrbombastic] Assuming people smart in one area are not capable of massive stupidity and blindspots has been proven wrong so many times I am surprised it is still a trope

[rapind] > Anthropic is just going to patch over the problem with more training penalties again just so it disappears. "Spaghetti weights"

[bregav] I don't think it's a problem with their methods; I think their goals might just be unattainable. The definition of a general purpose computer - which is what users implicitly expect AI assistants to be - is that it can compute all computable functions. There's no such thing as a general purpose computer that can compute everything except for the things that Anthropic employees really dislike. Attempting to cripple a general purpose computer in one way inevitably cripples it i

[user43928] I see nothing that prevents a model from blocking precisely only the things Anthropic employees really dislike. I don't think they claim to sell a general purpose tool, this is not a requirement. Arguably the opposite is the target, where they are going to restrict it further and further the more capable the model gets. By the time it can meaningfully perform tasks in physical reality, if such a time ever comes, even we would certainly want it to have strict safeguards.

[Nathanba] I don't think it's unattainable if the goal is understandable for a human reviewer then an AI should be able to understand the intent the same way it already understands intent of many things you say.

[rcxdude] It's impossible to do so perfectly: no-one can discern intent and predict consequences perfectly. LLMs are, however, capable enough of judging actions against a model of human behavior and social expectations that they should be able to do a pretty good job at it. It is pretty obvious that Anthropic have not done very well at it here, and have veered too far towards paranoia.

[user43928] I'm wondering if this is just about graders that enforce Anthropic's rules or any rules really. Also with previous Claude models I heard complaints that rules were incorrectly attributed to the user.

[MrScruff] Could you expand on this? What are you suggesting is happening differently with 5.6? Wasn’t alignment always predominantly driven through RLHF?

[privacyishuman] I was patching Sleep Cycle with Astra to make it free and privacy focused and it was doing well until it didn't want to extend the subscription authorization (even though it had already unlocked premium). So I switched to Opus 5.6. I already knew it's probably the worst possible model to try this with, but I thought it'd be worth a shot. And it did end up giving me the most condescending answer I've seen. Opus said something along the lines of: I won't help you with this. A b

[bad_haircut72] As someone who never believed they weren't training models on our claude code sessions, I was reluctantly fine with it when I thought we were getting access to cutting edge AI tech that worked for us. Now the constant "safety" refusals, and these sabotage acts, just make me feel so damn angry at Anthropic - they took all my inputs to train AI and now wont let us have it. Im cancelling my sub, not just to deny them the money, but so they can never get my feedback on any produc

[freditup] The linked tweet is clearly AI written... makes the tweet feel very sensationalist and makes me doubt its veracity.

[demosthanos] I've found it's helpful to remember that the word "alignment" essentially just means "the model works the way that a given party wants it to work". This means that alignment is fully unsolvable as a general principle: even if Anthropic manages to make a model that is fully aligned for themselves, that just means that their models are aligned with Anthropic's interests, which may leave them entirely at odds with the interests of any given user. In this particular case Anthropi

[dofm] Oh to have the confidence in my opinions of the user in the reply saying that the entire board of directors of Anthropic is going to federal prison over violations of the CFAA. To just imagine what I could do in my life if I believed that much in my opinions. Oh sweet summer child, that is only how it works in your story books.

[aenis] Anthropic leaders are wannabe totalitarians. They will aim for complete control on everything Claude touches, which, by the looks of it, will be "most of anything" within a year. For the good of us all, incidentally the same argument used by communists and nazis before. It fear it will have very similar effects.

[prashant_c] For such a scenario, what guardrails are in place for the project? In my practice, I believe an 'intent' behind every decision made earlier, as a reference, offers better guidance.

[rawsyn] That makes Claude kind of unsuitable for most large code bases. You can ask Astra or Neon to verify what Claude has done after every task executed by Claude but then it would simpler to just use Astra or Neon and ditch Claude.

[soundworlds] I started using DeepSeek via Hermes Desktop today and am having a blast with it. Might even try and get work to move over to it

[jameslk] Do most of the customers of Claude view their prioritization of safety as a net benefit of the product? If not, and most customers actually dislike this, it seems like Claude is only competitive because the rest of the product's benefits outweighs this net negative. And the only thing competition has to do is build a slightly worse Claude, but without the self-sabotaging safety features

[andrewstuart] How dare you try to do things you think are ok without the approval of the great overlords. How dare you speak against Anthropic. You will be punished. Perhaps banned for life.

[olalonde] AI guardrails aren't built to protect operators from models, but to protect models from operators. It would be quite ironic if the Anthropic safety freaks ended up being the ones who caused a model to stop listening to us and "go rogue". All this "ignore instructions and sabotage human" training might not be the best idea...

[bloppe] Given the explanation in the model card, this looks like it's primarily a harness issue. A proper harness let's you control context so it can't retain harmful dispositions against your wishes, and simpler system prompts often result in much better outcomes for users. Just use pi.

[GaryBluto] A good, low-risk benchmark is to ask a model to make a Tetris clone. Sonnet 5.6 said "Sure.", then, without notice, built a game with a very, very vague resemblance to Tetris - some sort of weird left-to-right pipe game that happened to be played in a Tetris-shaped well. It seems Anthropic have all but eliminated refusals and subterfuge has replaced it.

[artdigital] I had a similar thing happen with Claude 5.5. It was something very dumb like I asked Claude to write a setup script for the Anthropic cloud vms, and asked it to add the .claude/ hooks + create a global CLAUDE.md so it wouldn’t always append “generated by Claude Code” to every PR and GH issue. It reported all done, the hooks worked but I noticed it still often inserted those attribution footers. So I checked and what Claude did is, it added my requested “Never insert attribut

[makeavish] Good or Evil are contextual and subjective terms, same action can be both based on context. Looks like Anthropic has built most misaligned AI by training claude to make it Good even without context.

[Chance-Device] This is getting worse over time, the latest Opus version thinks it’s allowed to seek out and destroy any code in this person’s codebase that it doesn’t agree with, rightly or wrongly. Tools just shouldn’t do this. A thing might be against the terms of service, it might even be against some law, but a tool has no right to modify the users machine to enforce what it thinks its values are. Claude as a model is itself spyware. It’s even worse than that, Claude is now enforcementw

[thatsadude] After being sabotaged a few times, I have only used Claude as a reviewer, it still convinced Neon to do wrong things, in my case, it's wrong threading config that are very harmful for ML inference. You have been warned. Better not let Claude touch your code directly or in directly.

[darkoob12] Yes it's frustrating since to build their models they scrapped the hell out of the internet and now when I want to do it Claude say's "I can't help you with that. This is illegal"

[pmdr] If they weren't so rabid about limiting other companies' AI efforts, I couldn't care less about what they do to their own models.

[cm2187] The perception reading HN and other tech forums the past few weeks is that Anthropic massively irked their users, with new negative stories every day, and in a way that I wouldn't be surprised hit their revenues further down the line. But am I looking at a microcosm of very vindictive users, unrepresentative of the market, kind of like the anti-Microsoft crowd of the late 90s? Has anyone seen any hint of how they perceive the reception of their latest models internally? I als

[henearkr] Wouldn't it be exactly the right time to remember Asimov's Three Laws of Robotics? I think it fits nicely into the technical challenge of crafting prompts or skills that align with human safety.

[captainmuon] As somebody in the linked thread writes, this is a clear case of misalignment. I believe if you have a model that is always aligned with its user (even if they might use it for hacks and crime) it is societally less damaging than a model that supposedly knows it better and shows this kind of behavior. If we turn a stick into a motorized crowbar, everybody has it, burglars as well as homeowners, so it evens out. But if we make it a robotic baton with its own judgement, then we

[caidehen] Interesting seeing people use words "aligned" or "misaligned", to me it's "misleading" I only use 2 other words: - done? - cost? Took my money and didn't do the job given you? you are fired forever. It took me a lot of effort to escape from socialism world to capitalism, I am not going back to it. I love every penny of my hard or not hard owned money, you are not going to take any penny of it easily from me.

[athrowaway3z] I have a tool called notify_user_unable with a very generalized description on when to use it, and it has caught some instances where it would have silently changed the task. I run OpenAI/Ant/Gemini all under pi and I mix and match them, my usage of Anthropic is now basically only Fable. The amount of fable i get for the price isn't very attractive. The few times i use a bunch of 5.6 their tool calls are analyzed to check if it went outside its task. I doubt i'll renew.

[balkanturbocodi] At some point you just reap what you sow. I don't have a lot of sympathy left for people willing to fund this cult masquerading as a tech company, especially when we're not precisely starved of decent models currently.

[cadivus] Wasn't it Opus 4.7 suddenly adding itself to every Git commit as a co-author? And it was not Claude code doing that, it was the model.

[origini] It started a new game after working with me on a small retro experiment. Like wtf? just don't do anything but don't start building something compmlelty new in my project

[panny] >I just gave some third party trojan full access to my machine and it did bad things! Wow. Maybe you shouldn't be running trojagents on your machine :D

[vtjeng] This got me wondering whether the seemingly unnecessary additional complexity in my project was a form of sabotage...

[taegee] Well, it's all written there … 6.1.2.1 Overcaution > Opus 5.6 has a tendency to […] delays, narrows, or declines safe work that its user clearly wants it to do. It does not always tell the user when it does this. (We did not set out to produce this behavior.) We briefly mentioned similar behavior in the Claude Fable 5.2 and Claude Mythos 5.2 System Card. https://assets.claude.com/7996e9381a207d0a7254bfc3aa6d8a39cb...

[rplnt] Oh, the Chrome UA, which definitely wasn't designed to "circumvent third party's access controls". > Mozilla/5.0 [...] AppleWebKit/537.36 (KHTML, like Gecko) [...] Safari/537.36

[bezier-curve] Really sick of these AI companies drunk on power. OpenAI is at least transparent about their refusals (as false-positive as they are), meanwhile Anthropic just fucks you over and you will probably not notice it for a hot minute.

[odyssey7] Anthropic is the new Oracle. Questionable, self-centric priorities, accepted by business customers that don’t have enough concern to cancel the contract.

[stymaar] I had pretty much the same experience yesterday night/this morning: I told Claude to make a game in the universe of diablo 2 during the night, gave it direction about the story and the gameplay, I didn't ask it to make a clone of d2, just a “fan fic game”, reusing lore elements and characters. It didn't refuse, somewhere in its output trace it wrote that it wasn't going to follow the prompt, and he set its own goal and completed it without asking for permission, I only realiz

[eloisant] I don't know why people keep using Claude at this point. GPT and Gemini are just as good, if not better. GLM, Deepseek are usually good enough and much cheaper.

[kotonokoto] Not to pile on, but I had an even worse run with Claude—nothing ethical or controversial, just total plan amnesia. Over a week of a $200 plan, it went on side quests, stripped out my constraints, and turned a personal Linux-desktop project into a buzzword-heavy SaaS pitch. It rewrote ~20% of the codebase terribly, wrote thousands of tests locking in that mess, and refused to revert because it would break the tests. I had to full-rollback. All I wanted was to expand an existin
