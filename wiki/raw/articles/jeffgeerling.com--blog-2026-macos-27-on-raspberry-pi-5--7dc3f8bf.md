---
title: "macOS 27 runs on Raspberry Pi 5 (bare metal XNU)"
url: "https://www.jeffgeerling.com/blog/2026/macos-27-on-raspberry-pi-5/"
fetched_at: 2026-12-16T10:00:55.254236+00:00
source: "jeffgeerling.com"
tags: [blog, raw]
---

# macOS 27 runs on Raspberry Pi 5 (bare metal XNU)

Source: https://www.jeffgeerling.com/blog/2026/macos-27-on-raspberry-pi-5/

Over the weekend, I noticed a few new 'macOS on Raspberry Pi' projects in my feeds, most notably
MacOS-on-Raspberry-Pi
and
ProjectMalum
.
I've seen plenty of emulator-based approaches to running one OS on a device it doesn't support, so even though it is technically interesting, I didn't pursue testing the former project, as it is based on
iDroid
and runs macOS within a stripped-down HLE (High-Level Emulation) layer.
Instead, I spent a couple days tinkering with ProjectMalum, and at the end, had a functional, though
very
sluggish macOS 27.2 install booting natively on the Pi, with Metal GPU acceleration through the Pi's VideoCore VII iGPU.
Really, more like
deceleration
, since I only saw 1-2 fps on the macOS desktop. And that's with Liquid Glass disabled, 'Reduce Motion' turned on... the photo above depicts the even-less-refined CPU renderer, which seems to pick random objects to draw on screen, in sometimes amusing ways.
As of earlier today, someone's already gotten rendering optimizations in that bring it up to 10-15 fps... and I don't doubt it will be better by the time you're reading this.
I made a quick video on the current state of things on my second channel:
My main takeaway, after using Claude to crank through some features I wanted to see working for my own needs (
NVMe/PCIe Gen 3 boot
,
Ethernet
,
power button support
,
easy prep from a macOS IPSW download
...), is that porting like this is an area where AI tooling shines.
From my work helping with eGPU drivers for the Raspberry Pi, I know how much of a slog it was translating kernel panics and crash dumps into helpful stack traces—especially when a
hardware
failure doesn't even allow a debugger to intervene.
With Claude or my
local Turnstone AI setup
, I can drop crash logs in, and within a minute have a full trace of where memory gets mapped, what functions are affected, etc.
This used to take me at
least
15-30 minutes per issue. And there are dozens of issues that need solving for each major feature.
Even frontier AI tooling can get sidetracked and 'miss the forest for the trees' now and then, though, which is why a guiding hand is necessary.
I'm excited to see where macOS on Arm goes, not only for the Pi (just because I enjoy the little SBCs), but also for Ampere, Qualcomm, and other Arm systems that might be able to take macOS places Apple never even knew it could go...
Update
:
While I was writing this blog post
, someone else shared a project (soon to be released) with even more hardware enablement on the Pi 5, CM5, and Pi 500+. I'll link to it once it's public.
