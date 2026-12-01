---
title: "Monty Host Function Calls"
type: concept
created: 2026-12-01
updated: 2026-12-01
tags:
  - concept
  - sandbox
  - programmatic-tool-calling
  - developer-tooling
  - agent-safety
sources:
  - https://gist.github.com/samuelcolvin/5060b451b939b12050bcf44314347054
  - https://pydantic.dev/logfire/agent-sandboxes
---

# Monty Host Function Calls

**Host function calls** are the mechanism by which code running inside the
[[concepts/monty-sandbox|Pydantic Monty]] interpreter reaches *out* to the host
process to invoke a real function, then receives the result back inside the
sandbox. They are the only sanctioned I/O boundary for Monty code: the sandboxed
interpreter holds no OS resources and no ambient network/filesystem access, so
every externally-visible side effect is an explicit, host-mediated, traceable
call.

This is the capability that turns Monty from a pure "run untrusted Python in
Rust" interpreter into a usable agent tool-execution layer — and the reason the
[[concepts/code-execution-with-mcp|Code Execution with MCP]] and
[[concepts/code-mode|CodeMode]] patterns can wire arbitrary tools into a
sandboxed `run_code` tool without exposing the host.

## The Dec-2026 demo: a sandbox playing a tune

On **Dec 1, 2026** [[entities/samuel-colvin|Samuel Colvin]] demonstrated what he
called *"probably a first"*: **code running inside a Logfire Agent Sandbox
calling external host functions in real time to play a musical tune** — and, in
his words, *"Amazingly it actually sounds good!"* ([X](https://x.com/samuelcolvin/status/2127749095607665039),
[gist](https://gist.github.com/samuelcolvin/5060b451b939b12050bcf44314347054),
[docs](https://pydantic.dev/logfire/agent-sandboxes)).

The demo's point is precisely that playing sound *requires* live host calls.
Audio output is an OS/IO operation that the Monty interpreter cannot perform on
its own; each note is produced by the sandboxed code calling back into the host
on a tight, time-sensitive loop. If host function calls are fast and coherent
enough to drive a melody in real time, they are fast enough to drive the
tool-call loops an agent depends on. Colvin explicitly framed it against the
"we broke post-quantum cryptography" genre (e.g. the CIRG
[[raw/articles/2026-11-30_cirg-initial-assessment-anthropic-lattice-cryptography.md|Anthropic
lattice-cryptography assessment]]): not a dramatic exploit, but a
**first-of-its-kind capability demonstration** for the sandbox tier.

It also doubles as a **marketing differentiator for Logfire**: because every host
call crosses the sandbox↔host boundary inside Logfire, each call is traced next
to the agent run, so the demo is simultaneously a capability proof and an
observability pitch.

## Why it matters in the sandbox tier

- **Capability without ambient access.** A Monty sandbox can drive real-world
  effects (audio, network, tool execution) *only* through host functions the
  operator explicitly exposes — the security model and the capability model are
  the same surface. This is the opposite of a container/VM sandbox that grants
  broad syscalls and trusts the guest not to misuse them.
- **Coherence under timing pressure.** Real-time audio stresses the host↔sandbox
  round-trip far harder than typical tool calls. That it "sounds good" is
  evidence the boundary is cheap and low-jitter — relevant to the standing
  cold-start / restore-cost concerns in [[concepts/monty-sandbox]].
- **Traceability as a first-class property.** Host-mediated I/O means the agent's
  external actions are enumerable and loggable by construction, not something
  bolted on afterward. See [[concepts/agent-sandbox-patterns]].

## Limitations / open questions

- The demo is vendor-run (Pydantic) on vendor infrastructure (Logfire + Monty);
  the "real time" claim rests on Colvin's subjective "sounds good," not a
  published latency/jitter benchmark.
- "A first" is Colvin's claim, not independently verified.

## Related Concepts

- [[concepts/monty-sandbox]] — the isolated interpreter that hosts the calls
- [[concepts/code-mode]] — CodeMode wraps tools into a sandboxed `run_code`
- [[concepts/code-execution-with-mcp]] — treating MCP servers as code APIs
- [[concepts/programmatic-tool-calling]] — the broader API mechanism
- [[concepts/agent-sandbox-patterns]] — security framing of isolate-the-tool
- [[entities/samuel-colvin]] — Pydantic founder, author of the demo

## Sources

- [Playing a tune from a Logfire agent sandbox (gist)](https://gist.github.com/samuelcolvin/5060b451b939b12050bcf44314347054)
- [Agent Sandboxes — Pydantic Logfire](https://pydantic.dev/logfire/agent-sandboxes)
