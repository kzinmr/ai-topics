---
title: "Bound a function, bound its series coefficients"
url: "https://www.johndcook.com/blog/2026/12/13/krzyz/"
fetched_at: 2026-12-14T10:10:48.532818+00:00
source: "johndcook.com"
tags: [blog, raw]
---

# Bound a function, bound its series coefficients

Source: https://www.johndcook.com/blog/2026/12/13/krzyz/

Let
D
= {
z
: |
z
| < 1} be the open unit disk. Suppose a function
f
is holomorphic in
D
and
|
f
(
z
) | ≤ 1
for all
z
∈
D
. Then it is easy to show that for
n
≥ 1, every coefficient
a
n
in the Taylor series for
f
satisfies
|
a
n
| ≤ 1.
Krzyż’s conjecture, proposed in 1968, asserts that if
f
(
z
) ≠ 0 for any
z
∈
D
then the bound can be improved to
|
a
n
| ≤ 2/
e
.
A proof of Krzyż’s conjecture was posted today on
Hexagon
. For each
n
, equality holds if and only if
f
(
z
) = exp( −(1 +
z
n
)/(1 −
z
n
) )
or some rotation of the above, i.e. you can multiply
z
or
f
by some constant with absolute value 1.
See this
related post
on Bieberbach’s conjecture (now de Branges’ theorem).
