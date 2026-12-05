---
title: "Cursed circuits #7: incandescent gain control"
source: "https://blog.coredump.cx/p/cursed-circuits-7-incandescent-gain"
blog: "lcamtuf.substack.com"
date: 2026-12-05
type: article
scrape_status: "manual-recovery (blog-ingest unsaved)"
---

# Cursed circuits #7: incandescent gain control

Source: https://blog.coredump.cx/p/cursed-circuits-7-incandescent-gain

In the early days of electronics, incandescent lightbulbs had uses beyond producing light. For example, if you flip through a sufficiently old textbook, you might spot a miniature lightbulb in the schematic for the Wien bridge oscillator, a simple circuit that produces sine waves.
What’s harder to come by is a good explanation of what the component was supposed to achieve. It’s one thing to describe its function in a word or two; it’s another thing to show what’s going on behind the scenes.
Dimly-lit miniature lightbulb. Photo by author.
Before we proceed, a word of caution: you’ll need a grasp of basic circuit terminology and the principles of signal amplification. If you made it at least halfway through
The Secret Life of Circuits
, you should be all set. Otherwise, it might be best to start with the following articles:
For the youngest readers out there, we should probably start with a bit of history: before the advent of CCFL and LED lightbulbs, most household lighting used a thin tungsten filament kept under vacuum in a glass envelope and then heated to a bright glow by the flow of electricity.
In LEDs and CCFLs, the conductivity of the light-emitting medium increases sharply with the applied voltage; for this reason, both technologies require additional current-limiting circuitry to prevent overheating. In contrast, in a tungsten wire — or really, in any metal — the conductivity drops as the material heats up. This allowed incandescent lightbulbs to be electrically simpler: the filament could tolerate fairly substantial voltage fluctuations without blowing up.
We can illustrate the effect by gradually increasing the current supplied to a small indicator lightbulb rated for 6 V (
product link
). As we do this, we record the voltage needed to push the charge carriers through. This produces the V-I plot shown below. It also allows us to calculate the effective resistance resistance of the filament from Ohm’s law (
R = V/I
):
Filament resistance in function of current. By author.
This tells us that when cold, the filament has a resistance of about 5 Ω; as it heats up due to the flow of charges, the value increases more than tenfold, to about 70 Ω.
This change is not instantaneous; it takes a moment for the filament to heat up or cool down. We can observe this effect on the following plot, in which the current supplied to a hot filament is abruptly reduced from about 70 mA to 5 mA at the “zero second” mark. Past that point, the voltage needed to push 5 mA through the device tapers off gradually as the lightbulb cools down:
Filament cooldown measurements, by author.
In a physically larger lightbulb, the process can slower by an order of magnitude.
If you’re wondering what this has to do with electronics, I’m about to get to the point!
In many types of electronic devices, it’s desirable to automatically adjust the amplitude of an input signal. For example, a voice recorder needs higher microphone amplification in quiet environments, but must reduce sensitivity to avoid clipping when things get loud. This is known as
automatic gain control (AGC)
; in modern devices, it’s usually done using specialized voltage-controlled or software-programmable amplifiers, often prepackaged into chips.
Of course, in the olden days, you had nothing of the sort. You needed to improvise, and the simplest improvised approach was this:
A rudimentary lightbulb + resistor signal attenuator.
For now, think of the lightbulb as a constant resistance. Further, assume the signal source can supply reasonable currents and that there’s no appreciable loading on the output leg. Under these conditions, the circuit is a straightforward two-resistor voltage divider. There’s a common current flowing through both components, dictated by the applied signal voltage and the combined series resistance:
I_{comm} = \frac{V_{signal}}{R_{total}} = \frac{V_{signal}}{R_{bulb}+ R_{fixed}}
From Ohm’s law, this common current produces a voltage drop of
V = I
comm
· R
fixed
across the bottom resistor. This voltage is what’s seen on the output leg. Combining the equations, we get:
V_{out} = V_{signal} \cdot { \frac{R_{fixed}}{R_{bulb} + R_{fixed}} }
If the input signal stays near 0 V, there’s not much current flowing through this path, so the filament in the lightbulb stays cold. This keeps
R
bulb
low, keeping the denominator of the fraction in check and thus producing a multiplier closer to unity.
As a practical demonstration, if we use a 10 Ω resistor along with the miniature lightbulb from the earlier experiment, and if we supply an input signal that swings to 500 mV at 1 kHz, the filament will be heated only slightly, bringing
R
bulb
to about 9 Ω. The resulting multiplier is about 1/2; in other words, the output signal is attenuated by a factor of 2. This is shown in the following oscilloscope trace:
Lightbulb + resistor attenuator, response to a 500 mV input signal.
In contrast, if the input signal begins to swing all the way to 5 V, the filament begins to glow and
R
bulb
reaches about 57 Ω, resulting in 7× attenuation on the circuit’s output leg:
Lightbulb + resistor attenuator, response to a 5 V input signal.
This isn’t exactly automatic
gain
control — there’s no voltage gain possible with a voltage divider — but it’s still pretty darn neat: we achieved variable attenuation that compresses high-amplitude signals without impacting low-amplitude ones nearly as much.
To build a more practical amplifier with automatic gain control, we start with a conventional op-amp voltage follower:
A simple voltage follower.
If you’re unfamiliar with op-amps, I recommend flipping back to the
earlier article on signal amplification
; explains the circuit’s operating principle and the underlying math. That said, in a nutshell, an op-amp is a device that calculates the difference between the voltages on its input legs (
V
in-
and
V
in+
), multiplies the result by a big number (often around 1 million), and then presents the amplified difference as a voltage on the output leg.
Simplifying a bit, because of the huge amplification factor, any noteworthy difference between
V
in-
and
V
in+
sends the output voltage toward one of the supply rails; the device can only output intermediate voltages if
V
in-
≈  V
in+
. This tells us that in the above circuit, the only stable state is
V
out
≈  V
in+
.
The circuit can be turned into a voltage amplifier by placing a two-resistor voltage divider in the feedback loop. This makes
V
in-
equal to a resistor-dependent fraction of
V
out
, thus forcing
V
out
to swing proportionately higher to reach the equilibrium condition of
V
in-
≈ V
in+
:
A non-inverting voltage amplifier.
For example, if the voltage divider halves the
V
in-
signal, V
out
will need to swing to about 2 ·
V
in-
for the equilibrium to hold.
As discussed earlier, the multiplication factor for a simple two-resistor voltage divider is
R
g
/ (R
f
+ R
g
)
.  This means that
V
out
is multiplied by the inverse:
(R
f
+ R
g
) / R
g
= 1 +
R
f
/ R
g
. That’s the circuit’s signal gain.
Now, for the final trick — let’s choose
R
f
= 33 Ω and replace the bottom resistor with a lightbulb:
Op-amp with lightbulb gain control.
As before, the signal gain in this circuit is 1 +
R
f
/ R
bulb
. If the output of the op-amp doesn’t stray far from 0 V, there’s not much lightbulb current and the filament stays cold. This keeps
R
bulb
low and chooses high signal gain:
Lightbulb-limited op-amp, 100 mV input signal.
In this oscilloscope trace, a 100 mV input signal is amplified to about 620 mV (6.2×). From this figure, we can work out that the filament has a resistance of about 6 Ω.
For comparison, here’s what happens if we increase the amplitude of the input signal to 2 V:
Lightbulb-limited op-amp, 2 V input signal.
In this instance, the signal is amplified to about 3.65 V — a gain of only 1.8×, implying hot filament resistance of circa 40 Ω.
This brings us to the circuit mentioned at the beginning of the article: an interesting, oscillator with a remarkably low component count that uses a lightbulb as a gain stabilization mechanism.
The basic idea is shown in the schematic below:
The architecture of a Wien bridge oscillator.
This arrangement is best viewed as a non-inverting voltage amplifier circuit in which the output is looped back onto the input leg after passing through a bandpass filter. A bandpass filter can be modeled as an R-C lowpass filter followed by a matched R-C highpass.
If you don’t know what this means,
this article
should help. Otherwise, I’ll spare you the math; the important point is just that a lowpass filter passes low frequencies largely unmolested, but progressively attenuates and shifts the phase of sine-wave signals above a certain design frequency. A highpass does the opposite, attenuating low frequencies with an inverse phase shift.
If the two filters are stacked together to form a bandpass filter, there is some center frequency at which the attenuation is the lowest and the phase shifts introduced by both stages cancel out. At this frequency, signals can pass from
V
out
to
V
in
+
with the least amount of interference, forming a frequency-selective positive feedback loop.
The problem with this circuit, however, is that even at the center frequency, the feedback signal is attenuated to some extent; for oscillations to start and then continue, we need to use a voltage divider on the negative leg of the op-amp to introduce some non-trivial gain. On the flip side, once the oscillations start, we don’t want their amplitude to keep growing forever, as that would result in a distorted and clipped waveform instead of a nice sine. This, as you might be guessing, is where the lightbulb AGC section comes into play.
Of course, you should never do that! Lightbulbs are inefficient and tend to burn out. But you gotta marvel the ingenuity.
Some related articles you might like:
I write about
electronics
,
math
,
geeky history
,
philosophy
, and more. If you like what you see, please subscribe.
