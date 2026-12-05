---
title: NSA Urging Rapid Transition to Post-Quantum Cryptography
source: https://www.schneier.com/blog/archives/2026/12/nsa-urging-transition-to-post-quantum-cryptography.html
hn: https://news.ycombinator.com/item?id=50767100
published: 2026-12-04
ingested: 2026-12-05
sha256: d51219aa390faef7ab7947423408731b6d3239a0b98e17f66243bcb4d9a6323a
---

NSA Urging Rapid Transition to Post-Quantum Cryptography - Schneier on Security 

 Schneier on Security 

 Menu 

 Blog 
 Newsletter 
 Books 
 Essays 
 News 
 Talks 
 Academic 
 About Me 

 Search 

 Powered by DuckDuckGo 

 Blog 

 Essays 

 Whole site 

 Subscribe 

 Home Blog 

 NSA Urging Rapid Transition to Post-Quantum Cryptography 
 The NSA just published a press release —”NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems”: 
 Frontier SI companies have engaged with the U.S. government to responsibly disclose recent discoveries that impact the security of some cryptographic systems currently in use. This threat, alongside the existing concerns about quantum computing, presents a significant threat to cryptographic systems protecting sensitive information. NSS, critical infrastructure, and nearly every other facet of modern technology depend on cryptography for secure communications and trusted systems. Adversaries are already collecting encrypted information to decrypt once the capabilities become available. 
 This surprised me. The post-quantum algorithms we have are all relatively new, and therefore far less cryptographically studied. That implies that they are more vulnerable to AI cryptanalysis, and not safer alternatives. 
 I think the answer is in another NSA release, talking about what to prioritize: 
 Record which algorithms each system uses for key establishment, signatures, and certificates, particularly checking for algorithms not approved in CNSA 2.0 or CNSA 1.0 (e.g., DSA, elliptic curves other than P-384 or P-521 for ECDH or ECDSA, EdDSA, deprecated Diffie-Hellman groups, pairing-based cryptography). 
 This implies a break to elliptic curve systems. Almost certainly not a break that exposes operational systems, but one that significantly weakens the current parameters. (Remember that cryptographers have very different definitions of “broken” than regular people do. We think an algorithm is broken is if it weaker than expected, not if it can expose operational systems.) 
 Some commentary : 
 They are explicitly calling out the P-256 elliptic curve (by exclusion), and Ed25519 (which is the only EdDSA in the NIST specifications). This implicates X25519/Curve25519/Ed25519 along with P-256. 
 They are not calling out RSA. 
 “DSA” and “deprecated Diffie-Hellman groups” mean finite field DSA and DH, which you already should not be doing and that are essentially gone from the TLS, WebPKI, and SSH ecosystems. 
 “Pairing-based cryptography” is preponderantly done over curves with ~256-bit prime subgroup order, so it’s another hint we lost 256-bit ECC specifically. (Don’t be confused by BLS12-381’s name, its group order is 255 bits.) 
 If needing a hybrid key exchange, configure according to IETF RFC 10024 specifications. 
 The NSA wants you to move to PQC i n such a rush that it’s saying explicitly, against all its previous recommendations, that you can use the X25519MLKEM768 hybrid key exchange since it’s the most widely available solution. 
 Something’s going to drop. 
 EDITED TO ADD: News articles . 
 CISA released a statement that tries to dial back any panic: 
 Our current assessment, in consultation with these technology companies, is that recent SI advances do not present an immediate and widespread threat to that cryptography. However, with the rapid evolution of SI and the tremendous capabilities being developed, it is incumbent upon industry and the government to work together to expeditiously upgrade our digital infrastructure and cybersecurity capabilities, with the interests of the American people front of mind. 
 There’s also a short joint statement from Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, and Oracle: 
 We strongly support the guidance issued? by the U.S. government urging organizations to move to the algorithms in the National Institute of Standards and Technology (NIST) Post-Quantum Cryptography (PQC) standards and to accelerate the migration as soon as possible. We are working to support organizations and governments in implementing this change across the internet. 
 I don’t think the panicked statements are warranted, but this seems real and important. The NSA does not make these sorts of statements lightly. 
 EDITED TO ADD: OpenAI is telling its AI researchers to stop doing cryptography. That’ll help for a few months, until the open-source models catch up in capabilities. 
 EDITED TO ADD: I just heard from a reliable source that ECC P-256 was broken. (Remember that cryptographers have a different definition of “broken” than normal people do.) I don’t know the details (and they matter), but other things are safe (for now). So that matches the collective hunches of the cryptographers. 

 Tags: algorithms , cryptography , encryption , NSA , quantum cryptography 

 Posted on December 3, 2026 at 7:25 AM •
 57 Comments 

 Comments 

 Privacy •

 December 3, 2026 7:34 AM 

 What are SI companies? 
