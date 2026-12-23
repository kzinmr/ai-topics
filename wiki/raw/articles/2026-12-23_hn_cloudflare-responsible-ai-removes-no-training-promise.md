# Cloudflare's Responsible AI page stops saying they don't train LLMs on your data (HN thread)

SOURCE (HN discussion): https://news.ycombinator.com/item?id=51016411
CAPTURED: 2026-12-23
TITLE: Cloudflare's Responsible AI page stops saying they don't train LLMs on your data
HN: https://news.ycombinator.com/item?id=51016411
POINTS: 547  COMMENTS: 13

--- brushfoot ---
On December 8, the page said: > What sets us apart is we do not train large language models (LLMs) ourselves, so customers never need to worry that their data is used to train LLMs. https://web.archive.org/web/20261208220914/https://www.cloud... By December 15 (the next archive.org snapshot), that sentence had been removed. https://web.archive.org/web/20261215162727/https://www.cloud... Does anyone know what LLMs they're now training on customers' data?

--- venussnatch ---
Sounds like it became factually untrue when they started training their own models, not necessarily the training on user data part. That said, I'd also want cloudflare to clarify that.

--- itake ---
The change time period is too short. My guess is an employee realized what was said was not true and asked the marketing department to remove it.

--- cyanydeez ---
They probably get more user data than Google at this point

--- gruez ---
>Sounds like it became factually untrue when they started training their own models, not necessarily the training on user data part. Not to mention that even if there isn't anything nefarious going on, a particularly enterprising lawyer can argue that training on even common crawl counts as training on "customer/user data", because that data is still (arguably) the customer/user's even though cloudflare independently obtained it from common crawl.

--- asdfsa32 ---
This is something I always find fascinating specially when dealing with engineer and biz c-suites at once. It is like seeing aliens interact with the way law-savvy business operators think and the way technical people see the world and law.

--- aksss ---
Can you expound on this? Not so I can reply again, just want to hear more.

--- saussianglat ---
these things always are so weasel wordy. what do they do with customer data?

--- majorchord ---
I think the reason is that they don't want us to know what happens with our data.

--- UqWBcuFx6NV4r ---
If you actually care, you can read the formal terms. As a B2B company, CF has to spell this stuff out clearly. Large B2B companies seldom get away with not doing so, because there are too often actual lawyers on the buyer’s side. This is pretty much a nothingburger because it’s a marketing / docs page and not the actual formal terms which you can find online.

--- jofzar ---
Lawyers, the answer is always lawyers

--- chpatrick ---
Pretty ingenious if they block crawlers but instead crawl everything themselves.

--- gruez ---
>but instead crawl everything themselves. Is there any indication they do this? Their crawling product specifically says it doesn't bypass cloudflare's protections.

--- ivanjermakov ---
This might answer: https://developers.cloudflare.com/web-search/

--- dawnerd ---
They list themselves in the ai crawler config though. You can block it just like the others.

--- AznHisoka ---
They technically don't need to. A lot of people use 1.1.1.1 and they pretty much see billions of web pages already.

--- doctorpangloss ---
i'm not sure that means what you think it means

--- kordlessagain ---
Oh, they can see them all right. Man-in-the-middle like.

--- cyanite ---
Not from people using quad1.

--- dmk ---
They released their own models in October, Clef and Clef-flash, basically fine tuned Qwen. So the "we don't train LLMs" sentence just wasn't true anymore. I'd be more curious about the RL fine tuning thing they launched with it that runs on AI Gateway traffic, I assume it's only trained on your own traffic but would be nice if they actually said that.

--- hizlikovboy27 ---
The trust pages are essentially marketing copy. The real answer lies in the terms and conditions for DPA, ai gateway and workers ai. It would be good for them to clarify especially when RL fine tuning is permitted whether the weights remain entirely computation based.

--- embedding-shape ---
> So the "we don't train LLMs" sentence just wasn't true anymore Nor is "customers never need to worry that their data is used to train LLMs" true anymore, since that part was removed too. Otherwise they'd remove half of it, keep the rest. But they didn't. Not sure why you're focused on the first part, when OP is focused on the second part.

