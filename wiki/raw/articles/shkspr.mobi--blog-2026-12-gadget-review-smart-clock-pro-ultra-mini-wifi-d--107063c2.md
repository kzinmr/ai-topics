---
title: "Gadget Review: Smart Clock Pro Ultra - Mini WiFi Display"
url: "https://shkspr.mobi/blog/2026/12/gadget-review-smart-clock-pro-ultra-mini-wifi-display/"
fetched_at: 2026-12-08T10:00:22.832379+00:00
source: "shkspr.mobi"
tags: [blog, raw]
---

# Gadget Review: Smart Clock Pro Ultra - Mini WiFi Display

Source: https://shkspr.mobi/blog/2026/12/gadget-review-smart-clock-pro-ultra-mini-wifi-display/

Here's a tiny display, with WiFi, powered by USB-C, which is pretty hackable and costs less than a fiver. Well, depending on what AliExpress's algorithm thinks you'll pay.
I got this for £3 from the fine retailer at "Shop1105404926" - purveyors of high quality, low price, certainly not explosive, discount electronics.
Operation is simple - plug in to USB-C power supply (it happily took a PD charger, not a given with cheap devices) and it will display this:
That link and QR point to
a Google Docs folder
with instructions and a firmware update.
Connect to its WiFi and enter your details.
Once it has connected to your WiFi, you can fiddle about with all its settings. Here's a mahooooosive screenshot.
Once set, you'll see something like this:
Apparently it has a hardcoded API key for
OpenWeatherMap
- although you can supply your own.
You can upload 240x240 images - including animated GIFs. There's over a megabyte of free space available. Spacious!
The display is surprisingly high quality. Here's one of its default photos:
The animation speed is OK, it's good enough for a flip-clock:
Undo two small screws on the underside and you can get inside the plastic casing. The brains of the machine are an ESP-12F, model ESP8266MOD:
The reverse of the board doesn't show much:
The screen has no identifying information other than
BL-A54045P-00
and a manufacturing date of a few months ago:
There is an outdated firmware update on
a suspiciously abandoned GitHub repo
.
Firmware, eh?
This thing has been
fully reverse engineered
and there are dozens of
alternative firmwares
of variable quality. There's no USB data connectivity, so it has to be flashed using the device's web-based uploader.
It is also possible to
push data straight from HomeAssistant
- which allows you to create automagically updated dashboards like this:
For less than the cost of a Meal Deal, this is a nifty little screen. The colours are bright, the screen dims to an acceptable level of blackness, the update speed isn't good enough to watch a movie but is good enough for a periodically changing dashboard. It would be lovely if the stock firmware was open - and didn't contain a hard-coded API key - but for this price I really can't complain.
