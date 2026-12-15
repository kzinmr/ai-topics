---
title: "Binary field discrete logarithm algorithm"
url: "https://www.johndcook.com/blog/2026/12/14/binary-field-discrete-log/"
fetched_at: 2026-12-15T10:01:11.340616+00:00
source: "johndcook.com"
tags: [blog, raw]
---

# Binary field discrete logarithm algorithm

Source: https://www.johndcook.com/blog/2026/12/14/binary-field-discrete-log/

There’s a new algorithm for solving the discrete logarithm problem, but in a context that is no threat to cryptography. The paper is available
here
.
The algorithm solves the discrete logarithm in the multiplicative group of a field with 2
n
elements, in soft polynomial time. (More on that shortly.) The discrete logarithm problem has long been easier to solve over such a field than over a large cyclic group, which is why contemporary cryptography is not based on this problem.
The runtime for the algorithm is
O
~
(
n
14
) and the space requirements are
O
~
(
n
9
). The tilde means that unspecified logarithmic terms have been suppresses, i.e.
O
~
(
g
(
n
)) =
O
(
g
(
n
) (log(
g
(
n
))
k
)
for some fixed value of
k
. So
O
~
(
n
14
) and
O
~
(
n
9
) are called “soft polynomial” rather than polynomial because powers of log(
n
) are not explicitly stated.