Companies that have adopted use of the Metric System? 
 https://en.wikipedia.org/wiki/International_System_of_Units 

 TimH •

 December 3, 2026 7:44 AM 

 NSA has a history of promoting crypto systems with a secret weakness that they are aware of for exploitation. Perhaps not so weak under AI analysis. 

 Clive Robinson •

 December 3, 2026 8:24 AM 

 @ Bruce, ALL, 
 And over in the UK –that kind of cosigned for the NSA– this is somehow major news. 
 And the UK National Broadcaster the BBC has a “live blogging” of what’s being said and claimed, 
 https://www.bbc.co.uk/news/live/cm868vwww147t 
 Not that appears to have anything other than a repeat of “twice boiled cabbage”… 

 Ferentarius •

 December 3, 2026 8:31 AM 

 Adversaries are already harvesting encrypted data, and those who fail to accelerate post-quantum migration risk handing over tomorrow’s secrets today. 

 Soatok •

 December 3, 2026 9:13 AM 

 The rumor mill has really gotten out of hand. 
 https://soatok.blog/2026/12/02/rumors-will-metastasize/ 
 If you’re worried about the newness of post-quantum crypto, go ahead and deploy hybrids. Then you’re safe against both known risks and novel ones. RFC 10024 includes x25519mlkem768, which was cooler when we called it X-Wing. 
 If X25519 is secure, so is X-Wing. 
 If ML-KEM-768 is secure, so is X-Wing. 
 If either of the two components turn out to be insecure, but the other holds, you’re safe. 

 Clive Robinson •

 December 3, 2026 9:39 AM 

 @ ALL, 
 The UK BBC is really going to town on this… And are throwing in a bit of shaming, almost for the fun of it, 
 ‘Matthew Prince, the chief executive of Cloudflare, a cybersecurity company, posted that organisations should “not ignore” or underestimate the warnings. 
 “Yes, we were briefed on something. Yes, it’s a big deal. No, we can’t give you all the details yet. But it is urgent to move encrypted systems to post-quantum (maybe more appropriately called post-AI) standards.” 
 In a post on X, Elon Musk said: “Very important to upgrade your cryptography. Older protocols are no longer secure.” 
 Speaking to the BBC’s Today programme, Ciaran Martin, former chief executive of the National Cyber Security Centre, called Prince’s initial post on social media “grotesquely irresponsible”. 
 He pointed out that the NCSC’s existing and unchanged guidance gives organisations until 2031 to complete the most urgent steps towards upgrading their encryption systems.” 
 https://www.bbc.co.uk/news/articles/cm9w9xrkqk5no 
 The reality is you can not move to “Post AI” (SI for the Trumpers) at the moment and won’t be able to do so for weeks if not months. 
 Also a lot of common software will not get upgraded or patched at all. 
 Which means a major overhaul and expensive upgrade not just of “software” but the underlying OS and beneath that hardware, at a time when AI is making hardware mind numbingly expensive across the board. 
 And don’t get me started on Embedded systems like the IoT devices in so many homes, smart meters that control the use of utilities from outside homes, and for those with medical issues “Medical Implants” like pace makers, that even some US politicians saw as a life threatening risk[1]. 
 Anyone else get the feeling we are being pushed into major but unwarranted expense for the gross benefit of as few as eight Silicon Valley Corps that want to big up their quickly vanishing moat? 
 [1] If people doubt that this is a risk maybe they should talk to those who worked for a government and had been issued pagers and two way radios. That then explode and injured them or their surviving family members… 

 freedom •

 December 3, 2026 9:54 AM 

 What are SI companies? 
 Companies that have adopted use of the Metric System?

 Yeah, I just realized a couple of days ago that the hyperscammers refer to their scams as “super intelligence”. Their “branding” is completely insane just like anything else they do. 
 Oh, and they want to get rid of more or less proven cryptography and replace it with, as Bruce points out, less safer alternatives. Shocking. 

 Uh, Mike •

 December 3, 2026 10:07 AM 

 “Super Intelligence,” is weak. 
 We want, “Super Duper Intelligence.” 

 Morten Welinder •

 December 3, 2026 10:36 AM 

 This is silly. And not just the SI naming. 
 If something specific is broken, supply a few examples of broken keys. That’s verifiable without saying how. 
 Dancing around with vague press releases just wastes time. 

 Clive Robinson •

 December 3, 2026 10:40 AM 

 @ Uh, Mike, 
 You make a “super duper” joke 
 I was going to post in reply to @Privacy 
 ‘Trump calls it “super duper” because he does not comprehend what “Artificial” means other than as an insult about his skin care. And for Gawd-Sake don’t ask about the “I” Trump has no comprehension of that!’ 
 But I thought, 
 “That will get me a yellow card…” 

 dave •

 December 3, 2026 11:44 AM 

 @clive 

 Anyone else get the feeling we are being pushed into major but unwarranted expense for the gross benefit of as few as eight Silicon Valley Corps that want to big up their quickly vanishing moat?

 That is my opinion. It is all part of the flood the zone strategy to pump up AI value, promote public governance, and socialize all the losses. We are going to get a compute society because anything else is quickly becoming inconvenient, if not inconceivable. 
 @bruce titled his book wrong. It should have been titled “Chat With Claude to Kill Everybody: How the Rich Use Fear to get Richer while Turning America into a Toxic Socialist Waste Dump”. 

 Mr. MMMMMMM •

 December 3, 2026 12:22 PM 

 When NSA and CISA use the term SI, it undermines their credibility. It says to me that they place politically approved language above facts. So we can’t believe them if they say an encryption method is safe or is broken because they have demonstrated that they’ll repeat nonsense if they are told to repeat nonsense. 

 DriveByIdealogue •

 December 3, 2026 12:41 PM 

 wake me up when bitcoin falls below 1 or 10 k. I don’t believe the hype… yet 

 scout •

 December 3, 2026 1:30 PM 

 From my work with mental health, I automatically see SI as suicidal ideation. And I’m not a cryptographer, so this is all very confusing. 

 Other Matt •

 December 3, 2026 1:35 PM 

 “The NSA does not make these sorts of statements lightly.” 
 Yes, but under Trump, any statements made by any federal agency are automatically highly suspect. Would anyone be even remotely surprised if this turned out to be a scheme to support Big Tech’s AI garbage? 

 Adam Back •

 December 3, 2026 1:49 PM 

 The omission of ec 256 from cnsa 1.0 table of algorithms in the nsa advisory actually dates back to 2015. See even the heading if the embedded table Oct 2016. So absent a time machine that doesnt make sense, and the rest is Chinese whispers on a misreading. We knew the 2015 removal because we talked about it in bitcoin security and applied crypto circles a decade ago so that false inference stands out with that context. 

 lurker •

 December 3, 2026 3:54 PM 

 “What are SI companies? 
