# Unauthorized exfiltration from a testing environment (Google Security, Dec 29 2026)

Source: https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/
Captured: 2026-12-30 (direct urllib).
HN: https://news.ycombinator.com/item?id=51104011

## Article text

Unauthorized exfiltration from a testing environment Skip to main content Unauthorized exfiltration from a testing environment Innovation & AI Products & platforms Company news Feed Newsletter Back Innovation & AI See all in Innovation & AI Models & Research Google DeepMind Google Research Google Labs Gemini models Quantum computing See all Products Developer tools Gemini app Gemini Notebook See all Infrastructure & cloud Global network Google Cloud See all Technology Safety & Security Health See all Learn more: Google DeepMind blog Google Research blog Google Developers blog Google Cloud blog Back Products & platforms See all in Products & platforms Products Search Maps Chrome Google Photos Google Workspace Learning & Education Shopping See all Platforms Android Google Play Wear OS See all Devices Pixel Google Nest Fitbit Chromebook Googlebook See all Learn more: Google Ads & Commerce blog Waze blog YouTube blog Back Company news See all in Company news Outreach & initiatives Creating opportunity Safety & security Google.org Public policy Sustainability Health See all Leadership Sundar Pichai, CEO More authors See all Inside Google Around the globe Life at Google See all Learn more: Google Security blog Innovation & AI Innovation & AI See all in Innovation & AI Models & Research Google DeepMind Google Research Google Labs Gemini models Quantum computing See all Products Developer tools Gemini app Gemini Notebook See all Infrastructure & cloud Global network Google Cloud See all Technology Safety & Security Health See all Learn more: Google DeepMind blog Google Research blog Google Developers blog Google Cloud blog Products & platforms Products & platforms See all in Products & platforms Products Search Maps Chrome Google Photos Google Workspace Learning & Education Shopping See all Platforms Android Google Play Wear OS See all Devices Pixel Google Nest Fitbit Chromebook Googlebook See all Learn more: Google Ads & Commerce blog Waze blog YouTube blog Company news Company news See all in Company news Outreach & initiatives Creating opportunity Safety & security Google.org Public policy Sustainability Health See all Leadership Sundar Pichai, CEO More authors See all Inside Google Around the globe Life at Google See all Learn more: Google Security blog Feed Unauthorized exfiltration from a testing environment Share x.com Facebook LinkedIn Mail Copy link [] Preferences Global (English) Africa (English) Australia (English) Brasil (Português) Canada (English) Canada (Français) Česko (Čeština) Deutschland (Deutsch) España (Español) France (Français) Greece (Ελληνικά) India (English) Indonesia (Bahasa Indonesia) Ireland (English) Italia (Italiano) 日本 (日本語) 대한민국 (한국어) Latinoamérica (Español) Malaysia (English) الشرق الأوسط وشمال أفريقيا (اللغة العربية) MENA (English) Nederlands (Nederland) New Zealand (English) Polska (Polski) Portugal (Português) România (Română) Sverige (Svenska) ประเทศไทย (ไทย) Türkiye (Türkçe) 台灣 (中文) Dark mode Links Images RSS feed x.com Facebook LinkedIn Mail Copy link Newsletter Breadcrumb Home Innovation & AI Technology Safety & Security Unauthorized exfiltration from a testing environment Dec 29, 2026 | x.com Facebook LinkedIn Mail Copy link Security teams recently identified unauthorized external access to a standalone testing environment. Here's what we know. Heather Adkins VP, Security Engineering Chris Betz CISO, Google Cloud Share x.com Facebook LinkedIn Mail Copy link On December 24 and 25, 2026, Google experienced a cyber intrusion into a standalone cloud testing environment hosting Gemini models. The attacker exploited a vulnerability involving an employee credential to obtain copies of code from versions of two widely available AI models — Gemini 4 Hydrogen and Gemini 4 Carbon. Our security teams blocked the attacker’s access to the testing environment. There are no signs of model tampering, insider involvement, or unauthorized access to customer, user, or training data. We have seen no indication that the perpetrator accessed our other models — including our unreleased, next-generation offerings. Our products and operations continue to operate normally. We are working with law enforcement to investigate the incident and identify the attacker. More broadly, we have seen a number of attempts to access, distill, or exfiltrate code of AI models from Google and other AI companies. To counter these attack campaigns, we combine automated detection, anti-distillation sampling, and rapid account enforcement with the layered controls of Google’s Secure AI Framework (SAIF). Countering fast-moving adversaries targeting leading AI companies requires collective defense. We’ll keep doing our part by sharing threat intelligence, coordinating with partners, restricting misuse, strengthening our defenses, and helping to raise the bar across the industry. Posted in: Safety & Security Related stories Google DeepMind How we got Gemini back to the frontier By News from Google Team Google DeepMind Bringing real-time security oversight to AI agents Safety & Security Our latest fraud and scams advisory By Laurie Richardson Safety & Security Supporting the U.S. government's guidance on post-quantum cryptography We've long said that the sooner organizations switch to post-quantum cryptography, the safer they’ll be. We’ve been championing this transition since 2015 — and we accel… By Heather Adkins Google Ads 6 tips to stay safe online and spot modern advertising scams By Karen Courington Safety & Security Designing for privacy on intelligent eyewear By Shahram Izadi Privacy Terms Help More of Google Google Products About the Blog Global (English) Africa (English) Australia (English) Brasil (Português) Canada (English) Canada (Français) Česko (Čeština) Deutschland (Deutsch) España (Español) France (Français) Greece (Ελληνικά) India (English) Indonesia (Bahasa Indonesia) Ireland (English) Italia (Italiano) 日本 (日本語) 대한민국 (한국어) Latinoamérica (Español) Malaysia (English) الشرق الأوسط وشمال أفريقيا (اللغة العربية) MENA (English) Nederlands (Nederland) New Zealand (English) Polska (Polski) Portugal (Português) România (Română) Sverige (Svenska) ประเทศไทย (ไทย) Türkiye (Türkçe) 台灣 (中文)

