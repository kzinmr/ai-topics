---
title: "sqlite-utils 4.3"
url: "https://simonwillison.net/2026/Dec/10/sqlite-utils/"
fetched_at: 2026-12-11T10:00:30.921485+00:00
source: "simonwillison.net"
tags: [blog, raw]
---

# sqlite-utils 4.3

Source: https://simonwillison.net/2026/Dec/10/sqlite-utils/

As is increasingly the case this month, recording
an advent calendar video
about migrations in
sqlite-utils
inspired me to add a new feature: you can now create and update migration files
using the CLI
. Here's an example:
sqlite-utils create-table creatures.db \
  creatures id integer name text --pk id -R
sqlite-utils add-column creatures.db \
  creatures weight float --record
-R
is short for
--record
- in both cases it means that instead of applying the specified change to the database that change should instead be written to a
migrations.py
file.
Having constructed that file, you can apply those migrations to a database like this:
sqlite-utils migrate creatures.db