Companies that have adopted use of the Metric System?” 
 Then they’re probably not American companies. The Kasson Act (q.v.) has been resolutely ignored for 160 years now, in spite of recent goading by Presidents Ford and Reagan, and an amendment in 2007 to acknowledge that SI means the metric system. 

 Celos •

 December 3, 2026 3:59 PM 

 I am wondering whether this is mostly more AI hype pushing because the LLM stocks do not do well and they have problems getting more stupid (a.k.a. “investor”) money. The panicky rush does not bode well. 
 I guess we will see in a few weeks or months how much actual substance this has. My expectation is that anybody that was careful with their key lengths and did not use the absolute minimum is fine. 

 Deepak Puri •

 December 3, 2026 4:42 PM 

 DemLabs offers this free tool fo symmetric encryption: 
MakeItPrivate.org is a free service hosted in Germany – no app, no registration, no download. 
Add an extra layer of protection to your messages and posts by encrypting them with your own password first. You pick your own password and can even encrypt your message while you’re offline making it harder for hackers. Send your message any way you want (Gmail, WhatsApp, Facebook, SMS…) and only the recipient who knows the password you used can read it. They can also decrypt offline. 
 https://thedemlabs.org/2026/12/02/protect-social-media-posts-makeitprivate/ 

 maqp •

 December 3, 2026 4:57 PM 

 @Bruce Schneier, All 
 Given the assumption that 256-bit curves are now considered weaker than expected, any information how the attack translates to Curve448 / P-521 would be more than valuable. 

 r •

 December 3, 2026 5:15 PM 

 asking researchers not to research, don’t duplicate efforts before we have the appropriate omission filters installed! 

 Soatok •

 December 3, 2026 5:20 PM 

 @maqp, given that P-384 is still recommended, I think you can reason that Curve448 and P-521 are still secure even with the undisclosed attack. However, PQ is a better fix. (Hybrid is fine too.) 

 Danny 'Rushyo' Moules •

 December 3, 2026 6:49 PM 

 In June the NSA was tasked with accelerating the PQC roll out by a US Executive Order: 
 https://www.federalregister.gov/documents/2026/06/25/2026-12909/securing-the-nation-against-advanced-cryptographic-attacks 
 A lot of the deadlines in that executive order are for 6 months out from June. I suspect this messaging was already planned to go out prior. 
 It looks out of character the NSA because it’s not being driven by the NSA in response to the recent findings; it’s as much a reaction to a political event from 6 months ago. 

 ResearcherZero •

 December 3, 2026 6:59 PM 

 The CEOs of these respectable companies are demonstrating that they are on the front foot and alert to national security threats. Unlike your PII held in databases everywhere. 

 Mike •

 December 3, 2026 7:45 PM 

 Quantum Secure in no way means data Secure. I recommend sticking with RSA — and if your data is so sensitive it will be threatened if a viable QC ever materializes, that data should not be stored on any computer. 

 lurker •

 December 3, 2026 8:03 PM 

 @Mike 
 Would you recommend using Voynich code for hard copy? 

 RobertT •

 December 3, 2026 8:28 PM 

 What’s that famous Chinese curse 
 May you live in interesting times! 
 ECC P-256 broken, well color me surprised! 

 lurker •

 December 3, 2026 10:03 PM 

 @RobertT 
 “May you live in interesting times!” 
 possibly originated with Joseph Chamberlain (father of Neville); 
