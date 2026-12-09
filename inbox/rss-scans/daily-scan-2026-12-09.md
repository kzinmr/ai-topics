# Daily RSS Scan Report — 2026-12-09

> Source: blogwatcher-cli RSS scan (run 20261209T100033Z, collected 2026-12-09T10:00:49Z)
> Total new articles in DB: 33 | Fetched this run: 20 | Saved as raw (after recovery + supplemental): 27

## Top stories

- **OpenAI — Scaling a coordinated response to critical vulnerabilities**: OpenAI details how Codex + Daybreak models were used with Searchlight Cyber to triage the "NemesIIS" .NET vulnerability chain affecting Exchange/SharePoint, and expands Daybreak access + Patch the Planet for OSS maintainers. Directly ties to today's Krebs Microsoft Patch Tuesday coverage.
- **Modal — Reprogramming kernels for Rubin**: deep engineering dive on NVIDIA Rubin GPU kernel work (die-local HBM locality, TMA data validity reporting, megakernels) optimizing Kimi K3.1 Pro serving with SGLang.
- **Sierra — When agents call agents (fleming-1 learnings)**: production data on AI-caller detection (99% precision / 95% recall on ~1,300 calls), Personal Agent Protocol (Poppy) v1.0, agent-to-agent phone etiquette.
- **Ed Zitron — The Great SiliConspiracy** (saved by the base run).

## simonwillison.net (6)

- [datasette 1.0a48](https://simonwillison.net/2026/Dec/9/datasette/) — saved (base run)
- [dbshare.town publishes SQLite databases via AT Protocol and Bluesky](https://simonwillison.net/2026/Dec/9/dbshare-town/) — saved (base run)
- [A quote from Anthropic](https://simonwillison.net/2026/Dec/8/anthropic/) — saved (base run)
- [The Datasette JSON API (Datasette Advent Day 8)](https://simonwillison.net/2026/Dec/8/the-datasette-json-api/) — **recovered** (short link-blog false negative)
- [Earshot: speech to text that stays on your device](https://simonwillison.net/2026/Dec/8/earshot/) — **recovered** (Cohere Transcribe 2 Nano ported to ONNX 4-bit ~290MB, runs in WebAssembly on iPhone Safari)
- [datasette 0.65.7](https://simonwillison.net/2026/Dec/8/datasette/) — **recovered** (beat post, fix #3172)

## OpenAI News (3) — supplemental save (fetch-cap overflow)

- [Scaling a coordinated response to critical vulnerabilities](https://openai.com/index/vulnerability-response-with-ai)
- [Perplexity builds and secures AI search with Codex and Daybreak](https://openai.com/business/customer-stories/perplexity-builds-and-secures-codex)
- [Millennium expands access to OpenAI models and expertise](https://openai.com/index/millennium-expands-openai-access)

## Modal Blog (2) — supplemental save

- [Reprogramming kernels for Rubin](https://modal.com/blog/reprogramming-rubin)
- [Powering 800B tokens of synthetic data generation in 14 days with Modal](https://modal.com/blog/datology-synthetic-data-generation)

## Sierra Blog (1) — supplemental save

- [When agents call agents: what we've learned since fleming-1](https://sierra.ai/blog/ai-agent-call-detection)

## borretti.me (1) — supplemental save

- [Thought-Terminating Copes](https://borretti.me/article/thought-terminating-copes) — AI-discourse critique ("merge with AI" as thought-terminating cliché)

## wheresyoured.at (1)

- [The Great SiliConspiracy](https://www.wheresyoured.at/the-great-siliconspiracy/) — saved (base run)

## krebsonsecurity.com (1)

- [Microsoft Patches 1,300+ Flaws, Warns of Exchange Zero-Day](https://krebsonsecurity.com/2026/12/microsoft-patches-1300-flaws-warns-of-exchange-zero-day/) — saved (base run). Pairs with the OpenAI NemesIIS post above.

## experimental-history.com (1)

- [Life has seven secrets but I can only remember one at a time](https://www.experimental-history.com/p/life-has-seven-secrets-but-i-can) — **recovered** (Substack body-html extraction; Adam Mastroianni essay incl. Erik Hoel dreams/stories argument)

## Other saved (base run)

- righto.com — [Inside the Intel 8087 chip: logarithm algorithms](http://www.righto.com/2026/12/intel-8087-logarithm-microcode.html)
- daringfireball.net — Britches Resizing; MacOS 27.3 Live Activity Indicator; sixcolors macOS 27.3 warnings relay
- devblogs.microsoft.com/oldnewthing — Ballmer's "except in Nebraska" Windows 1.0 parody ad
- evanhahn.com — Announcing Helmet v9
- idiallo.com — Self-hosting email is easier than ever
- shkspr.mobi — Gig review (non-AI, kept by pipeline policy)
- dfarq.homeip.net — Atari's earnings miss in December 1982
- entropicthoughts.com — He drew from the heaven the strange, fierce fire
- anildash.com — Out and About

## Left unsaved (correctly, no action)

| URL | Reason |
|---|---|
| youtube.com/watch?v=8ySD9XA19_Y (AI Engineer — eve/Vercel agent harness) | YouTube — handled by youtube-content skill |
| youtube.com/watch?v=1KedACPCONk (AI Engineer — Agent Workforce, Databricks) | YouTube — handled by youtube-content skill |
| lwn.net/Articles/1108845/ ([$] Debian APT repo configs 2027) | hard paywall |
| lwn.net/Articles/1112323/ (Firefox 162.0 released) | low-value release note |
| lwn.net/Articles/1112290/ (Bluefin "Dakotaraptor" beta) | low-value release note |
| lwn.net/Articles/1112286/ (Security updates for Tuesday) | routine distro errata table |

## Notes

- 4 `unsaved_articles` were false negatives (3 Willison short posts + 1 Substack) — all recovered per the unsaved-recovery-playbook; checkpoints patched (saved=27, unsaved=0).
- 13 articles exceeded the per-run fetch cap of 20; the 7 AI-relevant ones (OpenAI x3, Modal x2, Sierra, borretti.me) were saved as supplemental; the remaining 6 (2 YouTube, 4 LWN) were left alone per playbook.
