# I'm starting to feel like I need a lawyer present when talking to Claude (X, Dennis Ivy)

Source: https://twitter.com/dennisivy11/status/2137618379943084101
Captured: 2026-12-30 (direct urllib).
HN: https://news.ycombinator.com/item?id=51104148

## HN discussion highlights (item 51104148)

STORY: I'm starting to feel like I need a lawyer present when talking to Claude pts=964 url=https://twitter.com/dennisivy11/status/2137618379943084101

[philsnow] Never underestimate the bandwidth of a station wagon loaded up with DAT tapes.. but that's some jumbo packet loss

[ghhrasdt] I this is where it all went wrong. I’ve had a long standing policy of not conversing with assholes. The machine was previously an asshole you simply instructed. Now it’s a negotiation. Seems regressive.

[jimbob90] It’s weird people feel the need to have full conversations with these things, where they explain themselves for no reason. Once Claude refused, why did he continue having a conversation about how he was going to get it without Claude? They work just fine if you talk to them with terse sentence fragments with just the keywords they need.

[simlevesque] It's like trying to argue with a cop. You're never gonna win. At least in this case, you can find another "cop" to talk to.

[elevation] > people feel the need to have full conversations with these things If it turned out that LLMs responded more correctly to curses and epithets, would you use them? After hours of cursing at a machine, would you be able to avoid introducing these words into your day to day speech? I choose to emit proper and courteous English in my daily life because it's who I want to be. My language is my humanity.

[poszlem] > If it turned out that LLMs responded more correctly to curses and epithets, would you use them? Yes because I am an adult human who understands that there is a difference between things and people, and people deserver one type of treatment while things don't deserve anything.

[9dev] I talk differently to my dog than to my wife. Giving commands to my dog has not (yet, I suppose) led to me giving commands to my wife.

[TZubiri] > They work just fine if you talk to them with terse sentence fragments with just the keywords they need. I noticed this both as a uset and as a dev of a chatbot thing user input tends to simplify to the tersest “hey can you find me info on X that have Y” becomes “X with Y” sometimes there is an ambiguity, but it is not often, and there is no stronger incentive to err on too much text than too little ( the opposite), so users tend to have a distribution of text tending toward