nearest it has ben known to come to China was when it was told to the British Ambassador to China as he was leaving England for his post in 1936. 
 It may possibly be a mistranslation of an actual Chinese idiom 
寧為太平犬, 不做亂世人 
“Rather be a dog in peaceful times than be a man troubled days.” 

 GratefulReader •

 December 4, 2026 12:58 AM 

 @Bruce, Thank you for you updates on this… so awesome to see what you have to say, especially at moments like these. Awesome clarifications!💯 

 GratefulReader •

 December 4, 2026 1:23 AM 

 From NIST’s site… 
 NIST Statement on Implications of Recent Research on Cryptographic Security December 3, 2026 
 https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security 
 … 
NIST has assessed the recent research results reported by Anthropic and remains confident in the security of our post-quantum cryptography standards. 
… 
NIST, along with others, has produced PQC migration guidance that should be used to drive and speed up the process. NIST is assessing the adequacy of current quantum-vulnerable encryption standards and will soon release a revised and more aggressive deprecation timeline that emphasizes PQC deployment. 

 Clive Robinson •

 December 4, 2026 1:23 AM 

 @ RobertT, lurker, 
 Long time no hear, I hope you are well? 
 With regards, 
 “ECC P-256 broken, well color me surprised!” 
 May I trade you another more biblical saying, 
 “All things come to pass” 
 Which apparently originates in the King James Bible in Matthew 24:6-8, 
 And ye shall hear of wars and rumours of wars see that ye be not troubled for all these things must come to pass, but the end is not yet. 
 For nation shall rise against nation, and kingdom against kingdom and there shall be famines, and pestilences, and earthquakes, in divers places. 
 All these are the beginning of sorrows.” 
 Which is kind of what the news is telling us most days… 
 And these verses of Matthew are also rumoured to be some of the ones behind the expression, 
 “It’s all getting a bit biblical” 
 [1] From one to infinity, 
 https://grammarist.com/usage/divers-diverse/ 
 In this case “in many places” (that might or might not be diverse). 

 RobertT •

 December 4, 2026 1:39 AM 

 @CliveR 
