---
title: "New discrete logarithm algorithm for elliptic curves"
url: "https://www.johndcook.com/blog/2026/12/15/elliptic-curve-discrete-log-algorithm/"
fetched_at: 2026-12-16T10:00:55.453586+00:00
source: "johndcook.com"
tags: [blog, raw]
---

# New discrete logarithm algorithm for elliptic curves

Source: https://www.johndcook.com/blog/2026/12/15/elliptic-curve-discrete-log-algorithm/

Tis the season for discrete logarithm algorithms. Yesterday there was an announcement of a new algorithm for finite fields of characteristic 2, and this morning there was an announcement for finite fields of odd characteristic.
Now there’s a
new algorithm
for discrete algorithms over elliptic curves. Unlike the two algorithms mentioned above, this one may be relevant to cryptography for two reasons. First, it applies to the more common problem (in cryptography) of working over an elliptic curve rather than a finite field. Second, it could be more efficient than existing algorithms.
The new algorithm would be less efficient than previous algorithms for elliptic curves over fields with around 2
128
elements, such as the curves commonly in use today. The crossover point where the new algorithm is on par with previous algorithm is elliptic curves over fields with around 2
384
elements, like the curve P-384 that the NSA recommends everyone move to. For elliptic curves over larger fields, the new algorithm would be more efficient.
All else being equal, encryption using elliptic curves over larger fields is more secure, so the fact that P-384 stands near the crossover point is not a reason to avoid using it. If you’re skeptical of the NSA’s recommendation, you may want to use the curve
Ed448
.
