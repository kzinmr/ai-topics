---
title: "Extended Riemann Hypothesis"
url: "https://www.johndcook.com/blog/2026/11/29/extending-the-riemann-hypothesis/"
fetched_at: 2026-11-30T10:09:44.805390+00:00
source: "johndcook.com"
tags: [blog, raw]
---

# Extended Riemann Hypothesis

Source: https://www.johndcook.com/blog/2026/11/29/extending-the-riemann-hypothesis/

Riemann Hypothesis
The Riemann Hypothesis (RH) says that the zeros of the function [1]
in the critical strip (i.e. 0 < Re(
s
) < 1) all lie on the line Re(
s
) = ½. You’ll hear that all the zeros of ζ(
s
) have real part ½, but that’s not correct. The zeta function also has zeros at every negative even integer. These are the so-called trivial zeros.
Generalized Riemann Hypothesis
The Generalized Riemann Hypothesis (GRH) generalizes RH by changing the numerator of the terms to be χ(
n
) where the functions χ come from a family of functions (Dirichlet characters) that includes the constant function χ(
n
) = 1.
The conclusion remains the same: all zeros in the critical strip lie on the line Re(
s
) = ½. More on GRH
here
.
Extended Riemann Hypothesis
The Extended Riemann Hypothesis (ERH) generalizes RH even further [2], extending the Riemann zeta function ζ(
s
) to a Dedekind zeta function ζ
K
(
s
), where
K
is a “number field,” i.e. a finite-degree extension of the rationals ℚ. The numerators in the definition of ζ(
s
) are generalized in a way that depends on
K
. The ERH conjectures that for all number fields
K
, all the zeros of ζ
K
(
s
) in the critical strip lie on the line Re(
s
) = ½.
When
K
= ℚ the function ζ
K
(
s
) reduces to ζ(
s
), i.e. the Riemann zeta function is the Dedekind zeta function for the rational numbers.
Progress toward ERH
Levent Alpöge said in his
announcement
of a proof of RH
I believe I have, working with Claude, discovered a proof of the Riemann Hypothesis. In fact, the method easily extends much further, resolving the so-called Generalized Riemann Hypothesis, and I expect, with more time, the Extended Riemann Hypothesis too.
Axiom Math has posted a
paper
that uses the techniques from Alpöge’s proof of GRH to make progress toward ERH, partially confirming Alpöge’s prediction that his approach could extend to ERH. The new proof does not extend to all number fields but to “totally real” number fields, extensions of ℚ by a real number that is a root of a polynomial with rational coefficients having all real roots. It also extends to CM fields [3].
***
[1] The sum defines ζ(
s
) only where it converges, i.e., for Re(
s
) > 1. The Riemann zeta function is the analytic continuation of this function to the complex plane, except for a singularity at
s
= 1.
[2] The ERH implies GRH, even though Dirichlet
L
-functions are not Dirichlet zeta functions.
[3] A CM field is a number field
K
that is a totally imaginary quadratic extension of a totally real field
K
+
.
