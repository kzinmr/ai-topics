---
title: "ty 1.0"
url: "https://simonwillison.net/2026/Dec/1/ty/"
fetched_at: 2026-12-02T10:00:16.907744+00:00
source: "simonwillison.net"
tags: [blog, raw]
---

# ty 1.0

Source: https://simonwillison.net/2026/Dec/1/ty/

1st December 2026 - Link Blog
ty 1.0
(
via
) Astral's fast type checker for Python has hit 1.0, and they now "recommend it for production use".
ty
is now the default and most widely-deployed type checker at OpenAI, providing coverage for many millions of lines of critical Python. Internally, migrating to ty resulted in a median
24x speedup
and
73% reduction in peak memory usage
.
It has
built-in support for Django
provided the
django-types
package is also installed.
