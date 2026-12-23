---
title: "Gadget Review: Cheap ZigBee Lux Sensor"
url: "https://shkspr.mobi/blog/2026/12/gadget-review-cheap-zigbee-lux-sensor/"
fetched_at: 2026-12-23T10:00:33.362221+00:00
source: "shkspr.mobi"
tags: [blog, raw]
---

# Gadget Review: Cheap ZigBee Lux Sensor

Source: https://shkspr.mobi/blog/2026/12/gadget-review-cheap-zigbee-lux-sensor/

This is the HOBEIAN ZG-106Z, although it is sold under a variety of names on AliExpress. I picked it up for £3 - although no doubt you can find it in a bundle for less.
It does one thing and does it well. It reports back the amount of illumination it can see. Much like
the presence sensor I reviewed
, twist off the bottom to insert the included CR2450 coin cell. It comes with a small paper-clip tool - shove that in the little hole and it'll be ready to pair to your Zigbee network.
It regularly reports its light levels to Home Assistant.
I used HA to write a quick automation - if the sensor is below 5 lx and presence is detected, turn the lights on to 50%. Nifty!
The only annoyance is the battery sensor. When I got the device, it reported 90% charge. Over the last few weeks that's fluctuated rather a lot.
I don't know if that's dodgy firmware or a duff battery.
You'll find this sold under a variety of names - but I suspect they all have the same chip inside them. Oh, and it comes with a small piece of double-sided tape so you can mount it somewhere. Frankly, it weighs so little that a piece of BluTak will do.
