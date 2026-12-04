---
title: "Regular primes"
url: "https://www.johndcook.com/blog/2026/12/03/regular-primes/"
fetched_at: 2026-12-04T10:00:17.343559+00:00
source: "johndcook.com"
tags: [blog, raw]
---

# Regular primes

Source: https://www.johndcook.com/blog/2026/12/03/regular-primes/

Bernoulli numbers often pop up in unexpected places. This post will discuss a connection between Bernoulli numbers and Fermat’s last theorem.
Bernoulli numbers
When you take a calculus class and get to Taylor series, you’ll no doubt see the series for sine and cosine. Maybe the instructor presents the series for sine and you’re asked to find the series for cosine as a homework problem. In any case, the terms of the series have a nice simple description.
Then you see the series for tangent. Maybe you’re asked to find the first three terms as an exercise. But what is the general term? There doesn’t seem to be an answer.
Why don’t the terms in the series for tangent have a compact description? They do, if you introduce Bernoulli numbers. And what are Bernoulli numbers? Why, they’re the things that make the series for tangent have a nice form. :)
This makes Bernoulli numbers seem arbitrary, but they’re not. Bernoulli numbers come up in a wide variety of power series, integrals, combinatorial problems, and elsewhere. Which brings us to Fermat’s last theorem.
Fermat’s last theorem
Fermat conjectured around 1637 that the equation
a
n
+
b
n
=
c
n
has no solution for integers
a
,
b
,
c
and
n
with
abc
≠ 0 and
n
> 2. Andrew Wiles proved Fermat’s conjecture in 1994.
Mathematicians made incremental progress toward proving the conjecture in the three centuries between Fermat and Wiles. In 1850 Ernst Kummer proved Fermat’s last theorem for most values of
n
, sorta. He proved FLT for
regular primes
—we’ll get to what a regular prime is shortly—and Siegel’s conjecture is that about 60% of primes are regular. Specifically, Siegel conjectured that the natural density of regular primes is 1/√
e
≈ 0.6065. If FLT holds for a prime
p
then it holds for all multiples of
p
, and so Siegel’s conjecture would imply the natural density of multiples of regular primes is 1. However, Siegel’s conjecture has not been proven, and in fact it hasn’t been proven that there are infinitely many regular primes.
OK, so what are regular primes? There is an abstract definition [1], but a more tangible definition is that an odd prime
p
is regular if it does not divide the numerator any of the non-zero Bernoulli numbers up to
B
p
− 3
.
The first prime that is not regular is 37, and so Kummer proved FLT for 2 <
n
< 37 and for many values of
n
> 37.
Related posts
[1] An odd prime number
p
is defined to be regular if it does not divide the class number of the
p
th cyclotomic field ℚ(ζ
p
), where ζ
p
is a primitive
p
th root of unity.
