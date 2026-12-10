---
title: "Determinant, Permanent, Immanant"
url: "https://www.johndcook.com/blog/2026/12/09/determinant-permanent-immanant/"
fetched_at: 2026-12-10T10:00:24.374503+00:00
source: "johndcook.com"
tags: [blog, raw]
---

# Determinant, Permanent, Immanant

Source: https://www.johndcook.com/blog/2026/12/09/determinant-permanent-immanant/

Take an
n
×
n
matrix
M
and let
P
be the collection of all products formed by choosing one element from each row and column.
Another way to describe
P
is to choose a permutation σ of the numbers 1, 2, 3, …,
n
, and form the product of the elements in row
i
and column σ(
i
) as
i
varies from 1 to
n
. Now do this for all
n
! permutations σ.
Definitions
If you multiply each element of
P
by the sign of the corresponding permutation σ and form the sum, the result is the determinant of
M
.
If you simply sum the elements of
P
without multiplying by anything, the result is the permanent of
M
.
Computation
Determinant and permanent are closely related, and both are special cases of a more general function of
M
called the immanant. More on that below. But even though the determinant and permanent are defined similarly, the former can be computed far more efficiently.
If we were to compute the determinant or permanent from the definition, this would require computing
n
! terms. The determinant can be computed in
O
(
n
³) time using Gaussian elimination with partial pivoting. The permanent can be computed in less than
O
(
n
!) time, but it still takes essentially
O
(2
n
) time.
Recent results
Just how long it takes to compute the permanent is subtle and an area of active research. Until recently, the fastest known algorithm actually took
O
*(2
n
) time, where the star means that polynomial factors have been suppressed, i.e., the time is actually
O
( 2
n
f
(
n
) )
for some polynomial
f
. A few weeks ago Radu Curticapean [1] was able to improve the time to
O
( 1.9999999999999999999999999999999999999999
n
f
(
n
) ).
Like many other recent results, this was an AI-assisted galactic result. Here “galactic” means a result of no practical importance because it would only make a difference to an impossibly large problem. Galactic results are theoretically interesting even if they’re not practically interesting because they expose a fracture, however small, in our previous understanding.
Three weeks later Anthropic [2] and OpenAI [3] both posted claimed proofs of VP ≠ VNP, the algebraic circuit analog of the P vs NP problem. If their results are correct, the problem of calculating the permanent of a matrix is in VNP but not in VP.
Immanants
The difference between the definitions of determinant and permanent is the weight given to each product in
P
defined at the top of this article. The weights are given by a function χ(σ) of the permutation σ. Determinant uses the function that maps σ to its sign, and permanent uses the constant function χ(σ) = 1. The immanant of a matrix
M
generalizes determinant and permanent by expanding χ(σ) to be any “irreducible character of the symmetric”, a term defined in representation theory.
References
[1] Radu Curticapean, Get Permanent Results Faster by Counting Stars. arXiv:2611.03636 [cs.DS], 2 November 2026.
[2] Anthropic. VP ≠ VNP over every field. November 23, 2026. Posted on
GitHub
.
[3] OpenAI. VP and VNP are different. November 23, 2026. Posted on
GitHub
.
