---
title: "The Waste Land, Annotated (emollick/wasteland-annotated)"
created: 2026-09-23
updated: 2026-12-14
type: entity
tags:
  - open-source
  - education
  - code-generation
  - vibe-coding
  - culture
  - ai-product
sources:
  - raw/articles/github.com--emollick-wasteland-annotated--b2d94e5a.md
  - https://github.com/emollick/wasteland-annotated
  - https://the-waste-land.netlify.app
related:
  - entities/ethan-mollick
  - concepts/agent-generated-software
  - concepts/claude/fable-5
confidence: high
---

# The Waste Land, Annotated (emollick/wasteland-annotated)

**The Waste Land, annotated** is an open-source, agent-built scholarly website by [[entities/ethan-mollick]] (`github.com/emollick/wasteland-annotated`, live at [the-waste-land.netlify.app](https://the-waste-land.netlify.app)), in which **Claude Fable 5.1** produced an annotated guide to T.S. Eliot's 1922 poem *The Waste Land*. Mollick announced it on X (root tweet 2102179283737158019, Sep 21 2026) as a demonstration that *"AI can be a really wonderful tool for exploring topics far from coding,"* and open-sourced it Sep 23.

> **Naming note**: despite the slug `wasteland-annotated`, this is **not** the post-apocalyptic CRPG *Wasteland*. It is Eliot's poem *The Waste Land*. Mollick's separate CRPG/abandonware agent experiment is [[entities/ethan-mollick|Rescue Raiders]] (`rescue-raiders.netlify.app`, Sep 23 2026).

## What it is

The 1922 text of Eliot's poem with Eliot's own notes, a commentary on every part, and multiple navigation layers: lenses on the notes, sources, voices, languages, water, places, drafts and hours; thematic pathways; a map of its London; a listening room; a library of the texts it draws on. The stated design principle: **"The poem is the page, and everything else opens from it."**

## Repository structure

| Directory | Contents |
|-----------|----------|
| `site/` | Built site as Netlify serves it (`netlify.toml: publish = site`) |
| `build/` | `build.js` — writes `site/` from `data/`, `research/`, `art/` |
| `data/` | Poem, Eliot's notes, commentary in a structured record format: glosses, ways into each part, pathways & stops, drafts, library, listening room, voices, dates, page texts, "the tools' words", `works.txt` (cited editions/studies) |
| `research/` | Working files — 1922 text as fetched, records behind images/recordings, source links |
| `art/` | Tarot pack for Madame Sosostris, frontispieces/ornaments, London map vignettes — **all drawn as SVG by code**; per-directory `NOTES.md`, top-level `STYLE.md` art direction |
| `commentary/` | Commentary exported per part for editorial work, with `debates/` (per-part debates) and `citations/` |

## Build

`node build/build.js` — **Node alone, no dependencies**. Reads art and commentary from a shared project directory when present. `build/commentary.js export` writes commentary out for editing; `build/commentary.js import part1|…|part5|site|all` takes it back, **refusing a record whose fixed fields changed** — a schema-guard around human editing of LLM-generated structured content.

## Significance

A canonical case in [[concepts/agent-generated-software]] of a frontier model ([[concepts/claude/fable-5|Claude Fable 5.1]]) producing a **deep humanistic scholarly artifact** — annotation, commentary, multi-lens navigation — rather than an app or game. Two engineering details make it more than a demo:

1. **Structured-record content model** — the poem's scholarship lives in typed records, not loose prose, which makes the corpus navigable and diff-able.
2. **Human-in-the-loop editorial workflow** — the export/import round-trip with fixed-field validation is the same "verify, don't just eyeball" discipline that separates agent-generated software from unreviewed vibe-coded output.

## Sources

- [[raw/articles/github.com--emollick-wasteland-annotated--b2d94e5a.md]] — GitHub repo README (fetched Sep 23 2026), incl. X thread tweet IDs
- [emollick/wasteland-annotated](https://github.com/emollick/wasteland-annotated) — canonical repo
- [the-waste-land.netlify.app](https://the-waste-land.netlify.app) — built site