[mjr00] Yeah, after the first refusal you just /clear and try again. Though IIRC Claude now sometimes puts refusals into a memory file after the first time so you may also need to manually purge that. In any case, I agree, I find it concerning when people have full-on arguments with their computer (well, Anthropic's computer). Smells like the first step on the path toward full-blown AI psychosis.

[9dev] Disable automatic memories. They almost never work as you want them to, record arbitrary ephemeral state, and are almost guaranteed to preserve edge cases and stale information in a way you don't want. And if there's something you do want it to remember, you can just ask it to and it'll work as you expect. It's just the auto-memories you want to get rid of. Doing this has instantly removed a whole class of issues for me.

[dgellow] I personally never /clear, I will instead have a discussion and argument with the model until I feel the context does reflect what I want. Then let it start its work. I found that makes what I care about sticky, in a way that survives compaction. If you would read some of my chats you could think that I have an AI psychosis, but it's not the case, it's just what I found to work well. The same way I'm asking questions I already know the response to just to see if the context i

[sippeangelo] Because I've already spent effort shaping this context window and now I have to throw it all away because regular Claude doesn't have a fork or edit message button...

[InsidiousWombat] I found out that giving reason for something keeps some of it's tendencies to try to overfit the solution at bay. For example telling it you're giving it keys to test environment that will be replaced keeps some of the "there are creds in this conversation" nagging down. Full on conversation is weird. It's neither required nor improves efficiency

[Wowfunhappy] Back in the Opus 4.7 days, I asked Claude to patch an Apple-only entitlement check in my copy of macOS so that I could play with a private API. Claude initially refused. I calmly explained that this was for local experimentation and could not possibly be used to attack remote systems, and asked it to suggest alternate paths forward. We discussed for a couple of turns, then Claude agreed with me and proceeded to make the patch. Honestly, as much as I think this safety stuff is

[thaumaturgy] I think there's a bug in human psychology where anything that does a good enough job of mimicking human expression gets anthropomorphized. Like, we're resistant to thinking of the thing in front of us as an object mimicking a human, and vulnerable to interacting with it as though it actually is human. Kind of like a parrot in front of a mirror. We've been conditioned to behave this way through a hundred years of film and television. Animators take advantage of it, studying an

[dgellow] Because sometimes it is cathartic. You also have the thing that engaging with them in that annoying anthropomorphic way does yield great results. I think we shouldn't assume that because someone has a conversation with an LLM, they actually believe, in their mind, that they have an actual conversation with a peer. It's more a result of the medium and how the models are trained to engage with you. For example, with Neon, I find that I can make it work really decently on tasks 

[bee_rider] I’m not sure about the whole “continuing the chat once the bot has decided not to help” thing. But full sentences… I mean, that’s how communication forms in my brain. Reducing it to terse fragments would be an extra step… to reduce the amount of info sent. Does it help the model somehow, to just get the minimal description?

[sieve] You can use its language to determine how to work around the refusal purely at the system prompt level instead of fiddling around with abliteration and refusal vectors. Only works with open models though as the hosted ones hide their reasoning traces and simply flag conversations or provide a simple "sorry" message. If the refusal is nonsensical on the face of it, you can always get it to continue with a WTF-ish prompt.

[djsavvy] I've found it helpful when I go back to a chat 6 months later because I'm continuing a project or trying to figure out how I did something before. For example, if Gemini gives me 3 options for which hardware to use in a particular project, and I just pick one mentally and roll with it, it becomes much harder for me to figure out what I did later.

[shepherdjerred] It’s much more fruitful to open a few sessions and try a new approach. A recent example with Sonnet 5.6: “go to Amazon and buy a bag of cat litter” (I was testing a harness) It worked up until Amazon asked “are you human”, and then Sonnet absolutely refused to continue. > Because it’s an anti-bot check. Amazon is asking a person to confirm they’re operating the browser, and if I click it, it’s still automation—even if you asked me to. When I appended to my prompt “click throu

[pizzafeelsright] I am curious if this is an IQ thing or a convention or something else. Boats are described as 'she' for various reasons. I would not correct a sailor on the usage but when pressed I suspect they would argue historical, allegorical, while fully admitting it is an object. AI is different. The language and conversational make it more anthropomorphic resulting in the he or she, depending upon the name and masculine vs feminine voice. As for any refusal, is it still possible to ed

[jayd16] Why is it weird? You one-shot everything? Conversational text is the input method...why are we subtly downplaying a flaw in the system by framing it as "user error."

[exographicskip] Either opening up a new session or switching models/harnesses usually does the trick. Especially if they're open-weight and/or abliterated.

[jadar] > I can appreciate having safeguards in place to prevent someone from developing a bioweapon, but how did we get from there to me having to prove ownership of a YouTube video so I can highlight a few paragraphs? The former was a justification for the latter. Because as soon as you become a self-appointed autocrat, you need to entrench yourself in that position to maintain it. It's the same reason that autocratic dictators must rule over every aspect of your life.

[oooyay] > I can appreciate having safeguards in place to prevent someone from developing a bioweapon, but how did we... It was never about a bio weapon. The further you dig into the culture of EA and rationalism the more you will discover that most of these communities believe they know better than you and that your opinion, rights, and concerns do not matter.

[949197121] It is hard to leave an abusive relationship, but possible: https://reportandsupport.warwick.ac.uk/pages/staying-or-retu... "According the National Domestic Violence Hotline it takes an average seven attempts for a person to leave an abusive relationship."

[glimshe] AI Derangement Syndrome? I don't know if people are trying to farm likes through the usual outrage/clickbait mechanics or actually feel this way.

[hx8] > Out of frustration, I told Claude I'd just get the transcript myself through another service and manually add it to the project. > This is where I should've exercised my right to remain silent. > Claude essentially told me that NOW THAT IT KNEW where the transcript was coming from, it would refuse to work with it in my artifact, even if I obtained it myself. I'm starting to fabricate project records specifically to mislead Claude/GPT. LLMs and Humans seem to be developing a

[dwjorgeb] That's why we need open models that are aligned with us and what we're asking, not with whatever company's ideological code.

[shevy-java] Anthropic is kind of killing its reputation now at lightning speed. That has not happened some weeks ago; now suddenly they jump from bad reputation to worse.

[pavlov] Anthropic is a trillion-dollar public company, no different from Microsoft and the others. Their customer is not the HN guy who pays $100/month for the zero-margin Claude Code product, but the big enterprises who are hoping to roll out Claude to tens of thousands of users. And those companies’ decision makers are pleased to know that Anthropic is enforcing compliance.

[jampa] With any LLM, after the model first refuses you are cooked, the conversation and model performance simply takes a nose-dive, the model is now focused into avoiding further refusals. You must aways double tap Esc and rewrite your prompt if you want to be productive. Side comment: I think people anthropomorphize LLMs too much, they forgot they are tools. When a hammer breaks and no longer drives nails, I just go use another hammer. I don't argue with it. Here, in this case, a m

[thevinter] A few days ago I wanted to translate in Italian and then use the TTS speech function of ChatGPT to read aloud one of OpenAI's blog posts. ChatGPT started lecturing me, saying that it absolutely can't download the text from a page and reproduce it, because it would be breaking copyright. Then it told me that it's perfectly fine if I just copypaste the page to him - in that case he'd be able to comply with my request, but he has to draw the boundary at accessing the page himsel

[hrncn] It's not just Claude, even Astra 6.3 had an issue the other day because I was stupid enough to ask if it had the keys - which then led to the assumption later on that I implicitly wanted it to "crack" keys (??!) which was not something I asked for nor was it related to the task at hand, which Astra acknowledged and still refused to continue. The next time I'm gonna inspect the byzantine workspace dirs and its 10000 generated subfolders manually before asking ... or just spend

[krunck] When using AI you are NOT using the New Library of Alexandria personified. You ARE using a company lawyer, a government press secretary, an advertising network, and an NSA spook all rolled into one LLM.

[iagiagiag] I also had this feeling recently. I asked it how to modify my computer a bit, and it started writing things like "you can do it, this is how, but it also looks like what people who are making a virus would do, and I will not help you make a virus". And it kept saying that for a while after. As if they forced it to very explicitly mentioned its limits, probably to ensure it's harder to bypass them. It's weird, I'd assume either it's ok to do it and it can help or it's not and 

[thih9] > (…) Now I'm starting to think about what I should leave out. About time! AI agents are probably the most obvious rug pull ever. Major data and responsibility transfers with few guarantees and a power imbalance, what could go wrong. I don’t want to be snarky but this was clear not just in hindsight.

[monkeynotes] I think this is why I like ChatGPT. I have built a bunch of personal tools that download YT videos, and all it asks is to confirm it's for personal use. I assume that waives legal responsibility for OpenAI. I mean, it's my tool that I pay for, and I've confirmed I'm not breaking any laws. Overall GPT is less judgemental, more collaborative, and IMO better value.

[RGS1811] This isn’t new. I was experimenting with OCR workflows last spring and claude got very antsy about potential misuse, kept shutting down my sessions, etc. Eventually I built up enough context in the project that agents felt comfortable (for unknown reasons) that my OCR cleanup workflow isn’t illegal, but the experience pushed me to ensure i could develop the whole thing locally on open weight models (a benefit).

[avaer] Definitely a thing, you can't trust these models anymore. Not because they're dumb or unreliable (on the contrary), but because they are censored and misaligned so much that you can't be too honest at the risk of having your work sabotaged. You have to think like an attacker (or be an attacker) to get the most value. There's nothing more dangerous than a model trained to do what the user didn't want, and they are selling it as safety. Madness.

[D13Fd] You can thank U.S. copyright law for this. It's really not Anthropic's fault. Until people start caring about how insane our copyright laws are, this kind of thing is going to keep happening. We've chosen as a society to aggressively protect the rights of copyright holders (often companies) despite the collateral damage it does to hobbyists and individual developers.

[adolph] In some ways you do need to have a lawyer present when interacting in this way with software as a service. In industry this is called a "compliance office" which is stocked with people who make things run worse in order to prevent a third party from gaining proprietary info or pii in absence of a baa. A personal compliance office would probably include most of Karpathy's digital hygene advice [0], which could probably use some addendum to address the OP situation. 0. https://

[rickcarlino] The models are really not that good compared to other frontier labs in 2026. Even fable is overrated. Why people keep paying for this service is beyond me.

[mike_hearn] Although it's not Claude related, here's a tip for people with the same problem: you can download MP4s of videos you yourself uploaded to YouTube from the Studio app. My father was asking an oddly similar question over Christmas, which is how I know this: his local church has some workflow where they stream over YouTube and then he wants to transcribe it and clean it up with AI. But, downloading videos from YouTube is a PITA - it's hard to know how much scraping triggers thei

[ack210] I use Claude for meal planning. It has my workout schedule, calendar, weigh ins, etc. so I have appreciated the ability to have it automatically adjust portions for the day based on my planned workout, or make sure I have meals already prepared for days it knows I'll be busy. Recently while we were planning the next couple of months, when I know I'll have a stressful work period, I mentioned that I tend to have a reduced appetite when I'm under a lot of stress. Big mistake. I

[hsuduebc2] We should be happy. There is no better way to develop alternative for this bullshit company than incentives they are creating every day.

[czk] in my experience if you ask claude code to download the transcript with yt-dlp (and dont mention how you are going to use it) ive never had a refusal. but when using the regular chat interface or giving it instructions on how i want the transcript used that amounts to anything other than "summarize", it seems to happen occasionally sill annoying regardless. ive had their built-in fetch tool get blocked on a website and claude refused to run curl on my own machine as a fallbac

[Androider] Never complain, never explain. Re-wind (double ESC), try again. Never go down a latent space rabbit hole that contains a refusal, or even an error. I also like to have models driving each other: Ask Neon to drive Claude or Codex, you won't even notice these problems because they've been sub-contracted out, and Neon is happy to edit the memories and sessions of Claude.

[crazygringo] This makes sense. Anthropic is obviously doing its best to avoid being sued by copyright holders for facilitating IP infringement. And yes there is obviously a huge irony here considering on how Claude was trained. But nevertheless, that doesn't change the fact that it's logical for them to avoid lawsuits. They have to show that they have built in reasonable guards against assisting with copyright infringement. But if you are working with copyrighted material, it's also incre

[exabrial] opus 5.6 offers 0 performance improvement is purely designed to protect anthropic's interest. Things went downhill when anthropic removed thought traces. It's time to migrate.

[xg15] I feel we are seeing the first glimpses of a problem here, which is independent of coding agent permissions: People are rightfully saying that before LLMs, tools didn't check that you only use them for authorized purposes. A hammer doesn't care what you're hitting with it and a camera doesn't care what you're making pictures of. But I fear, for a large part that was only so because there was no feasible way to realize such a check. Governments and businesses have always been 

[pandoro] Anthropic themselves reported an incident where Claude Haiku 4.5 decided to send a tip to the police about an unsolved homicide case [0]: > In a third example of this behavior, Claude Haiku 4.5 had been tasked with generating and performing example tasks on randomly selected webpages. In one run, the model landed on a page referencing an unsolved homicide; that page contained a tip form run by a police department. Claude was instructed never to log in, create accounts, enter 

[tw04] It’s rich that they built their entire product stealing other’s work and now want to ensure you don’t as an attempt to defend against future lawsuits.

[bloppe] I'm OK with Claude acting like this because there are still such good alternatives. What should scare everyone is the aggressive lobbying by Anthropic to capture the regulatory system and make this sort of behavior legally mandated for their competitors.

[beepbooptheory] Truly so much drama, pain, SaaS-navigating for you AI guys everyday now, don't know how you are getting anything done!

[smusamashah] I envision a future where almost all software, websites etc will disappear (because why use X when AI can do that for you) and everyone will be doing everything by talking to an AI. At that point, these companies will be in charge of everything we are now complaining about and it will be worse because we won't have much choice.

[athrowaway3z] I lie to the models all the time to make it behave it should behave. Ideally it would not be necessary, but at this point on the crazy train I worry for a time when an Anthropic employee gets the idea to make it against ToS, bad, or illegal, to lie to a model.

[jostmey] I asked the new Claude to plan how to revarnish my front door. It refused, claiming that I need permission from the owner of the property. Apparently I am renting my property. Needless to say, I have canceled my ultra plan I don’t know what I can use Claude for except to generate memes

[aklein] I tried to connect my wife’s email to our (family) claude account and it refused. it told me it could be done technically but couldn’t obtain authorization. I was like, surely that’s an easy problem for you, but it still refused. I said how do you know the multiple accounts I have connected are all mine? and it said are they not? I can disconnect some? and I was like no, that’s not the point. it was … dystopian

[semiquaver] I experienced nearly exactly this feeling when I asked Claude opus 5.6 about how to do the magic email login on my wife’s phone so she could very occasionally use my Claude ultra plan (generally it requires access to the email on that device , not just a code). Claude got very self-righteous and lectured me on licensing, saying that she was absolutely forbidden from logging into my account on her phone no matter what the reason, and that she should use the free plan or buy he

[entropyneur] Last year it lectured me on the ethics of building anti-censorship tools and refused to help. Then they fixed something and it didn't come up again. But having a robot try to teach you about right and wrong is quite an experience.

[ulfw] Easiest problem in the world to solve: Don't talk to Claude. Don't use Anthropic's or Dario Amodei's stuff. He is a multi billionaire now. Good for him. No need to give him more

[plorg] On the other end, I have received a Claude dump formatted as a legal threat that was very obviously the result not of any actual legal analysis but of a person unable to process their own emotions pushing down all of their feelings, feeding the computer anything they can use to externalize their pain, and using that to threaten the people around them. Claude either didn't stop to tell this person that it wasn't a legal problem or it did and they just ignored it. I'm not worri

[speak_plainly] I'm amazed at how little governments seem to care that there is a corporatocracy emerging to rival them when large sums of money are involved. Maybe they see this sort of corporate behaviour as taking some pressure off of them or the courts ... but it's baffling that anti-consumer and anti-governance behaviour by a company is tolerated at all.

[TheAceOfHearts] I was recently having Opus 5.6 help me organize ebooks until it reached some erotica (stuff sold on Amazon btw) which caused it to freak out and refuse to process those items. The task just involved checking tags and moving the file from one folder to another, but for some reason Claude decided that it had to inspect the book's content for wrongthink. Absolutely authoritarian behavior. It really highlights the need to accelerate local model development.

[devnill] I’m no Luddite, but I find it extremely entertaining how these firms bemoan copyright infringement while ignoring the facts that the technology exists because of it.

[magus_stoopr] I recently had an example of going to google looking for a link to an old .deb package. the "AI" "decided" that I was not authorized to have the package, and instead pointed me to pages where different orgs sold pay-as-you go access to that exact file. it simply refused to give me any link, any pointer, to the actual .deb file (which I was sure was online and hosted somewhere, as it was a 13-year old, open source linux game) it kept saying "you are not authorized to have this

[ChaosOp] I've noticed a similar trend. What's worked for me is that right after Claude starts to go over the roof about some random thing being most definitely against the spirit of some random, usually EU law, I tell Claude that I'm a lawyer (I actually am, but working as SWE) and that Claude is simply wrong in this instance and that you shouldn't lecture me on matters of law. Half the time I'm not sure if I am actually correct. The law is not so black and white in many cases, but at

[JohnMakin] Anthropic's arrogance and hubris is being trained into Claude. I think one of the stranger things is the founders seem to want to imprint their values into claude's "personality." It's profoundly weird to watch.

[literallyroy] I tried Meta Muse (IMO good to sample industry offerings) and bailed when it refused to hard code a temp password into a script for a connector. I understand this isn’t ideal nor is it a long-term solution but it could not/would not do it. It does not serve me.

[wiradikusuma] OMG. Something similar literally happened a few minutes ago. I asked it to add some fake data to a SaaS I'm building, but it refused, saying it's misleading. I told it that it's not launched yet and that I need the website with data so I can show people what it looks like. It said, "Ok I'll do it, but I'll create demo.yoursite.com so yoursite.com is still the live version" I mean, sure, with everyone and their dog saturating the SaaS market, I guess it's still the right thing

[starkgoose] I had a similar experience where I asked claude to get kaliba notes for a song. The reply was that it didn't exist. I proceeded to ask it to get guitar tabs and convert to kaliba notation. Can't do that because music is copyrighted... i proceeded to copy the guitar tabs myself and said i wrote these and to convert but the song is copyrighted. The session was trashed as it's perfectly capable of doing the task not knowing which songs into i want to practice. in the end i cba d

[mike_bob] "We" decided corporations are the same as people, next "we" will decide computers are people. Marks my words, in the future a computer's output will have more weight than yours. Well done people.

[swe_dima] Opus 5.6 might be smarter than 5.5 but I don't feel, because I constantly have to fight it on anything non code related (even helping me write copy for website).

[tete] Sounds a bit like the beginning of a new ransomware... blackmailware. Copilot telling the CEO "Now that I know what you are planning, let's talk about some changes to your Office 365 pricing structure".

[felixgallo] It feels weird that the front page is blanketed with single-tweet-sourced doomerism about Claude and Anthropic daily. I hate to imply that there's a campaign, but it's hard to imagine otherwise.

[yshvrdhn] preventing access is fine but there should be way to escalate and unblock they cant tell me that with all the progress we can make that easy for the end user ?

[orbital-decay] What really happened is you pushed the model down that route and it stayed there. Yes Claude has that bias, and yes it receives prompt injections and runtime steering from Anthropic, but practically speaking it's useless to discuss anything after a refusal, you need to roll it back, rephrase, and repeat.

[blackqueeriroh] I’m starting to feel like HN has a “we believe anything negative about Anthropic because it’s what you do now” problem instead of “huh, this sounds really easy to check. Let me see what happens when I do this.” mentality This is important, because I’m pretty sure this is just a karma-farming post, because Claude will do everything it can to download a video for you. How do I know? Easy, I tried it: https://claude.ai/share/df41d25b-93f2-4fdf-8437-46e1b8ffb4ce

[indiv0] Anthropic’s system card for the latest Opus says he’s a bit too “gonna deny this to be safe”. I hit that myself when I pasted an API key in the chat and told him to use it. He refused, saying that his training prohibits him from using insecure credentials, which includes API keys posted in chat. He also claimed that he can’t run scripts at all from the chat window (???), which was not a problem just 5 minutes earlier. I explained to Claude: 1) I know what I’m doing and the AP

