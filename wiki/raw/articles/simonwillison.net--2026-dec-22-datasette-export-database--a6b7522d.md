---
title: "datasette-export-database 0.3a3"
url: "https://simonwillison.net/2026/Dec/22/datasette-export-database/"
fetched_at: 2026-12-23T10:00:32.494232+00:00
source: "simonwillison.net"
tags: [blog, raw]
---

# datasette-export-database 0.3a3

Source: https://simonwillison.net/2026/Dec/22/datasette-export-database/

Fixed a bug where exporting a database with a malicious filename could trigger code execution.
#8
Spotted by Claude Opus 5.6 while I was integrating this plugin into another project.
