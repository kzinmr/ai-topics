---
title: "datasette-llm 0.3a0"
url: "https://simonwillison.net/2026/Dec/7/datasette-llm-2/"
fetched_at: 2026-12-08T10:00:21.969425+00:00
source: "simonwillison.net"
tags: [blog, raw]
---

# datasette-llm 0.3a0

Source: https://simonwillison.net/2026/Dec/7/datasette-llm-2/

Users with the new
manage-llm-models
permission can choose the default model for each purpose, and which models are allowed or blocked, at
/-/llm
. Settings in
datasette.yaml
take priority. Changes are stored in Datasette's internal database, and the page shows a history of who changed what.
#14
Today's
advent calendar video
includes a demo of this feature
at 4m26s
. It looks like this:
