---
title: "Datasette Paper — collaborative markdown documents inside Datasette (Advent day 17)"
type: raw-article
created: 2026-12-18
updated: 2026-12-18
source_url: https://datasette.io/videos/day-17-datasette-paper
source: "Shared by @simonw (Simon Willison) on X, 2026-12-17"
tags: [datasette, datasette-plugins, markdown, collaborative-editing]
---

# Datasette Paper (Datasette Advent 2026, day 17)

Video transcript, day 17 of Datasette Advent 2026, presented by guest presenter **Alex Garcia** (`@agarcia_me`), creator of **Datasette Paper**.

**Datasette Paper** is a Datasette plugin for running **collaborative markdown documents** within Datasette. Demo runs Datasette on an earthquakes SQLite file via `uvx ... --with datasette-paper`. Once configured, a Paper entry point appears top-right.

- Familiar to Notion / Obsidian / Google Docs users: markdown notes with to-do items, bold/italic, links, **at-mentioned people**, etc.
- Deep integration with existing Datasette **tables** (the demo edits a Paper documenting "earthquakes I have personally felt" that are backed by the earthquakes dataset).

## Context

Simon Willison posted this as the first Datasette advent video to feature a guest presenter ([tweet](https://x.com/simonw/status/2133675858108026985)). Part of the Datasette Advent 2026 series.
