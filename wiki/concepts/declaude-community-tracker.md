---
title: "DeClaude community accountability tracker (Dec 2026)"
created: 2026-12-29
updated: 2026-12-31
type: concept
confidence: medium
tags: [anthropic, ai-backlash, hn-popular, controversy, dumpclaude-cancel-claude-campaign, ai-reputation, safety-washing, consumer-ai]
sources:
  - raw/articles/2026-12-28_declaude-community-tracker.md
  - https://de-claude.net/
  - https://news.ycombinator.com/item?id=51093837
---

# DeClaude community accountability tracker (Dec 2026)

**de-claude.net** ("Time to DeClaude") is a community tracker and cancellation call against Anthropic that
hit the HN front page on 28 December 2026 with **1,794 points / 428 comments**
([HN item 51093837](https://news.ycombinator.com/item?id=51093837)). It is the successor wave to
[[concepts/dumpclaude-cancel-claude-campaign]]: where dumpclaude.com is a *cancellation ledger* (proof of
cancellation, dollars reclaimed), DeClaude is an **ongoing accountability feed plus a developer-toolbox
plus an alternatives directory** — and it is the venue where the December 28 Claude Desktop telemetry and
device-check revelations ([[concepts/claude-desktop-telemetry-module]]) are being aggregated.

## Site structure (what kind of artifact it is)

Sections: Latest updates (RSS), Why DeClaude, Who's affected, Alternatives, Account bans, Open letter,
FAQ, **Developer checks** (run a tool to test whether Anthropic client-side checks ran on your machine),
and a "Check in" affordance for people who leave.

Two design choices matter for trust:
1. **Provenance labelling.** Each tracked item is tagged `Policy / Claude changelog / Official` vs
   `Community / Hacker News`, so readers can separate vendor statements from community reports.
2. **Disclosed AI assistance.** The feed states summaries are AI-assisted and that dates refer to the
   original sources — a rare explicit provenance disclosure for an activist site.

Sample tracked entries (Dec 21-22, 2026): the official changelog entries for cross-project messaging in
paid beta and Claude 5.6 API stopping incremental thinking-summary streaming; Simon Willison's Dec 21
hands-on Claude 5.6 tests (used to argue that available tools dominate model comparisons); and a legal-AI
lab operator reporting an Opus 5.6 tokenizer-task refusal plus a team migration to Gemini 4 Neon and
Astra 6.3 via T3 Code.

## The irony problem — the thread's dominant theme

The most-upvoted reaction was not about Anthropic at all: the site reads as Claude-generated, which
commenters took as evidence of the homogenization the campaign itself complains about (see also
[[concepts/ai-slop]]).

- [tufphan] "Jokes aside, it looks like Claude was used to build this app, judging by the website's color
  palette and overall design."
- [cliche] "The smell of Claude house style is pungent. Can't help himself with the, utterly pointless,
  all caps sub heading."
- [Humans] "I've kind of wondered if Claude was trained to use that orange color on front ends."
- [sph] "It's a performative vibe coded site not even the author has read, let alone written. Why should
  you?"
- [SuperCuber] "Ironically, probably one-shot with Claude. I wonder if the prompts for these are being
  generated too nowadays."
- [yunwal] (structural criticism) "most of the articles are just news about anthropic, without any
  particular theme... doesn't seem designed to convince me to leave anthropic."

The substantive minority thread was about **data-access economics** rather than ethics: [mctaylor] argued
that Anthropic/OpenAI multimillion-dollar deals for access to frontier models, combined with training on
user data, amount to "handing mega corporations access to front-run the innovations of individuals and
SMEs who use their models", strengthened for non-US users by intelligence-sharing with frontier labs.

## Why the campaign format is the interesting part

Earlier anti-lab backlash was a post or a thread. The December 2026 wave has institutionalized into
**maintenance-bearing infrastructure**: changelog aggregation, an alternatives directory, self-serve
client-side verification tools, and a check-in mechanism that converts private defection into public,
countable signal. That is a qualitatively different pressure on a vendor than a viral complaint, because
it lowers the per-person cost of coordinating exit and keeps the issue in view between news cycles.

The obvious failure mode, visible in the thread: an AI-built anti-AI site is self-undermining, and the
audience notices. Sites in this category will be judged on editorial curation, not on volume of
aggregated grievances.

## Dec 31: declauding.org evidence-preservation sister site

A second community site, **declauding.org** ("Request Your Claude Data", HN 51128612, 270 pts, Dec 31),
complements this tracker with a privacy-request builder that walks users through a formal data request to
Anthropic. The stated and community-inferred purpose is evidence preservation before the Claude Desktop
telemetry/class-action period — a request on record converts "quietly deleted logs" into either a production
obligation or an incriminating deletion (sudhirj, ptero). Practical friction reported: a data request emailed
to privacy@anthropic.com received a bot auto-reply telling the sender to email privacy@anthropic.com (bpev).


## Related

- [[concepts/dumpclaude-cancel-claude-campaign]] — the ledger-style predecessor campaign
- [[concepts/claude-desktop-telemetry-module]] — the Dec 28 disclosure this tracker aggregates
- [[concepts/anthropic-consumer-defection-wave-dec-2026]] — the measured migration wave
- [[concepts/anthropic-researcher-account-ban-controversy]] — the same-day 1,994-pt account-ban story
- [[concepts/anthropic-api-account-suspension-risk]] — business-side account control risk
- [[entities/anthropic]] — company page

## Sources

- Raw: [[raw/articles/2026-12-28_declaude-community-tracker]]
- [de-claude.net](https://de-claude.net/)
- [HN 51093837](https://news.ycombinator.com/item?id=51093837) — 1,794 pts / 428 comments
