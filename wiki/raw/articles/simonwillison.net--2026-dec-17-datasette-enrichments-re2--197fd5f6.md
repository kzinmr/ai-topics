---
title: "datasette-enrichments-re2 0.2a0"
url: "https://simonwillison.net/2026/Dec/17/datasette-enrichments-re2/"
fetched_at: 2026-12-18T10:00:44.251242+00:00
source: "simonwillison.net"
tags: [blog, raw]
---

# datasette-enrichments-re2 0.2a0

Source: https://simonwillison.net/2026/Dec/17/datasette-enrichments-re2/

Enrichment plugin for running regular expression transformations against data stored in SQLite, using Google's
re2
library.
This version adds hints for Datasette Agent (see
recent video
), a preview of the expected edits, and uses my new
re2-pyodide
library when running in Pyodide/WebAssembly, which means I can link to this demo of the plugin
running in Datasette Lite
.
