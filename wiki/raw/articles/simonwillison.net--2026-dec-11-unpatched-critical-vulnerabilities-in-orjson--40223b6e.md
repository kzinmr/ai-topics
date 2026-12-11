---
title: "Unpatched critical vulnerabilities in orjson"
url: "https://simonwillison.net/2026/Dec/11/unpatched-critical-vulnerabilities-in-orjson/"
fetched_at: 2026-12-11T10:00:30.920500+00:00
source: "simonwillison.net"
tags: [blog, raw]
---

# Unpatched critical vulnerabilities in orjson

Source: https://simonwillison.net/2026/Dec/11/unpatched-critical-vulnerabilities-in-orjson/

11th December 2026 - Link Blog
Unpatched critical vulnerabilities in orjson
. Trail of Bits found critical vulnerabilities in the
orjson
Python/C JSON parsing library, and were unable to get the maintainer to release a patched version.
If you use it to handle JSON from untrusted sources (a very common use case for that library) you should act now. Removing it entirely or switching to the new
meteorjson
fork are two good options.
You should also check that none of the software or libraries you use depend on
orjson
.
According to gitranks
it's the 155th most popular package on PyPI, with 227 million monthly downloads. Dependents include vLLM, AutoGPT, Streamlit, DSPy and many more.
