---
title: "Goldilocks and Solinas Primes"
url: "https://www.johndcook.com/blog/2026/12/07/goldilocks-solinas/"
fetched_at: 2026-12-08T10:00:22.224604+00:00
source: "johndcook.com"
tags: [blog, raw]
---

# Goldilocks and Solinas Primes

Source: https://www.johndcook.com/blog/2026/12/07/goldilocks-solinas/

The original Goldilocks prime
Mark Hamburg called the prime number
p
= 2
448
− 2
224
− 1
the Goldilocks prime for two reasons. First, the number has the form of the polynomial whose root defines the golden ratio
φ² − φ − 1.
Second, the elliptic curve he designed for encryption,
Ed448
, has a base field of order
p
, which he estimated to be just the right size. In light of recent
rumors
, his estimation may have been prescient.
Goldilocks primes in general
Subsequently prime numbers of the form
2
2
k
− 2
k
− 1
became known as
Goldilocks primes
, with Hamburg’s original Goldilocks prime corresponding to
k
= 224. See OEIS sequence
A098845
.
Arithmetic operations mod
p
can be carried out more efficiently when
p
is a Goldilocks prime. That was the motivation for its form.
Incidentally, Hamburg’s Goldilocks prime is part of a pair of consecutive Goldilocks numbers that are prime, i.e.
k
= 224 and 225 both yield primes. The only other known pair corresponds to
k
= 4 and 5.
Solinas primes
Goldilocks primes are a special case of
Solinas primes
, primes of the form
f
(2
m
) where
f
is a low-degree polynomial with small coefficients. These primes also allow tricks to speed up modular arithmetic. Note that
Mersenne prime
s are also a special case of Solinas primes.
What counts as a “low-degree” polynomial? And what counts as a small coefficient? The definitions have more to do with practical computing than pure mathematics. In practice, low-degree means low enough that the efficiency of arithmetic over the corresponding prime is acceptable. Sometimes the defining polynomial isn’t particularly low-degree but is sparse. For example, the base field for P-384 has
2
384
− 2
128
− 2
96
+ 2
32
− 1
elements, which is considered a Solinas prime even though it’s a 12th degree polynomial evaluated at 2
32
.
The coefficients of a polynomial defining a Solinas prime are typically in {−1, 0, 1} because these lead to the most efficient implementations.
Solinas primes are named after Jerome Solinas, one of the designers of the NIST elliptic curves, including the curve
P-384
, which the NSA is urging people to use. All the NIST prime field curves have a base field whose number of elements is a Solinas prime.
Related posts