--- dmk ---
Well the second part only worked because of the first, basically 'we don't train LLMs, so you don't need to worry'. If they train LLMs now they can't really say that anymore. Doesn't mean they use customer data, just that they stopped promising they don't, that's why I'd want them to clarify it.

--- kylehotchkiss ---
https://blog.cloudflare.com/autonomous-waf/ they just announced a new WAF powered by small models, it makes sense that network usage would feed into this.

--- riazrizvi ---
I still trust them. As a brand they've earned it. So giving them the benefit of the doubt, perhaps they have application specific models that help combat bots etc.

--- iaabtpbtpnn ---
I honestly can’t tell if this is sarcasm.

--- deadbabe ---
Why would it be sarcasm? Cloudflare is a major player that has done a lot of good to protect the internet.

--- rudedogg ---
There was the recent drama where the CEO, CTO, or someone high up was implying AI broke modern cryptography and caused a bunch of chaos.

--- asdfsa32 ---
If you put his tweets as pin over $NET share price. It is interesting.

--- bigfatkitten ---
I don't know why anybody puts any weight into anything he says. His tweets usually range from embellishments to outright lies, and this is why.

--- asdfsa32 ---
People trade with signals that moves people's opinion, not on objective merits of the signal.

--- asdfsa32 ---
I really like Cloudflare as a company but I really dislike how they're become a shadow-internet that is eating away the internet. On one hand, they afford safety to small players from the barrage of abuse online pretty much for free, but on the other hand, monocultures are never good long term.

--- lepaulo ---
I use them a lot as do lots of solopreneurs and home-labbers. We are fully aware they can sniff packets passing through their own tunnels (if they wanted to) but it's a small price to pay for the massive upside of bot and DDOS protection CF offers free users. It's not obligatory to use them and they don't have a monopoly on any of this. They offer huge amounts of services as part of their free tier and their domain registration fees are some of the cheapest out there. Honestly, if it wasn't for them, I wouldn't be building a lot of things I'm working on now and I bet thousands of others would say the same. I don't trust them more than any other major provider - I mean Google is way worse and I don't see anyone storming the barricades over how Google tranined their models using users' gmail and docs.

--- segmondy ---
cloudflare is another scary company that we need to figure out our way around before they go rouge like anthropic

--- GeorgeWBasic ---
How do you know they haven't already? They're already the MITM of the internet and have been for over a decade. I'd call that orange already, on the way to rouge.

--- pino83 ---
Boy, look when they started! You are - AS ALWAYS - a decade too late!

--- zeroq ---
"Don't be evil" was formerly Google's motto, and a phrase used in Google's corporate code of conduct.

--- usr1106 ---
Yes, Cloudflare is Google 2.0, I've had that feeling for a while. Started with impressive technology and a don't be evil mindset. But slowly turning into a hypercapitalist oligopolist which every ethically responsible person should avoid, but it gets harder and harder to do so.

--- altmanaltman ---
Why do animals keep evolving into crabs?

--- pino83 ---
Yeah and the same thing happens since millions of years. Unfortunate is just that people don't get it until it's too late. People are naive. THAT's the "news".... And it's not actually news...... They always were. And there will be the next Cloudflare, and people will start sniveling again as if they've never seen it happening before.

--- gspr ---
Aye. And in the next round of this dance, the one getting started right now, it won't "just" be search or email or compute or network infrastructure that people belatedly realize they've put in the hands of a hostile corporation. It'll be thought itself. Will we be able to extricate ourselves?

--- pino83 ---
> Will we be able to extricate ourselves? You never did. Did you already extricate text communication from WhatsApp, back to open networks? And what about Instagram? YouTube? LinkedIn? Discord? Android/Apple? Windows? The list goes on an on just in the digital domain. In other domains, (only) the names differ. There is one good news: The 'other side' is also just humans. They are stupid as hell as well (just funded a lot better). I'd say: A lot of these hostile actors could be A LOT more effective if they would coordinate better and have a better plan. Look e.g. how Microsoft screws up with everything they do. What would be if they would be more competent? Or some governments that were used to be part of the liberal western world, with some orange president. Whenever you feel that you 'extricated' yourselves, the other side just screwed up too heavily. That just happens every now and then, no matter what you do. Because, although funded a lot better, they are just like you. ;)

