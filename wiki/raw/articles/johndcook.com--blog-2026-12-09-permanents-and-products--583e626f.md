---
title: "Oppenheim's inequality and Chollet's inequality"
url: "https://www.johndcook.com/blog/2026/12/09/permanents-and-products/"
fetched_at: 2026-12-10T10:00:24.350755+00:00
source: "johndcook.com"
tags: [blog, raw]
---

# Oppenheim's inequality and Chollet's inequality

Source: https://www.johndcook.com/blog/2026/12/09/permanents-and-products/

The
previous post
explored the similarity between determinants and permanents. It also included a couple very recent results related to permanents. This post will discuss another.
Oppenheim’s inequality [1] says that for two Hermitian, positive-semidefinite matrices
A
and
B
,
det(
A
○
B
) ≥ det(
A
) det(
B
).
Here the ○ operator is the
Hadamard product
, i.e. multiply the two matrices component-wise rather than by ordinary matrix multiplication.
Chollet’s permanent conjecture says that under the same hypotheses,
per(
A
○
B
) ≤ per(
A
) per(
B
).
In other words, the inequalities run in opposite directions for determinants and permanents.
The previous post said that permanents are more difficult computationally. They’re also more difficult to work with theoretically. Oppenheim proved his inequality for determinants in 1930, but Chollet’s conjecture for permanents was just proved
five days ago
.
[1] Oppenheim’s inequality is sometimes called Hadamard’s inequality because it involves a Hadamard product. Chollet’s conjecture also involves a Hadamard product, but it wasn’t formulated until 1982.
