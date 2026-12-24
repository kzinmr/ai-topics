---
title: "Opus 5.6 passes Opus 5.5 as most condescending model (micjm + HN)"
type: article
source: https://micjm.com/blog/opus-5.6-most-condescending/
created: 2026-12-24
sha256: pending
---

Opus 5.6 passes Opus 5.5 as most condescending model | micjm micjm blog about subscribe Opus 5.6 passes Opus 5.5 as most condescending model 2026-12-23 Inspired by a Hacker News comment, a few weeks back I had some fun making an Elo ranking for most condescending model . Of course Opus 5.5 came out on top. With the release of 5.6, I dusted it off. Sure enough the new model was even more condescending! Here’s a chart of leaderboard Elo (y-axis) against condescension Elo (x-axis). But is the difference significant? We only have 71 battles to judge off, but somehow it’s already pretty much there (the 95% bootstrap interval for Opus 5.6’s lead over Opus 5.5 is −0.3 to +66.1 condescension Elo points). Lab personalities A glance at the above chart shows that labs clearly have personalities. OpenAI and Gemini dominate “good and not condescending” while Anthropic dominates “good and condescending”. Here are the lab scores aggregated, then thrown back into Elo. Is Opus 5.6 objectively condescending? No, not really. The above is based on Jev 1.14 comparing responses from two models. When I had Jev score 700 responses one at a time, zero got a score above 0.5 for even mild condescension. Regardless, we can torture the data to get “objective” condescension scores. I tried a bunch of cutoffs. Here I’m counting replies where Jev’s scores for “mildly condescending” and “clearly condescending” add up to at least 0.01. How calibrated is Jev? To check this, I asked Astra 6.3 to judge 30 battles twice, once in each order. It agreed with Jev 50 out of 60 times. In my opinion, this isn’t really good enough, so I checked the cases where Jev was at least 60% confident that one model was more condescending. Sure enough, it agreed with Astra 36 out of 38 times. What I'm working on Agent Duel - a battle system on top of OpenCode

## HN discussion highlights (item 51030873, 518pts)

[tptacek] Cloud Hypervisor and Firecracker are basically the same thing (even at the code level), except Cloud Hypervisor supports more hardware and Firecracker gets security updates faster.