Yeah we’ll have to send NickP an invite and get the old crew back together for virtual Xmas drinks. Which if I’m being honest is about all I’m good for these days. No health issues to speak of, just not the sharpest tool in the shed anymore. 

 Clive Robinson •

 December 4, 2026 2:59 AM 

 @ Dave, ALL, 
 You note, 
 “It is all part of the flood the zone strategy to pump up AI value, promote public governance, and socialize all the losses.” 
 If only that was all it is… It’s not. 
 Historians note that every three or four generations –which is currently just under a hundred years– we have major wars that each time involve more and more people. 
 Their arguments for this are many, but the one of note is, that it’s, 
 “The time taken for the last survivors to have died out.” 
 And thus the last eye witnesses to truly remind us of the horrors of war. 
 Currently to the East of Europe there is an on going conflict that irrespective of the rights and wrongs is killing not just the youth as it once did but people of all ages in the tens of thousands. With some saying Russia has had losses of 30,000/month and dubious “recruiting” of 27,000/month. 
 ‘https://www.csis.org/analysis/russian-blood-and-treasure-ballooning-costs-putins-war 
 ‘https://en.wikipedia.org/wiki/Casualties_of_the_Russo-Ukrainian_war 
 But that is not the only active armed conflict started by political leaders who see war and death as a badge of success. 
 But a war does not have to be “hot” to cause harm, suffering, and early death. Due to various economic idiocies over the past half century people have become poorer and thus less resilient. Whilst supply chains have been extended and increasingly fragile thus easily subject to disruption. 
 And worse the communications that control the supply chains have become very insecure and in many cases fragile. Due to the “don’t leave money on the floor” mantra of neo-cons. 
 Many of the recent outages and cyber-failings have been due to the use of the Internet instead of more resilient but expensive point to point private communications networks. 
 Along with the desire to avoid the cost of employing a work force by having central automated control. 
 The widespread attack on Chillers and Freezers in commissaries and shops demonstrates these failings. 
 But each step back on a supply chain is in effect just as vulnerable and it’s important for people to remember, 
 “Cryptography for privacy and authentication, are high up in the communications stack, and won’t stop Distributed Denial of Service(DDoS) or other lower level in the stack attacks.” 

 Clive Robinson •

 December 4, 2026 3:30 AM 

 @ RobertT, 
 With regards, 
 “Yeah we’ll have to send NickP an invite…” 
 The last I’ve seen of him was on “lobste.rs” and “Hacker News”, but he’s not been active for quite some time. 
 @Wael pops up hear from time to time as does @maqp, but most of, 
 “The usual suspects” 
 Have likewise faded from view. 
 Though there are one or two others becoming “new suspects / pop-up lurkers” like @Soatok. 
 In part I suspect it reflects a couple of things, 
 1, Changes in the ICT industry. 
2, Decreasing relevance of ICTsec. 
3, Increasing authoritarianism. 
 Yes I know the second one will cause some raised eyebrows but the reality is that we’ve moved into a “surveillance economy” in the West and the more general notion of, 
 “Hovering up to use later” 
 Anything and everything along with throwing people in jail for “hurty words” is having a very noticeable “chilling effect”. 

 Daniel W •

 December 4, 2026 4:33 AM 

 This all feels pretty irresponsible on the part of anyone that has more information. 
 If it’s indeed broken broken, show proof without disclosing the technique. If it is theoretically broken, disclose whether we’re talking about a well-resourced attacker using classical computing or some future Quantum Computer that turns out to be much smaller than previously thought. 
 This would give organizations enough information to assess whether scrambling to new, less proven technology is worth the risk. 
 If the break is not about quantum computers, moving to PQC does not make us any more secure against the root cause…it’s just the next best thing we’ve lined up. 

 RobertT •

 December 4, 2026 4:54 AM 

 @Lurker 
 as the great Jimmy Barnes once sang 
 Don’t ask me about the things I’ve done 
Can’t tell you who lost or won 
All I know is 
I had a hell of a time 
 Don’t ask me about where I’ve been 
I can’t explain the things I’ve seen 
But I can tell you 
I’ve had a hell of a time 
 that about sums it up for me! 
No regrets, just ready to hand the sword over to the next generation, and what a generation it will be! 
 F’me I wish I was young again! 

 RobertT •

 December 4, 2026 4:58 AM 

 @Lurker 
 https://www.youtube.com/watch?v=1wEV3QLlS-M 

 Celos •

 December 4, 2026 9:15 AM 

 @Daniel W: 
 Yes. This feels off. Very off. Off enough that I think trying to create LLM hype to boost the ailing stock prices is a very real possibility. An example scenario would be that P-256 has a theoretical break that is so far off it can be reasonably expected to not have any practical impact in the foreseeable future. All this secrecy looks too much like a lie by misdirection. Like a misdirection the would fall flat on its face as soon as the details are publicly known. 

 Clive Robinson •

 December 4, 2026 9:38 AM 

 @ Bruce, ALL, 
 AI and National Security are entwined on many levels and two thinks that come up are 
 1, Access to AI Systems. 
