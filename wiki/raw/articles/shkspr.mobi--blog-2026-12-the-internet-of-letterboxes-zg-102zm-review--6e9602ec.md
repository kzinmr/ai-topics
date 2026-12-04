---
title: "The Internet of Letterboxes - ZG-102ZM review"
url: "https://shkspr.mobi/blog/2026/12/the-internet-of-letterboxes-zg-102zm-review/"
fetched_at: 2026-12-04T10:00:18.151031+00:00
source: "shkspr.mobi"
tags: [blog, raw]
---

# The Internet of Letterboxes - ZG-102ZM review

Source: https://shkspr.mobi/blog/2026/12/the-internet-of-letterboxes-zg-102zm-review/

My quest to review every ultra-cheap Zigbee device continues!
Wouldn't you like to know when a courier puts a letter or package through your letterbox? Of course you would! This is the Hobeian  ZG-102ZM - a vibration sensor which works with HomeAssistant. It costs around £3.
It's small and unobtrusively designed.
Barely bigger than the two AAA batteries which slip into it.
It comes with a double-sided sticky pad for attaching to anything you like. I stuck it on my letterbox.
Put the batteries in, hold down the recessed reset button with the (included) paperclip, and it instantly pairs with HomeAssistant.
One minor annoyance, it shares the same device ID as a similar model which also has
a magnetic sensor for detecting whether a door is open or closed
. The unavailable entity can be disabled in HomeAssistant.
The sensitivity is adjustable, so you can have it listen for the merest tremble. Sadly the alert is a binary "vibration detected" rather than telling you the intensity.
Despite the details in the product listing, there's no specific tilt sensor, so you can't listen for the flap being opened a specific number of degrees.
I wish these sensors came with USB-C rechargeable batteries rather than requiring AAA. The battery life should be more than a year but, still, it's a bit annoying. The sensor's removable backplate has a couple of screw-holes if you fancy attaching it in a slightly more permanent method.
Total cost was
a mere £3.13
- that was discounted from £8. But, as ever, AliExpress will make you dance through hoops to get a few pennies off the kit.  I am weak willed and bought £25 worth of stuff in order to unlock further savings. Look, it's less harmful than smoking, OK!!
Getting an alert was relatively easy. HomeAssistant has a lovely GUI for building automations. The trickiest thing is getting the sensitivity right so it detects flapping, but not the rumble of lorries going by. Sadly, even on the lowest sensitivity it still triggers when the door is slammed. Perhaps I should have used a regular magnetic open/closed sensor?
