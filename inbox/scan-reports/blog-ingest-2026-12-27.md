# Blog Ingest Scan Report — 2026-12-27

- run_id: `20261227T100023Z`
- scanned: 12 new articles / saved by script: 9 / recovered by agent: 1 / left unsaved: 2
- Note: `scan.blogs_scanned=0` is the known blogwatcher reporting quirk, not a failed scan.

## Saved (script, 9)

| Blog | Title | AI relevance |
|---|---|---|
| seangoedecke.com | Managers, here's why you should still hire human engineers | **High** — AI coding-agent-era hiring/engineering org argument. Top triage candidate. |
| nesbitt.io | This Week in Package Management: 26 December 2026 | Medium — dev-tooling/pkg-mgmt ecosystem roundup |
| daringfireball.net | Textism, Retooled and Rejoiced | Low-Medium — text editing tools |
| construction-physics.com | Top Construction Physics Posts of 2026 | Low — non-AI |
| johndcook.com | Solving configuration issues (monitor/keyboard/terminal) | Low — non-AI |
| johndcook.com | Widest possible Möbius strip | Low — math |
| johndcook.com | Good Integers | Low — math |
| shkspr.mobi | Gadget Review: Portable and Flexible 10W(?) Solar Panel | Low — hardware |
| dfarq.homeip.net | Convert PS/2 to USB | Low — retro hardware |

## Recovered by agent (1)

- **simonwillison.net — datasette-sparklines 0.1** (2026-12-25, Release beat): new Datasette plugin that turns JSON arrays of numbers into sparkline charts. Saved via `entry-content` selector fallback (link-beat format dropped by `blog_ingest.py`). Raw: `wiki/raw/articles/simonwillison.net--2026-dec-25-datasette-sparklines--bd8aab83.md`. Candidate for update to `entities/datasette.md` / `entities/simon-willison.md` at blog-wiki-ingest.

## Left unsaved (2, by design)

- AI Engineer — "When Coding Agents Became an Everyday Tool" (YouTube short) — out of scope for blog-ingest; transcript extraction belongs to `youtube-content`.
- AI Engineer — "Eight Claude Code Sessions, One Conversation" (YouTube short) — same.

## Downstream handoff (blog-triage 07:30 / blog-wiki-ingest 07:50)

Priority promotion candidates:
1. `seangoedecke.com--managers-heres-why-you-should-still-hire-human-engineers--52a9b4fb.md` — strongest AI/agent relevance; check for/update an existing page on AI-era engineering hiring (seangoedecke entity likely exists).
2. `simonwillison.net--2026-dec-25-datasette-sparklines--bd8aab83.md` — short release beat; enrich `entities/datasette.md` rather than creating a new page.
3. `nesbitt.io--2026-12-26-this-week-in-package-management-html--943c593b.md` — weekly roundup; only promote if it contains an AI-relevant item (supply chain / package manager news).

Checkpoint `latest.json` and archive updated: saved_articles=10, unsaved_articles=2.
