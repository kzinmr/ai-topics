---
title: "Discrete logarithm for fields with odd characteristic"
url: "https://www.johndcook.com/blog/2026/12/15/discrete-log-odd-characteristic/"
fetched_at: 2026-12-16T10:00:55.462569+00:00
source: "johndcook.com"
tags: [blog, raw]
---

# Discrete logarithm for fields with odd characteristic

Source: https://www.johndcook.com/blog/2026/12/15/discrete-log-odd-characteristic/

Yesterday a
paper
came out with a new algorithm for solving the discrete logarithm problem over fields with 2
n
elements. Today a paper came out with a new algorithm for fields with
p
n
elements where
p
is prime. Said another way, yesterday’s paper concerned finite fields of characteristic 2 and today’s paper concerns finite fields of odd characteristic.
The new algorithm has run time
(
pn
)
O
(1)
i.e., the algorithm is polynomial in
pn
. According to the abstract, “The result is asymptotic: the construction has large constants and incurs substantial overhead, and no practical speedup is claimed.”
Note that this result is only interesting for the case of small
p
and big
n
, because the algorithm is polynomial in
p
, not log
p
.
Cryptography uses big
p
and
n
= 1. In that case the discrete logarithm can be solved in
o
(∛
p
) time.
Related posts
