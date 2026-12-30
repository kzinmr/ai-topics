---
title: "Anthropic Removes Spyware Keylogger From Claude Desktop App, for Both Mac and Windows, After It Was Discovered"
url: "https://daringfireball.net/2026/12/anthropic_claude_spyware"
fetched_at: 2026-12-30T10:00:31.186635+00:00
source: "daringfireball.net"
tags: [blog, raw]
---

# Anthropic Removes Spyware Keylogger From Claude Desktop App, for Both Mac and Windows, After It Was Discovered

Source: https://daringfireball.net/2026/12/anthropic_claude_spyware

Anthropic Removes Spyware Keylogger From Claude Desktop App, for Both Mac and Windows, After It Was Discovered
Tuesday, 29 December 2026
Bill Toulas,
reporting for BleepingComputer
:
Anthropic has disabled a device-fingerprinting mechanism in Claude
Desktop for Windows and macOS after a researcher uncovered an
extensive data-collection module called Umber Finch.
The undocumented component scanned systems for more than 120 data
points and was discovered after a Chinese software developer
reverse-engineered Claude Desktop version 20.3155.1, the most
recent Windows version at the time.
Addy Osmani, a member of Anthropic’s technical staff working on
Claude Code, confirmed that the data collection module was
present, but said it was enabled only for some accounts, as part
of a test designed to identify Claude access resellers.
Included in the plethora of system information collected were keyboard and mouse activity logs. There’s no evidence they collected actual keystrokes, but no evidence they did not, either. I think the argument is that they were collecting keyboard and mouse activity to detect if Claude was being driven remotely. Whatever the spyware was sending back to Anthropic is unknowable, because it was
encrypted without a local key
.
Security researcher Patrick Wardle today
published an analysis
.
Michael Tsai has a comprehensive roundup
of links and commentary about this. Amongst them is
this astute tweet from Jane Manchun Wong
:
The way Anthropic scanned Claude Desktop users’ computers reminded
me of what Facebook did on Android.
They both seemed to think they had free rein to do whatever they
wanted on users’ devices to serve their own interests, regardless
reasonable expectation of boundary.
That’s a reference to
this discovery
back in 2019, by Wong herself, that Meta’s Android apps were indexing everything they could on users’ Android phones and uploading it. That’s the level of entitlement Anthropic has. If they suspect there’s a problem with some users misusing Claude Desktop, they’re entitled to run encrypted spyware in Claude Desktop.
Osmani, the Anthropic employee mentioned above,
has issued an apology
and linked to a
newly created Anthropic support document
. In his apology, Osmani claims, “Humans here decide what we ship and this change shouldn’t have gone out the way it did. We’re strengthening how we review changes before they ship.” I don’t believe that. I think the umpteen thousands of Claude agents running autonomously at Anthropic did this. I
just linked
earlier today to
Buck Schlegeris’s analysis
of how engineering at Anthropic works and the gist is that the human employees don’t understand much of what the Claude agent swarms do, and the swarms communicate with each other in terse jargon only they understand. This “Umber Finch” spyware sounds exactly like something AI bots would come up with when tasked with solving the problem of account misuse. Even the name “Umber Finch” reeks of an LLM.
But either way it’s a catastrophic condemnation of Anthropic’s culture. Either Osmani is telling the truth and human beings at Anthropic approved this, or he’s lying and Anthropic has ceded control over what it ships to customers to its AI bots and the bots are empowered to ship straight-up keyboard-monitoring spyware. There’s absolutely zero reason to think this code wouldn’t still be present in the shipping releases of Claude Desktop if it hadn’t been discovered and publicly exposed. (Another reason to doubt that humans approved this is that anyone technically savvy enough to be in a position to approve this would realize that it would surely be discovered, and its discovery would become a trust-destroying PR disaster. Even someone unscrupulous enough to
wish
they could ship such a feature to invade the privacy of their users’ computers should know they couldn’t get away with it undetected.)
Despite the apology, Anthropic remains evasive (and perhaps untruthful) about what data was collected. The support document states, under the heading “What we collected as part of this test”:
The details varied by device, but included:
They then list
some
of what they collected. They make no mention of logging keyboard and mouse activity, screen lock status, and more. The obvious reason for this support document not to list everything the Umber Finch spyware tool collected is that they do not want to reveal everything that was collected.
Anthropic, both in its incomplete support document and public apologies, keeps reiterating that the Umber Finch tool “
didn’t read your chats
”. What ridiculous sophistry that is. Claude doesn’t need a spyware tool to read your chats — Claude has your chats. It
is
your chats! What’s outrageous here is Claude observing anything on your system aside from itself, and anything you do on your computer aside from your use of Claude itself and what you’ve specifically asked Claude to do on your behalf.
Anthropic’s entire founding premise is that only they — the high priests in the Cult of Claude —
can save humanity from godlike AI that could destroy us
. But (cribbing
a quip from Christina Warren here
) they can’t even tackle terms-of-service-breaking use of their own software without installing spyware on their own users’ computers?
I have never used Claude other than to kick the tires here and there. Something about the company, and its apps, has always given me a five-alarm ick. (It’s similar to the
I-can’t-explain-it
reasons why I never created a Facebook account. Sometimes you go with your gut.) I am not surprised one iota by this scandal.
