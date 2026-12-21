---
title: "The 7.4 kernel has been released"
url: "https://lwn.net/Articles/1115143/"
fetched_at: 2026-12-21T10:04:10.223747+00:00
source: "LWN.net"
tags: [blog, raw]
---

# The 7.4 kernel has been released

Source: https://lwn.net/Articles/1115143/

The 7.4 kernel has been released
[Posted December 20, 2026 by corbet]
Linus has
released the 7.4 kernel
.
"
Ok, a pretty big final week to cap off a big release
".  This
release was a record breaker on many fronts; it brought in nearly 24,000
non-merge changesets from nearly 3,500 contributors, over 1,000 of whom
were first-time contributors.
Significant changes in this release include:
a couple of new
close_range()
options
,
support for
lazy preemption
and
proxy execution
in sched-ext
schedulers,
the
steal-time-based governor
for
virtual-machine scheduling,
improved loop verification
for BPF
programs,
the
TCP
ROCCET
congestion-control algorithm,
and a vast number of fixes.  See the LWN merge-window summaries 
(
part 1
,
part 2
) and
the KernelNewbies 7.4 page
for details.
