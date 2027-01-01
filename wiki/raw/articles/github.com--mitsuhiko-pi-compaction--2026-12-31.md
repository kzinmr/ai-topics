# Cache-aware compaction (mitsuhiko/pi-compaction) — README

Source: https://github.com/mitsuhiko/pi-compaction (raw README, main branch)
Fetched: 2026-12-31 (x-accounts-scan cron)
Shared by: @mitsuhiko (Armin Ronacher), 2026-12-31T15:54:59Z — reply: "@aran384 Now yes. Full slop."

---

# Cache-aware compaction

Compacts a large idle conversation right before its prompt cache expires, when the model's prices say it pays off,
and takes every compaction's summary from the warm cache instead of sending the whole conversation again.

## What it does

**The countdown.** When a top-level conversation's run ends, the plugin estimates when the prompt cache entry of its
last request expires: the entry's lifetime, extended by the refreshes the providers plugin's cache warming sends for
up to half an hour while they pay off (`cache-expiry.ts`). A minute before that, if the conversation is still idle and
on the same model, it compacts it. A new request or any other compaction ends the countdown. Subagents get none.

**When it pays.** Only when compacting is expected to save at least $0.50 (`economics.ts`): left alone, the
conversation's next request writes its whole prompt to the cache again; compacted, the summary request reads it from
the cache and the next request writes only the summary and the recent messages. The saving counts only if the
conversation goes on (taken as one chance in two). The $0.50 is the price put on the detail a summary loses. From the
catalog's prices that is about 310K tokens for Claude Opus, 440K for Claude Sonnet, 430K for Gemini 3.1 Pro (its
long-context tier counted), and never within GPT-5.5's 272K window.

**The summary from the cache.** Durable's summarizer sends the conversation as text in a new prompt, which the cache
doesn't match. While the cache is warm, this plugin asks for the summary at the tail of the conversation instead: the
last request's body exactly as it was sent, the messages since, and a last user message asking for the summary
(`tail-summary.ts`). This applies to every compaction (the countdown's, `/compact`, Durable's threshold), not to a
context overflow. Anthropic Messages, OpenAI Responses and Completions, Codex and Gemini are known; any other API, a
cold cache, a changed model or a failed answer falls back to Durable's summarizer.

## Install

In Pi Roam's Plugins page, add the source `git:github.com/mitsuhiko/pi-compaction`, or ask an agent to install it.

## Limits

- The plugin can't see cache warming, so it repeats its schedule. With warming off for a provider, the cache expires
  earlier than estimated, and the summary request then writes the prompt once instead of reading it.
- The summary covers the whole conversation, including the recent messages Durable keeps after it.
- Countdowns live in the worker's memory: a reload or restart ends them, and the next answer starts one again.

## Develop

```sh
npm install --ignore-scripts
npm run check
npm test
```
