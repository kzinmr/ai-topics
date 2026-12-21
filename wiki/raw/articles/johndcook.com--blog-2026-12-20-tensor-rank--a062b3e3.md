---
title: "Tensor rank"
url: "https://www.johndcook.com/blog/2026/12/20/tensor-rank/"
fetched_at: 2026-12-21T10:04:09.488520+00:00
source: "johndcook.com"
tags: [blog, raw]
---

# Tensor rank

Source: https://www.johndcook.com/blog/2026/12/20/tensor-rank/

Gaussian elimination makes it easy to calculate the rank of a matrix. There is no analog of Gaussian elimination for tensors, and tensor rank is very hard to calculate.
Any tensor can be decomposed into a sum of rank-1 tensors. The minimum number of rank-1 tensors needed is the rank of the tensor. You can prove an upper bound on the rank of a tensor by demonstrating a decomposition, but it is difficult to prove that the decomposition is minimal.
This post will focus on
n
×
n
×
n
tensors. You could think of such a tensor
T
as a cube of numbers with elements
t
ijk
where 1 ≤
i
,
j
,
k
≤
n
.
A rank-1 tensor is the tensor product of three non-zero vectors. So if
a
,
b
, and
c
are vectors of length
n
, a rank-1 tensor would have the form
a
⊗
b
⊗
c
and the
ijk
entry of
a
⊗
b
⊗
c
is
a
i
b
j
c
k
.
You can get an idea of the typical rank of a tensor with a simple argument. A tensor contains
n
³ numbers, and a rank-1 tensor contains 3
n
numbers, so you might estimate the typical rank of a tensor to be
⌈
n
³ / 3
n
⌉.
But that’s not quite right. Although a rank-1 tensor is specified by 3
n
numbers, it has 3
n
− 2 degrees of freedom because for scalars α and β,
(α
a
) ⊗ (β
b
) ⊗
c
=
a
⊗
b
⊗ (αβ
c
).
In other words, two of the three vectors are only specified up to a constant multiple.
The corrected estimate
⌈
n
³ / (3
n
− 2) ⌉
turns out to be very useful. It gives a
lower bound
on the maximum rank of a tensor, because you cannot determine
n
³ degrees of freedom using fewer than
n
³ / (3
n
− 2) objects that have 3
n
− 2 degrees of freedom.
Now things get more subtle. We haven’t said what kinds of numbers fill our cube of numbers. The argument above holds for numbers coming from an infinite field; I’m not sure it holds for numbers coming from a finite field.
If the numbers are coming from an algebraically closed field, like the complex numbers, then Lickteig’s formula says that
⌈
n
³ / (3
n
− 2) ⌉
is not just a lower bound on the maximum rank of a tensor [1]. It’s also the
typical
rank of a tensor, meaning that a random tensor has this rank with probability 1. But this doesn’t hold if our tensor elements are real numbers. Like I said, things get subtle.
Even though almost all complex tensors have the rank given in Lickteig’s formula, it can be difficult or impossible to show that any particular tensor has that rank. This is a “
finding hay in a haystack
” problem as described in the previous post.
Yesterday a paper was
posted
on Hexagon claiming to prove that a 4 × 4 × 4 tensor over an algebraically closed field of characteristic 0 has maximum rank 8, one more than the typical rank of ⌈64/10⌉ = 7. That this is a new result shows how hard it has been to make incremental progress toward the general problem of determining the rank of a tensor.
[1] Except for
n
= 3. Then the typical rank is 5, not ⌈27/7⌉ = 4.