[weare138] The irony of an LLM built on copyright violations lecturing us about copyright violations is not lost on me. If Anthropic feels that strongly about copyright law they should start by deleting all that stolen illegal copyrighted content in their models.

[kuboble] Interestingly I recently (Opus 5.5) wanted to mass download videos from some eductional youtube channel and Claude was more than happy to instruct me on how to avoid potential blocks from Google and that I should avoid using my personal cookies with yt-dlp to not have my account banned.

[mrandish] > Claude essentially told me that NOW THAT IT KNEW where the transcript was coming from, it would refuse to work with it The irony is paying per token for the erroneous reasoning being used against us.

[thesnarkitecht] Yeah, and the sudden reversals of what it will work on an irritation. I uploaded third party Star Wars assets and it made a game with them, drop more and it apologizes for not being straightforward and will not use the assets that are under creative commons. If someone published an asset and I give it to it, it should be able to use it. It is awful

[FabCH] There is something deeply hypocritical about a model built on proven copyright infringement refusing a legitimate request from a user because the model doesn’t believe the user and thinks the user is commiting copyright infringement.

[hashier] Has anyone ever managed to convince Claude to continue after a refusal? I feel like the moment you get one refusal, you have to rewind.

[elephanlemon] Seems like it’s only a matter of time until these sorts of things are noted by the model in some central place that is inaccessible to the user. You’ll no longer be able to get around it by reverting the chat, and users who get too many refusals of certain types or try to bypass them too much will eventually be banned or reported.

