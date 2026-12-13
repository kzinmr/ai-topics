# Daily RSS Scan Report — 2026-12-13

> Source: blogwatcher-cli RSS scan (run 20261213T100032Z)
> Total new articles: 17 | Saved raw: 18 (15 automated + 3 recovered) | Left unsaved: 2

## Top stories

- **Introducing GPT‑6.3 Astra** (OpenAI News) — OpenAI's new flagship model. New highs on Terminal-Bench 4.1 (67.3%), FrontierCode-AA 2.0 (48.4%), Vals Code Migration v1.1 (89.6%); direct audio/motion perception added; 3x usage allowance + 25% faster serving vs GPT-6.2 Astra. *Recovered from `unsaved_articles` via `<article>`-region extraction.*
- **How Mozilla used GPT-6 Cyber to find 146 Firefox bugs** (OpenAI News) — Mozilla's agentic GPT-6 Cyber (Daybreak, Codex) workflow found 146 Firefox bugs (~3 weeks, 17 high-severity); ~8x bugs vs 2025; variant scans from 198 2023-derived targets found 14 new bugs. *Recovered.*
- **Claude Destroyed the Culture of My Bakery** (Han, Not Solo / leehanchung.github.io) — real-world case study of deploying Claude Code in a non-software business (bakery). Saved by automated ingest.
- **Unity: Bring your own harness** (Sierra Blog) — Sierra's bring-your-own-harness agent platform announcement. Saved.
- **Sign in with Bluesky for Datasette** (simonwillison.net, Advent Day 12) — new `datasette-auth-atproto` plugin: AT Protocol / Bluesky sign-in with no third-party OAuth setup, plus Datasette permissions intro. *Recovered (short link-blog false-negative).*

## Per-blog breakdown

### AI Engineer (2) — left unsaved
- [What It Takes to Run a Company on Agent Swarms — Karan Vaidya, Composio](https://www.youtube.com/watch?v=UexsaUJzmjg) — YouTube talk, leave (youtube-content skill).
- [Earning Autonomy: From Missions to Workstreams — Luke Alvoeiro, Factory](https://www.youtube.com/watch?v=PEkRWqhBbl4) — YouTube talk, leave (youtube-content skill).

### Han, Not Solo (3) — saved
- [Claude Destroyed the Culture of My Bakery](https://leehanchung.github.io/blogs/2026-12-12/claude-code-bakery/)
- [Measuring What Matters in AI Applications](https://leehanchung.github.io/talks/2026-09-23/measuring-what-matters-in-ai-applications/)
- [Show Us Your (Agent) Skills, Episode 7](https://leehanchung.github.io/talks/2026-07-16/show-us-your-agent-skills/)

### OpenAI News (2) — recovered
- [Introducing GPT‑6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra)
- [How Mozilla used GPT-6 Cyber to find 146 Firefox bugs](https://openai.com/business/customer-stories/mozilla-firefox-security)

### simonwillison.net (2) — saved
- [datasette-auth-atproto 0.1](https://simonwillison.net/2026/Dec/12/datasette-auth-atproto/)
- [Sign in with Bluesky for Datasette (Advent Day 12)](https://simonwillison.net/2026/Dec/12/sign-in-with-bluesky/) — recovered

### Others (8) — saved
- seangoedecke.com — Software bugs are socially constructed
- lucumr.pocoo.org — Debugging Routers
- nesbitt.io — This Week in Package Management: 12 December 2026
- construction-physics.com — Reading List 12/12/26
- pluralistic.net — The Darth Vader MBA enshittified Windows Solitaire
- daringfireball.net — Original 2007 iPhone OS 1.0 Emulated on the Web; SoundSource 6.3 / MacOS 27.3 permissions
- johndcook.com — ERH and abc
- shkspr.mobi, dfarq.homeip.net — retrocomputing pieces

## Left-unsaved table

| URL | Reason |
|---|---|
| youtube.com/watch?v=UexsaUJzmjg | YouTube talk — youtube-content skill |
| youtube.com/watch?v=PEkRWqhBbl4 | YouTube talk — youtube-content skill |

## Notes
- `scan.total_new` (17) == DB count; `articles.total` (20) > scan count is the fetch-cap artifact, no overflow.
- 3 false-negative recoveries recorded under `supplemental.extra_saved` in latest.json + archive.
