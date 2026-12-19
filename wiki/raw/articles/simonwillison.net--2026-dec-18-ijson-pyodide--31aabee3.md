---
title: "ijson-pyodide 3.6.0.post1"
url: "https://simonwillison.net/2026/Dec/18/ijson-pyodide/"
fetched_at: 2026-12-19T10:00:22.586777+00:00
source: "simonwillison.net"
tags: [blog, raw]
---

# ijson-pyodide 3.6.0.post1

Source: https://simonwillison.net/2026/Dec/18/ijson-pyodide/

See alse
re2-pyodide
the other day - the
ijson
Python streaming JSON parser library doesn't yet have a WebAssembly/Pyodide wheel on PyPI, so I've published this one as a stop-gap until they have their own.
You can use it in
pyproject.toml
like this:
dependencies = [
    "ijson; sys_platform != 'emscripten'",
    "ijson-pyodide; sys_platform == 'emscripten'",
]
Now that Datasette plugins
work in Datasette Lite
I keep finding dependencies like this that need a Pyodide wheel.
