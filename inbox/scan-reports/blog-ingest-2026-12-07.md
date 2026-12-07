# Blog Ingest Scan Report — 2026-12-07

**Job**: `blog-ingest` (no_agent script + agent recovery stage)
**Run ID**: 20261207T101013Z
**Scanned**: 21 total_new / 20 candidate blog articles
**Saved by script**: 15 · **Recovered by agent**: 4 · **Remaining unsaved**: 1 (YouTube)

> Note: `scan.blogs_scanned=0` with a populated article list is the known blogwatcher reporting quirk — not a failed scan.

## High AI-relevance items (script-saved → for blog-triage)

| Title | Blog | Raw path (tail) |
|---|---|---|
| LLM UI Smells & How to Avoid Them | simonwillison.net | `simonwillison.net--2026-dec-7-llm-ui-smells--3f81e16f.md` |
| Natural multilingual conversations | Sierra Blog | `sierra.ai--blog-natural-multilingual-conversations--aa47539c.md` |
| Relentless positivity in big tech companies | seangoedecke.com | `seangoedecke.com--relentless-positivity-in-big-tech-companies--31b90793.md` |

## Recovered by agent (4)

| Title | Blog | Outcome |
|---|---|---|
| Datasette Apps (Advent Day 6) | simonwillison.net | Saved. Short link-blog: sandboxed HTML+JS apps querying attached DBs; iNaturalist dashboard demo. AI-adjacent (Datasette × LLM tooling). |
| Browser Automation as a Code Optimization Problem | Ramp Engineering | Saved as **link-card stub** — SPA, body not server-rendered; OG description only ("make browser agent faster/cheaper by writing code instead of clicking, then letting other agents optimize that code"). AI-agent relevant. |
| Kernel prepatch 7.4-rc6 | LWN.net | Saved raw-only. Kernel release note, low AI relevance. |
| Five more stable kernel updates | LWN.net | Saved raw-only. Kernel stable releases (7.3.8/6.18.67/6.12.121/6.6.164/6.1.194), low AI relevance. |

## Remaining unsaved (1)

- **Machine Trust — CJ Avilla, Anthropic** (YouTube, AI Engineer channel) — `https://www.youtube.com/watch?v=_uyN-ie7L9g`. YouTube content; transcript extraction is handled by the `youtube-content` skill, not the blog-ingest HTML extractor. Left unsaved by design.

## Downstream handoff to blog-triage

- The 4 recovered raw files are committed; checkpoint `latest.json` now has 19 saved / 1 unsaved with `recovered_by_agent: True` markers.
- Suggested coverage checks for triage: `LLM UI Smells` (no `concepts/llm-ui*` page exists yet — candidate for new concept or simon-willison enrichment); `Datasette Apps` (enrich `entities/datasette-agent.md`); `Browser Automation` (related: `concepts/rodney-browser-automation-cli-for-agents.md`); Sierra multilingual voice-agent post (candidate `entities/sierra`).
- Kernel posts: safe to archive raw-only.