--- gspr ---
> You never did. Did you already extricate text communication from WhatsApp, back to open networks? And what about Instagram? YouTube? LinkedIn? Discord? Android/Apple? Windows? The list goes on an on just in the digital domain. In other domains, (only) the names differ. My point is that this time around it's about the very essence of humanity – intelligent thought. If I'm unable to extricate my digital communication from an evil corporation, that's a problem. Fully agree. But at least I'm still a thinking human being with intelligence and agency. I at least have the faculties to work towards extrication or mitigation. Not so if it'a my ability to reason that I've outsourced. > There is one good news: … Completely agree. But history, including very recent orange history, has shown that stupid evil can do a whole lot of damage too.

--- pino83 ---
> But at least I'm still a thinking human being with intelligence and agency. [...] Not so if it'a my ability to reason that I've outsourced. Yes; and maybe no. That's one of these discussions where you need hours of time, some beer, and some enriched cigarettes. I have the feeling that, at the current point, people's own "intelligence and agency" is already quite influenced... By what they call "Influencers"... At least they are honest with vocabulary... And even these Influencers are just a by-product. They all rely on the techbros' algorithms to steer people in their favor (i.e. in accordance to THEIR agenda). I see mothers running around, with one hand somehow steering their baby buggy, and with the other one doing doomscrolling in TikTok. I already had collisions with some of them because I rejected to go out of their way (of course I made it a very soft, symbolic collision ;)). What to expect from these people? But sure, AI is definitely not here to calm down all of that. It's the next level. > Completely agree. But history, including very recent orange history, has shown that stupid evil can do a whole lot of damage too. I'm from Germany... I heard about such cases... Yes, that definitely can happen and does happen. What I just wanted to say: Whenever it does NOT happen, it's not because you defeated them, but just because they've screwed up with things. PS: Once you would start coordinating against those dark forces, where would you do that? On Facebook of course!! Mark will just add these guys to some list in his database, and then it's a solved problem.

--- 59nadir ---
What impressive technology did Cloudflare start with?

--- rawsyn ---
>Started with impressive technology Which technology is that?

--- arccy ---
TLS added and removed here

--- onion2k ---
It's still there, just less prominent. https://abc.xyz/investor/board-and-governance/google-code-of...

--- tcherasaro ---
No, but I would hope cybersecurity models.

--- ShinyLeftPad ---
because more 0days is what we need.

--- crossroadsguy ---
Cloudflare is such a scary company in such a scary position, and somehow people are none the wiser. Some entities are really great at pulling the wool over people's eyes.

--- cududa ---
I mean I guess I’m just dumb for never looking into it, but I never realized the little green padlock in Chrome stopped meaning anything at “trusted” TLS termination edge providers. That nice little Cloudflare firewall allowing them to sniff everything in plaintext was a surprise to learn about - but again that’s on me.

--- smaudet ---
If you don't trust the entity on the other end, the "trust" in chain-of-trust is worthless. It's why CRLs (certificate revocation lists) exist, just because someone has a certificate, and someone else signed it, doesn't say jack about whether that certificate (or entity using it) is trustworthy... Someone can steal it, or give it to someone else to use...

--- pino83 ---
If you trust Chrome, you can absolutely trust Cloudflare as well!

--- pino83 ---
> Some entities are really great at pulling the wool over people's eyes. You absolutely don't have to. Back then I also had a picture in mind about smart people, a smart society, and some dark forces that constantly try to do bad things. In more and more evil ways, so they can constantly overcome the society becoming stronger and smarter every day. What I learned in the last decade: That's absolutely not what's going on. If people would at least be half as clever as their social media posts suggest, we would in fact live in a great world. Problem is just: They are not. Far away from that. You absolutely don't need an external force that pulls wool over their eyes in order to blind them.

--- lvl256 ---
People complain about OAI and Anthropic here but Cloudflare’s CEO is far worse. At least sama and Dario can say they have tech background. Prince is just the worst and their products reflect that.

--- frostbyte64 ---
It's safe to assume everything you do on the internet is being used as training data. Is it ethical? Fuck no. But it's very similar to how legal data brokers have been.

--- rawsyn ---
If anything, I worry that Cloudflare starts becoming a monopoly and a very large portion of web depends on its goodwill. We need more CDNs.

--- wraptile ---
What are some good alternatives?

