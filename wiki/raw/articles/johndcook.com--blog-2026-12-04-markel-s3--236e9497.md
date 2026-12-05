---
title: "Conjugacy class sizes"
url: "https://www.johndcook.com/blog/2026/12/04/markel-s3/"
fetched_at: 2026-12-05T10:01:05.193130+00:00
source: "johndcook.com"
tags: [blog, raw]
---

# Conjugacy class sizes

Source: https://www.johndcook.com/blog/2026/12/04/markel-s3/

Two elements
a
and
b
in a group
G
are conjugate if there exists some element
g
in
G
such that
a
=
g
−1
bg
.
A set of elements all conjugate to each other forms a conjugacy class.
Abelian groups
Each element of an Abelian group is in a conjugacy class of its own:
g
−1
bg
=
g
−1
gb
=
b
.
Things are more interesting in a non-Abelian group because the calculation above is not necessarily possible. It
might
be possible, because
b
and
g
might commute, but not all elements commute with each other.
Quaternion group
Q
Let
Q
be the quaternion group, the set
{±1, ±
i
, ±
j
, ±
k
}
with the usual rules for quaternion multiplication:
i
² =
j
² =
k
² =
ijk
= −1.
Then
Q
has five conjugacy classes:
{1},  {−1},  {±
i
},  {±
j
},  {±
k
}.
Two conjugacy classes have 1 element and three conjugacy classes have 2 elements.
Symmetric group
S
3
Let
S
3
be the group of all permutations of {1, 2, 3}. Then there are three conjugacy classes:
{
e
},  {(1 2), (1 3), (2 3)},  {(1 2 3), (1 3 2)}.
The first conjugacy class consists of just the identity, the do-nothing permutation. The second conjugacy class consists of transpositions and the third consists of rotations.
Notice that all conjugacy classes have distinct sizes.
New theorem
The trivial group {
e
} and the symmetric group
S
3
are the only two finite groups with the property that each of the conjugacy classes are a different size.
Marco Damele posted a proof of this theorem
yesterday
, formerly known as Markel’s
S
3
conjecture.
