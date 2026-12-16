---
title: "datasette 1.0a49"
url: "https://simonwillison.net/2026/Dec/16/datasette/"
fetched_at: 2026-12-16T10:00:54.943575+00:00
source: "simonwillison.net"
tags: [blog, raw]
---

# datasette 1.0a49

Source: https://simonwillison.net/2026/Dec/16/datasette/

I covered the biggest feature in this release in
this advent video
a couple of days ago: column extraction, allowing you to select one or more columns in a table and extract them out to another table, referenced by a foreign key.
The release also features a new API explorer -
try that out here
- as well as an improved system for tracking and then debugging permission checks.
Datasette tracks the 200 most recent permission checks that were performed, so users with the
permissions-debug
permission can debug permissions policies.
This interface was pretty noisy, since a page might run dozens of permission checks just for things like seeing if the user should have a visible "edit" button or not.
Datasette core now marks permission checks as "used" when they gate a real action that the user has performed - like updating or deleting a row. Plugins can then use the new
request_permission_checks()
hook to take custom actions against the list of checks used during a request.
