---
title: "Running Tenable and Qualys agents together at the same time"
url: "https://dfarq.homeip.net/running-tenable-and-qualys-agents-together-at-the-same-time/?utm_source=rss&utm_medium=rss&utm_campaign=running-tenable-and-qualys-agents-together-at-the-same-time"
fetched_at: 2026-12-07T10:10:30.026768+00:00
source: "dfarq.homeip.net"
tags: [blog, raw]
---

# Running Tenable and Qualys agents together at the same time

Source: https://dfarq.homeip.net/running-tenable-and-qualys-agents-together-at-the-same-time/?utm_source=rss&utm_medium=rss&utm_campaign=running-tenable-and-qualys-agents-together-at-the-same-time

The other day at work, someone asked me if I knew what happened if you try to run Tenable and Qualys agents at the same time on the same machine. Do they fight? Or do they play nice together? In this blog post, I’ll tell you what happens when you try to make two archrivals coexist.
The usual disclaimer
The Tenable agent is able to run together with its archrival Qualys agent better than one may think.
This should go without saying, but I do not speak for either company on this situation. Do not expect either company to support running their agents simultaneously. If you do run them both at the same time and anything goes wrong, each of them will tell you to uninstall the other one. Neither of them are in a position to test the rival agent running simultaneously with their own.
Can you run the Qualys and Tenable agents together?
But for several years, I was in such a position. I worked about five years for companies that partner with both of them. I was also in a position where I needed to generate data coming from both of them. So I dredged up some old, tired office PCs, loaded their agents on them, and watched what happened. I needed the data, but I was even more interested in how the agents would coexist.
Nothing bad happened. Both agents are relatively lightweight, because they know that they have to coexist with other security agents that are not known for being lightweight. Tanium may be the most notorious example. But I’ve also seen Crowdstrike Falcon, when administered badly, turn an i7 into a Celeron.
I will caveat this by saying I installed one agent, let it function for a good 24 hours, then installed the other. Installing both of them fresh within a short time frame of each other is more likely to cause problems, because both of them are most demanding when freshly installed.
But with that caveat aside, once both agents pull down what they need from the cloud to function on a day-to-day basis, they do a reasonable job of staying out of each other’s way.
I will also caveat it by saying I ran both of them using their default settings. Don’t expect them to coexist well if you crank one or both of them to the max.
My testing methodology
Of course, it’s one thing for these two agents to coexist in my basement, and another for them to coexist in a corporate environment. So I put the machines to work. I loaded the Folding At Home client on them and let it run at full power. I enabled both CPU and GPU folding if the system had a suitable GPU. CPU folding is less useful to the Folding At Home project, but is a better simulation of a corporate workload.
The agents and Folding At Home found a way to coexist and not adversely affect one another. I tell this story every time someone tells me they don’t want to load an agent because agents break things. Not every agent does, including two that were not designed to work together at all.
And to a small degree, I did end up testing this scenario in a corporate environment. During this same time frame, I had a client who was migrating from one of these products to the other, and they were doing so on a tight schedule. They were not fully certain they could finish disabling the old agent before it was time to start deploying the new one. They ended up with both agents installed on the same machine for a brief period of time, and they didn’t suffer any ill effects.
So is this something I recommend? No. But if you’ve got to do what you’ve got to do, will your systems melt down? Not in my experience.
David Farquhar is a computer security professional, entrepreneur, and author. He has written professionally about computers since 1991, so he was writing about retro computers when they were still new. He has been working in IT professionally since 1994 and has specialized in vulnerability management since 2013. He holds Security+ and CISSP certifications. Today he blogs five times a week, mostly about retro computers and retro gaming covering the time period from 1975 to 2000.
Related stories by Dave Farquhar
