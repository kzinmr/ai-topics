---
title: "The LLM CLI tool with reasoning, OpenAI endpoints, and integration with Datasette (Datasette Advent Day 7)"
url: "https://simonwillison.net/2026/Dec/7/llm/"
fetched_at: 2026-12-08T10:00:21.977061+00:00
source: "simonwillison.net"
tags: [blog, raw]
---

# The LLM CLI tool with reasoning, OpenAI endpoints, and integration with Datasette (Datasette Advent Day 7)

Source: https://simonwillison.net/2026/Dec/7/llm/

7th December 2026 - Link Blog
The LLM CLI tool with reasoning, OpenAI endpoints, and integration with Datasette (Datasette Advent Day 7)
. I've expanded the scope of my
advent calendar series
to include other projects in the wider Datasette ecosystem, so today's video is about
LLM
.
I demonstrate the two biggest features to land in LLM this year, both
from LLM 0.32 in August
.
The first is reasoning support: LLM can now display reasoning tokens from models as grey text on standard error, and those get logged and made available via the Python API as well.
The second is the
llm openai endpoint
command, which can be. used to run prompts against any OpenAI-compatible API endpoint in a single command. Thanks to
uvx
you don't even need to install LLM first. Here's the command I use in the video to have Qwen 4 35B-A3B running locally via
llama-server
describe
a photograph
I took of some pelicans:
uvx llm openai endpoint http://localhost:8080/v1 \
  --model Qwen4-35B-A3B \
  'describe this photo' -a pelicans.jpg --responses
The video also includes a demo of a feature I
added to datasette-llm
today: an interface for managing with models are available within LLM for which purposes.