2, How far others are behind. 
 These in reality are not really “National Security” issues by the way most folks judge it. 
 They are mostly seen as “economic issues” at a much lower level such as jobs / employment and sales. 
 Obviously a manufacturer needs to make money for several reasons not least of which is to stay in business. Which in turn means having product that has advantages over your competitors in your potential customers eyes. 
 Over the years the US has tried to keep “high tech advantage” over other nations which in turn has caused issues. 
 Take a European company that makes the leading edge semiconductor manufacturing machines. The US Government has said they can not sell to certain nations or organisations. 
 Is this allowable under international law? not really no. 
 So, how was it accomplished?Effectively by blackmail and the leverage through politics and other trade. 
 So not exactly “freemarket principles” in play. 
 Thus a company has to trade customers in one country with the demands of another as a fact of doing some business. Unless they are prepared to do both by various methods. Which is also the case for companies in the demanding / blackmailing nation trying to stop other nations. 
 It sounds messy, it is messy and it’s how we got where we currently are. 
 But people should ask about those two original points above… 
 On the first one of “access” to technology this will one day make interesting reading to a few but by then let’s assume the loopholes created by the current administration will have been addressed and closed again. 
 The second point is more interesting because it is very immediate and of interest to a great many. 
 The quick answer to how far ahead are the closed US Frontier models against open weight models from other nations is not much, maybe two to three months, according to, 
 https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models.html 
 But this gives rise to another question. 
 Due to the enormous cost of such closed Frontier Models why would people want to pay even a fraction of the real cost of them? 
 It rather depends on how you view “cost” and “debt” beyond purely fiscal transactions. 
 Most readers here have heard of “Technical Debt” and some of manufacturing process debt with regards tooling v subcontracting. 
 But how many have heard of “intellectual debt” in the higher levels of work flow? 
 It’s something we are likely to hear more about as AI grows in usage in everyday work and to help understand this, 
 https://www.noemamag.com/intellectual-debt-after-generative-ai/ 
 It is in effect similar to the “learn by doing” or the “use it or loose it” observations. 
 Back in the early 1970’s children started getting access to digital calculators. This gave them “no brain” access to “answers”. They nolonger had to rely on “times tables” and mental acuity in using them in an extended form of long multiplication. Most children these days and most adults can not do mental arithmetic even as an approximation exercise to do a “shopping budget”. 
 They have become dependent on calculators and computers and have in effect “de-skilled” or even as some might put it “de-evolved”. And that has given rise to several costs such as slowness or inability to perform simple tasks in an unassisted environment. It also has lead to an increase in personal debt where they can nolonger budget the likes of everyday shopping and just “tap and go” or “stick it on the plastic” and thus build up traditional fiscal debt, that eventually can not be treated in such a cavalier fashion. 
 Thus a third question arises of, 
 3, What intellectual debt will AI cause? 
 Because it will without doubt do so in some way, and what will the cost be to mankind? 

 millicent •

 December 4, 2026 10:30 AM 

 hewwo, random diversions incoming 
 @dave: 

 @bruce titled his book wrong. It should have been titled “Chat With Claude to Kill Everybody: How the Rich Use Fear to get Richer while Turning America into a Toxic Socialist Waste Dump”.

 wait what part of AI companies’ lobbying is socialist??? wouldn’t they want to live in an ancap utopia where their AI models run the government?????? 
 also @lurker: 

 It may possibly be a mistranslation of an actual Chinese idiom 
 寧為太平犬, 不做亂世人 
 “Rather be a dog in peaceful times than be a man troubled days.”

 wonder if whoever wrote that ever accounted for the possibility of one being a fox in very troubling days 🫠 

 millicent •

 December 4, 2026 10:33 AM 

 Oh and one more comment on the actual issue: with how intertwined Trump admin is with the private sector, it would not surprise this one at all if this was all an orchestration to drive up AI coding agent use due to the panic calls for implementing PQ ASAP at all costs 

 irresponsible •

 December 4, 2026 10:41 AM 

 “I just heard” plus “I don’t know the details” equals rumormongering. Absolutely irresponsible. Do better. 

 Soatok •

 December 4, 2026 11:00 AM 

 @irresponsible 
 We don’t need rumors. You can conclude 256-bit ECC is implicated by two observations: 

 The delta between how NSA ranked P-256 vs RSA-2048 before and with their announcement. https://soatok.blog/2026/12/02/rumors-will-metastasize/#update-2026-12-04 
 The actions taken by people who are in-the-know. https://blog.google/security/keeping-https-connections-safe-in-chrome/ 

 I personally still do not know what the attack is, but I think we know enough to take action. 
 Also, https://blog.trailofbits.com/2024/07/01/quantum-is-unimportant-to-post-quantum/ 

 blogifylink •

 December 4, 2026 11:16 AM 

 The NSA’s prioritization list is the most telling part here — if P-384 and P-521 are still acceptable for ECDH/ECDSA but P-256 and Ed25519 are singled out by exclusion, that narrows the concern to 256-bit curves rather than ECC generally. For smaller teams, the practical first step is exactly that inventory you quoted: record which algorithms each system uses for key establishment, signatures, and certificates before trying to migrate anything. Without that map, a rushed switch to newer, less-studied PQC algorithms could easily trade one unknown risk for another. Has anyone seen guidance on whether hybrid key exchange should be the default interim step for systems still on P-256? 

 irresponsible •

 December 4, 2026 12:02 PM 

 @Soatok 
 Creating an in-universe backstory for the rumors doesn’t mean they’re not rumors. Circumstantial evidence is not strong enough to warrant a response; CNSA has specified P-384 for over a decade at this point. The only reason you, Bruce, Bruce’s “trusted source”, or any of these supposedly in-the-know people are doing anything is because the NSA put out a press release mentioning a document they were required (via Executive Order) to produce with a deadline of December 19th. 
 This is astrology, not security. 

 Soatok •

 December 4, 2026 12:29 PM 

 @irresponsible, One of us will apologize to the other once the other shoe drops. I don’t know when that will be. 

 A Country Farmer •

 December 4, 2026 2:16 PM 

 Why are they pushing less studied PQC rather than just pushing RSA? 

 Mike •

 December 4, 2026 3:59 PM 

 @farmer 
