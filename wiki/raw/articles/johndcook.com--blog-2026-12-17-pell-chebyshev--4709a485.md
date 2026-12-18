---
title: "Pell’s equation and Chebyshev’s polynomials"
url: "https://www.johndcook.com/blog/2026/12/17/pell-chebyshev/"
fetched_at: 2026-12-18T10:00:44.532792+00:00
source: "johndcook.com"
tags: [blog, raw]
---

# Pell’s equation and Chebyshev’s polynomials

Source: https://www.johndcook.com/blog/2026/12/17/pell-chebyshev/

Pell’s equation is
x
² −
n
y
² = 1
where
n
is a positive, non-square integer and
x
and
y
are integers.
The name “Pell’s equation” is standard, but the equation has a long history, including contributions by Fermat (1607–1665), Brahmagupta (c. 598–c. 668), Diophantus (fl. 250), and Greek mathematicians around 400 BC.
You can find solutions to Pell’s equation in two steps. First you find a fundamental solution (
x
1
,
y
1
) using continued fractions. Then you can bootstrap the fundamental solution to find the rest of the solutions. The latter is connected to Chebyshev polynomials.
Fundamental solution
To find the fundamental (i.e. smallest positive) solution of Pell’s equation, write √
n
as a regular[1] continued fraction. The coefficients in the continued fraction will have some period
r
.
Let
h
i
/
k
i
be the
i
th convergent of the continued fraction, starting from
i
= 0. Then the fundamental solution is
(
h
j
,
k
j
)
where
j
=
r
− 1 if
r
is even and
j
= 2
r
− 1 if
r
is odd.
For example, let’s look at
x
² − 41
y
² = 1.
The regular continued fraction for √41 has period 3:
The fundamental solution is therefore the numerator and denominator of the 5th convergent. The convergents, starting from the 0th, are
6/1, 13/2, 32/5, 397/62, 826/129, 2049/320, …
The fifth convergent is 2049/320 and so the fundamental solution is (2049, 320).
Additional solutions
Once you have the fundamental solution, you can find the rest of the positive solutions recursively.
x
k
+1
=
x
1
x
k
+
n
y
1
y
k
y
k
+1
=
x
1
y
k
+
y
1
x
k
So in the example above,
x
2
= 2049 × 2049 + 41 × 320 × 320 = 8396801
y
2
= 2049 × 320 + 320 × 2049 = 1311360
and
x
3
= 2049 × 8396801 + 41 × 320 × 1311360 = 34410088449
y
3
= 2049 × 1311360 + 320 × 8396801 = 5373952960
Chebyshev polynomials
There’s an interesting connection between the solutions of Pell’s equation and Chebyshev polynomials found in [2].
x
k
=
T
k
(
x
1
)
y
k
=
y
1
U
k
− 1
(
x
1
)
where
T
k
and
U
k
are the
k
th Chebyshev polynomials of the
first
and
second
kind respectively. We can verify that these equations give the same solutions as the recurrence above with the following Python code.
>>> T2 = lambda x: 2*x**2 - 1
>>> T3 = lambda x: 4*x**3 - 3*x
>>> U1 = lambda x: 2*x
>>> U2 = lambda x: 4*x**2 - 1
>>> x1, y1 = 2049, 320
>>> T2(x1), y1*U1(x1)
(8396801, 1311360)
>>> T3(x1), y1*U2(x1)
(34410088449, 5373952960)
Related posts
[1] In a regular continued fraction, all the numerators equal 1 and the denominators are positive integers, except that the first term may be any integer. A generalized continued fraction allows other numbers in the numerators.
[2] Alan Wayne. Fermat’s Equation and Tshebysheff’s Polynomials. The American Mathematical Monthly, Vol. 56, No. 9 (Nov., 1949), p. 626
