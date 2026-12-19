---
title: "Stumbling into an interesting problem"
url: "https://www.johndcook.com/blog/2026/12/18/stumbling-into-an-interesting-problem/"
fetched_at: 2026-12-19T10:00:22.136260+00:00
source: "johndcook.com"
tags: [blog, raw]
---

# Stumbling into an interesting problem

Source: https://www.johndcook.com/blog/2026/12/18/stumbling-into-an-interesting-problem/

Yesterday
I wrote a post about Pell’s equation
x
² −
n
y
² = 1
and wanted to include an example of solving the equation. Naturally my first thought was to choose
n
= 2026.
Why is that a natural choice? There is a longstanding tradition in informal mathematical writing to set a parameter equal to the current year as a way of implying that the choice wasn’t specially chosen. The current year is a sort of
nothing-up-my-sleeve number
.
The first step in solving Pell’s equation is to expand √
n
as a regular continued fraction and find the period
T
(
n
) of the terms in the fraction.
When I calculated the continued fraction for √2026, I found, to my disappointment, that
T
(2026) = 1, too short to make a good example. Of course it’s legitimate for a series to have period 1, but it would be better exposition to use a sequence with a little longer period. Eventually I chose
n
= 41 in the previous post because
T
(41) = 3, which seemed just right.
Before settling on
n
= 41, I tried a few other values. Some value of
n
that I tried—I can’t remember which—was a fairly small integer whose square root had a surprisingly long period as a continued fraction. That led me to suspect the function
T
(
n
) could be interesting. I wondered whether there is an OEIS entry for
T
(
n
), and of course there is:
A003285
.
As explained above, my initial thought was to choose
n
= 2026 because there’s nothing special about 2026. Except there
is
something special about 2026 in this context. It’s a number of the form
k
² + 1, and
T
(
n
) = 1 if and only if
n
has this form.
My first few experiments all happened to have small values of
T
(
n
), but
T
(
n
) is typically around √
n
, though it varies quite a bit. Here’s a plot of
T
(
n
) borrowed from OEIS.
To learn more about
T
(
n
), see the OEIS page, and in particular the article by Marius Beceanu mentioned on that page.
