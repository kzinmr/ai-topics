---
title: "datasette 1.0a48"
url: "https://simonwillison.net/2026/Dec/9/datasette/"
fetched_at: 2026-12-09T10:00:48.573661+00:00
source: "simonwillison.net"
tags: [blog, raw]
---

# datasette 1.0a48

Source: https://simonwillison.net/2026/Dec/9/datasette/

Another substantial feature release for the Datasette alpha series:
A new table filter form, which now includes autocomplete search against foreign keys and common values. There's a video demo
in the PR
.
A much improved UI for creating restricted API tokens. I
demonstrated that one
in yesterday's advent calendar video.
Users with the
trust-query
permission can now created
trusted stored queries
through the web UI. Previously these could only be created in a static configuration file. Trusted queries are queries that anyone can execute even if they don't have permission to interact with the underlying tables.
Users can now drag and drop one or more CSV/TSV/JSON files directly onto the database page to kick off a data import, or drop a single file onto a table in order to insert more data.
Video in PR
.
You can now configure Datasette to
allow CORS requests
from a specific list of domains.
