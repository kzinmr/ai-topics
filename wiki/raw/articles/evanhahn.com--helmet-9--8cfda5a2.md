---
title: "Announcing Helmet v9"
url: "https://evanhahn.com/helmet-9/"
fetched_at: 2026-12-09T10:00:49.327967+00:00
source: "evanhahn.com"
tags: [blog, raw]
---

# Announcing Helmet v9

Source: https://evanhahn.com/helmet-9/

I’m pleased to announce the next major version of
Helmet.js
, my module that sets security-related HTTP headers.
This major version brings a few breaking changes that I don’t expect to cause issues for most people. I dropped unsupported Node.js versions and tightened some invalid/unusual inputs. You can see
the full changelog here
.
Helmet is designed to be low-maintenance, so I tried to make minimal breaking changes. For example, I’ve maintained a number of
legacy aliases
for years. I’d love to remove these, but that could be slightly disruptive to people who don’t want to update their code, so I keep them around. A little extra work for me saves a
lot
of extra work for downstream users!
I looked at
this year’s download numbers
and was surprised to see that Helmet has exceeded 600 million downloads. This is almost 3× as much as last year! It’s a small utility that
you might not even need
, but I’m honored that so many people have tried it.
