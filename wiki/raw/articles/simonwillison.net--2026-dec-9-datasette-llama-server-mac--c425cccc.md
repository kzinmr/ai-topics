---
title: "datasette-llama-server-mac 1.1.1a0"
url: "https://simonwillison.net/2026/Dec/9/datasette-llama-server-mac/"
fetched_at: 2026-12-10T10:00:24.167757+00:00
source: "simonwillison.net"
tags: [blog, raw]
---

# datasette-llama-server-mac 1.1.1a0

Source: https://simonwillison.net/2026/Dec/9/datasette-llama-server-mac/

A cheeky little plugin that bundles the latest complied macOS binary of
llama-server
from
llama.cpp
- I built this so I could include this
uvx
one-liner in my
demo video
and have it start a working Datasette + Datasette Agent +
llama-server
combination with a single command:
uvx --with datasette-llama-server-mac \
  --with datasette-apps --with datasette-agent \
  datasette --root --internal internal.db
Running that command on a Mac should bring up a Datasette server that runs the bundled
llama-server
binary and provides a UI for installing and running local models.
