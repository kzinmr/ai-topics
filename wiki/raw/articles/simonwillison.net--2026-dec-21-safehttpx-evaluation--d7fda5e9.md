---
title: "Fetching and streaming user-provided URLs with safehttpx"
url: "https://simonwillison.net/2026/Dec/21/safehttpx-evaluation/"
fetched_at: 2026-12-23T10:00:32.501434+00:00
source: "simonwillison.net"
tags: [blog, raw]
---

# Fetching and streaming user-provided URLs with safehttpx

Source: https://simonwillison.net/2026/Dec/21/safehttpx-evaluation/

Making user-initiated HTTP requests from inside a web application is a surprisingly gnarly problem.
You need to consider attacks like
Server-side request forgery
, where an attacker uses your server to proxy access to something they could not otherwise access, such as the AWS EC2
http://169.254.169.254/latest/meta-data/
endpoint.
You need protection against maliciously large responses, or tarpit URLs that tie up your client by trickling back content at a deliberately slow speed.
You need to watch out for
DNS rebinding attacks
, where you resolve DNS from an attacker's server which then switches the response to something malicious in between your initial check and your final response.
I went looking for a Python library for this and found
safehttpx
, recently reworked on top of
httpx2
by Gradio. Here's a research report where I had Codex + GPT-6.3 Astra evaluate the library for me.