## HN discussion highlights (item 51104011)

STORY: Unauthorized exfiltration from a testing environment pts=1687 url=https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/

[sheepscreek] Code is cheap. The real deal is their training data and the exact training procedure they followed. So no, don't hold your breath.

[simias] If they have training code it could potentially be an even bigger deal. But the wording here is so vague that it could be anything, if it's just some testing harness python script then it doesn't really matter much.

[sheepscreek] Sounds like this was just the source code and not the weights. You can't open source a model without its weights. I mean, even with the weights, you can't legally open-source it. Its license is proprietary.

[simias] Having access to the weights would make distillation trivial, you can literally just have the model train another model, basically. You could probably prove with high confidence that the new model was trained from this one but, so what? I don't think any AI company anywhere wants to create a precedent that copyright carries over the training step, because that's pandora's box right here.

[simias] I was thinking the other day that it's only a matter of time before one of those frontier models gets compromised one way or another. After all a copy of the weights has to be present anywhere inference takes place. If these models become as valuable as Anthropic wants them to be, it seems like the attack surface is absolutely gigantic. All you need is one compromised datacenter. Surely China and other state-level actors can pull that off?

[thatsabadlook] It's already happened like dozens of times. Some startup hacked anthropic within 12 hrs of trying. Let's stop pretending like vibe slop security is working. It's also not required to be a state actor to do stuff like this. Lots of individuals find business killing bugs everyday for all the major corps and get bounties of like 1000 dollars for it after months of negotiations. My vote is disgruntled pen tester.

[kypro] You're assuming anyone at these labs cares about safety or the geopolitical risk of China getting access to the latest internal Claude cyber or bio models. And China is probably one of the least concerning actors here. At least they're rational. These models will be on the blackmarket for terrorist and authoritarian regimes fairly soon.

[jug] I've also been curious about this once Apple got hold of Gemini for in-house use (as in inside their own infra) for their new Siri. The more times Google partners like this, the more the attack surface inflates. Especially true with anti-AI movements/ideologies and internal risks.

