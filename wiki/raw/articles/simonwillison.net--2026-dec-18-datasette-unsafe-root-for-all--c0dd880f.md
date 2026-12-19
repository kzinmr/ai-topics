---
title: "datasette-unsafe-root-for-all 0.1a0"
url: "https://simonwillison.net/2026/Dec/18/datasette-unsafe-root-for-all/"
fetched_at: 2026-12-19T10:00:21.967905+00:00
source: "simonwillison.net"
tags: [blog, raw]
---

# datasette-unsafe-root-for-all 0.1a0

Source: https://simonwillison.net/2026/Dec/18/datasette-unsafe-root-for-all/

A really simple Datasette plugin - here's the full implementation:
from
datasette
import
hookimpl
@
hookimpl
def
actor_from_request
():
return
{
"id"
:
"root"
}
I found myself wanting this for my local development servers - running this to get a root session for all requests is useful for testing new plugins:
uvx --with datasette-unsafe-root-for-all datasette
