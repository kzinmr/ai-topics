# DeClaude community accountability tracker

Source: https://de-claude.net/
Captured: 2026-12-29 (direct urllib, server-rendered).
HN: https://news.ycombinator.com/item?id=51093837 (1,794 pts / 428 comments)

## What the site is

An "independent community tracker" and call to cancel Claude and move work elsewhere. Structure:
Latest updates feed (with RSS), Why DeClaude, Who's affected, Alternatives, Account bans, Open letter,
FAQ, plus a "Developer checks" section (tools to test whether Anthropic client-side checks ran on your
machine) and a "Check in" affordance for leavers. Update entries are labelled by provenance —
"Policy / Claude changelog / Official" vs "Community / Hacker News" — with a note that summaries are
AI-assisted and dates refer to the original sources.

Sample tracked entries (Dec 21-22, 2026):
- Official changelog: Claude adds cross-project messaging with permission controls in paid beta
  (Pro/Max/Ultra; one-time or continuing permission, disableable in project settings).
- Official changelog: Claude 5.6 API stops streaming incremental thinking summaries.
- Community / Simon Willison: Dec 21 hands-on Claude 5.6 tests — Opus produced an interactive animation
  and a code-generated video; both new models produced SVG illustrations at five effort levels — used to
  argue that available tools matter when comparing models.
- Community / HN: a legal-AI research lab operator reports Opus 5.6 refusing a tokenizer task, and says
  their team already switched to Gemini 4 Neon and Astra 6.3 using T3 Code.

## HN discussion highlights (item 51093837, 1,794 pts)

The dominant thread was aesthetic rather than substantive — the site is widely read as Claude-generated,
which commenters treated as evidence of the homogenization the campaign complains about:

- [tufphan] "Jokes aside, it looks like Claude was used to build this app, judging by the website's
  color palette and overall design."
- [cliche] "The smell of Claude house style is pungent."
- [Humans] "I've kind of wondered if Claude was trained to use that orange color on front ends."
- [sph] "Nope. It's a performative vibe coded site not even the author has read, let alone written."
- [SuperCuber] "Ironically, probably one-shot with Claude. I wonder if the prompts for these are being
  generated too nowadays."
- [yunwal] (criticism of the site itself) "most of the articles are just news about anthropic, without
  any particular theme... doesn't seem designed to convince me to leave anthropic."
- [mctaylor] (substantive) Anthropic and OpenAI floating multimillion-dollar deals to access frontier
  models means they are "essentially handing mega corporations access to front-run the innovations of
  individuals and SMEs who use their models."

## Context

DeClaude is the successor wave to dumpclaude.com (launched Dec 19-20 against pretraining-research
safeguards). Where dumpclaude is a cancellation ledger, DeClaude is an ongoing accountability feed plus
developer-check toolbox plus alternatives directory, and it is the venue where the Dec 28 Claude Desktop
telemetry/device-check revelations are being aggregated.
