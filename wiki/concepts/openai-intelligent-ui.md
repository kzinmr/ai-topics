---
title: "Intelligent UI (ChatGPT response system)"
type: concept
created: 2026-12-20
updated: 2026-12-20
tags:
  - generative-ui
  - openai
  - chatgpt
  - product
  - ai-agents
sources:
  - raw/articles/openai.com--index-how-we-built-intelligent-ui--f001ab0c.md
---

# Intelligent UI (ChatGPT response system)

**One-line summary**: OpenAI's official build writeup of moving ChatGPT answers from flat text to model-generated JSX/JS interfaces; a server compiler + client runtime + native renderers cut the CPU increment from >2x back to a low single-digit percent.

Intelligent UI is OpenAI's December 2026 overhaul of ChatGPT's response stack: rather than answering every question as flat Markdown text, the model **generates the answer format itself** — diagrams, simulators, quizzes, and interactive tools — using an MDX-like format of **JSX component primitives + JavaScript for interactivity**. OpenAI calls it "some of the largest updates to ChatGPT's response system since its original launch," and frames it as "the first step toward this interface to AGI."

## Why Markdown / HTML / answer cards were not enough

OpenAI evaluated three prior response formats and rejected each as a default:

| Format | Model expressivity | Response speed | Platform-native rendering | Streaming |
|---|---|---|---|---|
| Markdown | Low | High | Yes | Strong |
| Prebuilt answer cards | Limited (fixed shapes) | High | Yes | Partial |
| Inline HTML/JS | High | Slow (many tokens) | No (WebView) | Limited |
| **Intelligent UI** | **High** | **High** | **Yes** | **Strong** |

- **Inline HTML** was too slow to generate (layout/styling/behavior cost many tokens) and had to render in a mobile WebView, which crashed with multiple open views and "felt like a web page embedded in the conversation." Kept for one-off mini-apps, site building, and some inline diagrams.
- **Prebuilt answer cards** were fast and polished for predictable requests (weather, stock history) but broke on small changes in the ask — a one-city weather card cannot put two cities side by side. Building a card for every one of the billions of daily message varieties was infeasible.

## Architecture

The model authors an **MDX-like format with its own component library** (`box`, `text`, etc.), leaning on pretraining-familiar syntax (Markdown, JSX, JavaScript) so training time went to "taste and judgment" rather than a new language. Three new components enter the response stack:

1. **Server-side compiler** — compiles the model's streamed response into a JavaScript program. It supplies implicit JSX end-tags so a component renders while the model is still writing its children, and kicks off async server work (e.g. image search) as soon as the model emits the request tag, patching the result in later.
2. **Client runtime** — runs the compiled program in an **isolated sandbox** (model-authored JS is denied direct network/endpoint access; it sends safe UI updates and allowed actions through a host bridge). A custom reconciler diffs UI updates; **component identity and state persist across streamed program updates**, so a slider a user moved mid-stream does not snap back.
3. **Platform-native renderers** — on mobile, components render as native views for gestures, animations, navigation, maps, and image viewers.

**Token-efficiency design**: strong component defaults do double duty — good UI style with fewer tokens, so the model spends its token budget on unique layout/interactivity. Both latency and compute cost scale with generated tokens. Special JS delimiters let the model place the minimal control code just before the control, so parts of the answer are usable while the rest is still streaming.

## Security and performance

- **Red-teaming via Daybreak**: because the runtime executes model-written code, OpenAI ran its Daybreak-enabled models in mass automated red-teaming, including attempts to exfiltrate synthetic data to a controlled honeypot endpoint, hardening until the most capable models could no longer succeed. OpenAI claims Intelligent UI is now "one of our most tested codebases."
- **Codex-optimized stack**: the compiler/runtime/renderer landed in the critical path of every request and **more than doubled server CPU usage** in early load tests; Codex agents profiling the stack in parallel landed dozens of subtle optimizations in days, cutting the incremental CPU cost to a **low single-digit percentage** by launch.

## Positioning

This is the ChatGPT-side counterpart to Anthropic's [[concepts/claude-design]] (artifacts/design generation) and a concrete instance of the [[concepts/generative-ui]] pattern where the model — not the app developer — owns the presentation layer. OpenAI's stated product-organization shift is notable: teams no longer pre-build interface sets the model picks from, they build the *system* that teaches models design principles so the model designs interfaces "we never anticipated." Cross-reference [[concepts/coding-agents/coding-agents]] for the agent-authored-code trend this depends on, and [[entities/openai]] for platform context.

## Related

- [[concepts/claude-design]] — Anthropic's parallel generated-interface surface
- [[concepts/generative-ui]] — the broader model-owns-presentation pattern
- [[concepts/coding-agents/coding-agents]] — agent code generation underlying the stack
- [[entities/openai]] — ChatGPT platform

## Sources

- OpenAI, "How we built Intelligent UI in ChatGPT" — `raw/articles/openai.com--index-how-we-built-intelligent-ui--f001ab0c.md`
