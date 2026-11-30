---
title: "datasette-charts 0.5a0"
url: "https://simonwillison.net/2026/Nov/28/datasette-charts/"
fetched_at: 2026-11-30T10:09:44.620843+00:00
source: "simonwillison.net"
tags: [blog, raw]
---

# datasette-charts 0.5a0

Source: https://simonwillison.net/2026/Nov/28/datasette-charts/

After some extensive prototyping, I added three new chart types to Datasette Charts:
Calendar heatmaps
, where density of dates over a year is represented as a heatmap calendar.
Box plots
, capturing the variance of a numeric value by representing the quartiles, median, minimum and maximum values.
Active over time
, which detects
start
/
end
date pairs and uses them to determine how many records were active during different time periods.
Here's
a calendar heat map demo
in Datasette Lite, showing the publish dates of releases in the Datasette package ecosystem.