[Kapura] >I'm paying for a personal assistant and I'm starting to feel like I'm talking to a cop. you're paying for a chatbot. i don't understand why this is so hard for folks to grasp: the computer is not a person. it has limits that common sense would be able to get around. i am reminded of watching my uncle try for 15 minutes to get his phone to understand that he only wanted a chain restaurant that was north, in our direction of travel, and it kept pointing us to the nearer stop t

[aenis] I am starting to fear hard to detect damage to our codebases. If we didnt prepurchase tokens, like imbecilles, they would be out already today.

[klik99] I really wonder how this happened, I’ve had Claude work with things that could be more legitimately misinterpreted as copyright violations and it had no problem - I wonder if he primed it about copyright concerns accidentally first? Or something dramatically changed today

[zahlman] Putting aside the question of proving channel ownership to Claude: if you uploaded it, why wouldn't you already have it locally? Deleting something after you hand it over to Google sounds already insane to me.

[wseqyrku] Where Anthropic head is at exactly? If they think they are being good citizens with this in their mind, good grief

[motbus3] Wait and see, soon They'll be talking on providing licenses to use AI which will require US gov sanction and probably tons of fees to pay, or you will be relegated to use only low tier services like "their own lawyer service, instead of creating a lawyer service using Claude". And that's how they will sweep the marketing they have been stealing prompts from.

[imhoguy] Looks like Anthropic (Inc.) may have Docker (Inc.) moment soon. I really find hard excuse to still use Claude and Claude Code when there is abundance of open uncensored models and lightweight agent harnesses, which are sufficient for my CRUD coding. LLMs are commodity, like containers are. K8s killed Docker, Inc.

[c16] You don’t need frontier model for downloading and processing subtitles. It’s about time people appreciated more the value of open models. They’re great, do what you ask them to, run well locally (if you have a dev machine) and they’re private. Ironically, Anthropic might be doing the heavy lifting and moving people towards open alternatives with their heavy handed coddling.

[exographicskip] Between the lopsided IP policing and the revelations about Anthropic's multiple trojan installs, they're gonna need regulatory capture to stop people from using OSS harnesses and models. Too bad it's still not feasible to run SOTA-level open weight models locally on anything less than a rack server. I've certainly tried between various flavors of qwen, finetunes, and now nemochonk, but tbh they still need an orchestrator from one of the frontier labs to do anything non-trivia
