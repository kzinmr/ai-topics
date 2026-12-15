---
title: "Asymptotic of Asymptotic Coefficients"
url: "https://www.johndcook.com/blog/2026/12/14/log-gamma-coefficients/"
fetched_at: 2026-12-15T10:01:11.399406+00:00
source: "johndcook.com"
tags: [blog, raw]
---

# Asymptotic of Asymptotic Coefficients

Source: https://www.johndcook.com/blog/2026/12/14/log-gamma-coefficients/

This morning I was fixing a typo in an equation from a
post
from this summer.
I was curious about the denominators of the coefficients: 12, 360, 1260, 1680, …. You can write down a formula for these numbers in terms of
Bernoulli numbers
and powers of 2, but I wondered whether there was a simpler expression, at least approximately for large
n
.
Obviously the coefficient of
z
−
n
is the reciprocal of an integer. Except it’s not! The coefficient of
z
−9
is 1/1188 but the coefficient of
z
−11
is −691/360360. The coefficient of
z
−13
is 1/156, but that’s the last coefficient that’s the reciprocal of an integer.
The coefficients of
z
−
n
are zero for even values of
n
and alternate sign for even values of
n
. The asymptotic value of the absolute value of the odd coefficients is
2(
n
− 1)! / (2π)
n
+ 1
,
which doesn’t involve Bernoulli numbers, but it’s not as simple as I expected.
