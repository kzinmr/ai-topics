---
title: "Before coming up with a solution to a problem, make sure it's the right problem: Point clustering"
url: "https://devblogs.microsoft.com/oldnewthing/20261221-00/?p=112968/"
fetched_at: 2026-12-22T10:01:08.060928+00:00
source: "devblogs.microsoft.com/oldnewthing"
tags: [blog, raw]
---

# Before coming up with a solution to a problem, make sure it's the right problem: Point clustering

Source: https://devblogs.microsoft.com/oldnewthing/20261221-00/?p=112968/

Some time ago, there was a program that wanted to do point clustering on a map. They had a collection of points of interest that were being shown on a map, and they wanted to show each individual point when the map is zoomed in, but as the user zooms out, they want the points that overlap or are close to overlapping to be grouped into clusters, replaced by a number that represents the number of points in the cluster.
The developers had taken care of the code that clusters nearby points, but the remaining problem was deciding which points were close to each other. They decided to do this by using complicated trigonometry to calculate the great circle distance between the points, and use that to generate three-dimensional clusters.
I pointed out that they were working too hard at solving the wrong problem.
The problem was finding points that overlap
on the map
, not points that overlap
on a globe
.
The nature of mapping a sphere to a plane results in pairs of points equal distances apart on the globe not necessarily mapping to equidistant pairs of points on a flat map. And since we are rendering the clusters on a flat map, we should use their flat coordinates to identify clusters, not their three-dimensional spherical coordinates.
Bing maps, for example,
publishes their formula for converting latitude and longitude to a two-dimensional flat coordinate
. Use that formula to see where the points will appear when shown to the user, and then cluster based on those points. Clustering where the points are in three-dimensional space is missing the point of the exercise.
