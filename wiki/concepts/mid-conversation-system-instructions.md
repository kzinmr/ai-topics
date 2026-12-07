---
title: "Mid-Conversation System Instructions (Gemini Interactions API)"
created: 2026-12-07
updated: 2026-12-07
type: concept
tags:
  - prompt-caching
  - context-engineering
  - agent-harness
  - tool-calling
  - google
  - kv-cache
sources:
  - raw/articles/2026-12-07_google_gemini-api-mid-conversation-instructions.md
  - https://news.ycombinator.com/item?id=50785466
confidence: high
---

# Mid-Conversation System Instructions (Gemini Interactions API)

**Mid-conversation system instructions** (public preview, December 2026) let Gemini API developers update system instructions or the callable tool set *in the middle of a conversation* without invalidating the prompt cache. The mechanism is a `system_input` step sent through the **Interactions API** (`v1beta`) — available across all Gemini 4 models — which carries the same authority as the top-level `system_instruction` and takes precedence over user messages, while all earlier turns remain cached at cached-token rates.

## The problem it solves

Long-running agents span dozens-to-hundreds of turns during which rules, permissions, and available tools change. The two prior workarounds both had costs:

1. **Instructions as a user message** — preserves the cache but carries less weight than top-level system instructions, and users can imitate them (a prompt-injection surface; cf. [[concepts/prompt-injection]]).
2. **Rewriting system instructions / tools** — carries proper authority but invalidates the prompt cache, forcing full re-processing of history (cost + latency; see [[concepts/token-economics]]).

## How it works

- Pass the previous turn's `previous_interaction_id` and place a `system_input` step directly before `user_input`. Keep the top-level `system_instruction` unchanged so the prompt prefix stays cache-valid.
- Each `system_input` appends to history as its own step, active for the rest of the session; on conflict, the model favors the most recent instruction.
- **Tool deltas**: keep the same top-level `tools` list every turn (tool declarations sit at the prompt start and break the cache if changed) and use `added_tools` / `removed_tools` inside `system_input`. Currently only function tools — **not MCP server tools** — can be updated this way.
- **Auditability**: `interactions.get()` returns `system_input` steps in order alongside `user_input` / `model_output`, making multi-turn agent traces straightforward to audit — a notable trace property for [[concepts/agent-trace-integrity|agent trace integrity]].
- **Security posture**: Google explicitly frames `system_input`/tool deltas as *orchestration controls, not authorization*: the application must still authorize every function call on the backend and keep untrusted end-user content out of `system_input`.
- **Pricing**: no separate fee; `system_input` tokens billed at standard input rates, earlier turns stay at cached rates.

## Analysis

- This is the cache-preservation problem (see [[concepts/prompt-caching]], [[concepts/kv-cache]]) generalized from *content* to *policy*: state transitions that previously cost a full prompt rebuild now append at the turn boundary. It pairs naturally with cache-first engineering for [[concepts/long-horizon-agents|long-horizon agents]].
- The `system_input`-as-user-message confusion it replaces was itself an impersonation vector — making privileged instructions structurally distinguishable from user text is a small but real prompt-injection hardening step.
- Anthropic shipped a comparable mid-conversation system-messages capability in 2025 (raw: `2026-05-28_claude-mid-conversation-system-messages.md`); Google's differentiator is the explicit cache-intact guarantee plus tool-delta semantics.

## Related Pages

- [[concepts/prompt-caching]] — the cache mechanics this preserves
- [[concepts/kv-cache]] — the underlying KV-reuse substrate
- [[concepts/token-economics]] — cost model of cache invalidation
- [[concepts/context-engineering/_index]] — the broader discipline
- [[concepts/prompt-injection]] — why instruction privilege boundaries matter
- [[concepts/gemini/gemini-4-neon]] — model used in the official examples
