---
title: "Why is Windows Explorer displaying a message about a software conflict with Roblox?"
url: "https://devblogs.microsoft.com/oldnewthing/20261201-00/?p=112909/"
fetched_at: 2026-12-03T10:00:45.885551+00:00
source: "devblogs.microsoft.com/oldnewthing"
tags: [blog, raw]
---

# Why is Windows Explorer displaying a message about a software conflict with Roblox?

Source: https://devblogs.microsoft.com/oldnewthing/20261201-00/?p=112909/

A customer
received a notification
[warning: salty language] that purported to be coming from Explorer:
⚠️ Windows Explorer
⋯ ×
⚠️
Error
Third-party software is interfering with
Roblox. If you’re using software for
exploiting or reverse-engineering, you’ll
need to uninstall it.
A little web searching reveals that
it is coming from the Hyperion anti-cheat technology
that Roblox uses, because it misdetected
another
program’s anti-cheat technology as a cheat program. (Sounds sort of like the
two anti-malware programs thinking that the other is an intruder
.)
But why does the notification say “Windows Explorer” in its title?
The title of a notification is the name of the program that raised it
. And evidently, Hyperion decided that, instead of raising the toast notification from their own program (which presumably could be given a useful title like “Hyperion anti-cheat software”), they instead injected code into Explorer and raised the toast notification from their injected code, causing the notification to be misleadingly attributed to Explorer.
That’s a great way to reduce support calls: Make your message look like it’s coming from somebody else! In this case, it looks like Windows Explorer now has some sort of software conflict detector that has not only detected a conflict between
something
and Roblox but even recommends that you uninstall that
something
.
If you want to display a notification, do it from your program so that users know who it is coming from. And while you’re at it, add a “Learn more” button to the toast notification which, say, sends the user to a web page that explains what the notification means and how they can fix it.
Thanks.