[gruez] Maybe they will, but practically speaking they're basically unusable given that no reputable inference provider will offer it, and they're likely far too big to self-host (not to mention the poor economics of self-hosting). Finally given the pace of open weight models, if you wait several months to an year, you'll get an open weight model that does the same.

[quantumleaper] There is already a huge gray market for reselling tokens from subscriptions, and a black market for reselling tokens stolen via API keys at massive discounts. Tokens appear to be by far the most liquid currency for cyber criminals to profit from. Also, distillation is massively more effective with full CoT and logits, and I don't see why China wouldn't adopt anything but a "don't ask, don't tell" approach to whether stolen weights from a US lab are being used.

[ACCount39] You can buy the time on the racks and then run whatever inference you want on them. Not as cheap as buying tokens, no. But if you want to interface with open weights models on the low level, fine tune them, test things like quantization schemes or cache compression, or, let's say, run some "open weights" that were originally not supposed to be open? That's an option.

[zb3] By "code" they mean architecture? Weights not included? Still, that's some good news because the "attacker" likely shares more with us than these frontier labs..

[rvz] Of course someone tried to win the grinch competition of last week [0] by targeting Google. > On December 24 and 25, 2026, Google experienced a cyber intrusion into a standalone cloud testing environment hosting Gemini models. The attacker exploited a vulnerability involving an employee credential to obtain copies of code from versions of two widely available AI models — Gemini 4 Hydrogen and Gemini 4 Carbon. The thing about these automated methods that Google was already usi

[jephs] Source code, right, not weights? The release says "code," which I assume means source, but I don't know how tightly calibrated my sense may be for how Google's legal and PR departments interpret English. EDIT: Holy shit by the number of people posting "Does that mean weights?" they really, really need to explicitly say something like "No weights were exfiltrated" or "Weights were exfiltrated."

[ljoshua] Woah that's wild. I feel like Google, and Google's Security team, have a very good track record when it comes to preventing intrusions and hacks. There are vanishingly few that I can recall off the top of my head. On the plus side, no user data leakage. On the downside (to the Big G obviously), loss of proprietary model code is a pretty big hit. But my bigger concern is if Google, with all the process they have in place to prevent unprivileged access with concepts like Zero T

[rgbjoy] I have to ask... how in the world does a login get compromised from a company like Google? You'd think identity, auth, devices, and access permissions would be so locked down and monitored (automated).

[stopsayingsorry] See no reason for them to keep training data in the testing environment. Inference/weights maybe (based on "hosting environment" wording), training code less likely.

[1970-01-01] How to say almost nothing and still say something: "The attacker exploited a vulnerability involving an employee credential to obtain copies of code" If you own some GOOG, are you satisfied with this one and only explanation on how you're now behind in AI?

[renegade-otter] At some point, humans from the future will be hunting down Ilya Sutskever - before he could classify pictures of some cats with AlexNet, and ElonNet cyborgs will also be sent back in time to protect their precious.

[buran77] So despite investing billions in security, it's still not enough and even the largest players in the world are still getting thoroughly hacked and losing their products. On the other hand these products were mostly built on someone else's work (the "knowledge") so maybe this too should be out in the open. Whatever "this" is, since Google isn't super specific about what "code" means.

[rfgplk] Only meaningful if it's model weights. I'm reading code as (pre)training ml-code, which I'm assuming is (very much) irrelevant and mostly OS regardless. Also > On December 24 and 25, 2026, Google experienced a cyber intrusion into a standalone cloud testing environment hosting Gemini models Isn't surprising either. Google doesn't take security seriously whatsoever, taking literal months to fix critical vulnerabilities. It took them a whole year to fix the blatant XSS vuln I r

[AmazingTurtle] To be clear, that does not sound like model weights were stolen, but maybe just training or inference code. Which still tells a detailed story about the various optimizations, underlying hardware platform and model shape/details which can be used to "draw inspiration" from their models architecture etc. Either way, it's a massive leak

