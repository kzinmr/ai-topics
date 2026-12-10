---
title: "Datasette release notes to Markdown"
url: "https://simonwillison.net/2026/Dec/7/datasette-release-notes/"
fetched_at: 2026-12-10T10:00:24.233238+00:00
source: "simonwillison.net"
tags: [blog, raw]
---

# Datasette release notes to Markdown

Source: https://simonwillison.net/2026/Dec/7/datasette-release-notes/

Another deeply specific tool. Datasette's changelog is maintained
as a changelog.rst file
, but I like to publish those release notes in parallel as Markdown through GitHub's "releases" feature.
That means I need to convert reStructuredText to Markdown. I had previously used my
Rich text to Markdown
tool for this - copying the rendered release notes in to get Markdown back out again - but I still had to do manual cleanup on that every time I used it.
I now have a page I can visit which uses Pyodide to run Sphinx against the latest copy of the rST release notes, fetched directly from GitHub.
