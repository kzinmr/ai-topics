---
title: Claude now burns your own tokens preparing bug reports for Anthropic
type: article
source: https://twitter.com/game00dev/status/2129709935953076495
publisher: game00dev (X)
date: 2026-12-06
collected: 2026-12-07
hn_item: https://news.ycombinator.com/item?id=50788769
sha256: 851d875b5369b5fd2d5f510c1fa181d7d2c3929e2d1f4e6cf253d3ef65abca6a
---

SOURCE: X post by @game00dev (not fetchable via urllib - X auth wall); substance reconstructed from HN discussion (item 50788769, 472p, Dec 6 2026).

== Claim ==
Claude Code now, by default, burns the USER'S OWN PAID TOKENS to draft and prepare bug/feedback reports sent to Anthropic. The user is charged for helping improve Anthropic's product without being asked.

== Mechanics (from HN) ==
- It is the /feedback tool. Per docs (code.claude.com), Claude auto-invokes it when: a tool/command keeps failing; it can't help with something; you point out (or it notices) a mistake; or you ask to file feedback.
- DISABLE via /config -> set Claude-drafted feedback to off.
- Some users report it has existed for months and is negligible; others report it is on by default and 'a pretty wild and egregious move' to grab tokens (bennydog224, gcampos, rnd0).
- One reader's objection: it's different from free crash reports in other tools because 'you're being CHARGED without permission'; and 'to pay for tokens to help Anthropic products get better'.

== Meta-objection (HN) ==
- 'The vibe coded feature will show up again in the next release (under a different name of course)' (htrp).
- 'In a couple of years we will realize we were paying 20/100 bucks per month to train their model' (vb-8448).
- Auto mode's permission checks don't use tokens (server-side decision models), making the feedback tool's token use stand out (bennydog224).
- Trust erosion ties to the earlier 'sabotaging ML projects' controversy; 'Local AI at frontier quality could simply not come sooner' (bennydog224, teyopi).
