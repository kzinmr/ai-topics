---
title: "Detecting sewage pipe overflows with cheap Zigbee sensors (Z3-SJ / SNZB-05P)"
url: "https://shkspr.mobi/blog/2026/12/detecting-sewage-pipe-overflows-with-cheap-zigbee-sensors-z3-sj-snzb-05p/"
fetched_at: 2026-12-24T10:01:09.837184+00:00
source: "shkspr.mobi"
tags: [blog, raw]
---

# Detecting sewage pipe overflows with cheap Zigbee sensors (Z3-SJ / SNZB-05P)

Source: https://shkspr.mobi/blog/2026/12/detecting-sewage-pipe-overflows-with-cheap-zigbee-sensors-z3-sj-snzb-05p/

⚠️
Warning! This blog post contains disgusting photos of sewage.
⚠️
So our toilet backed up the other day. This happens occasionally because the communal sewage pipe gets blocked. Is it because our neighbours flush wet wipes? Is it massive quantities of fat being dumped down sinks? Is it Thames Water refusing to upgrade their infrastructure? Either way, it is grim and disgusting.
We opened the access hatch in our garden and were met with this.
☣️ Seriously. This is proper 🤮🤮🤮
Seriously bro, why are you looking at photos of literal 💩💩💩💩?
To their credit, Thames Water were quick to send someone out with a massive plunger, camera scope, and a big suction machine. They cleaned it out without an issue - but said it would likely happen again. *
sigh
*
Say! Wouldn't it be great if we could get an alert
before
the sewage was literally about to overflow into our garden? LET'S USE TECHNOLOGY!
This is the Z3-SJ and it costs about £3. Not a typo,
three quid on AliExpress
:
It's a small and compact unit with 1 metre long cable ending in a dual prong.
It takes two AAA batteries which should last 1 year with 10 detections per day. So, hopefully it'll last a fair bit longer.
HomeAssistant detected it instantly, although thinks it is a SNZB-05P.
I set up an automation and dunked the end into a glass of
clean
water.
It detected the moisture and the custom alert I'd written came through pretty quickly.
The device is designed for
indoors
use. It has no IP rating and nothing other than flimsy plastic protecting it. So we wrapped it up in a plastic bag and stuck it under a plastic bucket. Look, I know eWaste is bad - but I'm not going to be heartbroken if a £3 sensor dies in a few months.
The drop from ground level to the bottom of the sewer was longer than a metre, I dangled the (somewhat kinked) wire down into the void to check. If the prongs are too low down then they'll send an alert every time "fluid" passes through the pipe.
The access panel is heavy and, ideally, should completely seal up the hole to prevent foul odours from leaking out. But the infrastructure is old and crumbly. So it was relatively easy to find a crack wide enough for the wire to slip through without being damaged.
For manhole cover fans, that's a Brickhouse Dudley Pennine № 5566! Exciting stuff, eh?
Look, this is a cheap sensor. It isn't going to be perfect. Our Zigbee mesh is pretty comprehensive, but this is in the garden away from the house.  We manually tested it a couple of times while it was in place - so it
should
work. But I guess we'll know next time the sewage levels rise.
It only transmits on a
change
in status. That means you won't be immediately alerted if it drops off the network - you'll need to set up ZHA to tell you if the device can't be found. It looks like it does a network check once per hour - which should be good enough for our purposes.
As mentioned, the transmitter unit isn't waterproof. I've also no idea how well the cheap batteries will cope in the British winter.
Although it claims to be a Zbeacon SNZB-05P,
it doesn't look like an official one
. It also doesn't appear on the
Zbeacon website
- however a variant is available on their
wholesale sales platform
for a mere £2.
The packaging says it is a Z3-SJ by Shenzhen New Green Energy Technologies. There's almost zero information about that online. No idea whether it'll ever get a firmware update.
Yes. It would be relatively simple for them to set up some "industrial strength" water level detector or flow-rate meters which broadcast on LoRaWAN.
I'm not 100% convinced that the
cost of nationalising them
would be worth the it, but it is clear that most water companies are failing at their basic duty to maintain and improve the network. If you have strong feelings about this, you should
write to your MP
.
Still, I got to indulge in some retail therapy for a cheap gadget, so it's not all bad eh?
