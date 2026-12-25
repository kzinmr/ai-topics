---
title: "Feeling the motion - a 4-in-1 Zigbee sensor (_TZE284_gnpflcoq TS0601)"
url: "https://shkspr.mobi/blog/2026/12/feeling-the-motion-a-4-in-1-zigbee-sensor-_tze284_gnpflcoq-ts0601/"
fetched_at: 2026-12-25T10:01:02.175045+00:00
source: "shkspr.mobi"
tags: [blog, raw]
---

# Feeling the motion - a 4-in-1 Zigbee sensor (_TZE284_gnpflcoq TS0601)

Source: https://shkspr.mobi/blog/2026/12/feeling-the-motion-a-4-in-1-zigbee-sensor-_tze284_gnpflcoq-ts0601/

This is one of the more expensive Zigbee sensors - coming in at a whopping
£6.35
- although I found it in a bundle for around £3.50.
For that you get:
mmWave presence detector
Illuminance
Temperature
Humidity
All in this tiny package:
It takes two AAA batteries and comes with a double-sided sticky pad for the back.
Annoyingly, it didn't work by default in HomeAssistant's ZHA. It needs
a custom quirk added to it
.
Once done, it looked like this:
The "Presence" sensor is really a
motion
sensor. If I stood very still it eventually said the room was clear. But it I so much as wiggled my fingers while in its sight, it immediately said motion was detected. The sensitivity is adjustable - once I upped it to medium it detected movement through a wooden door!
Yup, I placed it about 1 metre away from my closed door and it
still
detected people walking past. That's just astonishing and so much better than a standard PIR sensor. Hurrah for
mmWave
.
Even at medium sensitivity, when I had it laying flat on a table, it sensed movement in the room above it! You'll want to carefully consider where you place it and which direction it faces to avoid unwanted triggering.
You can adjust the "Hold Time" - that's how long it waits before saying an area is clear of motion.
Mixed. I placed it next to my Awair sensor.  The Awair said it was 20.1℃ whereas the TZE284 said 19.2℃. Similarly the Awair though the humidity was 42.27% but this Zigbee sensor said 55%.  There's only a tiny opening at the bottom of the sensor, so I'm not exactly sure how it is getting its readings.
I left them next to each other for a day - this is how closely they tracked each other. Temperature was pretty good - albeit consistently low.
Humidity was a bit of a disaster though.
Good enough for broad strokes, but nothing you'd want to rely on.
The Illuminance sensor was adequate - I placed my hand over it and it dimmed. It rose and fell depending on the brightness of my lamp. There's no transparency or opening that I can see; any sensor is behind the white plastic casing.
I shoved in two AA batteries (not included) with the expectation they'd last at least a year. The battery levels are all over the place.
After a few days they dropped to 90%, then fluctuated between 80 & 90, and a few days later wobbled between 70 and 80.
I
hope
thats just shitty firmware. But perhaps I also need to position it so that it doesn't interpret me typing as constant movement in need of a trigger? I'll report back on how long these actually last.
Both the box and the sticker on the back of the sensor say this is a LQ-Y09 - which appears to be a universal remote control.
It should be possible to manually adjust the temperature and humidity offset, but that isn't exposed with the quirk.
Also, there's no way to specify how often you want the temperature and humidity to report back. Although that is supposed to be supported.
These regularly come up on AliExpress for £3.50 - £7.50.
As a presence sensor it is excellent. Temperature is OK if you can find a way to adjust it. Lux is good enough. Humidity is rubbish.
If you need to sense motion through walls - which PIR sensors cannot do - then mmWave is a cheap and effective way to get that functionality.
