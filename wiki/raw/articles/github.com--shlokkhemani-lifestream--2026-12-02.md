---
title: "Lifestream (shlokkhemani/lifestream) — README scrape"
source: https://github.com/shlokkhemani/lifestream
domain: github.com
captured: 2026-12-04
captured_by: x-accounts-scan (curl + <article> tag-strip)
announced_by: "@shloked (Shlok Khemani), 2026-12-02"
type: raw-article
---

# Lifestream

Repo one-liner (GitHub meta description): "A record of your life, updated as you live it, owned by you, and readable by the agents you choose. Messages, mail, photos, places, health and screen in one encrypted folder on your Mac. Private and open source."

Product site: https://trylifestream.com/

## README content (scraped 2026-12-04)

Lifestream is a Mac app that, once set up, gathers your life as you live it from **40+ sources**: messages, mail, photos, places, health, calendar and screen. It also imports your past from exports (Google Takeout, iPhone backups, ChatGPT/Claude/Spotify/Google Maps exports) so the record goes back years. Everything is stored **locally in one encrypted folder on your Mac**, and you can search all of it. Your agents — ChatGPT, Claude, Instinct, Muse, Grok Bot — read the record **through MCP**, and you choose which connectors and which time span each agent sees. Positioning: "Private and open source, Lifestream is the foundation for your personal AI."

### Architecture / devices

- **Mac app** keeps your data and works alone. Requires Apple silicon, macOS 14.2+. Notarised by Apple, built from a commit on the repo's main branch.
- **iPhone app** (TestFlight beta, iOS 26+) adds location, motion, iPhone photos, voice notes.
- **Chrome extension** reads your Claude, ChatGPT and WHOOP data in your own browser.
- Free. Needs: a paid AI plan for Chat (ChatGPT/Claude paid plan or OpenRouter key with credit), disk space (~3 GB/week from Mac, +5 GB from iPhone), and a Mac that is awake.

### Connectors (named in README)

WhatsApp, iMessage, Gmail, Google Calendar, Photos and Google Photos, Apple Health and WHOOP, Notes and Granola, calls, Spotify, browsing, GitHub, and ChatGPT / Claude / Claude Code / Codex conversations. Missing sources: "add a connector with your coding agent".

### Features

- **Search your life** — natural-language questions across every source ("when did I last see Priya?").
- **Timeline, People, Places** — day-by-day view, people joined across messages/contacts/photos, places visited. Also on iPhone (reads from the Mac).
- **Agent sharing** — MCP-based; per-agent scoping by connector + time span; disconnect any time. Per-task model choice, including a local model on the Mac.
- **Privacy transparency** — Settings › Privacy › "What left Lifestream today" counts the items that went to each company and shows each one as the model received it. "Nobody at Lifestream" has access to a service that receives your data.

## Announcement context (X)

@shloked, 2026-12-02 20:38 UTC, root tweet (id 2128227288928207234):

> Lifestream search is now 10x more efficient and 2x faster.
>
> It's hard to describe how magical it feels for an agent to search your entire life (every message, email, photo, note, AI conversation and screen session, plus 40+ other sources) to find literally anything, or to connect dots you'd never be able to yourself.
>
> Today we search our own lives like cavemen. Once you've tried this, it's hard to go back. It's genuinely sci-fi shit, and worth experiencing for yourself.

The scanned tweet (2128227395438358814) was a follow-up reply carrying only the two links (trylifestream.com, GitHub repo).

## Notes / gaps

- Performance claims ("10x more efficient, 2x faster" search) are first-party, no methodology published.
- No third-party benchmarks or independent security review of the encrypted folder / MCP sharing model at capture time.
- iPhone app is TestFlight beta; Mac-only storage means the Mac is a single point of availability.
