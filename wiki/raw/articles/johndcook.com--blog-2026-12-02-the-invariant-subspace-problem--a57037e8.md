---
title: "The invariant subspace problem"
url: "https://www.johndcook.com/blog/2026/12/02/the-invariant-subspace-problem/"
fetched_at: 2026-12-03T10:00:45.052316+00:00
source: "johndcook.com"
tags: [blog, raw]
---

# The invariant subspace problem

Source: https://www.johndcook.com/blog/2026/12/02/the-invariant-subspace-problem/

This post will be more technical than most, presuming familiarity with Banach spaces.
Personal background
I was interested in functional analysis when I was an undergrad and intended to specialize in the subject in grad school. I quickly changed my mind.
What I found interesting about functional analysis was how it provided a unified framework for various topics. For example, finite element analysis and other areas of numerical analysis make more sense from the perspective of functional analysis.
However, in grad school I realized that the functional analysis group was more interested in
classifying
function spaces than
applying
them. I could not get interested in the problems they were interested in. I switched to partial differential equations, an area that uses functional analysis heavily.
A new result in functional analysis came out today, and seeing the news took me back to the days mentioned above.
The invariant subspace problem
A bounded linear operator
T
on a complex Banach space
X
always has at least two closed invariant subspaces: {0} and
X
. The invariant subspace problem asks under what assumptions on
X
does every
T
have a closed, non-trivial invariant subspace.
If
X
has finite dimension, every linear operator
T
:
X
→
X
has an eigenvalue, and the corresponding eigenspace is a closed, invariant subspace. However, there are linear operators on infinite dimensional separable Banach spaces that have no non-trivial closed invariant subspaces. Per Enflo published the first result along these lines in the 1980s.
The case of
X
= ℓ² has remained unsolved until possibly today [1]. Anthropic posted a paper entitled
A Counterexample to the Invariant Subspace Problem on ℓ²
. The paper claims to construct a bounded linear operator
T
on a separable Hilbert space
X
such that the only closed subspaces of
X
left invariant by
T
are {0} and the whole space
X
.
Related posts
[1] You’ll see this described as “an infinite dimensional separable Hilbert space.” But up to isomorphism ℓ² is the only such space.
