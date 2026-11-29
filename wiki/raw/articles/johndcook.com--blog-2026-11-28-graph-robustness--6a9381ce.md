---
title: "Measures of graph robustness"
url: "https://www.johndcook.com/blog/2026/11/28/graph-robustness/"
fetched_at: 2026-11-29T10:00:17.206896+00:00
source: "johndcook.com"
tags: [blog, raw]
---

# Measures of graph robustness

Source: https://www.johndcook.com/blog/2026/11/28/graph-robustness/

There are multiple ways to quantify how badly a network fragments after a targeted attack on its nodes. They’re all defined using a small set of concepts.
Basic definitions
Given a graph
G
, let
S
denote a subset of the nodes of
G
.
G
−
S
denotes the new graph formed by removing the nodes in
S
and all edges running to a node in
S
.
c
(
G
−
S
) is the number of components in
G
−
S
.
m
(
G
−
S
) is the number of nodes in the largest component of
G
−
S
.
The set
S
is called a cutset if
c
(
G
−
S
) > 1.
Measures of robustness
For each of these measures, larger values imply more robustness.
Integrity
The integrity of a graph
G
is the minimum of
|
S
| +
m
(
G
−
S
)
over all subsets
S
of the nodes of
G
. You could interpret |
S
| as the cost of an attack and
m
(
G
−
S
) as the damage done by the attack.
Tenacity
The tenacity of a graph is the minimum of
( |
S
| +
m
(
G
−
S
) ) /
c
(
G
−
S
)
over all cutsets
S
[1]. Tenacity measures damage two ways: the size of the largest rremaining component and the number of components created.
Toughness
The toughness of a graph is the minimum of
|
S
| /
c
(
G
−
S
)
over all cutsets
S
. This is the cost of an attack relative to the number of components it creates.
Measures of fragility
These are also measures of robustness, except they run backward: smaller values are more robust. So you could say they measure fragility rather than robustness.
Scattering number
Scattering is the maximum of
c
(
G
−
S
) − |
S
|
over all cutsets
S
. It is similar to toughness in that it compares the cost of an attack to the number of components it creates. It takes a difference rather than a ratio, and it runs in the opposite direction.
Rupture degree
Rupture degree measures damage the same way scattering does, except it also accounts for the size of the largest remaining component. Rupture degree is the maximum of
c
(
G
−
S
) − |
S
| −
m
(
G
−
S
)
over all cutsets
S.
Computation
All the measures above are hard to compute exactly for large graphs. However, any guess at an optimal set
S
gives a one-sided bound. It’s harder to estimate how close to optimal a choice of
S
is.
Related posts
[1] A complete graph has no cutsets, and so measures below that range over cutsets are assigned conventional values for complete graphs. For example, the toughness of a complete graph is defined to be ∞.
