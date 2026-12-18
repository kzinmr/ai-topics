---
title: "re2-pyodide v1.1.20261208"
url: "https://simonwillison.net/2026/Dec/17/re2-pyodide/"
fetched_at: 2026-12-18T10:00:44.253033+00:00
source: "simonwillison.net"
tags: [blog, raw]
---

# re2-pyodide v1.1.20261208

Source: https://simonwillison.net/2026/Dec/17/re2-pyodide/

Google's
re2
library provides a fast and safe regular expression implementation, designed to handle regular expressions from untrusted sources (user-provided expressions, for example) without risk of catastrophic performance edge-cases.
It's published as
wheels on PyPI
for almost every platform, but was missing the Emscripten/Pyodide/WebAssembly build.
I shipped my own wheel to PyPI under the name
re2-pyodide
to close that gap. I'm hoping
re2
ships one itself
soon, so I can retire this one.
For the moment though, you can get a package to install my version for Pyodide by adding this to
pyproject.toml
:
dependencies = [
    "google-re2; sys_platform != 'emscripten'",
    "re2-pyodide; sys_platform == 'emscripten'",
]
That syntax is Python packaging
environment markers
.