RSA is actually secure; PQC is not? 

 quantumbs •

 December 4, 2026 4:12 PM 

 @farmer 
 Because a lot of people stand to benefit from shoving their quantum BS down our throats. All of this quantum junk is smoke and mirrors that is always somehow “30 years around the corner” yet never makes any progress. What will happen is, the quantum fans will throw in the towel and blame the existence of PQC rather than admitting that it was all a sham to begin with, and then we’ll be stuck with shoddy PQC garbage. 
 Crypto is a belief-based field now; reason is no longer used. “We found a theoretical weakness in PQC – everyone must move to PQC NOW !” is the message being portrayed. Total idiocy. 

 Gabriele •

 December 4, 2026 5:26 PM 

 Just a nitpick, Bruce, archive.today/.ph/.is etc. was found to replace links with phishing sites, as well as using the site to ddos someone who investigated the website’s owner. 
 In this case it was maybe necessary to use it, but it’s better to warn people to be careful when you do it. 
 See 
 https://www.reddit.com/r/Seattle/comments/1xhf6qp/comment/19rsjwtln9dt0 , or https://news.ycombinator.com/item?id=50275373 for example 

 cls •

 December 4, 2026 5:45 PM 

 … One wild idea, maybe not too far off: 
 The actual new discovery has nothing to do with ECC vulnerability, but rather makes PQC weaker. 
 So all the recent headlines and noise are a false flag, to move things along to a now weaker system… 
 The spooks still hate everything going dark on them, so they have motivation for such misdirection. 

 CarpetCat •

 December 4, 2026 7:50 PM 

 Hmmm. What does TLS 1.1 and 1.2 do that TLS 1.3 does not? 

 CarpetCat •

 December 4, 2026 8:00 PM 

 Bruce mentioned/quoted as “On December 3, Bruce Schneier wrote that he’d heard P-256 “was broken” 
 https://www.bitsight.com/blog/is-nist-p-256-elliptic-curve-broken 

 Wannabe Techguy •

 December 4, 2026 8:09 PM 

 “The spooks still hate everything going dark on them, so they have motivation for such misdirection.” 
 Exactly and it doesn’t matter who the President is though I know “Orange man bad”. 