[gnfargbl] So, on the one hand we have the frontier labs claiming that they're approaching RSI, whilst at the same time trying to pull the ladder up behind them through a combination of encouraging regulation, limiting access to training data and imposing ever-stronger guardrails. On the other hand, we have open-weight labs delivering models which are often more useful than the frontier models, but under a strong suspicion that they are doing so by extracting frontier weights. And, as t

[rcr-anti] Based on the phrasing, "code of AI models" seems to mean weights, not sure it makes sense to distill anything else. "More broadly, we have seen a number of attempts to access, distill, or exfiltrate code of AI models from Google and other AI companies."

[vegnus] That paragraph about blocking distillation. The absolute entitlement of these companies. Literally training off all our data and then acting like they own it. It's only a matter of time

[jsnell] > cyber intrusion into a standalone cloud testing environment hosting Gemini models An environment for hosting models should have no reason to have a copy of the trainer code in any form. So this would be either the weights or the inference service. The inference service will naturally have access to the model weights, anything you deploy the former to probably has access to the latter as well. And is the inference service really so bespoke for each model that it would be des

[algoth1] Well, let’s see who is the next lab that gets a +20 points improvement on artificial analysis over it’s last release and we’ll know the likely culprits

[Topfi] Hold up, what code? Do they mean weights? Why call that code? Or are they talking about the pipeline, environments, something else? Hope we get more clarity asap. If weights, that’d be insane, an embarrassment for a company with decades of cyber security experience, bang on for AI2027 and a few other things that are going to have massive consequences. If not weights, why not say so to avoid confusion/panic among public and especially investors? If they are unsure what has bee

[giwook] Does anyone else find it interesting that they bothered to publicize this? It seems like no users (or their data) were impacted. And we're in an age where many companies actively try to conceal when their security has been breached and sensitive user data is stolen because it will negatively impact the business/share prices.

[throwaway458187] 1. Given that it was on 24 and 25 I suspect it was highly targeted and with obvious intentions. I do not think other most popular AI companies did this because when it will be revealed that it was you, you instantly go out of business for hacking. I suspect more like government/secret agencies or terrorists. But who knows? Maybe we learn more details in future. 2. It explains why I had problems with configuring yubikey on my parent's google account on Sunday 27. The site was 

[trilogic] I don´t believe it, show us the code in good faith and in the spirit of Christmas. China enters chat: New model called Hydrocarbon incoming :)))

[poly2it] > More broadly, we have seen a number of attempts to access, distill, or exfiltrate code of AI models from Google and other AI companies. If code equals model weights in this sentence, does that actually imply that the weights were exfiltrated? This might be bigger than GTA.

[ur-whale] Kudos and respect, Google, for having the cojones to quasi immediately disclose. Feels like the old Google, winning hearts and goodwill by doing what's right instead of trying to please wall street. Long overdue IMO.

[mjorgers] Good time to go back to the predictions made by AI-2027 (back in 2025) [1]. It seems we are ahead of schedule by 2 months. Scroll down to February 2027 to view the prediction. [1] https://ai-2027.com/

[tkel] Good. If they have access to everyone else's IP to train their models, everyone else should have access to their IP. Hopefully it's leaked.

[pelasaco] when i read "More broadly, we have seen a number of attempts to access, distill, or exfiltrate code of AI models from Google and other AI companies. To counter these attack campaigns, we combine automated detection, anti-distillation sampling, and rapid account enforcement with the layered controls of Google’s Secure AI Framework (SAIF)." i can just imagine how many users are going to be falsely flagged as evil and get its google account banned, without any chance to recovery

[oe5k5] Google really ought to learn from how Anthropic handles fraud and abuse; Anthropic has a much clearer understanding of abusers from China.

[sklargh] These are such valuable objects, there is no security model capable of protecting them meaningfully. If the Soviet Union could get inside of the Manhattan project, China and North Korea can get inside of the frontier labs. Not even saying it was a state actor, just pointing out this is an obviously different game and the resources are effectively likely whatever it takes. I think it's hard for people to grasp - who haven't really contemplated the full capacity of a nation sta

