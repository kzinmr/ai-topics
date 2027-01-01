---
title: "unkernel"
url: "https://simonwillison.net/2026/Dec/31/unkernel/"
fetched_at: 2027-01-01T10:00:35.913743+00:00
source: "simonwillison.net"
tags: [blog, raw]
---

# unkernel

Source: https://simonwillison.net/2026/Dec/31/unkernel/

31st December 2026 - Link Blog
unkernel
. unkernel describes itself as "a real Linux kernel, compiled to WebAssembly". It's a new project from
Pooya Parsa
, who has serious open source credentials as maintainer/creator of
Nitro
,
H3
, and
UnJS
.
I've previously experimented with
v86
for running Linux in WebAssembly, but that project emulates an entire computer where unkernel offers a smaller and faster mechanism where syscalls are handled directly by the kernel running as native WASM.
The project launched
in November
but is already attracting a flurry of activity.
It works great in a browser, but I'm also excited about its potential application as a robust sandbox for server-side code.
unkernel-rs
offers a Rust and Python package for running Linux 7.x micro-VMs, using
Wasmtime
as the WebAssembly engine.
Here's a
uv
one-liner to try that out:
uv run --with unkernel-rs python -c '
import unkernel_rs
print(unkernel_rs.Vm().shell("uname -a").stdout_text)'
I get this output:
Linux unkernel 7.3.4+ #603f80190af8 SMP Mon Nov 30 11:42:45 UTC 2026 aarch64 Linux
I came across unkernel while digging into
computerplease
by Steve Faulkner, which uses unkernel to run extremely cheap full Linux machines inside Cloudflare's Durable Objects.
