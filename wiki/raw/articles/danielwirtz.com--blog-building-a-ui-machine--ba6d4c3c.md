---
title: "Building a UI machine"
url: "https://danielwirtz.com/blog/building-a-ui-machine"
fetched_at: 2026-12-12T10:00:18.524525+00:00
source: "danielwirtz.com"
tags: [blog, raw]
---

# Building a UI machine

Source: https://danielwirtz.com/blog/building-a-ui-machine

1
---
2
name
:
ui
-
machine
3
description
:
When building or exploring a UI feature
,
also build a configurator (a "UI machine") next to it
,
so the user can play with the feature's options live. The current configuration can be saved
,
copied to the clipboard
,
or shared as a link
,
and once the user picks one
,
the agent implements it and removes the configurator. Use when the user asks for a configurator
,
a UI machine
,
a layout machine
,
or to "play around with options".
4
---
5
6
#
UI Machine
7
8
A UI machine is the feature you are building plus a small configurator for its interface. Instead of guessing one design, the agent exposes the open decisions as controls. The user plays with them, saves the configuration they like, and hands it back to the agent. The agent then implements that configuration and takes the configurator out of the UI.
9
10
##
1. Find the open decisions
11
12
Read the request and the surrounding code. List the things that are still undecided or that the user wants to try, for example:
13
14
-
effects (tilt, reflection, hover, motion)
15
-
layout, slots, and grid sizes
16
-
spacing, size, radius, and color
17
-
content or state variations
18
19
If the user named specific ideas ("add a tilt effect and maybe a reflective effect"), include all of them. Add other obvious options only if they help the exploration.
20
21
##
2. Build the feature so the options are configurable
22
23
-
Put every open decision in one typed config object with sensible defaults.
24
-
The feature renders from this config, so any change to the config changes the UI immediately.
25
-
Use the project's existing components, tokens, and styling conventions.
26
27
##
3. Build the configurator
28
29
Add a panel next to (or floating over) the real UI, on a development-only route or behind a development-only flag, so it never ships to production.
30
31
Pick the right control for each option:
32
33
34
|
---
|
---
|
35
|
on/off
|
toggle
|
36
|
a few named choices
|
select or segmented buttons
|
37
|
a number (range)
|
slider with min, max, and step
|
38
|
color
|
color picker
|
39
40
Also include:
41
42
-
**
Reset
**
, which returns to the defaults.
43
-
**
Saved configurations
**
: a "Save" button stores the current config under a short name in
`localStorage`
, and clicking a saved one restores it, so the user can compare options.
44
-
**
Copy config
**
, which copies the current config to the clipboard as JSON.
45
-
**
Copy link
**
, which copies a URL that restores the current config (for example, the config encoded in the query string).
46
47
Changes must update the UI live, without a reload.
48
49
##
4. Hand it over
50
51
Tell the user:
52
53
-
the URL of the page where the UI machine is available
54
-
which options they can change
55
-
that they can save configurations, copy the one they like, and paste it back to the agent
56
57
Then stop and let the user explore.
58
59
##
5. Implement the chosen configuration
60
61
When the user pastes or shares a configuration:
62
63
1.
Apply those values to the real feature as fixed values (or as its defaults).
64
2.
Remove the configurator, the saved-config storage, and any development-only route or flag.
65
3.
Check that the feature still looks and behaves exactly as it did with the chosen configuration.
66
67
If the user wants to keep exploring instead, leave the UI machine in place.
