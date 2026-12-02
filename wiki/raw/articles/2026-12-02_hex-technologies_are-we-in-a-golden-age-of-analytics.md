---
title: "Are we in a golden age of analytics?"
source: "Hex Technologies Blog"
url: "https://hex.tech/blog/are-we-in-a-golden-age-of-analytics/"
scraped: "2026-12-02T06:00:42.966260+00:00"
lastmod: "2026-12-01"
type: "sitemap"
---

# Are we in a golden age of analytics?

**Source**: [https://hex.tech/blog/are-we-in-a-golden-age-of-analytics/](https://hex.tech/blog/are-we-in-a-golden-age-of-analytics/)

Skip to main content
📈
A new era for Hex and data:
Announcing Hex 4.0 and a $100m fundraise building toward the agent-native future for analytics.
Blog
Are we in a golden age of analytics?
AI is making analytics easier. But that's only half the story.
Katie Bauer
Data teams
December 1, 2026
Share:
twitter
linkedin
In this article
More people, from more teams, more often
People aren't just asking questions. They're going deep.
Most of this isn’t even happening in a BI tool!
What’s the playbook for a golden age?
Get started for free
If you choose to spend your career in the data world, you do it because you believe in the power of data to shape your understanding and actions for the better.
But doing that is easier said than done. I’ve worked up and down the data stack, and after years of defining and redefining metrics, building dashboards, and rolling out the latest data technology du jour, it has always felt like there’s a ceiling on how many people were willing and able to use data. I’ve long been skeptical that the interface was the problem, but the ease of working with data through AI over the past year has begun to change my mind.
But access is not the same as impact. Are people actually using data for the better, or are we just building more dashboards, faster? Is the way data makes it into our work and decisions evolving too?
Working at Hex gives me the privilege of seeing this up close, and the early signs are that people are legitimately trading tokens for insight. Here are a few trends I find most interesting, and what I think it means for data teams.
More people, from more teams, more often
For many people for many years, “data” functionally meant knowing SQL or a drag-and-drop BI tool. Neither was impossible to learn, but they required enough effort to mean that the group of people who could get to data themselves was automatically pretty small.
But that's obviously changed as the barrier to entry’s dropped to typing out a question. Since launching our conversational analytics product, Threads, in
October 2025
, we’ve not just seen more questions get asked, but a much broader range of
who
is asking them.
Across Hex customers, we're seeing the biggest usage burst come from functions that are not the usual suspects. When I’ve previously rolled out a BI tool, I’ve never seen especially widespread adoption among sales, customer, or engineering teams, but across Hex’s customer base, those are the groups we see growing fastest.
The surge in data usage isn't coming from the usual suspects.
Encouragingly, this doesn’t appear to be a one-off experiment or people simply dipping their toes in. They’re coming back regularly and making data apart of their regular week.
People aren't just asking questions. They're going deep.
But again, usage is not the same as impact! We’ve all seen dashboards become a gloried interface for exporting to CSV, with all the substantive work either happening elsewhere or being unceremoniously thrown over the wall for the data team to figure out.
This was very much a reflection of the technical barriers mentioned above, and it meant that most data work stopped after answering “what happened?”. But now that the next step is simply asking another question, it’s natural for people to keep pushing into the “how”, the “why” and the “what’s next”. Since last year, we’ve seen the share of Threads with users having conversations of 10 or more messages in a given month triple, going from 7.5% to 23%.
The first answer is increasingly just the beginning.
In the past these types of deep dive investigations were largely reserved for data teams, but that’s no longer the case. We’re seeing Finance, Marketing, and Product folks having 10+ message Threads at roughly the same rates (or more!) as people on data teams.
Deep investigations are no longer reserved for data teams.
Long conversations could be a lot of things, though, especially when asking your agent to tweak a chart’s formatting counts as a conversational turn. But the structures of these long conversations are not just whittling and refining. Relative to one-and-done quick questions, Threads with 10 or more messages involve
building charts
and more sophisticated analysis methods in Python. We’re also seeing agents draw more on
existing analyses and past threads
, tribal knowledge tucked away in
code repositories
, and other forms of context.
With every follow-up, agents are more likely to reach beyond semantic models.
One thing that caught my eye in particular was how little semantic model usage changed as conversations got longer, so I dug into that a bit further. Essentially, if you have a semantic models in your workspace, your agent will use them. But the longer a conversation goes, the more likely your agent will find the limits in their coverage. In these Threads that are 10+ messages long, we see that 92–97% of query steps involve SQL written by the agent rather than queries through the semantic model.
The specific numbers paint a dramatic picture, but it does reflect something all seasoned data professionals know in their bones: you can’t anticipate every question people will want to ask. In the past, we covered these gaps by writing SQL by hand on behalf of our stakeholders. Now we have agents to pick up that slack.
Most of this isn’t even happening in a BI tool!
One of the most striking things about all of this is that while Hex is being used by more people than ever, fewer and fewer of them are actually
going
to Hex to use it.
As of October 2026, 51% of new Threads were being initiated by agents outside of Hex, like Claude, ChatGPT, and Cursor.
More and more data questions are happening outside analytics tools altogether.
In a previous chapter of my career, I spent a lot of time thinking about developer velocity, and one of the biggest lessons was that data is most useful when it’s embedded in the tools someone would be using anyway.
As more people build their own agents and use MCP to flesh out missing functionality, it’s easier than ever to bring data into your workflow. Whether you’re a developer checking product usage stats to inform what you’re building or a sales rep prepping for a QBR, pulling in the data you need is now only a prompt away.
What’s the playbook for a golden age?
Increasingly, data is everywhere! It does feels like we’re entering a golden age of analytics, but the question on every data person’s mind is how we prepare for it.
When I talk to friends and colleagues leading data teams, it’s clear the playbook for this era is not yet written. But I do think it’s worth questioning some of our assumptions based on what we used to see folks do with data.
For one, the people we've historically seen most eagerly adopt analytics tools might not be the best representation of who's actually going to use them today. That salesperson you've never talked to, or the executive you assumed only looked at the same dashboard, might actually be worth bringing into the room or factoring into your decisions as a data team.
Two, what’s the new balance between modeling data up front and discovering what’s important by paying attention to what your stakeholders care about? Clean foundations and a high quality data model are as important as ever, but when orgs and products are changing so fast, there’s a lot of leverage in less structured forms of context, like previous analysis or the code in your application’s codebase. Rather than incur tech debt by modeling everything up front, these more ephemeral forms of context can give you the breathing room to see which topics and concepts are stable and important enough to be worth properly modeling.
And perhaps most importantly, if analytics is becoming part of whatever people are already doing, how can we shift our strategies from pushing everyone into
our
tools to making it possible for them to pull data into
their
tools? I suspect we’ll spend a lot less time worrying about how to make sure everyone is seeing the same thing in the place, and a lot more worrying about how to make the same data, context, and artifacts relevant to people working in many different types of agents.
Things are changing a lot, and probably aren't going to slow down anytime soon. But after years of trying to get more people to use data, it does feel like we're finally making progress.
Share:
twitter
linkedin
This is something we think a lot about at Hex, where we're creating a platform that makes it easy to build and share interactive data products which can help teams be more impactful.
If this is is interesting, click below to get started, or to check out opportunities to join our team.
✨
Get started for free
👩‍💻
Open roles
More on Data teams
BLOG
Introducing the Knowledge Engine
Katherine Harrison
·
November 19, 2026
BLOG
The AI data sprawl
Barry McCardel
·
September 9, 2026
Nobody can trace it. The data team still owns the mess.
BLOG
Introducing Hex 4.0
Olivia Koshy
·
October 27, 2026
Made with
🍩
☕
🥟
🍺
🍰
🔮
🔒
🥖
🍷
🛌
💜
🥨
🛹
🍤
🧄
🍞
🥥
⛳
🤞
✨
🔊
🎧
🌊
🍀
🤠
🎷
on
🌎
.
Platform
AI and agents
Agentic notebooks
Conversational analytics
Context Studio
Data apps
Hex CLI
Business intelligence
Exploratory analysis
Embedded analytics
Integrations
Changelog
Resources
Pricing
Switching to Hex
Enterprise
Docs
Blog
Events
Templates
Compare
Trust Center
Status
Company
About
Careers
Customers
Solutions
Media kit
Newsroom
Connect
Request a demo
Technical support
Contact us
LinkedIn
X (Twitter)
YouTube
©
2026
Hex Technologies Inc.
Privacy policy
Terms & conditions
Modern slavery statement
You have opted out of data tracking
