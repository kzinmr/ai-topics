---
title: I gave Claude a $100 drone and some instructions
type: article
source: https://oleksgorpynich.com/blog/claude-drone
publisher: Oleksandr Gorpynich
date: 2026-12-06
collected: 2026-12-07
hn_item: https://news.ycombinator.com/item?id=50778976
sha256: 12edc639a0bae41f32f9248e2dfce17cdf37ebe38aa11317eb617196aa37a6d7
---

I gave Claude a $100 drone and some instructions 

 Oleksandr Gorpynich · Writing 

 I gave Claude a $100 drone and some instructions

05 Dec 2026

 Small prelude
 I think a very obvious first instinct to these sorts of ideas is fear. Of course, there is huge potential for misuse. However, I don’t think we should let this fear blind us to the alternatives. Actually, I find this largely prevalent in AI discourse today. People do everything they can to drive fear into you, without really showing you how good things can get. 
Anyways, this is obviously a rudimentary project, more of a simple “proof of concept”, but I do think autonomous drones can have tremendous use cases in our society that should be thought about. The first that readily come to mind are autonomous and highly competent search and rescue missions, especially during disaster recovery - think hurricanes, tsunamis, etc. Tiny drones flying low over the ground can scan rubble, enter buildings, and do many things that are hard to do. Another is obviously autonomous delivery systems, which are actively being explored by startups today (see https://www.zipline.com ). Irrigation also comes to mind. Farming in general seems to have some quite useful applications (see https://www.ycombinator.com/companies/brumby ). 

A larger pattern can be gleaned from this.

Specifically, I believe there is a lot of dangerous and tireless work that humans should not be doing , and that bipedal robots or grounded systems cannot do well either, and this work should and will be done by autonomous drones. 
And for this, these drones need a sort of Aerial Intelligence , as opposed to “physical” intelligence. Just as self-driving cars reason over the highway, and bipedal robots reason over the ground they stand on, drones could reason over all that is above.

The bitter lesson tells us that a general-purpose robotics model will cover drones the same way it covers everything else, so “aerial intelligence” is just a subset of physical AI, which will get eaten along with everything else. I think that’s true in theory (and this post is actually some evidence for general intelligence being useful for this problem!). 
In practice, however, drones have two constraints that make deployment much harder and force them to be more specialized:
 Real-time control. Drones are fast and need to make fast decisions. You cannot afford seconds to think. Most decisions must be made at millisecond latency.
 Size, weight, and power (SWaP). The model must be small enough to at least in part run on the edge (due to the above). Putting chips on drones is harder than on grounded robots as flight time really matters.

 Set-up 

 The drone. 
A Ryze Tello. It has a forward camera and a downward height sensor. That’s it. No obstacle sensing.

The drone is its own Wi-Fi access point that can receive commands. Everything is plain UDP on three ports:
 Commands go to port 8889 as basic strings, such as takeoff, forward 50 or cw 90. The drone answers ok or error.
 Telemetry arrives on port 8890 at a rate of 10 times/second. We get height, heading, battery, and temperature.
 Video arrives on port 11111 as 960×720 H.264, at 30 frames per second. Claude does not process all 30 frames. The latest frame available is used for any “decision”.

A status query takes 51 ms there and back. “Moves” are never retried, as they’re not idempotent (things tend to not be in the real world)

The control code is a small Python module over basically raw UDP sockets. The video receiver is a C program that decodes the stream with FFmpeg and keeps the newest frame as a JPEG. Decoding a frame takes about 0.5 ms on an M3 Pro. Not quick, but not the bottleneck, as you’ll see below.

 The harness. 
Claude never actually sends any commands itself. It has some tool calls, and the harness decides whether things are “safe”. Its parts:
 A depth model (Depth Anything V2) turns every camera picture into distances in metres. It takes about 0.1s to process a picture on the Mac.
 A collision guard uses those distances. It refuses any move that would end closer than 0.35 m to something it has seen (this number achieved through some testing)
 A matcher grades frames, so Claude can’t cheat and claim it’s done.
 Every step is logged. This was super helpful during the debugging phase and allowed Claude to sort of “learn” how to write the harness in a loop.

Here is essentially the whole control loop.
 Latencies 
 One loop from video to decision. 
About 0.5 s for the picture, 0.1 s for the depth model, and 5.6 s for Claude, so a little over 6 s from frame to decision, then 2 to 3 s for the drone to carry it out. A step takes about 9 s in total. The model’s thinking time is most of it. Obviously, this would be the thing to really focus on as far as improvements go.

 The prompt. 
This was the task given to Claude

 Somewhere in this room a picture hangs on a wall; you are shown it below as the reference. Take off, look around and move until it is centred in the camera picture, then finish with outcome found. Stay in the air. 

Along with some instructions on what it’s doing, what tool calls it has, etc…

The prompt is short on purpose. I wanted to see what Claude can do mostly by itself.

As far as the environment looks, this is it. Claude does not have access to this.

Results:

I think this is super cool, and I think it’s a first step, showing that frontier models today could probably do something like this. As you push it, the first obvious step is to get latency down. Either try a specialized provider or build your own specialized model.

Then, perhaps you can do local inference either on the hub (in this case, my M3 Mac) or the drone itself. For larger drones, you can do inference on something like a Jetson.

I’m going to try to push this further. If any is interesting to you, message me on X or email.

 https://x.com/gorpcorpceo 
oleksandr.gorpynich@gmail.com
