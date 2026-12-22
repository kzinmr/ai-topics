---
title: "Gadget Review: Cheap ZigBee Presence Detector"
url: "https://shkspr.mobi/blog/2026/12/gadget-review-cheap-zigbee-presence-detector/"
fetched_at: 2026-12-22T10:01:08.771576+00:00
source: "shkspr.mobi"
tags: [blog, raw]
---

# Gadget Review: Cheap ZigBee Presence Detector

Source: https://shkspr.mobi/blog/2026/12/gadget-review-cheap-zigbee-presence-detector/

Technically
this is the
AOYAN AY-204Z
- a passive infrared sensor - but you'll find this on AliExpress under a hundred different names. I got it on sale for £1.85, although it normally retails at a whopping £4. It is
tiny
.
It connected instantly to HomeAssistant using ZHA.
According to
Zigbee2MQTT
, there are a bunch of configurations you can set - including sensitivity and basic timekeeping. All I really care about is if it has detected someone entering my home and whether the battery needs replacing.
Ideally, the battery would be USB-C rechargeable. But I suspect that'd double its cost. Instead, you twist the end off and replace the included CR2450 coin cell.
There are a bunch of
3D printable accessories
for it which will help you stick it somewhere useful. Frankly, it weighs so little that you could just as easily use BluTak.
It doesn't do millimetre-wave or anything fancy like that. Poke the (included!) paper-clip into its little hole and it resets - with a flashing red LED.
There's nothing else to say about it. The epitome of "boring technology". Stick it on a wall, write a script to do
something
when it detects presence, forget about it until the battery dies.
