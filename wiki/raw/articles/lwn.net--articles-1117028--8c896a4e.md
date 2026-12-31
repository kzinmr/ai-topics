---
title: "Three stable kernels for Wednesday"
url: "https://lwn.net/Articles/1117028/"
fetched_at: 2026-12-31T10:01:11.162491+00:00
source: "LWN.net"
tags: [blog, raw]
---

# Three stable kernels for Wednesday

Source: https://lwn.net/Articles/1117028/

Three stable kernels for Wednesday
[Posted December 30, 2026 by jzb]
Greg Kroah-Hartman has announced the release of the
6.12.124
,
6.6.167
, and
6.1.197
stable kernels. He has also
explained
why there was no -rc announcement ahead of their release:
I was trying to take it a bit easy over the holiday break, but the
constant "why isn't this CVE fix in this older LTS kernel release yet"
emails finally wore me down.  These releases all contain a few handfuls
of known kernel bugfixes that have all been in newer kernel releases
(i.e. 6.18.y and newer) and so users of those kernels have benefited
from those fixes.  But for those odd users who still rely on the older
LTS releases for some reason, here's some releases for these issues that
you are now free to upgrade to in order to feel better (you can just
ignore the other few hundred unfixed CVEs in those trees for some reason
just fine allowing yourself to stick to these old kernel trees, so hey,
whatever makes you sleep better...)
Anyway, that's why these are out, and yes, anyone still using these LTS
kernels should update in order to get these fixes.  Normal -rc stable
release cycles will resume next week when we start to dig out under the
huge onslaught of the -rc1 merge window (I count over 2500 cc: stable
patches so far in that release, with I'm sure more to come...)
