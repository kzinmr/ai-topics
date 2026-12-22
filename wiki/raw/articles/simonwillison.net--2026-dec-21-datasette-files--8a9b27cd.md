---
title: "Datasette Files (Datasette Advent Day 21)"
url: "https://simonwillison.net/2026/Dec/21/datasette-files/"
fetched_at: 2026-12-22T10:04:00+00:00
source: "simonwillison.net"
tags: [blog, raw]
---

# Datasette Files (Datasette Advent Day 21)

Source: https://simonwillison.net/2026/Dec/21/datasette-files/

21st December 2026 - Link Blog

[Datasette Files (Datasette Advent Day 21)](https://datasette.io/videos/day-21-datasette-files). [datasette-files](https://github.com/datasette/datasette-files) is a plugin that adds file storage and management to Datasette.

File content is stored in a BLOB table, on the filesystem, or in object storage using plugins like [datasette-files-s3](https://github.com/datasette/datasette-files-s3).

Files can be attached to existing rows, or you can populate a table automatically with a row for every file in an uploaded batch.

You can [preview it in your browser](https://lite.datasette.io/?install=datasette/datasette-files@37b8563&root=1&data=1#/-/files) using Datasette Lite.

Posted [21st December 2026](/2026/Dec/21/) at 8:27 pm
