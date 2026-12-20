# Daily RSS Scan Report — 2026-12-20

> Source: blog-ingest cron (run 20261220T100035Z)
> blogwatcher total_new: 12 | fetched batch (incl. AI feeds): 20 → 19 saved after agent recovery

## Top stories (AI-relevant, recovered by blog-ingest agent)

- **Introducing GPT-Live-1.2 with full-duplex video** (OpenAI News) — new default voice model with native full-duplex video; listen+ speak + see simultaneously; 15 new consumer voices, 41 across 11 languages; 10 new API voices. Now default for Plus/Pro/Business/Enterprise.
- **How we built Intelligent UI in ChatGPT** (OpenAI News) — expressive response format that generates a bespoke UI per answer; new server-side compiler + client runtime + platform-native renderers. Largest ChatGPT response-system update since launch.
- **Staying in the loop: Measuring human oversight of agent-mediated AI research** (OpenAI News) — eval of human oversight of agentic research.
- **Qodo reviews code 1.5x as fast with 50% fewer tokens** (OpenAI News, customer story) — Codex in code review.
- **How a small wealth firm puts ChatGPT, Codex, and dots to work** (OpenAI News, customer story) — Abundance Wealth Counselors.
- **How datasette.io (and the advent calendar) are built on Datasette** (Simon Willison, Advent Day 19) — link-blog: datasette.io on Datasette, Baked Data pattern, MacWhisper + Claude Code for transcripts.

Also saved in main batch (AI-relevant):
- **Multi-cluster is where you start, not where you end up** (Together AI) — `together.ai--blog-multi-cluster-fine-tuning`
- **The Best Defense is a Good Offense: Red Teaming Modal with AI Agents** (Modal Blog) — `modal.com--blog-the-best-defense-...`
- **ChatGPT's Skydive desktop voice control** (The Verge via daringfireball)

## Per-blog

### simonwillison.net
- ✅ How datasette.io (Advent Day 19) — RECOVERED (link-blog, readability empty body → bs4)
- ✅ Quoting Maciej Cegłowski — saved (main batch)

### OpenAI News — RECOVERED via browser-UA httpx + readability (all 200, full bodies)
- ✅ Staying in the loop: human oversight of agent-mediated AI research
- ✅ How we built Intelligent UI in ChatGPT
- ✅ Introducing GPT-Live-1.2 with full-duplex video
- ✅ How a small wealth firm puts ChatGPT, Codex, and dots to work (Abundance)
- ✅ Qodo reviews code 1.5x as fast with 50% fewer tokens

### johndcook.com (off-domain math — left to triage)
- Finding hay in a haystack / Fermat's Latest Theorem / Connecting statistics and complex analysis

### retrocomputing / off-domain (left to triage archival)
- righto.com — Brilliant Computer Chip Diné Weaving
- oldvcr.blogspot.com — Tomy Tutor Transfer bitbanged serial
- dfarq.homeip.net — Actiplaque Activision labels
- shkspr.mobi — Book Review: The End of Everything
- nesbitt.io — This Week in Package Management (dev-tooling adjacent)
- construction-physics.com — Reading List 12/19/26

## Left unsaved (leave-it)

| URL | Reason |
|---|---|
| lwn.net/Articles/1115166/ "Stable kernels for Saturday" | LWN kernel release notes, off-domain |

## Notes
- `scan.blogs_scanned=0` with `total_new=12` is the known checkpoint anomaly — DB count (12) matches, scan is fine.
- The 20-article fetched batch exceeds the 12 blogwatcher articles because AI company feeds (OpenAI/Together/Modal) are added from a separate source; 6 AI-relevant items failed the main-batch scrape and were recovered by the agent.