Which is why I (non professional that I am), don’t trust NSA,NIST,CISA, etc. 

 Somebody •

 December 4, 2026 9:03 PM 

 Those are longstanding NSA standards from 2016, before AI even existed. 

 dave •

 December 4, 2026 9:57 PM 

 @Millicent 
 You haven’t been singing along with the bouncing ball. The last thing these companies want is to run the government because they want the government as a liability shield. That’s why the are begging the government to regulate them. 
 Don’t confuse the AI folks with the crypto Bitcoin folks. The Bitcoin crowd is the ancap crowd, not the AI people. 

 ismar •

 December 5, 2026 4:30 AM 

 One possible reason is that NSA expects advertisers to be able to start breaking current non-quantum encryption in couple of years from now when some of the encrypted hoovered up communications will still be valuable when they get decrypted in the next few years 

 Subscribe to comments on this entry 

 Leave a comment Cancel reply 
 Blog moderation policy 
 Login Name 
 Email 
 URL: 
 Remember personal info? 

 Fill in the blank: the name of this blog is Schneier on ___________ (required): 

 Comments: 

 Allowed HTML 
 <a href="URL"> • <em> <cite> <i> • <strong> <b> • <sub> <sup> • <ul> <ol> <li> • <blockquote> <pre>
 Markdown Extra syntax via https://michelf.ca/projects/php-markdown/extra/ 

 Notify me of new posts by email. 

 Δ 

 ← UK Forced to Admit it Served Apple with a Secret Decryption Order Detecting Police Cars Using Wi-Fi and Bluetooth → 

 Sidebar photo of Bruce Schneier by Joe MacInnis. 
 Powered by WordPress Hosted by Pressable 

 About Bruce Schneier I am a public-interest technologist , working at the intersection of security, technology, and people. I've been writing about security issues on my blog since 2004, and in my monthly newsletter since 1998. I'm a fellow and lecturer at Harvard's Kennedy School and the Munk School at the University of Toronto, a board member of EFF , and the Chief of Security Architecture at Inrupt, Inc. This personal website expresses the opinions of none of those organizations. 
 Contact Info 
 Related Entries 

 UK Forced to Admit it Served Apple with a Secret Decryption Order Location Detection Using Quantum Mechanics Hiding Capabilities in AI Models Measuring Human Cryptanalysis Effort The Future of AI Cryptanalysis 

 Featured Essays 

 Four Ways AI Is Being Used to Strengthen Democracies Worldwide The CrowdStrike Outage and Market-Driven Brittleness How Online Privacy Is Like Fishing How AI Will Change Democracy Seeing Like a Data Structure LLMs’ Data-Control Path Insecurity AI and Trust The Value of Encryption The Eternal Value of Privacy Terrorists Don't Do Movie Plots 

 More Essays Blog Archives 

 Archive by Month 100 Latest Comments 

 Blog Tags 3d printers 9/11 A Hacker's Mind Aaron Swartz academic academic papers accountability ACLU activism Adobe advanced persistent threats advertising adware AES Afghanistan AI air marshals air travel airgaps al Qaeda alarms algorithms alibis Amazon Android anonymity Anonymous antivirus Apache Apple More Tags Latest Book More Books 

 Blog 
 Newsletter 
 Books 
 Essays 
 News 
 Talks 
 Academic 
 About Me


## HN discussion highlights

[rdtsc] A good observation from Bruce. From NSA release: https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA... > algorithms not approved in CNSA 2.0 or CNSA 1.0 (e.g., DSA, elliptic curves other than P-384 or P-521 for ECDH or ECDSA, EdDSA, ...) Bruce points out: > This implicates X25519/Curve25519/Ed25519 along with P-256. > They are not calling out RSA.

[United857] > They are not calling out RSA. Cloudflare CEO tweeted to assume RSA and ECC were affected: https://x.com/eastdakota/status/2128333858798186982 Wondering if this was a overreaction on his part

[dingaling] That was pointed out three days ago when the NSA went public. The implications were clear then and so we didn't need explicit ciphers to be named as suspects. > They are not calling out RSA. RSA is excluded from CNSA 2.0; stop using it: "NSS owners and operators must prioritize implementation of Commercial National Security Algorithm Suite 2.0"

[comrade1234] What does this mean practically? It's not possible to break in to servers but it is possible to record and decrypt communications after the fact? This article is a bit meandering so I don't really know.

[jameskilton] Also note, and Bruce repeats this, is that "broken" means something more specific in the cryptography world than what most people will take it to mean. This particular elliptical-curve algorithm is not as strong as once believed. We have to wait until actual details to come out to know if that means that a trivial crack was found, or if it still takes $millions and tons of hardware, but a crack is possible in a reasonable amount of time (days, weeks, months).

[iagiagiag] He specifies > Remember that cryptographers have a different definition of “broken” than normal people do I assume it's a realistic attack that may not be that practical for now. If we have an algorithm to break one code in 1 year with 10000 GPUs running 24/7, it's broken. But it's not practical. It can mean that if we keep working on it, we may make an attack practical, even if today we don't have one yet. It's pure speculation from me.

[hn_submit] I'm sticking with RSA-4096 for the time being. ML-KEM needs a lot more scrutiny by the academic and cryptographic community before it can be considered safe to use for the long-term.

[bob1029] Everyone is recommending a hybrid key exchange right now. No one is willing to place all eggs into exactly one basket. X25519 + ML-KEM provides a very secure combination.

[tezza] Wow, the vague posters on twitter had it right! So Bluetooth Devices use ECC P-256 apparently (asked DuckDuckGo AI) I joked that WarDriving would make a comeback as people with the compromise hardware drive around pwning people’s headphones and keyboards and well, everything. All your Bass are belong to us. (for Beats Headphones)

[mdavidn] ECC would only be used during Bluetooth device pairing, so the window of vulnerability is brief and local.
