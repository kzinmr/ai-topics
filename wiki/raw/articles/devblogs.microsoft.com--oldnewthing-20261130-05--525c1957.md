---
title: "Version control is not the same as version numbers"
url: "https://devblogs.microsoft.com/oldnewthing/20261130-05/?p=112904/"
fetched_at: 2026-12-01T10:00:43.445810+00:00
source: "devblogs.microsoft.com/oldnewthing"
tags: [blog, raw]
---

# Version control is not the same as version numbers

Source: https://devblogs.microsoft.com/oldnewthing/20261130-05/?p=112904/

A few months ago,
Microsoft Comic Chat was released as open source
. Comic Chat was an IRC client that rendered the conversation in the style of a comic book, with automatic placement of characters, speech balloons, and character expressions. Perhaps its most notable (though perhaps not necessarily greatest) contribution to the world is that it introduced the
widely-derided font Comic Sans
. (Though to be honest, the derision is not directed at the font itself, which is a perfectly fine font, but rather to its misuse and overuse.)
In the README for the Comic Chat repo, it notes,
v1.0-pre and v1.0 share the same internal version number (rup 206, “Beta 2”)…
In response to this, someone asked with disbelief, “How can Microsoft have messed up the version numbering? Don’t they use version control?”
Version control is not the same as version numbering.
Version control is for recording an accurate history of the source code, and allowing developers to make changes to that source code in a coordinated manner.
Version numbering is where you stamp a number into a file to declare “This is version 1.0.” You have to put it in a place that the build process itself can access, such as a version resource or a manifest.¹ And it is typically updated by editing a value in a file that is part of the source code, like a resource script or a manifest file. (Or a data file that is in turn used to generate the version resource or manifest or whatever.)
In other words, version numbering is a
release management
problem, not a source control problem.
Somebody decided to publish a new version of Comic Chat but didn’t go through the full release management checklist, so they missed the step that says “Update the internal version number.”
Comic Chat was a product of the Research division, and my understanding is that projects over in Research are not often put in a situation where they require release management diligence at a level suitable for mass-market software. Their primary audience is other researchers, and it’s usually sufficient to say that the “version number” is just “whatever code drop I sent to you most recently.”
So yeah, the internal version number didn’t get incremented before a public release. Don’t blame the version control system. Blame the release management team. (Which for a project in the Research division is probably the same people who did the coding.)
¹ Alternatively, you could have the build process attempt to infer the version number from some other source. You can’t use just the branch name because that would cause all commits from that branch to have the same version number. You could try to build a version number from
git describe
, though you will have to remember to handle the case where there are uncommitted local changes, since they don’t show up in
git describe
. And even
git describe
won’t help you figure out whether
v1.2-15-g314159
is older or newer than
v1.2-15.g271828
.
