---
title: "Release: asgi-gzip 0.4"
url: "https://simonwillison.net/2026/Dec/22/asgi-gzip/"
fetched_at: 2026-12-23T10:00:32.503818+00:00
source: "simonwillison.net"
tags: [blog, raw]
---

# Release: asgi-gzip 0.4

Source: https://simonwillison.net/2026/Dec/22/asgi-gzip/

My
asgi-gzip
library imitates gzip compression support from Starlette using
a scraping technique
to alert me to changes in that library.
This release catches up to
Starlette's most recent implementation
, including running compression tasks for large responses in a thread (except for in Pyodide, since that platform doesn't support additional threads).
