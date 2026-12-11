---
title: "How We Built An AI CSM That Improved Response Time By 96%"
source: "ElevenLabs Blog"
url: "https://elevenlabs.io/blog/ai-csm"
scraped: "2026-12-11T06:00:54.695628+00:00"
lastmod: "2026-12-10T16:59:50.280Z"
type: "sitemap"
---

# How We Built An AI CSM That Improved Response Time By 96%

**Source**: [https://elevenlabs.io/blog/ai-csm](https://elevenlabs.io/blog/ai-csm)

Blog
Product
How our AI customer success manager improved response time by 96%
Written by
Matt
Alegria
Ally
Yeung
Jake
Tennant
Published
Dec 10, 2026
Listen
Listen to this article
0:00
0:00
0:00
1.0x
On this page
Introduction
Why we built El
An improved customer experience
What we learned
Next steps
El is our AI customer success manager, built on ElevenAgents. It's one of the easiest ways for customers to reach us. They tag El in a shared Slack channel or email our success inbox, and El either answers and takes the next relevant action or brings in the right person.
Since launching at the end of October, El has been added to about 300 customer Slack channels. It’s also triaged the customer success inbox, which serves thousands of enterprise customers globally. Its median time to first answer is just 110 seconds, a 96% improvement over the 51 minutes it used to take a person to reply. El has also resolved 45% of inbound Slack conversations without needing to hand off to anyone.
1
×
Auto
Why we built El
Every company has faced the same tradeoff: As you scale, either the customer experience slips, or the cost of delivering it climbs. We built El to break us out of that choice. We analysed 1,427 customer first-contact emails, and realized about half of them could be answered from repeatable documentation and account context. The rest, we found, should always reach a person.
This created an opportunity for a simple front door across Slack and email, where nothing goes unanswered. El takes the first set of repeatable questions, so our account managers can spend more time on strategic work with customers.
An improved customer experience
El brought massive improvement in response time, without sacrificing quality. To ensure El’s responses are grounded, it links the docs behind every answer, and when it can’t confirm something, it brings in the account team.
This creates a collaborative structure between account managers and El. When an AM joins a thread, they build on top of what El has already shared, without needing to look up the related documentation themselves. In one example, El answered a question about concurrency limits in a few minutes, and the account manager added the customer's 90-day peak usage to get to a better total resolution.
Another benefit to El’s speedy response time is that it is often the first to respond in an incident, when many customer queries may pop up at the same time. It shares a link to our status page, and debugging goes to our support and engineering teams.
In addition to saving our AMs time on common queries, El also captures feature requests for our product team, where another agent sorts requests and triages them to the correct team.
What we learned
Staged rollouts and guardrails let us build trust. We started with lower-touch accounts and expanded in batches, so we could fix any issues before going broader. El will not negotiate, confirm a cancellation, or guess at an answer, and when it is even a little bit unsure, it brings in the right person.
Adoption comes down to habit. Customers often tag their account manager by default instead of El. We ask account managers to bring El into conversations where it fits. When customers see El answer accurately in seconds, they start using it on their own, and adoption grows.
Next steps
El started as a front door for inbound customer questions, and we're now turning it into a more impactful teammate. In the future, El will reach out first, instead of waiting to be asked. This could mean flagging a customer who is approaching their concurrency limit before it becomes a problem. El will also act as a co-pilot for account managers, prepping account context ahead of calls and drafting follow-ups so AMs can spend their time on the conversation itself.
To build your own support agent across Slack, email, or voice, learn more about
ElevenAgents
.
Written by
Matt Alegria
GTM Director
View profile
