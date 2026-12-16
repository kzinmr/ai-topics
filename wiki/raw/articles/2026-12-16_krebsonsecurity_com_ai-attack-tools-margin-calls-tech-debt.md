---
title: "AI Attack Tools are Making Margin Calls on Tech Debt"
source: https://krebsonsecurity.com/2026/12/ai-attack-tools-are-making-margin-calls-on-tech-debt/
type: article
date: 2026-12-16
ingested: 2026-12-16
sha256: 84a5889862175187e8d7c2a308b03043fd8d5be195263a8660f4a62e001e510d
---
AI Attack Tools are Making Margin Calls on Tech Debt – Krebs on Security 

 --> 
 Advertisement

 Advertisement

 The recent proliferation of easy to use AI-based cyberattack platforms has unleashed a torrent of data breaches and tech outages across corporate America and the U.S. government in recent weeks. Security experts warn these attack platforms help to streamline and speed up intrusions, and that cybercriminals are finding rampant success with them not by exploiting novel “zero-day” vulnerabilities but by rapidly pinpointing where organizations have buried their infosec skeletons.

 The FBI recently joined many security firms in warning about a spike in automated attacks from ARTEX , an AI-based autonomous penetration testing tool first released on GitHub in July 2026. ARTEX’s developer pulled the code offline in October after media reports identified its use in a growing number of cyber intrusions, but by that time the code had already been incorporated or “forked” into several dozen open-source copycat variants, with names like CyberStrikeAI and Cairn .

 Experts say ARTEX and its ilk work by rapidly finding and chaining together multiple low-level misconfigurations, vulnerabilities, and exposed credentials to gain administrative control over a target. Using these platforms requires little to no technical sophistication, apart from connecting them to accounts at large language model (LLM) providers — particularly China-based LLMs that have fewer (or at least more pliable) guardrails restricting what users can do on their platforms.

 Using natural language instructions, attackers can simply tell ARTEX what to attack or what they’re after, and the platform will spin up multiple AI “agents” that try to achieve that goal by aggressively probing the target and any of its suppliers and partners for known security weaknesses and exposed secrets. This rather “noisy” activity can include exploiting unpatched systems, brute-force “password spraying” attacks to break into online accounts, and poring over all public code commits made by employees at the targeted app, website or network in the hunt for leaked API keys.

 According to the FBI, ARTEX excels at “identifying and exploiting peripheral systems receiving less security attention than flagship applications, including partner and supplier portals, mobile backends, employee applications, sales-support systems, legacy services, third party integrations, and applications created across different business units.”

 There is a phrase in the lexicon of information security called “tech debt” that aptly describes why these autonomous attack platforms are having so much success right now. Put simply, tech debt is the accumulation and continued use of outdated IT infrastructure that is unpalatably expensive and/or inconvenient to replace. It describes a pattern of “security by obscurity” that involves hiding and limiting access to all of the IT stuff that’s woefully insecure, often while repeatedly kicking the can down the road on a variety of important security initiatives.

 Tech debt often flows from a failure to revisit critical security assumptions made eons ago in Internet time, such as the amount of resources an attacker would likely need to exploit security gaps, or the likelihood of certain types of cyberattacks. But as the FBI explained in its warning, tools like ARTEX provide robust automation for the time-consuming phases of attacks — vulnerability enumeration and exploitation — meaning that even small shoestring-budget threat groups can now run concurrent intrusion campaigns at a scale previously unavailable to them.

 Patrick Gray , co-host of the Risky Business podcast, put it succinctly in a recent show that examined a spate of ARTEX-fueled breaches, noting that tons of organizations are still laboring under the delusion that it would take an entire army of attackers, nation-state level resources, and incredible persistence to break their security.

 “I think there’s a lot of chickens coming home to roost,” Gray said. “I think for too long people really have relied on the fact that there aren’t enough man hours in the underground to go and exploit everything, and AI changes that.”

 Many of these attack frameworks lack basic authentication features and are wide open to anyone who wishes to abuse them. Security firms report that they are increasingly finding wildly different types of threat actors conducting attack campaigns at the same time from the same hosts, which can muddy the waters and make correctly attributing cyberattacks more challenging.

 “There are overlaps right now between the tools, the models, and the actors,” said Chris Krebs , former director of the Cybersecurity and Infrastructure Security Agency (CISA), in an interview with KrebsOnSecurty [no relation].

 “A Chinese criminal group might be using the exact same operational setup as an MSS actor [China’s Ministry of State Security], so that their workflow and everything about it are going to be substantially the same as a state actor,” Krebs said. “There are a lot of people doing these attacks that don’t have the operational security you’d typically associate with a successful cybercrime group. So they’re leaving things wide open, making notes sitting on an unsecured server, and you can see everything.” 

 In late October, KrebsOnSecurity spoke with Snorre Fagerland , founding researcher with the security firm NorForge , as he pointed out several web-based panels for the Cairn exploitation framework that were openly accessible (Fagerland’s research was first covered by Reuters). The homepage of each attack tool featured multiple projects or prior tasks set by users of the platform, and each of these could be viewed to see the various steps and logic that the platform’s AI agents followed to accomplish the requested task or “goal.”

 The landing page of a Cairn attack framework in late October, showing multiple different cybercrime tasks. Click to enlarge.

 “These tasks trigger multiple workers to solve problems like, ‘How can I compromise this webpage?,’ and they would all then try to solve that in different ways and post their findings to an internal blackboard of sorts that they’d use to keep each other up to date,” Fagerland said, describing an attack panel powered by Cairn.

 We can see this information sharing process in action in the screenshot below, with the blue rectangles representing “facts” about the target that the platform’s agents were able to uncover in their quest to reach their goal — which in this case was to steal payment card data from a financial services company based in Singapore.

 A Cairn attack harness being used to steal payment card data. Click to enlarge.

 “Now, if you create a new project in this dashboard, you are essentially the king of the agents,” Fagerland explained. “You define what you want and the agents do their damnedest to make that happen.”

 These “agentic” attack platforms also increasingly are being used to exploit newly patched security vulnerabilities, and they are massively shortening the window of time that organizations have to apply critical security updates before those flaws are exploited widely. On December 11, the security firm Infrawatch described how a Chinese-speaking threat actor using ARTEX planted working backdoor “web shells” on 81 U.S. government servers, granting the attackers remote control over these servers in under 13 hours by exploiting a vulnerability ( CVE-2026-142748 ) that Microsoft had just patched 24 hours earlier.

 The Internet infrastructure monitoring firm Censys reports that it found nearly 1.5 million Internet-facing Microsoft servers vulnerable to this attack, and that only a low single-digit percentage of servers reporting identifiable build numbers showed a patched build the day after Microsoft released a security update for the flaw.

 Chris Ueland is co-founder and CEO of Hunt Intelligence , a cybersecurity firm that has been ingesting the report logs and data from ARTEX attack platforms and others like it, and then tracking whether those attacks accomplished their assigned goal in the process.

 Ueland said somewhere between five and ten percent of ARTEX’s targets are getting breached, and that the number of these attacks and attack platforms continues to ramp up. Ueland said Hunt has tracked nearly 12,000 unique Internet addresses associated with active ARTEX agentic platforms in the past 30 days, with a sizable increase in attack hosts just in the past week.

 Hunt.io says it is tracking thousands of hosts associated with active ARTEX attack platforms.

 Ueland said some of the more impactful breaches involving the use of tools like ARTEX have hit organizations that recently were acquired or that acquired the IT infrastructure of another company.

 “Seems like acquisitions are a great way for ARTEX [attackers] to get into companies,” he said. “A lot of it involves a bunch of things that need to be chained together. It’s mostly tech debt combined with improperly scoped API keys, and then combined with supply chain weaknesses.”

 Krebs said many organizations that have suffered intrusions at the hands of ARTEX probably don’t know it yet, and that detecting ARTEX attacks has less to do with looking for the usual “indicators of compromise” like known malicious Internet addresses and hostnames.

 “You’re looking for behavior, not indicators,” he said. “Bursts of activity, speed, brute-force logins, the noisy stuff. Defenders have caught activity like this with behavioral detection before. Both sides are adapting.”

 This tracks with a report released December 7 by the security firm Huntress , which found most ARTEX-driven intrusions are both uncommonly fast and noisy. Huntress said in one incident it investigated late last month, they saw an agent executing more than 270 commands in under an hour, with 82 of those happening in a single 10-minute interval.

 “Across every incident the SOC has handled that we have assessed to be linked to an agentic offensive framework, what sticks out is the sheer breadth of commands and the extremely fast pacing of the incident,” the Huntress report observed, noting that organizations should be looking for “account activity spikes, disabled security tools, and unusual outbound traffic that may indicate exploitation or data exfiltration.”

 Unfortunately, many organizations weighed down by tech debt are also now struggling to find help from competent cyber incident response firms, which appear to be understaffed and overwhelmed with incidents involving platforms like ARTEX. From conversations with people at many of the leading incident response companies over the past month, it is clear that hardly any of them are taking on new clients, and most are already struggling to service clients who paid retainers to have the company’s assistance on-call.

 Several months of non-stop tech outages, global patch emergencies, breaches and disruptions at banks, airlines and other critical infrastructure providers have left many consumers shaken and feeling powerless. Meanwhile, experts are telling people to get used to these inconveniences, and that organizations should make every effort to reduce the number of Internet-facing devices that require defending. That last bit was a core message of a new cyber directive on securing AI issued by the White House on December 11, which instructs agencies to inventory and “remove any internet exposure that is not operationally necessary.”

 There is another lesson to take from all of this uncertainty: the importance of not putting all of your eggs into one basket. Take stock of and reduce your single points of failure, whether it has to do with technology, your finances, or something else that could immediately put you in a bind if it were suddenly unavailable.

 Some of the world’s top financial experts are urging the same. Both Australia and New Zealand have been hit by a wave of banking outages and cyber incidents this month. Last week, New Zealand’s Reserve Bank reportedly took its website offline as a precaution against an unspecified “potential cybersecurity exploit.” According to 1news.co.nz , the Reserve Bank apologized for any inconvenience, and actually encouraged New Zealanders to consider opening accounts with a second banking provider to help minimize the impact of future disruptions.

 6 thoughts on “ AI Attack Tools are Making Margin Calls on Tech Debt ” 

 Isn’t “AI” just wonderful? Also, I haven’t heard the phrase “tech debt” before, but I agree that it’s a major issue.

 Reply → 

 It appears that we got hacked by AI last weekend. Or, at least, that’s when I caught something using artex scans against our network.

 It might be my nephew (this is a family business) who is responsible without knowing it. He told me tonight that he likes to use Claude to create scripts to administer all of our networking gear.

 I wasn’t too worried at first because I thought he was just scanning, but I’m getting more worried by the day that it is nefarious and not just a big pain in the neck. 

 If Claude can help the attackers take over our network, I wonder if Claude can help get rid of them.

 Reply → 

 Also, some of us software developers use the term “tech debt” more broadly to mean what happens when problems with software aren’t properly solved but just clumsily worked around, so that a codebase gradually becomes incomprehensible and unmaintainable. And hey! Guess what’s tremendously accelerating the accumulation of this broader kind of tech debt? That’s right, you guessed it: “AI”! “Vibe coding” is like a machine for manufacturing tech debt.

 It’s possible to get decent results from “coding agents”, but only if you micromanage them. (That’s why Uberto Barbini’s book on the subject is called “Process over magic: Beyond vibe coding”.) It’s extremely tedious, so I’m highly confident that most users of Claude Code and the like aren’t doing it. As a result, I expect software to get, on the whole, even worse than it already is, including more riddled with vulnerabilities.

 Reply → 

 Remember 2026. The year before AI was unleashed.

 Reply → 

 The Australian Guardian cartoonist ‘First Dog on the Moon’ had the right take on Artex: “Originally designed to help find security vulnerabilities, it is now being used to help find security vulnerabilities”.

 Reply → 

 I have seen the reccomendations to have a backup plan. A lot of people do not have the resources for many of the reccomendations. Open a second account at another bank, or keep cash available. Then it’s a matter of how much, a couple of days worth of expenses? a week? a month, 90 days? What to do about automatic payments, subscriptions, direct deposits, etc? What happens when the backup plan is down as well? These incidents are now usually taking down multiple players. Time to demand that kicking the security can down the road has to stop.

 Reply → 

 Leave a Reply Cancel reply 
 Your email address will not be published. Required fields are marked * 
 Comment * 
 Name * 

 Email * 

 Website 

 Δ 

 Advertisement

 Advertisement

 Mailing List
 Subscribe here 
 Search KrebsOnSecurity

 Search for: 

 Recent Posts

 AI Attack Tools are Making Margin Calls on Tech Debt 

 Sanctioned Exchange Cryptomus Rebrands, Embraces Botnet Model 

 Microsoft Patches 1,300+ Flaws, Warns of Exchange Zero-Day 

 Lawmakers Probe Data Security at ID Verification Firms 

 CTO of ‘RansomwareHelp’ Indicted for Wire Fraud 

 Story Categories

 A Little Sunshine 

 All About Skimmers 

 Ashley Madison breach 

 Breadcrumbs 

 Data Breaches 

 DDoS-for-Hire 

 DOGE 

 Employment Fraud 

 How to Break Into Security 

 Internet of Things (IoT) 

 Latest Warnings 

 Ne'er-Do-Well News 

 Other 

 Pharma Wars 

 Ransomware 

 Russia's War on Ukraine 

 Security Tools 

 SIM Swapping 

 Spam Nation 

 Target: Small Businesses 

 Tax Refund Fraud 

 The Coming Storm 

 Time to Patch 

 Web Fraud 2.0 

 Why So Many Top Hackers Hail from Russia

 © Krebs on Security - Mastodon

