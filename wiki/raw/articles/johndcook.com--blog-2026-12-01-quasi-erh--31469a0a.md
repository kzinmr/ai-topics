---
title: "Chipping away at the Extended Riemann Hypothesis"
url: "https://www.johndcook.com/blog/2026/12/01/quasi-erh/"
fetched_at: 2026-12-02T10:00:17.107246+00:00
source: "johndcook.com"
tags: [blog, raw]
---

# Chipping away at the Extended Riemann Hypothesis

Source: https://www.johndcook.com/blog/2026/12/01/quasi-erh/

The Riemann Hypothesis (RH) is the first rung on a ladder of more general conjectures. The next rung is the
Generalized Riemann Hypothesis
(GRH). Both were proved at the same time, and now attention is focused on the third rung, the Extended Riemann Hypothesis (ERH).
The ERH says that for any number field
K
, i.e. any finite-degree extension of ℚ, all the zeros of the corresponding zeta function ζ
K
(
s
) in the critical strip 0 < Re(
s
) < 1 lie on the line Re(
s
) = ½. The Riemann zeta function ζ(
s
) is the zeta function associated with the rational numbers.F
There are at least a couple approaches to making progress toward ERH. The
previous post
looked at proving the ERH for
some
number fields. This post will look at another approach: showing that ζ
K
(
s
) has no zeros to the right of a line inside the critical strip.
For all number fields
K
, the function ζ
K
(
s
) is never zero for Re(
s
) ≥ 1. It also has “trivial” zeros, i.e. ζ
K
(
s
) = 0 for some values of
s
with Re(
s
) ≤ 0. The requirement that all zeros of ζ
K
in the critical strip lie on the line Re(
s
) = ½ is equivalent to saying ζ
K
(
s
) ≠ 0 if Re(
s
) > ½ [1].
Shortly before there was a proof of the Riemann Hypothesis, there was a proof of the quasi-Riemann Hypothesis, saying that ζ(
s
) ≠ 0 for Re(
s
) > 1 − ε for some positive ε. The first proof was for ε = ⅛. The RH is equivalent to the quasi-RH for ε = ½.
The ERH analog of the quasi-Riemann Hypothesis was proved on October 12 for ε = 1/32 [2]. A paper [3] first posted October 20 claims to prove quasi-ERH for ε = 0.12511…. The paper applies to a more general class of functions [4] that includes ζ
K
. So not only does the paper make progress toward ERH, it also makes progress toward the next rung in the ladder, generalizing the RH to wider and wider classes of functions.
***
[1] You can show that within the critical strip, if ζ
K
has no zeros to the right of the center line, it has no zeros to the left of the central line either.
[2]
A quasi-Riemann hypothesis for Dedekind zeta functions
[3]
Zero-free half-planes for Hecke L-functions over number fields and Quasi-Riemann Hypothesis
[4] Finite-order Hecke
L
-functions
