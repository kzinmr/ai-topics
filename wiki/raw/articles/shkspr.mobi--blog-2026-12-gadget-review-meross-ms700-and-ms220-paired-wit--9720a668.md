---
title: "Gadget Review: Meross MS700 and MS220 - paired with MSH450P"
url: "https://shkspr.mobi/blog/2026/12/gadget-review-meross-ms700-and-ms220-paired-with-msh450p/"
fetched_at: 2026-12-02T10:00:17.792847+00:00
source: "shkspr.mobi"
tags: [blog, raw]
---

# Gadget Review: Meross MS700 and MS220 - paired with MSH450P

Source: https://shkspr.mobi/blog/2026/12/gadget-review-meross-ms700-and-ms220-paired-with-msh450p/

I've been
reviewing Meross Smarthome products
for a few years - so I was intrigued when they offered to send me their new hub and a couple of gadgets to review.
Sadly, I don't think I can recommend these products. They're poorly designed, unpleasant to use, and don't integrate well with Home Assistant. Let me take you through them and why I find them so disappointing.
The MSH450P is a smart-hub specifically for Meross products. Why? Shouldn't everything be using ZigBee or WiFi by now? No one wants to plug in yet-another hub into a crowded cupboard. Instead, it can
only
speak Bluetooth and 433MHz. Why? Bluetooth range is OK, but can't integrate with a mesh for longer-distance communication. 433MHz has range - but only one-way communication. You can't send messages to a device; only receive from them.
As HowToGeek put it "
433MHz is the smart home technology you forgot about
". I've no idea how secure it is either.
In fairness, the Hub is well designed. It has an Ethernet connection if you want more stability than WiFi. It takes USB-C for power, so you don't need a proprietary dongle. It has a speaker with decent enough volume, so it can alert you.
It also acts as a "Matter Hub" - in that it will expose its devices to a Matter enabled controller on your network. After a bit of fiddling, I managed to get my Alexa to see the devices. Mostly. More on that later.
There's voice alert built in to the hub. The English voice sounds weird and cuts off before it finishes speaking. Although you can change the volume, you can't change the tone or the voice. It is harsh and unpleasant. It pronounces "Meross" like "Morose" - which is unintentionally funny.
Oh, and there's no battery in it.
Basically, this device shouldn't exist. Small sensors should use modern mesh technology designed specifically for smarthomes.
Where's your front door? For anyone living in a house, not a flat, it is probably outside. Would you want a doorbell which is
for indoor use
only? Probably not. Perhaps it is handy to have a doorbell on your toilet's door to see if anyone is inside before you go barging in?
It is a lumpy and unbalanced device. I've no idea why there's a big gap on the back, nor why there's a weird translucent nodule protruding from it.
The picture of the bell is indistinct, which is unfortunate as there's only a very small area which can actually be pressed.
The noise it makes is… cheap. There's no other word for it. The speaker emits a series of pitiful bleeps and bloops. While there are a few different chimes to choose from, they all sound pretty dire.
There's a magnetic sensor built in - along with a small magnet. This can be used to tell if a door is open or closed.
Quite why this doesn't recharge with USB-C is anyone's guess. How easily can you find a CR123A battery in your corner shop?
The small magnetic sensor does work fairly well and pushes alerts through the Meross Android app.
Similarly, it has a vibration sensor. I
think
this is so you can tell if someone is knocking at your door (or kicking it). There's adjustable sensitivity and, again, the alerts come through quickly.
It comes with two small pieces of double-sided sticky pads. The device is relatively light, but the lump on its back means it'll be easy to pry off from the wall. The magnet needs to go on the same side of the door as the doorbell. So anyone breaking in can just hold a small magnet to the device to stop the alarm going off. It's just a really bad design all round.
A weird mish-mash of a device. It has:
Temperature and humidity sensors
Monochrome display screen
Four buttons
Vibration sensor
Pick the device up and the screen turns on for a few seconds. The screen is clear and reasonably bright, but very small so you don't get much information on it. Meross promote this like a remote control:
It is boxy, lumpy, and doesn't fit well in the hand.
The lump appears to be just for the large battery. The plastic is a mix of smooth edges and harsh corners. Compared to something like a Fire Stick remote, it feels unusual and uncomfortable to hold in the hand.
The vibration sensor reacted quickly. Whenever I picked it up, it displayed "Screen 1 Button 1" with no obvious way to change it.
In theory you can hook the buttons up to various actions - but the Meross app only lets you trigger other Meross devices. So if you have a Meross light, you can turn it on via the button.
The temperature and humidity sensor seems accurate enough - and you can set triggers based on them. So it can turn on a fan if the temperature is too high. But you can't get it to make an announcement or send an alert to app, so it is fairly limited.
The Android app has a lot of options. They're mostly well laid out, but you can't change many of the settings unless you first press a button on the device.
So I found myself scuttling from room to room to activate the sensors before making changes.
The app doesn't look or act like a typical Android app. The interface is small and cluttered. To be fair, there are a
lot
of options to fiddle with. These aren't opinionated devices - you can customise them extensively.
As mentioned, you can set up some extremely limited triggers within the app.
For anything more complicated, you need the…
Mixed. Some functionality simply didn't work - I couldn't get the humidity readout working.
But I was able to get Alexa to take specific actions when I pressed buttons.
So that's a bit better than the official app.
There's only an
unofficial Meross integration for Home Assistant
. It hasn't been updated for a while and doesn't support these devices - other than to show their battery level.
I tried to get Alexa to share the Hub via Matter to see if Home Assistant could pick it up. That
could
be my weird set up. But, either way, Meross should play nicely with the enthusiasts in the Home Assistant community.
I struggle to see who these devices are for. Bluetooth and 433MHz devices are rare and, in any case, the hub only works with Meross's products - so you're locked into their ecosystem.
The buttons on the devices aren't very nice to use. They're small and have poor definition on the labels. The sounds from the speakers in both the devices and hubs is genuinely unpleasant.
If you have an existing smarthome via Alexa or Home Assistant, these don't integrate well with either.
Do you live with multiple people? Perhaps you want to give someone access to the sensors but not let them change any settings? Tough.
There's no sharing of Meross devices
- you have to give other people full admin access.
They're relatively cheap - each device is around £20. There's a discount if you buy them together with the hub. But given you can buy ZigBee devices for the same price or cheaper, it's hard to recommend getting the Meross proprietary ones.
If you're already bought in to their ecosystem but want a new hub, this might be right for you. Even then I think I'd recommend replacing everything with vendor agnostic technology.
