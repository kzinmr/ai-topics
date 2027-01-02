---
title: "Gemini 4 Neon is in a sustained nerf (NerfCheck community nerf tracker)"
url: "https://www.nerfcheck.com"
fetched_at: "2027-01-02T12:05:00+00:00"
source: "NerfCheck (community nerf tracker) + HN discussion"
type: article
date: 2027-01-02
sha256: c021015da54c79bc879bd25eb9c8f67852b41b00f4e5c002e7fa51ee2c80ef98
tags: [raw, article]
---

# Gemini 4 Neon is in a sustained nerf (NerfCheck, HN 51155017, 51 pts / 18 comments, 2027-01-02)

Source: https://www.nerfcheck.com — "Community-Based AI Nerf Tracker. Real-time anomaly telemetry for live AI subscriptions & coding harnesses (28-day baseline, non-exhaustive)."

## Tracker content (raw cache)

Headline status: "Gemini 4 Neon is in a sustained nerf. Cross-check with independent benchmarks · v4.0 methodology."

Model board: Claude Opus 5.6 Normal · Claude Sonnet 5.6 Normal · Claude Opus 5.5 Normal · Claude Fable 5.2 Normal · GPT-6.3 Astra Normal · Gemini 4 Neon SUSTAINED NERF (used in Gemini Antigravity) · Gemini 4 Carbon Normal (listed as "calmest peer").

Sustained nerf readout: 6.1x calm baseline over 24h · "37% Dumbed Down". Bands: Normal (0-3.3x), Elevated (3.3-5.3x), Nerf Spike (>5.3x). Top issue: Dumbed Down. Baseline anomaly p(24h) < 0.001, BH q < 0.001, phi = 2.2, RRR = 4.9x.

Top reported issues (24h share): Dumbed Down 37% · Lazy/Shortcuts 23% · Ignored Context 15% · Usage Drain 6%.

## How NerfCheck works (methodology FAQ)

- Every 15 minutes NerfCheck counts user problem reports on the site, bug reports from GitHub, Hacker News and official developer forums, provider status pages, and unauthenticated HTTP gateway probes. It compares live report velocity against each model/tool's 30-day calm baseline to flag unusual spikes.
- "Does NerfCheck measure model intelligence? No. NerfCheck is a crowd and feed anomaly radar, not a synthetic capability or intelligence benchmark. Gateway HTTP probes check network reachability and round-trip latency only." It recommends pairing spikes with automated prompt-suite benchmarks (MarginLab, LiveNerf, AIStupidLevel).
- Baseline multipliers: a 2.5x multiplier means report volume in the active window is 2.5x higher than expected for that same weekday and UTC hour on calm days over the past 30 days (excluding the last 24h and prior spike days). During site-wide traffic waves from HN or X, a single model only flags if its share of reports jumps disproportionately above the rest of the fleet.
- Sudden spike = 1-hour burst clearing a minimum report floor (e.g. 8 reports at 2.5x baseline) plus a false-alarm threshold across all 13 tracked entities. Sustained nerf = elevated report rates persisting across 24 hours or accumulating over consecutive days; clears only after hours of calm volume or a clear majority of "Working Normally" votes.
- Models vs harnesses are tracked on separate tabs, with npm CLI releases plotted on the timeline: "If a harness spikes right after a CLI update while other tools running the same model stay calm, the bug usually sits in the harness (compaction, tool loops, or prompt changes) rather than model weights."
- Acknowledged limits: frustrated users report far more often than satisfied ones, viral threads spark copycat reports, votes limited to one per IP network per UTC day.

## HN discussion highlights (item 51155017)

[altcognito] Often it seems that nerfs are the result of a new model about to be released. I don't know if it is to make the new model feel that much better or extra stress put on resources by rolling out the model.

[stingraycharles] This has never been proven and doesn't make a lot of sense practically ("hey we're about to release a new model, let's swap our old model for this heavily quantized alternative"). Last time with Anthropic people were shouting for at least a month that they were about to release a new model "tomorrow" because things were nerfed.

[stavros] "Hey we're about to release a new model, let's swap our old model for this heavily quantized alternative so the new model seems amazing in comparison."

[lazypenguin] I hate this website, scrolled down to the FAQ to understand the methodology. Just pure AI slop techno babble explanations. If Neon is "nerfed" that's a bummer but honestly I haven't noticed any issues myself (pure based on "feels").

[jnwatson] One explanation I read: a new better model is like having four-wheel drive — it allows you to get stuck further off the road. You try a new model, it solves problems the old model couldn't, then you run into problems it can't solve. It seems nerfed but you're just using it for harder/larger problems.

[on_the_train] I dispute it. I think it's mass hysteria. If you look at Codex and Claude Code reddits, people are absolutely crazy. Almost 100% talk about nerfs. I've never experienced them, and they've never been measured.

[carlmr] There's a certain random nature; you always face regression to the mean. If the first outputs were bad and it gets better, people think they got better at prompting. If the first outputs are great and then get bad, the model is nerfed. In the end you get random intelligence.

[open592] Whenever it's reported that a model is nerfed I'm always interested in the harness — 9 times out of 10, it's not that the model was nerfed, but that the harness updated and there is some logic bug causing reduced thinking, compaction issues, etc.

[bob1029] Population based sampling is the best way to deal with something relative and subjective like this. The key value proposition is knowing when others are having the same difficulty.

[tinfever] I think they are mostly an illusion. However, the Claude nerfs earlier this year were real — a noticeable decrease in thinking effort when those were in effect. Silently changing your model quality would be a great way to anger paying customers who integrate you into their product.
