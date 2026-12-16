---
title: "wterm — Terminal Emulator for the Web"
source: https://wterm.dev
type: article
date: 2026-12-16
ingested: 2026-12-16
---

# wterm — Terminal Emulator for the Web

**wterm** ("dub-term") is a terminal emulator for the web, built by **@RaillyHugo** and amplified by
**@ctatedev** (Chris Tate, Vercel). It is part of the Vercel OSS family (the site lists it alongside
Next.js, the AI SDK, shadcn/ui, etc.).

## Core idea

wterm **renders to the DOM**, so native text selection, copy/paste, browser find, and screen-reader
accessibility "come for free" rather than being reimplemented on a canvas. The pitch Tate amplified is
*"the perfect blend of a11y and performance."*

## Features (from the docs)

- **Pluggable cores** — a lightweight **Zig/WASM** core, or **Ghostty VT emulation** for richer
  terminal compatibility. The interactive demo is "Ghostty-powered."
- **DOM rendering** — native selection, clipboard, browser find, screen-reader support.
- **Native hyperlinks** — OSC 8 links stay attached to their exact cells through viewport and
  scrollback, with safe HTTP(S) anchors.
- **Dirty-row tracking** — only touched rows re-render each frame via `requestAnimationFrame`.
- **Synchronized output** — mode 2026 blocks paint atomically with a bounded recovery deadline.
- **Themes** — CSS custom properties with built-in Default / Solarized / Monokai / Light.

## Packages & integrations

`@wterm/core`, `@wterm/dom`, `@wterm/react`, `@wterm/vue`, `@wterm/svelte`, `@wterm/ghostty`,
`@wterm/just-bash`, `@wterm/markdown`. Framework integrations for React / Vue / Svelte / Vanilla JS.
Examples include a Next.js SSH client, a local shell, Vite markdown streaming, and a Ghostty-core
build. The docs expose a "Copy for LLM / View Markdown" surface and a **WebMCP API** — i.e. wterm is
positioned as an agent-consumable terminal surface for the web, not only a human-facing widget.

## Why it surfaced (X scan 2026-12-16)

@ctatedev praised both the speed of his own TUI work and wterm specifically: *"@RaillyHugo is doing
an exceptional job making wterm fast. It's the perfect blend of a11y and performance. And wterm is
showing up on more websites you use."*
