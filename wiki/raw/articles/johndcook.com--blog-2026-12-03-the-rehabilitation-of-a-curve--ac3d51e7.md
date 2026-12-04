---
title: "The rehabilitation of curve P-384"
url: "https://www.johndcook.com/blog/2026/12/03/the-rehabilitation-of-a-curve/"
fetched_at: 2026-12-04T10:00:17.354633+00:00
source: "johndcook.com"
tags: [blog, raw]
---

# The rehabilitation of curve P-384

Source: https://www.johndcook.com/blog/2026/12/03/the-rehabilitation-of-a-curve/

In the NSA’s recent announcement urging everyone to adopt post-quantum encryption ASAP, there’s one little line I’d like to expand on:
Use Curve P-384 for all classification levels.
There’s an interesting story behind this technical detail.
The term P-384 means nothing to most people. Maybe the name reminds them of PT-109, a patrol boat commanded by future president John F. Kennedy during WWII. (PT-109 subsequently became the title of a book, a movie, a song, and a video game.)
Curve
P-384
is an
elliptic curve
designed by NIST for use in cryptography. Keys using this curve have 384 bits. Elliptic curve cryptography commonly uses 256-bit keys, and the NSA is urging everyone to use curves with longer keys.
But why this curve in particular? That’s the interesting part.
NIST standardized several elliptic curves for cryptography that were designed by the NSA. After the Snowden revelations, researchers became suspicious that the curves may have been designed with a backdoor. (Not without reason: see the story of
Dual_EC_DRBG
.) When asked how the curves were seeded, Jerry Solinas, the man who specified the seeds, said he could not remember exactly how he chose them.
So is the NSA now recommending everyone use an elliptic curve containing a backdoor? Apparently not. A few weeks ago, researchers from
Anthropic
reverse engineered the process used to seed the NIST curves.
AI gives and AI takes away. There’s a push to accelerate the move to quantum-resistant cryptography due to fears that AI might find algorithms to weaken elliptic curve cryptography. But AI also exonerated the elliptic curve the NSA is recommending everyone use until elliptic curves are replaced by other methods [1].
Related posts
[1] The NSA was recommending the move to P-384 before the rise of AI. See, for example,
this post
. The agency now feels the move is more urgent, not because of imminent quantum computing but because AI might find ways to attack elliptic curve cryptography using existing computers.