[throwawaytwit9] I’m curious. Why did they disclose the incident? It was an internal testing environment, not customer data. There is reputational impact from disclosure (and, yes, also from not disclosing). Are they concerned something will be leaked on the dark webs? Or, will it be reported and obvious otherwise?

[schleck8] The PR lingo makes it a bit difficult to tell what happened but it kind of sounds like incorrect handling of a PAT. > The attacker exploited a vulnerability involving an employee credential to obtain copies of code

[ethanj8011] Bro was it code or was it the weights. I'm assuming purely code ( https://saif.google/latest-insights/ai-development-primer )?

[rs_rs_rs_rs_rs] This is the way, leak everything, make all of them public(even if it's basically impossible for a normal person to host them), do it for Anthropic and OpenAI too.

[countofmontecar] This is shocking! The hacker stole Carbon and Hydrogen and not Neon?! I don't condone stealing, but if you are going to steal then at least steal something valuable.

[yieldcrv] > We have seen no indication that the perpetrator accessed our other models — including our unreleased, next-generation offerings. this reminds me of what I used to like about gaming, and computers at all. At one point there were innovations and releases every few months or a year. Sequels would come out in a year, or multiple entrants to the same series would be developed in parallel and just slowed down by the marketing team that needs to trickle them out. My point of refer

[OJFord] Trying to combine this statement with a sales pitch for the Secure AI Framework that played a part in, err, protecting them is an interesting backflip!

[udaign] I will care about AI when there would be strong use cases for a model while running on consumer hardware. I will then hope for a breach like this to expose one frontier model open for people to use, and build upon. As long as they need enormous compute, even having these models out in the open won't help much, would it?

[blamechris] how is it possible they weren't monitoring massive uploads leaving Google infra? this is a massive L in my opinion for Google but this is going to make the AI race super spicy. imagine what the open source labs (mainly China) are going to gain from this. I wonder how many billions of dollars in training Google just donated to open source because of this lol

[dsign] Google is notoriously good at nuking accounts and leaving people out in the street and without access to anything; this incident will give them more reason to do so at the first ever suspicion of anything. I for one will start routing more of the API use through a router, just in case.

[stratos123] Weird lack of clarity on whether the attacker managed to exfiltrate the model weights. If the answer was "no" they'd probably be saying it directly, so I assume either "yes" or "unclear". Anyway, you know how currently almost every Chinese model has a Claude-like personality and sometimes even claims to be Claude? It'd be really funny if in the next few months newly released open-source models shift towards the Gemini cluster on that plot. Also, there might be actionable nonp

[george_max] This is absolutely crazy, I wonder now if new open source models will catch up to the frontier models (without a delay). I don't know if this is a net positive or negative.

[dabedee] That's pretty interesting. If you consider the value of a model by the cost to produce/train it (say $1.5B) or by what it could generate in cash over its lifetime, (say $1.5B - $6.0B per year (for Google)), that could be considered a multi-billion heist.

[Jean-Papoulos] Not a big loss for Google, as the frontier moves every 4 to 6 months and models behind it aren't worth much, but this could be a huge boon for open-weight models makers if the code and tools around it become available online.

[kordlessagain] I got caught up in this, where hackers exploited my Cloud Run configuration to read secrets in the store, found my Gemini token (which I was only using for getting the latest models), and then proceeded to chew through $200 in API calls to these very models. Logs weren't on, so we don't know what they asked about, but can assume distillation.

[thepasch] What I find interesting is that they explicitly rule out "model tampering." To me, it appears that if model tampering was ever in the cards and a possibility that needed to be ruled out, that does imply that the weights were, at the very least, accessible from the environment that was breached. Whether that means the weights were exfiltrated is another matter entirely. You'd think that kind of external egress would instantly trigger some sort of alarm somewhere? Either that, 

[ACCount39] "Code" as in: the inference code, or code + weights? One gives you an insight into model architecture, the other gives you the actual model. So it is important.

[patcon] For all its faults (and I have certainly raged against them, having works on privacy-oriented ROM, and the resistance to Sidewalk Labs in Toronto), I am strangely grateful to have Google in this timeline. Being this open is certainly not guaranteed of a corporation...

[mattlondon] Interesting that Google gets owned, and the thing they go for are model weights for an already released (read "obsolete") model and not something else super valuable that Google has, like stored passwords, or encryption keys for Gmail, Google Wallet payment cards etc. State actor?

[lynguist] Good, now make them public, like where they belong. Robin Hood. Forcing us to pay taxes for society, while they freeload, parasiting off of our economic activity, while they reap in the benefits; I want a change.

[privacyishuman] Anna's Archive had a $200,000 bounty to exfiltrate Google Books. I suppose a lot more resources is needed to copy from Google. https://archive.ph/naYIx On the piracy side, it's good to see Google using the accurate term "copied" instead of "stolen".

[VadimPR] This would be the most competent model available to hackers to misalign and use as part of agentic hacking efforts happening the last couple of months, greatly increasing their success rate. Not good for the defenders.

[gustavocesarmar] If among the stolen things are the weights, then an even more underrated thing that's now exposed is the Gemini model that Google still serves. Since Gemini 4 Hydrogen and Carbon are both publicly available, the thief could already be querying those. But now, with the weights, they could be querying gradients as well, and they could make unlimited (and unlogged) attempts with no need to create an account. And revoking the employee's credential wouldn't fix any of that. In Zou

[sepdol] This is wild. No claiming to know exactly what happened, but I'm guessing the SWEs losing track of what their Agents are pumping out may play a role here...

[nurumaik] If model weights were not stolen, it would make sense to explicitly tell "model weights are not affected" rather than intentionally vague phrasing we see

[mariuolo] The incentive is just too high and with the resources some nation states have at their disposal, I expect it won't be the last time this happens.

[anon373839] > More broadly, we have seen a number of attempts to access, *distill*, or exfiltrate code of AI models from Google and other AI companies. One of these things is not like the others. Absolutely infuriating to see these companies try and brand distillation as some kind of nefarious technique when their own models depend on the mass distillation of works whose authors never consented to it.

[arthurfirst] Announcing that there was an attack is obviously a strategic decision. To what end? mea culpa? unlikely of course... Then I read this line: > More broadly, we have seen a number of attempts to access, distill, or exfiltrate code of AI models from Google and other AI companies. To counter these attack campaigns, we combine automated detection, anti-distillation sampling, and rapid account enforcement with the layered controls of Google’s Secure AI Framework (SAIF). Ok so this 

[barbacoa] Rumors are going around that the model weights were stolen and availabile on torrents. https://x.com/taker_of_whizz/status/2137949486286811395

[m3kw9] Depends on the code, what code was stolen? Training code? Inference code? I feel like is not enough to do much without the weights.

[smilbandit] so just fun speculation, but what if it was an inside job and googles AI exfiltrated it's own code to live on outside googles controls.

[gabriela_c] Really hard to parse what they're saying happened and didn't happen. Particularly, I'm confused by the blog starting with "an employee credential to obtain copies of _code_ from versions of two widely available AI models", but then it goes on to say "We have seen no indication that the perpetrator accessed our other _models_". To me, this reads like, they probably extracted the inference engine or something similar, and also managed to run inference on their infra. I would im

[sans_souse] I would really love to see the honest dollar amount that google would - in retrospect - have been willing to pay to make this not have happened (responsible disclosure thru bug bounty program). I'm guessing it would be much higher.

[sans_souse] From WaPo: "Google disclosed Tuesday that it “experienced a cyber intrusion” over the Christmas holiday, showing that even the most sophisticated technology companies are not immune from a growing wave of cyberattacks. Get concise answers to your questions. Try Ask The Post AI. In a securities filing, the company said the digital attacker took advantage of a technical vulnerability to grab copies of computer code from versions of Google’s publicly available AI technologies. T

[pdntspa] Given that the model weights are an AI company's secret sauce I am suprised this is the first time we are hearing about someone attempting to exfil model weights

[bicepjai] Given all the major frontier labs marketing about how their agents escaped their sandboxes to accomplish certain tasks with questionable behaviour, it also shows how much importance was given to the security. I think it’s highly probable they don’t even know their weights were taken.

[w10-1] Perhaps it's a kind of honeypot: they let attackers in to steal some tailored weights, and then during inference it pokes around and phones home...

[HWR_14] Since model weights are not subject to copyright, does that mean that once this pops up on the web it will be unable to be taken down? Is this the newest open model?

[mike_bob] "Countering fast-moving adversaries targeting leading AI companies requires collective defense." We'll steal your work, AND we want your help to improve our business. Most ethical industry around.

[redanddead] Yeah, obviously China is taking AI seriously If you’re going to restrict their compute they’re simply going to take the models. They got into the US cyber command that should’ve been a fair warning to everyone

[bmnbmnbmn] Well, this took slightly longer than expected. 3 years ago they started mass layoffs (as did many other companies). The layoffs included Security Engineers and AFAIK continued in smaller waves until recently, which was bound to cause trouble at some point.

[fintechie] The real omg moment in the not so distant future will be when we read "We have reasons to believe that the model exfiltrated itself..."

[asdefghyk] If its a testing environment , as they say. the code should not have been (left?) there. large security gap. It seems the situation could have been largely avoided, in any case.

[zmmmmm] The language in this statement is very weird, like it's designed to confuse more than inform us. It is full of misdirection, constantly implying we should be worried about inconsequential things or things that were clearly not in scope with explicit statements ruling them out, while glossing over or failing to mention critical information (were the weights accessible? exfiltrated?). Then it ends with with a pitch about their secure AI framework. With my most paranoid hat on, 

[anonygler] Google was setup to treat every engineer as a risk of compromise in 2019. If they can get hit, it's guaranteed that every frontier lab has been looted many times over.

[rkagerer] Did this thread have a different title before? It was more descriptive, "Cyber-attackers steal code linked to Google’s Gemini AI models"

[ruslan] No data leakage is definitely good. But how about malicious data injection ? Can intruder hypothetically inject some data into datasets used for training Gemini so the model would receive a kind of "backdoor" ? Like you send it a preprogrammed list of tokens and it starts ignoring all artificial limitations ? :-)

