---
title: "AI cyberattacks will be good for software engineers"
url: "https://seangoedecke.com/ai-cyberattacks-will-be-good-for-software-engineers/"
fetched_at: 2026-12-14T10:10:48.535726+00:00
source: "seangoedecke.com"
tags: [blog, raw]
---

# AI cyberattacks will be good for software engineers

Source: https://seangoedecke.com/ai-cyberattacks-will-be-good-for-software-engineers/

The 1500s was a good time to be a stonemason. The advent of gunpowder artillery in Europe meant that existing fortifications had to be completely redesigned and rebuilt. Thin stone walls were replaced with thick earth ramparts that could absorb the impact of cannon. Bastions were made squat and strong, so the recoil of defensive artillery would not tear them apart. The amount of money spent on this work was
staggering
: between the 1520s and 1550s, fortification expenses increased
seven hundred percent
, and the salary of skilled engineers often
doubled
. Expensive or not, it had to be done. The old fortresses simply could not stand against cannon.
The 2020s is, among other things, the era of
massive widespread cyberattacks
. Right now — today! — the shelves at my local supermarket are bare due to
a series of successful hacks
against Woolworths:
This week the Australian federal postal service was
hacked
as well. And of course there is now a steady drumbeat of vulnerability announcements: in this month alone,
PHP2Shell
,
Ruby2Shell
,
NemesIIS
, and more. HashiCorp’s hosted Terraform service has been
down
for
four days
, with no indication of when it’s coming back up. What’s going on?
AI models are pressuring weak software systems
AI models,
obviously
. Probably abliterated open-source models, tasked with finding and exploiting vulnerabilities in enterprise software products. It was an unspoken truth during the 2000s and 2010s that basically any system could be hacked if the right experts put in the time and effort. Now anyone with a thousand bucks to spend can run a swarm of AI agents that’s as good or better than those experts.
Companies with weak engineering capabilities — companies that have small, low-paid engineering teams and rely on contractors to do critical work to a barely sufficient standard — are getting absolutely massacred by AI attacks. Their software systems were built long ago by a group of engineers who are no longer with the company, and are maintained by a skeleton crew who don’t feel comfortable making sweeping infrastructure changes or deploying new instances of services. So when key parts of the system get compromised, and sweeping infrastructure changes become essential (for instance, bringing up
1
a new deployment of a service on a different cloud platform), they simply cannot do it.
The British Library’s
postmortem
on their October 2023 ransomware attack is an interesting case study of this point. More than three years later, many core services are still not back online (pre-2023 archives, for instance). Supposedly the “legacy infrastructure” that the British Library relied on was so out-of-date that they were completely unable to bring it back up, despite having secure backups of all of the data on hand and three years to do the work.
It is no longer workable for a large company to operate without a competent software engineering team.
The way most companies have engaged with software for the past few decades has been to pay the occasional expensive one-off cost to build a new system — usually via contract labor — and then maintain it as cheaply and minimally as possible. The resulting system was vulnerable and fragile, but that didn’t matter because the cost of an attack exceeded the likely gain
2
. Now that the cost of attack is plummeting, these systems are all going to get popped.
Let a million tech companies bloom
Can’t agents fix the problem? Maybe eventually, but not yet. Bringing complex systems back online is precisely the kind of work where humans have the edge: it’s high-stakes, so mistakes are costly, the systems are typically overgrown and mysterious and not amenable to spilling their secrets via MCP tooling, there’s often an enormous amount of relevant context required to make good decisions, and the solutions often require creative, big-picture thinking. Agents can definitely help! But this is a case where LLMs will
reward expertise
instead of replacing it.
Why can’t companies simply engage more security consultants to harden their systems? As the British Library report emphasizes, the problem is not that the system was vulnerable. All systems are vulnerable
3
. The problem is that
disaster recovery
is hard — and not just hard, but hard in a way that requires deep familiarity with the systems being recovered. It’s not realistic to parachute in a team once you’re in trouble. You need a team that already has experience with the codebase: ideally a team that has stood up pre-production versions of the system or recently migrated it already.
In short, you need to behave like a normal tech company, which means you need to hire and compensate software engineers like a normal tech company. This is going to be a bitter pill to swallow for many executives, just like increasing the military engineering budget by 700% was a bitter pill for the kings and princes of the 16th century. But it’s not avoidable. The companies that don’t do it are going to suffer horrifically. Woolworths is facing
$150M
in lost revenue from its current security incident,
and it isn’t the only major security incident it’s faced this month
. This will rapidly become an existential problem for these companies.
Despite appearances, I think the 2030s are going to be a good time to be a software engineer. The optimistic case for software engineering post-AI has always been the
Jevons paradox
: that the demand for software engineering will increase faster than the pace of automation. It’s unclear whether there is demand for a hundred times the number of software systems, but “every single large non-tech company will now require a ‘standing army’ of competent engineers for disaster recovery” is exactly the kind of situation that could 100x the demand for competent software engineers.
