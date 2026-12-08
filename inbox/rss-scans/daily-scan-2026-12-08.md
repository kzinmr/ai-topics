# Daily RSS Scan Report — 2026-12-08

> Source: blogwatcher-cli RSS scan (blog_ingest run `20261208T100006Z`, 10:00 UTC)
> Total new in DB: 40 | Fetched this run: 20 | Saved raw: 17 | Unsaved (leave-as-is): 2

## Top story (AI relevance)

- **Simon Willison — Datasette Advent Day 7**: LLM CLI ツール（reasoning / OpenAI endpoints / Datasette 統合）+ `datasette-llm 0.3a0` + Cohere Transcribe 2 ライブ文字起こしウェブアプリ。3本連続投稿。
  - https://simonwillison.net/2026/Dec/7/llm/
  - https://simonwillison.net/2026/Dec/7/datasette-llm-2/
  - https://simonwillison.net/2026/Dec/7/transcribe-2/
- **Gary Marcus**: Could the Huang-Trump Affair turn out to be the worst scandal in American history?（AI業界/NVIDIA 政治絡みの論評）
  - https://garymarcus.substack.com/p/could-the-huang-trump-affair-turn

## Articles by blog

### simonwillison.net
- [The LLM CLI tool with reasoning, OpenAI endpoints, and integration with Datasette (Datasette Advent Day 7)](https://simonwillison.net/2026/Dec/7/llm/) ✅ saved
- [A web app for running live transcription through Cohere Transcribe 2](https://simonwillison.net/2026/Dec/7/transcribe-2/) ✅ saved
- [datasette-llm 0.3a0](https://simonwillison.net/2026/Dec/7/datasette-llm-2/) ✅ saved

### troyhunt.com
- [Weekly Update 533: The LifeStance Breach](https://www.troyhunt.com/weekly-update-533/) ✅ saved

### jeffgeerling.com
- [The Raspberry Pi 5 can FINALLY go to sleep](https://www.jeffgeerling.com/blog/2026/pi-5-suspend-to-ram/) ✅ saved

### garymarcus.substack.com
- [Could the Huang-Trump Affair turn out to be the worst scandal in American history?](https://garymarcus.substack.com/p/could-the-huang-trump-affair-turn) ✅ saved

### lcamtuf.substack.com
- [Let's make a theremin](https://blog.coredump.cx/p/lets-make-a-theremin) ✅ saved

### johndcook.com
- [Goldilocks and Solinas Primes](https://www.johndcook.com/blog/2026-12-07/goldilocks-solinas/) ✅ saved

### it-notes.dragas.net
- [The Links We Leave Behind](https://it-notes.dragas.net/2026-12-08/the-links-we-leave-behind/) ✅ saved

### devblogs.microsoft.com/oldnewthing
- [API design note: Avoiding the mutex trap](https://devblogs.microsoft.com/oldnewthing/20261207-00/?p=112931/) ✅ saved

### nesbitt.io
- [In Defence of Lockfiles](https://nesbitt.io/2026-12-07/in-defence-of-lockfiles.html) ✅ saved

### refactoringenglish.com
- [The Tech Stack for My First Book](https://refactoringenglish.com/blog/tech-stack-first-book/) ✅ saved

### daringfireball.net (relayed links)
- [The New York Times Company to Acquire Letterboxd](https://www.nytco.com/press/letterboxd/) ✅ saved (relayed to nytco.com press release)
- [Down the drain - All this](https://leancrew.com/all-this/2026/12/down-the-drain/) ✅ saved (relayed to leancrew.com)

### shkspr.mobi
- [Gadget Review: Smart Clock Pro Ultra - Mini WiFi Display](https://shkspr.mobi/blog/2026/12/gadget-review-smart-clock-pro-ultra-mini-wifi-display/) ✅ saved

### blog.jim-nielsen.com
- [Netlitics: Mentions for My Netlify Sites](https://blog.jim-nielsen.com/2026/netlitics/) ✅ saved

### dfarq.homeip.net
- [What happened to CompUSA?](https://dfarq.homeip.net/what-happened-to-compusa/) ✅ saved

## Unsaved (diagnosed, leave alone)

| URL | Title | Verdict |
|---|---|---|
| `nytimes.com/2026-12-07/climate/lisa-jackson-...` | Lisa Jackson / Laurene Powell Jobs foundation | leave — curl returns `<title>Page Not Found</title>` (29KB NYT error shell), paywall-gated relay. No content lost (non-AI topic). |
| `nytimes.com/2026-12-07/business/tesla-spacex-merger-talks-musk` | Tesla and SpaceX End Merger Talks | leave — same NYT Page Not Found shell. Non-AI business news. |

## Notes

- `[Sponsor] Copilot Money` entry removed from `unsaved_articles` in both `latest.json` and the run archive — it is advertising, not an article, and should never be ingested.
- Checkpoint anomaly `blogs_scanned=0` with `total_new=40`: known cosmetic issue in blog_ingest.py stdout parsing (see blogwatcher-db skill). `total_new` / saved lists are reliable; no re-scan performed.
- AI-relevant clusters for triage: Datasette Advent LLM integration series (LLM CLI, datasette-llm 0.3a0, Cohere Transcribe 2), Gary Marcus on NVIDIA/Trump. Remaining posts are general tech/security/hardware.
