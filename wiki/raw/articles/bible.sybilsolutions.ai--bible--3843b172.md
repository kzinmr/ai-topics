---
title: "Bible (Sybil Solutions)"
source_url: "https://bible.sybilsolutions.ai"
fetched: 2026-12-13
type: raw-article
note: "Client-rendered SPA (vanilla JS modules: boot/main/core/sync/fellowship/data/pages/sheets/pwa). Raw body not server-rendered; content below reconstructed from <head> metadata, manifest, and inline CSS comments."
---

# Bible (Sybil Solutions)

> A quiet Bible reader: twenty-two translations in thirteen languages, the wider canon, and a verse each day. Local by default, with optional private sync, friends and reading clubs.

**Source**: https://bible.sybilsolutions.ai — a Sybil Solutions / Sero (@0xsero) side project.

## Overview

A "quiet" (ad-free, non-engagement-optimized) Bible reader web app / PWA. Product description (from the page meta description, the canonical description since the app body is client-rendered):

> A quiet Bible reader: twenty-two translations in thirteen languages, the wider canon, and a verse each day. Local by default, with optional private sync, friends and reading clubs.

An earlier scrape (via the X card) reported: *"twenty-one translations in twelve languages … What you read, mark and write stays on your device."* — the copy evolved within hours to "twenty-two translations in thirteen languages," suggesting active iteration.

## Key features (from product description)

- **22 translations in 13 languages**, including the wider canon (deuterocanonical / apocryphal books).
- **A verse each day** — daily-verse devotional mode.
- **Local by default** — reading, highlights ("mark"), and notes ("write") stay on the user's device. No account required to use it.
- **Optional private sync** — end-to-end-style private cross-device sync for those who want it.
- **Friends & reading clubs** ("fellowship") — social/group reading features.

## Implementation notes (from HTML source)

- Vanilla JS module architecture: `boot.js`, `main.js`, `core.js`, `sync.js`, `fellowship.js`, `data.js`, `pages.js`, `sheets.js`, `splash.js`, `pwa.js`.
- Installable PWA (`manifest.webmanifest`, apple-touch icons, theme-color for light/dark).
- Phone-first design; dark + light themes. Typography: self-hosted **Literata** (serif, 4 unicode-sliced woff2 subsets) + **Inter** — both SIL OFL.
- Visual design follows the sybilsolutions.ai house style ("Colours, type and pills after sybilsolutions.ai").
- Fonts subset via a custom `tools/subset_fonts.py`.

## Context

Sero's "Freedom Tech" / open-source ethos applied to a non-AI, personal-software product: a local-first, privacy-respecting reader app with no ads and no engagement hooks — consistent with his stated "Rules for Sanity" (avoid short-form content, read physical books) and his broader "control, not dependency" philosophy. Announced via a reply on X (Dec 13, 2026).
