---
title: "Running local LLMs like Qwen inside Datasette to analyze data and build custom apps (Advent Day 9)"
url: "https://simonwillison.net/2026/Dec/9/running-local-llms/"
fetched_at: 2026-12-10T10:00:24.171176+00:00
source: "simonwillison.net"
tags: [blog, raw]
---

# Running local LLMs like Qwen inside Datasette to analyze data and build custom apps (Advent Day 9)

Source: https://simonwillison.net/2026/Dec/9/running-local-llms/

9th December 2026 - Link Blog
Running local LLMs like Qwen inside Datasette to analyze data and build custom apps (Advent Day 9)
.
datasette-llama-server
is a brand new plugin for Datasette that uses a
llama-server
subprocess (from
llama.cpp
) to serve local models that can then be prompted through
Datasette Agent
.
In this video I demonstrate the new plugin running both
Qwen 3.5 4B
(2.7 GB) and
Qwen 4 35B-A3B
(58.8 GB) to explore data in Datasette, answer questions, and even build a custom dashboard using
Datasette Apps
.
Since these are local models, all of this can run entirely offline once the models themselves have been installed.
Here's the command I ran on my Mac to start Datasette with the necessary plugins (and the bundled copy of
llama-server
):
uvx --with datasette-apps \
  --with datasette-llama-server-mac \
  --with datasette-agent \
  datasette content.db --root --internal internal.db
You can grab the
content.db
database I used with:
wget https://datasette.io/content.db
