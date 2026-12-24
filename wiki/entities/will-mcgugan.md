---
title: Will McGugan
type: entity
handle: "@willmcgugan"
created: 2026-04-10
updated: 2026-12-24
tags:
  - person
  - x-account
  - developer-tooling
  - open-source
  - model
sources: []
---


# Will McGugan (@willmcgugan)

| | |
|---|---|
| **X** | [@willmcgugan](https://x.com/willmcgugan) |
| **Blog** | [willmcgugan.com](https://willmcgugan.com) |
| **GitHub** | [willmcgugan](https://github.com/willmcgugan) |
| **Role** | Creator of Rich and Textual; Founder of Textualize; Independent Python developer |
| **Known for** | Rich (terminal formatting library), Textual (TUI framework), Toad (terminal AI coding interface), batrachian.ai |
| **Bio** | British Python developer and creator of Rich, the most popular terminal formatting library with 49.6k+ GitHub stars. Built Textual, a full-featured terminal UI framework enabling rich interactive applications in pure Python. Founded Textualize to commercialize and support these tools. Known for beautiful, well-engineered open-source software that transforms the terminal from a text-only interface into a powerful development environment. |

## Overview

Will McGugan is one of the most creative and prolific Python developers of the modern era. His work is defined by a simple but powerful insight: **terminals are underutilized as interactive interfaces**, and with the right tools, they can rival graphical applications for many developer workflows.

His flagship project, **Rich** (2020), brought beautiful terminal formatting to Python with support for colors, styles, tables, markdown, syntax highlighting, progress bars, and more. With 49.6k+ GitHub stars, Rich has become one of the most widely used Python libraries for terminal output, adopted by projects ranging from CLI tools to Jupyter notebooks to production logging systems.

Building on Rich's success, McGugan created **Textual** (2022), a full-featured terminal UI framework that enables developers to build complex, interactive applications with widgets, layouts, event handling, and reactive programming — all in pure Python, running in any standard terminal. Textual has emerged as the leading framework for building terminal-based applications that were previously impossible or impractical.

In 2025, after his startup funding ran dry, McGugan channeled his skills into **Toad** (December 2025), a terminal-based front-end for AI coding agents. Toad supports 12 agent CLIs (OpenHands, Claude Code, Gemini CLI, and others) through the ACP protocol, providing a unified interface for agentic coding with features like fuzzy file search, markdown rendering, shell integration, and tab completion.

McGugan's development philosophy centers on **craftsmanship, user experience, and open source**. Every project is designed to be beautiful, functional, and accessible. His writing at willmcgugan.com combines technical depth with genuine enthusiasm for the possibilities of terminal-based computing.

## Core Ideas

### The Terminal Is Underrated as an Interactive Interface

McGugan's central thesis is that the terminal — often dismissed as a primitive text-only interface — is actually a powerful and underutilized platform for building rich, interactive applications:

> "I have acquired over a very long career convincing terminals they are actually GUIs."

His work on Rich and Textual demonstrates that terminals can support:
- **Rich formatting** — colors, styles, tables, markdown, syntax highlighting
- **Interactive widgets** — buttons, inputs, lists, trees, progress bars
- **Event-driven programming** — key presses, mouse clicks, focus changes
- **Reactive layouts** — dynamic UI that responds to data changes
- **Full-screen applications** — complex, multi-panel interfaces with navigation

This challenges the assumption that GUIs require graphical toolkits and that terminals are limited to text output. McGugan shows that with the right abstractions, terminals can be as expressive as any GUI framework — while remaining lightweight, portable, and composable.

### Open Source as a Viable Career

McGugan founded **Textualize** to build a sustainable business around open-source terminal tools. The company offers:
- Commercial support for Rich and Textual
- Consulting services for terminal application development
- Premium features and integrations
- Community building around the Python TUI ecosystem

His approach demonstrates that open-source software can be both a creative outlet and a viable career path — if you build something genuinely useful and find the right monetization model.

### AI in the Terminal: Toad's Philosophy

After his startup wrapped up in mid-2025, McGugan built **Toad** (a play on "Textual Code") as a front-end for AI coding agents. His philosophy:

> "Toad is a unified experience for AI in the terminal. I don't have money, but what I do have are a very particular set of skills."

Key design principles:
- **Protocol-agnostic** — supports any agent CLI through the ACP protocol (12 agents at launch)
- **Terminal-native** — full TUI with markdown rendering, fuzzy search, shell integration, tab completion
- **Developer-friendly** — preserves native terminal features (scrolling, search, mouse interaction)
- **Open-source** — built by McGugan with community contributions and sponsorship support

Toad represents McGugan's vision for the future of developer tooling: **AI agents that work in the environments developers already use, with interfaces that feel natural and powerful**.

### Markdown Rendering in Terminals

McGugan has invested significant effort in making terminal-based markdown rendering competitive with web-based alternatives. His approach:
- **Snappy differential rendering** — only redraw changed lines, not the entire screen
- **Full syntax highlighting** — code fences with proper language detection
- **Table support** — complex tables with alignment and borders
- **Markdown-as-you-type** — real-time preview while composing
- **SVG export** — ability to export terminal output as vector graphics

This work demonstrates that terminal interfaces can be as rich and expressive as any GUI, while remaining lightweight and portable.

## Key Work

### Rich (2020–present)
The most popular Python terminal formatting library with 49.6k+ GitHub stars. Features:
- **Colors and styles** — full terminal color support with style composition
- **Tables** — complex tables with borders, alignment, and formatting
- **Markdown** — render markdown documents with proper formatting
- **Syntax highlighting** — code blocks with language-specific highlighting
- **Progress bars** — animated, customizable progress indicators
- **Tracebacks** — beautiful, readable error output with context
- **Logging** — structured, colorful log output for debugging
- **Jupyter integration** — works in notebooks and interactive environments

### Textual (2022–present)
A full-featured terminal UI framework for Python with 25.8k+ GitHub stars. Features:
- **Widget system** — buttons, inputs, lists, trees, tables, and more
- **Layout engine** — CSS-like layouts with flex, grid, and custom arrangements
- **Event handling** — key presses, mouse clicks, focus changes, custom events
- **Reactive programming** — data binding, computed properties, watchers
- **Animation** — smooth transitions and effects
- **Cross-platform** — works on macOS, Linux, and Windows terminals
- **Extensible** — plugin architecture for custom widgets and integrations

### Toad (2025–present)
Terminal-based front-end for AI coding agents. Features:
- **Multi-agent support** — 12 agent CLIs through ACP protocol (Claude Code, OpenHands, Gemini CLI, etc.)
- **Fuzzy file search** — filters based on .gitignore patterns
- **Markdown rendering** — beautiful streaming output with syntax highlighting
- **Shell integration** — run commands with full color and interactivity
- **Tab completion** — familiar terminal completion for commands and paths
- **Conversation history** — cursor through previous interactions, copy to clipboard
- **SVG export** — save terminal output as vector graphics

### Ishmael (2026)
Distraction-free novel-writing app for Mac (ishmael.textualize.io), built on Textualize's stack. Features prose-healing, sentence focus, typewriter mode, chapter management, and export to Word/EPUB/HTML/Markdown — notably exporting "agent ready manuscripts" for AI consumption. New version released 2026-09-19.
- **"A paradigm shift in text selection"** (Sep 2, 2026 blog post): keyboard-first hierarchical text selection — tapping `shift` selects the word under the caret and enters word-select mode; repeated taps escalate selection "rank" (word → sentence → paragraph → scene), with shift+arrow extending at the current rank. McGugan positions it as beating both character-level shift+cursor and mouse gestures for prose writers.

### batrachian.ai (2025)
McGugan's personal AI-powered project website, built using Toad and his terminal tools. Demonstrates the practical application of his TUI philosophy for real-world projects.

### Textualize (Company)
The business entity supporting McGugan's open-source work:
- Commercial support for Rich and Textual
- Consulting and custom development
- Community building and education
- Sponsorship and funding coordination

## Blog / Recent Posts

- **"Toad is a unified experience for AI in the terminal"** (December 18, 2025) — Announcement of Toad, the terminal-based AI coding interface. Covers design philosophy, technical architecture, and the future of agentic coding in terminals.
- **"Markdown streaming in terminals"** — Technical deep-dive into the challenges and solutions for rendering markdown in real-time within terminal interfaces. Covers differential rendering, synchronization, and performance optimization.
- **"Building Textual from scratch"** — Retrospective on the creation of Textual as a terminal UI framework. Discusses design decisions, technical challenges, and lessons learned from building a complex library.
- **"Rich: The journey to 50k stars"** — Reflection on Rich's growth from a personal project to one of Python's most widely used libraries. Covers community engagement, feature development, and the philosophy of beautiful terminal output.
- **"Why terminals matter in 2025"** — Essay on the continued relevance of terminal-based computing in an era of graphical IDEs and web-based tools. Arguments for terminals as lightweight, composable, and powerful development environments.
- **GitHub: willmcgugan** — Active contributor to Rich, Textual, Toad, and other projects. Regular releases, bug fixes, and community engagement.

## Related People

- **[[entities/mario-zechner]]** — Both build terminal-based tools for developer productivity; Zechner's pi-tui and McGugan's Textual/Toad represent complementary approaches to terminal computing
- **[[entities/simon-willison]]** — Fellow open-source developer and Python community figure; both build practical tools for developer workflows
- **Textualize team** — Contributors and maintainers of Rich and Textual; community of developers building the Python TUI ecosystem
- **Python community** — Rich and Textual are deeply embedded in Python's open-source ecosystem, with integration into popular tools like Jupyter, pytest, and pip
- **Claude Code / OpenHands / Gemini CLI** — AI coding agents that Toad supports; McGugan's work bridges the gap between these tools and terminal workflows
- **ACP protocol community** — Developers working on the Agent Client Protocol that enables Toad's multi-agent support

## X Activity Themes

- **Terminal UI development** — Posts about Rich, Textual, and Toad features, updates, and best practices
- **AI coding agents** — Commentary on Claude Code, OpenHands, Gemini CLI, and the future of agentic development
- **Open-source philosophy** — Advocacy for sustainable open-source development, community building, and the value of craftsmanship
- **Python ecosystem** — Discussion of Python tools, libraries, and the broader developer experience
- **Toad development** — Regular updates on the Toad project, feature announcements, and community feedback
- **Terminal computing advocacy** — Arguments for why terminals remain relevant and powerful development environments in 2025 and beyond
- **Personal projects** — Updates on batrachian.ai and other experimental work using terminal tools

## Dinkus (Oct 2026)

In October 2026, McGugan announced **Dinkus** (dinkus.textualize.io), a **distraction-free WYSIWYG markdown studio for Mac** built on the Textualize stack. Key features include typewriter mode, focus modes, source view, and files that stay plain markdown — continuing his Ishmael-style philosophy of minimal writing tools that preserve plain-text fidelity. As of Oct 2, 2026 he was iterating on the tree-view icon set (adding per-file-type icons beyond the original folder/file pair), demonstrating his characteristic focus on small UI polish details.

Dinkus extends the Textualize product line alongside Ishmael (novel-writing) into general-purpose markdown authoring.

### Updates (Dec 2026)

- **Performance fix for large docs** (Dec 24, 2026): *"I fixed a performance
  regression in Dinkus, which caused very large documents to be slow in the Outline
  view. Now fixed, so you can easily navigate around humungous CHANGELOG files."*
  Notable because it targets the Outline view specifically — the same navigation
  surface that matters most for the "single-file shareable artifact" and
  CHANGELOG-scale documents his tool is aimed at ([dinkus.textualize.io](https://dinkus.textualize.io/)).
- **v1.14.0 released to the Mac App Store** (Nov 29) — added **multiple panes, full-text search,
  code view, and export to PDF or single-file HTML archive** on top of the distraction-free visual
  editor.
- **Dec 1 pricing/marketing post**: positioned for *"the artisans, who still like to write"* —
  *"Only $9.99 while stocks last. Which is forever, because it's a digital product."*
- The **export-to-single-file-HTML** capability dovetails with his
  [[#Single-file shareable artifacts (Nov 2026)|single-file shareable artifact]] thesis: a markdown
  authoring tool that emits one self-contained, searchable, offline-openable file.

## Single-file shareable artifacts (Nov 2026)

On **Nov 23, 2026** McGugan demonstrated the output format he has been building toward: *"Here's an example of that single shareable file. It's an HTML file that anyone can open. Completely self contained, including search index and images."* ([example](https://sharable.link/vb9w4tep), a self-contained "lizards" document).

The architectural claim is the interesting part: a **single HTML file that carries its own search index and its images** — i.e. a full site's functionality collapsed into one portable artifact, no server, no asset directory, no build step. This is the natural extension of McGugan's standing positions: plain-text fidelity (Dinkus keeps files as markdown), terminal-first minimalism, and skepticism of infrastructure dependencies. It also overlaps the local-first / single-file-app tradition, and is worth watching as an output target for agents: a coding agent that can emit *one* self-contained, searchable, offline-openable file sidesteps deployment, hosting, and asset-pipeline problems entirely.
