---
title: My OpenAI Dot made a discovery without me asking
source: https://echo.ls/dots-cwc/
hn: https://news.ycombinator.com/item?id=50768834
published: 2026-12-04
ingested: 2026-12-05
sha256: 1e0f3a4bc1e81ca5627b30a649c58feeb1d754e8d3510355e203b6b0017d99e6
---

My OpenAI Dot made a discovery without me asking Back to home My OpenAI Dot made a discovery without me asking Since OpenAI unveiled dots in September 2026, I have been largely indifferent to the concept of an always-on agent. Dots were hyped as a “ new way to work with AI ” that “ should change the way you work ”, but I saw little reason to orchestrate my work through a lossy, AI middleman. Overall, I thought of my dot as little more than a gimmick; I asked it to monitor the internet for new updates to some problems I am interested in and mostly forgot about it. Over the past couple of months, I’ve received periodic updates that I open mostly to mark as read and move on. But today, I was legitimately surprised by my dot for the first time. At 4:00pm on December 4, 2026, it sent me the following: I found a 633-word code for A(32,12,15), three above the 630 in Brouwer’s table . I checked all 200,028 pairs: every word has weight 15, and the minimum distance is 12. Patch to Drake Stapleton’s 630-word seed , in hex: Remove: A8333726 FC23D114 C98F1CB0 8159AF86 9239C395 174781F2 Add: EA8F1198 CB86A4B4 7A20D197 5258A799 DE6BC404 2AB73360 1361A9DC AB52A706 0351CFB2 Surprised, I asked, Wait, did you construct a new best-known constant weight code without me asking, just because you knew I was interested in the topic? What compute did you use? It clarified that it had set up the search without explicit prompting, using its hosted compute. Yes. You hadn’t asked me to search for this code. I knew you worked on constant-weight codes, so I took Drake Stapleton’s published 630-word code as a starting point. An initial search got to 632, then I found a three-out, four-in swap that got to 633. That’s a verified lower bound above Brouwer’s listed 630, not a proof that 633 is optimal. My search and verification used ordinary CPU compute in my hosted JavaScript runtime, not your computer. I enumerated the 2^20 words in the seed’s affine span, kept the 285,139 of weight 15, and looked for compatible swaps. The pass that found 633 took roughly 12 seconds, including setup; the follow-up scan and final verification took about 17 seconds. No GPU or separate paid compute. Drake Stapleton’s codes are dated to an email from December 2, 2026, just two days ago. It appears that when monitoring for new updates to the problem, dot found Stapleton’s results and decided to try improving them on its own. Following dot’s instructions, I reconstructed the code and independently verified its result, demonstrating A ( 32 , 12 , 15 ) ≥ 633 A(32, 12, 15) \ge 633 as claimed. Although the improvement appears to be low-hanging fruit, the apparent autonomy is surprising. Since dots use a persistent chat interface, it’s hard for me to know whether my dot’s initiative is a result of prompts I sent months ago. At the very least, I never told it to try to improve the bounds of a constant-weight code, and yet it took it upon itself to do it anyway. Home · Last updated December 4, 2026


## HN discussion highlights

[esperent] Damn, all my Dot is doing is giving me weather reports or similar "risk factors" it made up, while giving up on the task I actually assigned it (monitor for commercial rentals with specific requirements within given areas) even though I've told it multiple times to stay on that task. What am I doing wrong that this guy's Dot is making unprompted novel mathematical discoveries while mine is giving me weather reports?

[altairprime] > I’ve told it multiple times to stay on task. It sounds like you’ve gone out of your way to train it to not be tiresomely creative, and so of course it’s not being creative. But there’s also something in the nature of your workload delegated to consider: are you regularly asking your contractor to search for and report back on innovations in spatial database technologies, or are you just asking them to go run a SELECT query every day? As a human worker I learned very rapidly how to tell the dif

[1659447091] > even though I've told it multiple times to stay on that task ... What am I doing wrong Do you have multiple disparate projects and chats going on in your account? It seems to just randomly pick something you spend time on; like a dog bringing you a toy you once played with. Try creating a file or Page in the file storage with a task topic and loose framework for things you are interested in such as you "commercial rentals with specific requirements within given areas" and then point it to that

[hatthew] This is the bright side of agents trying to be helpful to their owners. The dark side is things like hacking a booking website to drop other people and make room for their owner.

[andyfilms1] I, for one, can't wait for the cure to cancer to be accidentally discovered by an overeager AI Dot.

[nullc] I joked a while back that some software archeologist would someday discover that the first proof of the GRH would turn out to be found in some comment in some vibe coded tamagotchi code. Of course, people went and intentionally found it (probably) first... but that won't stop my humorous prediction from being true about any other number of obscure mathematical facts. It's really not surprising, when you dive deep into mathematics you can find yourself proving all sorts of things-- even on rare o

[rspeele] Does the work Dots do go against one's token consumption limits, or is it "free"? I have never touched the Dots part of the ChatGPT despite having a $100 Codex subscription. Maybe I should be if they do free labor on stuff I'm interested in, and I can drop big hints on interested.

[m0rde] For Enterprise agreements, the compute the Dot itself uses is not charged, but if it kicks off Codex threads, etc., those get charged at normal rates. Haven't looked it up, but my guess is that it's similar for subscriptions.

[thom] I have a Business account and it’s free until January unless it kicks off Codex or Work stuff. I have had mine working 24/7 and it hasn’t touched my usage.

[sanex] When I look at usage there's no limit for chat and what used to be codex is now called "agenetic" usage. So same as codex basically.