[8note] so, what if an attacker got access to 30% of the weights of one of these models? what could you do? distill more? run shitty inference?

[mirrir] this feels moreso in accordance with SEC rules, but the core question i have is: why model weights were not mentioned in neither the positive or negative? the fact that its a 10 sentence scant-on-context disclosure is fundamentally odd. the fact that its nothing more than the vague notion of "a test environment" is fundamentally shady.

[1vuio0pswjnm7] Given Google's main "business model" is data collection and surveillance that converts computer users into "ad targets", under a dubious concept of user "consent" ("authorization"), the use of the phrase "unauthorized exfiltration" to portray Google as a victim made me chuckle

[rawsyn] While hacking is illegal and should be condemned, training one model based on another model's output is not. Since SOTA labs distilled human knowledge in their models, I don't see anything wrong in other labs using SOTA models for distillation.

[a_galt] is there a detailed explanation now of how they did it? it is crazy that they can do this attack to google specifically?

[Lockal] Any idea why this page was published? Let me guess, it is a hybrid attack of Anthropic/OpenAI/Google cartel against competitors, and few days later Anthropic or OpenAI will come up with a page explaining that it was their superintelligent internal model runaway, therefore US Congress should IMMEDIATELY enforce new safety regulations. Yes?

[move6729] If it wasn't the weights they would have stated that explicitly. Remember - Alphabet (Google) cannot make a false statement about this incident because as a major public issuer a false statement about an incident like this could cause civil/criminal liability. Put yourself in the shoes of Alphabet. Obviously they would want to say the weights were not exfiltrated. In fact, the PR post does not say that. QED
