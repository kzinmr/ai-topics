---
title: "Connecting statistics and complex analysis"
url: "https://www.johndcook.com/blog/2026/12/19/r-variance/"
fetched_at: 2026-12-20T10:00:49.908162+00:00
source: "johndcook.com"
tags: [blog, raw]
---

# Connecting statistics and complex analysis

Source: https://www.johndcook.com/blog/2026/12/19/r-variance/

Teng Zhang just posted a paper [1] on Hexagon that connects basic statistics and new results in complex analysis.
The paper begins by defining the
r
-variance of a polynomial
p
of degree
n
≥ 2 by
for 0 <
r
< ∞, and by
for
r
= ∞. Here the
z
i
are the zeros of
p
, listed with multiplicity.
Real case
Suppose the
z
i
are real numbers and the infimum above is taken over ℝ. Then σ
r
is the minimum
r
-norm distance from a vector
(
z
1
,
z
2
, …,
z
n
)
to a constant vector
(
c
,
c
, …,
c
).
The value of
c
that defines the 2-variance is the
mean
of the data
z
1
,
z
2
, …,
z
n
. The 2-variance is proportional to the
standard deviation
.
When
r
= 1, the minimizer
c
is the
median
of the data [2]. The 1-variance is the
mean absolute deviation about the median
.
When
r
= ∞, the minimizer
c
is the
midrange
of the data, the average of the largest and smallest value. The ∞-variance is half the
range
of the data.
Complex case
When the data are complex and the infimum is taken over ℂ, the
c
minimizing the 2-variance is still the
mean
of the
z
‘s.
The
c
minimizing the 1-variance is the
geometric median
of the
z
‘s.
The
c
minimizing the ∞-variance is the
center
of the smallest disk containing all the
z
‘s.
Borcea’s conjecture, now Zhang’s theorem
Zhang’s paper proves Borcea’s
r
-variance conjecture:
Let
p
be a complex polynomial of degree
n
≥ 2 and let 1 ≤
r
≤ ∞. Then for every zero
a
of
p
, there exists a critical point ζ of
p
such that |
a
− ζ| ≤ σ
r
(
p
).
Zhang proves the case
r
= 1, and the rest follow since σ
r
(
p
) is a non-decreasing function of
r
. (See
this post
.)
[1] Teng Zhang. Borcea’s variance conjecture for complex polynomials.
https://hexagonmath.org/2612.04066v1
[2] More precisely, the median of the data is
a
minimizer of the 1-norm; the minimizer might not be unique.
