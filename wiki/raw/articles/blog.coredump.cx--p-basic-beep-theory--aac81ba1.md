---
title: "Basic beep theory"
url: "https://blog.coredump.cx/p/basic-beep-theory"
fetched_at: 2026-12-19T10:00:22.038874+00:00
source: "lcamtuf.substack.com"
tags: [blog, raw]
---

# Basic beep theory

Source: https://blog.coredump.cx/p/basic-beep-theory

On this blog, we covered audio-related topics more than once. On the more theoretical side, we discussed
microphone circuits
,
analog oscillators
,
R-C filters
, and more. As for hands-on experiments, the following posts are probably fun to read:
Today, I’d like to take a brief look at sound synthesis: a simple idea that left an indelible mark on a big chunk of pop culture. Up until the 1970s, most music relied on traditional string, percussion, or wind instruments. But then, this happened:
(If you want a more modern example, you might enjoy
Helen Marnie
.)
Early electronic synthesizers produced complex, hitherto-unheard tones with nothing more than a couple of voltage-controlled oscillators working in tandem. Today, the same principles can be tapped into in software — and that makes it easier than ever to uplevel your beep-making skills.
If you’re interested in electronics, you have probably encountered the following wave shapes:
Sine, triangle, sawtooth, and square waveforms.
Let’s choose a timing variable
t
and normalize it so that one cycle of the desired waveform corresponds to an increment of 1. With this assumption in mind, the value of the sine waveform at any chosen
t
can be trivially calculated with the following C code:
A triangle wave is quite similar, except it travels back and forth in a straight line between a positive and a negative peak. We can model this motion thusly:
A sawtooth wave is even simpler. It increases monotonically from the lower to the upper bound, then resets:
Finally, a square wave jumps between two values, with nothing in between:
In analog electronic circuits, variable-frequency square waves are the easiest to produce. They can be generated using a variety of simple relaxation oscillators; I give an example of a rudimentary example with voltage-based frequency control in an
earlier article
.
A high-fidelity triangle wave can be obtained by integrating a square wave — or, in plain language, by supplying a constant charging current to an output capacitor while the square waveform is at its positive peak, and a constant discharging current while it dwells at the negative peak. An example of an integrator circuit is discussed in
this article
. The same architecture can be used to produce sawtooth waves; all we need to do is let the discharge current be much higher than the charging current — say, by incorporating a diode that’s reverse-biased during the charging cycle and forward-biased when the input signal changes polarity.
A bit surprisingly, true adjustable-frequency sine waves are trickier to make. The shape can be approximated reasonably well in a couple of ways, not the least of which is integrating a square wave twice. That said, this day and age, there’s little reason to take the analog route; even if you’re building a standalone musical instrument, many sub-$1 microcontrollers are equipped with digital-to-analog converters or pulse-width modulation subsystems that can be used to produce arbitrary analog waveforms with excellent linearity, minimal energy footprint, and few external components.
Right. We talked about waveforms; let’s find out what they actually sound like:
In electronics, there is a tendency to portray the sine wave as the only “real” waveform; this is because sine waves are ubiquitous in nature and fairly easy to analyze, and because other signals can be deconstructed into sums of sines. That said, not only is this view too reductionist — we can build mathematically equivalent domains where only square waves are “real”  — but it’s also not how we perceive sounds. None of the tones in the videos feel like complex combinations of notes. They’re all monophonic beeps.
In the video, all samples have the same numerical amplitude. The sine wave sounds very quiet — barely audible at 100 and 200 Hz — and has the most muffled and arguably uninteresting timbre. Triangle wave is a bit louder and more airy, but still fairly low-key. In contrast, the asymmetric sharp edge of the sawtooth wave makes a huge difference and gives it an interesting, gritty sound. Meanwhile, the square wave is just the classic, clean computer beep.
Because of its organic buzzing sound, the sawtooth wave is the workhorse of sound synthesis. On its own, it’s not particularly pleasing, however, so the first thing we can try is to take the edge off by running the waveform through a low-pass filter:
The filter simply limits the rate of change for the output voltage, rounding the sharp falling edge at the end of every cycle. The simplest analog low-pass filter can be implemented with a single resistor and a capacitor. In software, the same rate limiting technique can be realized as follows:
You can change 0.2 to another value; choosing 0 renders the entire loop equivalent to
out[i] = out[0]
— i.e., it prevents any signal change. In the same vein, setting it to 1 simplifies the expression to
out[i] = in[i]
, allowing signals to pass through with no rate limiting. Intermediate values have in-between rate-limiting effects.
So far, we’ve made the beep a bit more pleasant to listen to, but we haven’t really gotten closer to anything marketable.
This brings us to the most important trick in the synthesizer playbook: modulating the waveform with a slower-changing signal produced by another portion of circuitry (or another software algorithm). The first thing we can try is generating an
envelope
: a slow pattern that ramps up the amplitude (loudness) at the beginning of the note and then allows it to taper off toward the end. In software, this is a matter of scalar multiplication of two time sequences. In an analog circuit, we can achieve the same effect by varying the control voltage supplied to a variable-gain amplifier.
An example envelope can be listened to in the first part of the video below:
The other two notes in the video demonstrate frequency modulation, in which the speed of the primary oscillator is tweaked by a slower-running
low-frequency oscillator
(LFO). In software, we can do this by changing the per-sample stepover of the timing variable
t
. In an analog circuit, we would use a voltage-controlled primary oscillator steered by the LFO.
The video uses a sawtooth wave for the base tone in all three examples, but demonstrates two types of modulating waveforms: sine and square. Sine modulation results in more of a warble; square wave produces a trill.
In an article on
resonant R-C filters
posted on this blog back in 2024, I noted that passive low-pass and high-pass filters exhibit a very gradual transition between “pass” and “stop” frequencies. This is often unwelcome: we’re typically interested in preserving some frequencies and rejecting others, with no need for halfway states in between. A way to alleviate the problem is to build an active filter with a frequency-selective positive feedback loop. This loop effectively increases gain near the critical region of the frequency response curve, giving it a sharper knee followed by a more definite transition into the “stop” region.
I also noted that if the amount of positive feedback is high, the filter will exhibit self-resonance around that critical feedback frequency: the filter’s input will feed on echoes of the output waveform even after the external stimulus ceases. This is
usually
a bad thing, but it can be used creatively in audio synthesis by adding an ethereal echo to the note:
This resonant effect tends to be more interesting when implemented with analog circuitry than when done in software; this is because the feedback loop amplifies some amount of circuit nonlinearities and noise, giving the resonance a less predictable and more organic vibe. A digital version is sterile unless you artificially inject PRNG noise or otherwise sabotage the math.
The parameters of the filter — its center frequency and the Q factor — can be modulated the same way we can modulate the amplitude or the frequency of the primary oscillator. Other interesting effects can be obtained by combining several waveforms to produce polyphonic chords (some of which will sound better than others — a learned cultural preference), or by mixing a modulated signal with a phase-shifted copy of itself. But I think it’s wise to wrap up here: I don’t want to overwhelm the readers with synthesizer theory if the goal is just to make computer beeps a bit less bleak.
I write original, slop-free articles about
electronics
,
math
,
history
,
philosophy
, and more. If you like what you see, please subscribe.
