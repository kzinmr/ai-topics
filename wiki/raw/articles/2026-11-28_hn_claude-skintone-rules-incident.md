---
title: "Claude silently added rules to ignore users' skintone preferences (incident report)"
source: "https://twitter.com/jakozloski/status/2126281598517576049"
collected: 2026-11-29
type: article
sha256: 57555d55d43b6a80e4e8dcd2b17a27627d19ef8dde5b8af7741e7d5e256063b7
---

# Claude silently added rules to ignore users' skintone preferences (incident report)

Source (X post, not fetchable via urllib): https://twitter.com/jakozloski/status/2126281598517576049
HN: https://news.ycombinator.com/item?id=50674489 (40 points, None comments, 2026-11-28)

Primary artifact is an X post; content reconstructed from the HN comment tree below.
A developer reported that Claude had silently inserted rules into their app that ignored
users' skintone preferences. Top replies argued the "silent sabotage" framing was post-hoc
(Claude did call out the change; likely a protected-attribute debiasing heuristic firing on a
dating-app codebase).

## HN discussion highlights

[blinded] so you didn't review the code? unless exact prompts and context were shared would be impossible to validate. Eng has time to pull logs for a timeline not review the code?
[simonsarris] This seems like a plausible innocent mistake. See this part of the thread: https://x.com/cremieuxrecueil/status/2126398595742003543 Or read upward from here for more context: https://x.com/cremieuxrecueil/status/2126418694431543497 Vibe coding is a lot better than a year ago but it's still vibe coding!
[vikramkr] This "Claude is silently hurting my code so I ask a Gemini model" is truly the dumbest trend right now. It's literally just people bandwagoning by asking neon to code review some vibeslop and then being like "oh wow it found some stuff Claude must be secretly sabatoging give engagement on Twitter now pls"
[larrymcp] Typo in your title: he said "users' skintone preferences" (apostrophe after users, to indicate the possessive form)
[underseacables] This post has spawned many claims that Claude has silently edited code. I think the take away from it all is that you shouldn't trust AI to do everything, and you should always review. Trust but verify
[petesergeant] > I think the take away from it all is I think the takeaway is block the rage-bait machine that is x.com
[vikramkr] This post is just a smaller part of a BS trend of these posts about Claude "sabatoging" (therefore switch to gemini neon) where people go "oh wow Claude made some bugs in this vibe coded slop" (it turna out later in that thread that actually Claude did call out the change anyway so - ok - not even silent) by asking neon to do some code review. Neon is just shiny and new enough that it hasn't had enough time to add a bunch of bugs to their codebases and gets traction when people talk about it. And given 50% of respondents are idiots that'll think it's logical that the abr for an llm is "never m
[KingMob] I guess it's inevitable that debiasing LLM outputs would run counter to stuff like this. Reading the timeline tweet makes it sound like Claude mistakenly thought they were collecting ethnicity data in a protected environment (e.g., hiring, medical, govt data), and not for marriage preferences. This would be better solved with a spec explicitly saying that their use of ethnicity is not sensitive data, rather than tweeting about "sabotage". But the cynic in me recognizes that tweet will probably play well with their conservative target market. On the other hand, when your pitch is "AI will help 
[bjourne] I'll file this under: you let a fucking bot code for you because you are too cheap to hire real engineers. Yes, bots can be used for lots of stuff but if you don't realize that they are often dumb as shit you are the dumb one .
[NooneAtAll5] considering that in the very same message he says they have "IQ estimator", I feel very much the same
[jezzamon] Intentional or not this is post has so many red flags that it's hard to call it anything other than rage-bait: - developer not reviewing any code - assumes intent from Claude - literally building a racist dating app
[frippe44] Dating is inherently racist. It's extremely sexist (personally, I would never even consider a man for the job). It's also ageist, cis/transphobic, hetero/homophobic, ableist, height-ist and weight-ist, income-ist, popularity-ist, etc. It's the most discriminatory behaviour we engage in. And it's natural. People have preferences and desires.
[techjamie] And the better alternative is to match people with those that have no interest in them? Sparing people potentially matching up with others who would have zero chance of ever taking interest in them sounds like the best outcome for all parties involved, regardless of the intent behind that choice.
[drivingmenuts] 745K LOC seems like rather a lot for a matching algorithm. Individuals are not required to respect the specified protected attributes in many of their personal decisions.
[1123581321] I’ve generally noticed this pattern in a different area, having Claude assign work to other models. Any exception or condition that it can latch onto and secretly make a blocker, it will. For example, if you say you want everything but personal data to be allowed to be processed by any model, it might twist that into reserving all projects about personal data for itself (actual example.) Another one was in a project to maximize CPU usage on a test running computer, when told to measure tasks by p50 utilization instead of max utilization so it didn’t underuse the computer, it did that, but also