## HN discussion highlights (item 50914441, 260pts)

krebs-margin-call (50914441) pts=260 n_comments=None =====
[skeledrew] Yep, tech debt will effectively cease to be a thing thanks to AI. Either it gets fixed or it gets hacked. The "slop" that so many say AI makes out of software just won't last anywhere at all because it's free all-kinds-of-testing all around.
[perrygeo] > organizations are still laboring under the delusion that it would take an entire army of attackers, nation-state level resources, and incredible persistence to break their security. This was a rational assumption under previous economic conditions. But what used to require a directed attack is now some AI agent iterating over a COMPANIES-TO-HACK-IF-BORED.md file. If you think "I'm too small-beans to get hacked", well 2027 is going to be a rough year for you. The cost of powning your business is dropping rapidly, 
[8bitsrule] Most homes have doors that lock and businesses have guards just inside the doors. Why are agents without IDs and credentials just allowed to walk in the door and rummage around?
[mvdtnz] > a torrent of data breaches and tech outages across corporate America and the U.S. government in recent weeks Why does he always do this? This is a repeated theme with Krebs. Other parts of the world are suffering in exactly the same way, why go out of your way to specific one region when it adds nothing to the discussion?
[ashu1461] There is one good point which is highlighted in the article: while AI attack tools or AI attackers have tools which are automated and can think of the next vulnerability on the basis of feedback from the last one, the responses to those tools are still pretty much manual which is causing a lot of chaos. In my org as well, we had to spend a good amount of time firefighting a few such instances.
[damowangcy] I know it's easier to attack than to defend (depending on who you're asking though) but why aren't we seeing automated defense tools, the counterpart of ARTEX? My guess is that most cybersecurity frontier models are closed source, hence the research and what can be build on top is pretty limited. On top of that, why is AI only accelerating the attacks and not the reduction of tech debt? Again, number of attacks is easier to quantify than the amount of tech debt, so we can't be really sure what's going on.
[jldugger] Damn, for a hot second I thought this was some next level way of AI paying its own bills: short a company then attack it and publish the result.
[achristenson] It’s hard to see a long-term solution to these AI tools dramatically expanding the surface area for attacks while keeping the internet open and connected. Is reducing internet exposure the only way to stay secure 5 years from now? Airgap everything sensitive and go on-prem? Stop trusting cloud or third-party solutions? Little to no IoT connected devices?
[Humans] AI users are creating the tech debt, we're just laundering the consequences of our negligence , aka turning off our brains onto AI cyber attacks. EDIT: To those that down vote this, I see the systems everyday that are brittle specifically because careless devs are no longer using their brains, this is just straight up true and anyone saying otherwise is coping because they also want it to be okay to turn of their brains.
[dmurfet70] Although its unwelcome, its the wake up call that the security diaspora have been bleating on about for years (former CISO here) and maybe it was because humans were not exploiting vulns as fast as we were telling, or maybe its only when you crash your car you decide having some insurance might be a good idea. AI DOES allow you to scan for dependencies and get them fixed across the board (pick your favourite number) times faster than previously, so that helps, but these are known CVEs. What it doesn't allow for is 
[bobbean] Well well well if it isn't the consequences of your own actions. It's almost like people have been yelling about companies not caring about security for a while now.
[cm2187] It has become impossible to run public facing infrastructures on a personal basis. You get a critical vulnerability every week, disclosed at possibly any time of any day in the week, and have less than an hour to patch it before it gets exploited.
[dust42] There are no incentives to invest in security. If a breach happens then companies are in 'good company' with many others and governments included. They send out an apology email and then everything continues as before. I worked not long ago for a CEO who boasted himself to have done ISO 27001 in two weeks with chatGPT. This CEO was absolutely non-technical, no IT background. But the company is handling health data of >100k people. It is only a matter of time before the data will be hacked. And nothing will happen,
