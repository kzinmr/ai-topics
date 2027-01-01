---
title: "Windfall: AMD and Nvidia GPU Driver for Apple Silicon"
url: "https://www.jeffgeerling.com/blog/2026/windfall-gpu-driver-for-macos/"
fetched_at: 2027-01-01T10:00:35.922198+00:00
source: "jeffgeerling.com"
tags: [blog, raw]
---

# Windfall: AMD and Nvidia GPU Driver for Apple Silicon

Source: https://www.jeffgeerling.com/blog/2026/windfall-gpu-driver-for-macos/

As part of my
macOS on the 128-core Thelio Astra
adventure, I worked on a macOS GPU driver for AMD graphics cards on arm64 systems (Pi 5 and Ampere Altra CPUs), starting with old Polaris-era cards.
I wanted better graphics support for non-Apple Silicon arm64 macOS 27, and I got it. It was better than running Mesa's llvmpipe on macOS across 64 or 128 CPU cores, as well as the Pi 5's VideoCore VII GPU.
But surely, I could find a way to get the same driver working on Apple Silicon, using the PCIe Gen 4 x4 link available on Thunderbolt 4 and 5...
And yes. It works.
tl;dr
: I can beat M3 Ultra GPU performance (and nearly match the M5 Ultra) on my base model M4 mini:
Nevermind the fact the RTX PRO 6000 in that 2nd spot costs more than my car—or an entire
M5
Ultra with 256 GB of RAM—but this setup
works
, and you don't have to buy a $13,000 graphics card
to give a
massive
speed boost to even low end Macs like my base model M4 MacBook Air:
Required Hardware
In addition to Raspberry Pi 5 and Ampere Altra systems, Windfall now supports any Mac running macOS 27 or later with Thunderbolt 4 or 5—though I've only validated a base model M4 Mac mini and MacBook Air so far.
Other hardware you'll need, if you want to replicate my setup:
I've tested almost my entire arsenal of graphics cards, built up from a decade of hardware testing:
AMD Polaris, RDNA, RDNA2, RDNA3, and RDNA4 (including the latest RX 9070 XT)
Nvidia 3060, 3080 Ti, A2000, A4000, and RTX PRO 6000 Max-Q
I also have some Intel GPUs I'd like to try, but that's a bit harder, since Intel driver support is
good
but not great (I still have struggles with those cards on Linux...).
Unlike the Pi 5 and Thelio Astra, I can hot-plug my eGPU dock on a Mac, assuming nothing is holding the GPU actively. But once you have it plugged in (make sure you're plugged into a
Thunderbolt
port—some Macs have only USB on the front ports), you should see a new device in the 'PCI' section in Apple's System Information app:
Windfall
I'm not going to detail Windfall's installation process here, for two reasons:
It currently requires
disabling
System Integrity Protection (SIP)
, which is not something I'd recommend you do on any Mac outside of dev/testing purposes.
Setup is convoluted and can be vastly improved.
The README has
Install instructions
for Pi 5, Ampere Altra, or Apple Silicon Macs, so if you're feeling adventorous, have at it!
Here are the current features of Windfall:
Full desktop rendering through eGPU, with Screen Sharing support
eGPU Hardware video encode/decode support
Multiple display output and mirroring
Multi-GPU speedups for LLMs (e.g. increase VRAM pool and prefill speed for llama.cpp by adding an eGPU)
Sound over DisplayPort/HDMI to attached monitors
Metal and ray-tracing acceleration for games and apps (e.g. vkQuake, Godot, Blender)
Validated on Apple Silicon (M4), Pi 5, and Ampere Altra Max arm64 computers
There's more, too, but those are the headline features. My goal was to see if I could get Metal compute working on these cards, but it kinda ballooned out from there.
Performance
My first goal was to see if I could get
anything
working between an eGPU and macOS. tinygrad set the precedent, but the way it works isn't really "driving a PCIe GPU directly," so I wanted to see if I could get a card initialized through PCIe.
I did, then I found most of my Metal driver work on the other Arm systems transferred directly. So I pushed harder to get complete functionality on the fastest GPU I have access too, an RTX PRO 6000. Eventually, I got it rendering scenes in Blender
just a hair
faster than a top-of-the-line M5 Ultra. And this was on my MacBook Air:
I let Claude go through a few dozen cycles fixing bugs in the Metal driver and finding ways to work around the many quirks of having more than one Metal GPU available where most apps assume there will only ever be one available.
Open source apps like llama.cpp, Blender, vkQuake, and Godot were the simplest targets, because I could patch and recompile them to recognize the eGPUs. And running LLMs is where the RTX PRO 6000 shines:
It's not a clean sheet for Nvidia; the M3 and M5 Ultra both take wins in
many of the benchmarks
, but if you don't have an 'Ultra' SKU, there are many GPUs—some still slightly affordable—which could boost macOS's performance for LLMs, gaming, and rendering.
I tested a dozen cards in three different Macs through about 40 driver iterations. Unfortunately with that wide coverage, I don't have every card fully benchmarked. Not to mention, I'm not a GPU reviewer, so there are significant gaps in my collection. But here's the geometric mean of all benchmarks:
Using my base model M4 Mac mini as the baseline, most cards better than a 3060 will boost GPU-bound performance.
And there are other reasons eGPUs are helpful, too. For example, most GPUs include H.264, H.265, and AV1 encoders, which boost video encoding performance:
Unfortunately, the Thunderbolt connection hampers performance in many scenarios here, since frames have to traverse a (relatively) slow link between the eGPU and the Mac's CPU. Decode favors the integrated GPU even more than encode (
even the Pi 5 does well there!
).
All
the performance data is available on
windfall.jeffgeerling.com
.
Adding Capacity for LLMs
I tested whether I could bridge the M4 mini's internal GPU with its 32GB of VRAM with the 12GB on an Nvidia A2000, to run a larger model than could fit on either GPU individually.
As with
clustered Mac Studios
, speed gets a boost, but
capacity
is the main benefit of multi-GPU setups:
I was able to run Qwen3 Next 80B A3B (UD-IQ3_XXS), a 33 GB model, across a 9070 XT
and
the M4's built-in GPU. Despite the Thunderbolt link, it was twice as fast as trying to run it internally on the M4, in tandem with the CPU.
Getting an entire model into VRAM is always ideal (as the top bar in the above graph shows), but having the capacity to run a model in VRAM split across two local GPUs is a neat way to run large models faster, without splurging on graphics cards.
Why no Tiny Chestnut or tinygrad?
Earlier this year, tiny released the
Chestnut
, their own self-contained USB3.2/4 to PCIe eGPU Dock, using the same ASM2464PD chip as my JMT dock. I bought one, but quickly found out the
open source firmware
it ships
only supports USB3 right now
.
To get any of the Windfall features working, it
has
to run through a USB4 PCIe tunnel. Even if everything could run over USB3, the performance for anything outside of on-card LLMs would be pretty poor; the tunnel would be
under 1 GB/sec
versus 3 GB/sec with PCIe over USB4.
It's also more expensive, and is only made to work with
tinygrad
.
The Chestnut is nice if you want to work with Comma.ai or tinygrad, and it has a nifty power supply setup for smaller GPUs, but it's not ideal for Windfall.
Fixing macOS Bugs
One interesting aside: I bought an LG 4K monitor a few years back, and used it on a number of Macs. It still works great to this day—but a couple years ago, after some major macOS update (maybe 10.15 or 26?), it had an annoying problem: whenever it was plugged in via DisplayPort, it would beep as if it were waking up every 30 seconds or so, when my Mac was asleep.
The only way to silence it was to turn it off. So for a few months I would manually turn off the monitor every time I went away from the computer. This got annoying (first-world problem, I know), so I eventually upgraded to a ProArt monitor that didn't have the problem.
I've used the LG as a test monitor since then, and used it as a DisplayPort target. While testing Windfall, I noticed it doing the same beep-cycling while the driver had it 'off'!
Claude got the driver to
set the right command for display sleep
, and the problem is solved—at least on Windfall on macOS.
There were probably a dozen or so other bugs (some self-inflicted) I encountered, including
this fun ColorSync profile bug
adding stutters to rendering every 5 seconds, or
this one
that caused all AppKit app launches to hang for 5s due to a missing
DeviceEnclosureColor
!
Pi 5 and every other Arm system
Since my last blog post, I've seen more macOS-on-everything developments:
Not all of these projects are running Apple's XNU kernel bare metal like Pectin and Malum, but they're bringing macOS into new environments ripe for experimentation. It feels like some walled gardens might not be so walled in the future, as hobbyists poke holes in the hedges.
Services like iCloud and the App Store ecosystem are still restricted. Fortunately, most of the things I do on my Mac can be done without them. If I could get Final Cut Pro running on the Thelio Astra, I'd seriously consider trying it as my main workstation for a while. Single core performance is a bit lacking, but it's fun to throw 128 cores at a problem, despite the power draw :)
