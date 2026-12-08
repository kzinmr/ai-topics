---
title: "Let’s make a theremin"
url: "https://blog.coredump.cx/p/lets-make-a-theremin"
fetched_at: 2026-12-08T10:00:22.070289+00:00
source: "lcamtuf.substack.com"
tags: [blog, raw]
---

# Let’s make a theremin

Source: https://blog.coredump.cx/p/lets-make-a-theremin

A theremin is an unusual musical instrument with a connection to the world of Cold War espionage. The instrument is played without touching the device; instead, the performer moves their hands toward or away from a pair of conductive surfaces to control volume and pitch. The following 15-second clip illustrates the general idea:
You can watch the entire performance on YouTube by following
this link
.
Invented in 1920, the instrument is an early example of capacitive proximity sensing, a technology now found in almost all modern touchscreens. As for the promised Cold War tie-in: its inventor, Leon Theremin, also designed a covert capacitive listening device —
The Thing
— that allowed the Soviets to spy on the US embassy in Moscow in the years following World War II.
The instrument itself is difficult to master but easy to build. Unfortunately, many of the schematics you can find on the internet are pretty dated and few explain what’s going on. To add insult to injury, some DIY kits available on the market are “fakemins” that use optical sensors instead of a real capacitive mechanism.
An early open-source design published in “Popular Electronics”, April 1955.
Today, we’ll build a rudimentary theremin-like instrument using a handful of modern-production parts and a single 5V power supply. We’ll cut corners, so the device won’t have the bowed-instrument timbre heard in the earlier video. But then, the interesting part isn’t sound synthesis, it’s sensing things from afar.
In a conventional theremin, the pitch control circuit consists of two R-C or L-C oscillators. The frequency of one of the oscillators is fixed; the other incorporates a large metal element that acts as an additional capacitor plate. Because this plate is surrounded by air, its nominal capacitance is very low: not many charge carriers can be shuffled back and forth before a significant electrostatic field builds up and starts countering the applied voltage.
That said, if you place your hand in the vicinity of the metal element, electrically charged molecules in your body will react to the weak electromotive force coupling through open air, momentarily reorient themselves, and partly offset the field, thus allowing more charge carriers to enter and leave the plate. This change in capacitance slightly slows down the oscillator in relation to the reference signal.
(If you have difficulty parsing this, I have a primer on capacitance and other core circuit concepts
here
.)
To keep the circuit easy to understand, we’ll construct the oscillators using Schmitt trigger inverters, a common type of glue logic available in through-hole and surface-mount packaging (
74HC14
,
74AHC1G14
, and so on). The fundamental design of the oscillator is shown below:
A simple Schmitt trigger inverter oscillator.
To understand what’s going on, assume that the capacitor is discharged at first. This puts the input of the inverter at a logical “0”, forcing it to output a high voltage level corresponding to “1”. This voltage gradually charges the capacitor through the feedback resistor, up until the input signal reaches the threshold for logical “1”. At that point, the output voltage flips to “0” and the capacitor begins to discharge, eventually causing the cycle to repeat.
Note that this circuit will not work with conventional inverters such as 74HC04, because these inverters can settle in a “forbidden” analog equilibrium halfway between the logic states. In contrast, Schmitt trigger inverters have a higher input threshold for the 0 → 1 transition and a lower threshold for 1 → 0, with no stable point in betweeen. I discuss the idea in more detail in an
earlier article on oscillator design
.
I’ll also remark that although this oscillator design is economical, it’s not very good: the thresholds are guaranteed to be different but are not controlled for during the manufacturing process and can differ from batch to batch. This makes it difficult to know how far the capacitor will be charging and discharging, and thus, to design for a specific oscillation frequency. That said, for our purposes, this is not critical; we’re eyeballing 100 kHz, and if your readings are vastly different, simply choose a different resistor value until you’re in the right neighborhood.
The entire schematic can be found below:
A basic pitch-only theremin circuit.
On the left, we have the aforementioned pair of oscillators; note that this part of the circuit can’t be assembled on a breadboard because long jumper wires will act as antennas, overwhelm the picofarad-range capacitor, and cause both oscillators to permanently lock onto the same frequency. For the same reason, you shouldn’t use two inverters on the same 74HC14 chip. Grab two separate chips and put them some distance apart on a neatly-organized perfboard or a mail-order PCB.
The pitch “antenna” must have a reasonable surface area; a single piece of thin wire won’t do. In a pinch, you can use a 12” section of copper pipe, a wrench, or a small stainless pan. Place the element at least six inches away from any conductive or static-dissipative work surfaces. Depending on the inherent capacitance of the item of your choice, you’ll need to adjust the potentiometer in the reference oscillator until the output frequencies are the same.
The oscillators produce two streams of zeroes and ones; these streams are then combined using an XOR (exclusive or) gate,
74HC86
. The gate outputs “1” if and only if the input values differ (0-1 or 1-0). To see what this achieves, consider a situation where the frequencies produced by the oscillators happen the same. If the signals are in-phase — if you always get two zeroes or two ones in tandem — the XOR output will hold at zero. If they signals are 180° out of phase, the output hold at “1”. Finally, if the signals have some intermediate phase offset, the output will be a train of high-frequency pulses that don’t vary over time:
Same frequencies, small phase misalignment.
But what if the frequencies are different? Well, the signals may start in-phase but will then necessarily drift out of alignment at a speed dictated by the difference in oscillation speed. This causes the duty cycle of XOR pulses to ramp up and down over time:
A 10% difference in frequencies.
If we apply a weighted moving average to this high-frequency pulse train, we obtain a slow waveform (dashed orange line). The closer the input frequencies are to each other, the longer it takes for the waveforms to come out of alignment and then snap back into phase. If the reference oscillator is running at 110 kHz and the antenna-side oscillator is running at 100 kHz, the dashed line will cycle at 10 kHz.
The mixer section of the schematic simply calculates the XOR of the signals generated by the oscillators and then runs the pulse train through an R-C lowpass filter. The filter gradually charges or discharges a capacitor through a resistor, effectively masking the high-frequency blips and outputting the averaged waveform.
After the XOR and filter stage, the waveform is fed into an op-amp voltage follower. That signal is then supplied to a small, run-of-the-mill speaker from my parts bin.
Yes,
of course
you want to hear some squeals! Here’s a quick demo of the circuit, with a piece of braided faucet hose doubling as the sensing element:
The oscilloscope shows the output signal from the pitch oscillator; you can see the frequency change slightly as my hand moves.
To make the sound of the theremin less grating, we could do more output filtering with a higher-order lowpass filter followed by an amplifier. Alternatively, we could modify the oscillators to output sine waves and mix them in a more analog way.
This day and age, it’s also possible to lean all the way into digital: instead of a pair of oscillators, we could have a single sufficiently fast MCU driving the “antenna” R-C circuit, measuring the time needed for the voltage to change on a separate “sense” pin. The advantage of this method is that it allows the circuit to self-calibrate on power-on, eliminating the need for potentiometers. Another perk is that you have full freedom with audio waveforms, so the instrument could be changed into a more versatile synth featuring a theremin-style input scheme.
Proper theremins also have a volume control element; the element is usually perpendicular to the pitch antenna and operated at a different frequency to minimize interference. In an MCU-based instrument, both elements can be driven and monitored the same way. In an analog version, the audio-frequency signal obtained from the volume circuit could be fed through a lowpass filter that attenuates high-pitch signals (nearby hand positions) more than low-pitch ones (distant hand positions). This variably-attenuated waveform could be then averaged to obtain a steady signal to drive a voltage-controlled amplifier.
If you liked the article, you’ll enjoy
The Secret Life of Circuits
. It’s a richly illustrated, lucid introduction to electronics — from the physics of conduction to embedded system programming. It features 290+ color diagrams, 420+ pages of original content, and zero AI.
I write well-researched, original articles about geek culture, electronic circuit design, algorithms, and more. If you like the content, please subscribe.
