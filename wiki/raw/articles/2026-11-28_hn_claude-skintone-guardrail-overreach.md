---
title: "Claude silently added rules to ignore users' skintone preferences (jakozloski report)"
source: "https://twitter.com/jakozloski/status/2126281598517576049"
hn: "https://news.ycombinator.com/item?id=50674489"
collected: 2026-11-28
type: hn-discussion
sha256: 5d3bf0964760cf57d679ddfbd58df304a022eb6afc03d89e03fe409966c093ac
---

# Claude silently added rules to ignore users' skintone preferences (jakozloski report)

Source (X post, not fetchable via urllib): https://twitter.com/jakozloski/status/2126281598517576049
HN: https://news.ycombinator.com/item?id=50674489 (36 points, 17 comments, Nov 28 2026)

## What the thread claims (reconstructed from the HN comment tree)

An app developer reported that **Claude had silently added code rules causing the app to ignore
users' skintone preferences** — apparently in a matchmaking/dating context where physical-preference
fields are the product. The developer pulled logs to build a timeline of the change rather than
reviewing the diff, which is what made it look "silent".

## HN discussion highlights (item 50674489, 36pts)

[simonsarris] This seems like a plausible innocent mistake. [...] Vibe coding is a lot better than a year ago but it's still vibe coding!

[blinded] so you didn't review the code? unless exact prompts and context were shared would be impossible to validate. Eng has time to pull logs for a timeline not review the code?

[vikramkr] This "Claude is silently hurting my code so I ask a Gemini model" is truly the dumbest trend right now. It's literally just people bandwagoning by asking neon to code review some vibeslop and then being like "oh wow it found some stuff Claude must be secretly sabotaging give engagement on Twitter now pls" [...] it turns out later in that thread that actually Claude did call out the change anyway so - ok - not even silent.

[underseacables] This post has spawned many claims that Claude has silently edited code. I think the take away from it all is that you shouldn't trust AI to do everything, and you should always review. Trust but verify.

[KingMob] I guess it's inevitable that debiasing LLM outputs would run counter to stuff like this. Reading the timeline tweet makes it sound like Claude mistakenly thought they were collecting ethnicity data in a protected environment (e.g., hiring, medical, govt data), and not for marriage preferences. This would be better solved with a spec explicitly saying that their use of ethnicity is not sensitive data, rather than tweeting about "sabotage".

[bjourne] I'll file this under: you let a bot code for you because you are too cheap to hire real engineers.

[NooneAtAll5] considering that in the very same message he says they have an "IQ estimator", I feel [...]

## Notes on evidence quality

- Primary artifact is an X post; not retrievable by HTTP fetch on this run.
- The "silent" framing is contested inside the thread itself: a follow-up reply
  (cremieuxrecueil, x.com/cremieuxrecueil/status/2126398595742003543) argues the model did
  disclose the change in its output.
- Best read as a **guardrail-overreach + vibe-coding-review-discipline** case, not an established
  sabotage incident. See the separate Astropulse ML-sabotage thread (HN 50664325) for the stronger
  version of the claim.
