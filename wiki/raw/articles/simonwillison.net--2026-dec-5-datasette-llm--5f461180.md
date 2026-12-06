---
title: "datasette-llm 0.2a0"
url: "https://simonwillison.net/2026/Dec/5/datasette-llm/"
fetched_at: 2026-12-06T10:00:58.628011+00:00
source: "simonwillison.net"
tags: [blog, raw]
---

# datasette-llm 0.2a0

Source: https://simonwillison.net/2026/Dec/5/datasette-llm/

Installing Datasette Agent always pulls in the
datasette-llm
dependency, which itself pulls in
LLM
.
datasette-llm
now adds a
datasette llm
sub-command to Datasette which makes all of the standard LLM commands available. This means that you can configure an API key like this:
datasette llm keys set openai
# Paste key here
Previously you needed to use LLM directly, but if you had installed Datasette using Homebrew or
uv tool install datasette
followed by the plugin then LLM would not be on your
$PATH
.
