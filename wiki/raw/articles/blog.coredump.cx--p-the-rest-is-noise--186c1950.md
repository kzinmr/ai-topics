---
title: "The rest is noise"
url: "https://blog.coredump.cx/p/the-rest-is-noise"
fetched_at: 2027-01-01T10:00:36.016659+00:00
source: "lcamtuf.substack.com"
tags: [blog, raw]
---

# The rest is noise

Source: https://blog.coredump.cx/p/the-rest-is-noise

Computation is deterministic: there’s no mathematical problem whose outcome depends on chance. If you’re in a contemplative mood, this is an interesting challenge to some techno-rationalist beliefs about the universe; more practically, it means that computers need outside help to generate outputs that are meant to be unpredictable to adversaries, be it for online games or big-ticket cryptography.
Sometimes, it’s enough to assume that certain input events, even if not random
per se
, are unpredictable in the aggregate. A computer may be instructed to collect the precise timings of keystrokes, mouse movements, or network packets; these timings can be then mashed together and used as a seed. That said, this isn’t always so simple; for example, datacenters are largely devoid of human-injected entropy. To solve this problem in a more robust way, we build specialized circuitry that measures analog fluctuations inherent to certain physical phenomena.
This can be done in a number of expensive and overengineered ways, but “budget” random signals are useful for more prosaic reasons too. For example, in the
previous article
, we talked about sound synthesis using sinusoidal, triangular, and square waveforms. In analog synthesizers, stochastic hiss-like signals also have their place: they’re what you need for the
pssh
in
ba-dum-pssh
.
In today’s article, we’ll talk about a robust and inexpensive way to generate noise without exotic sensors or other unusual components.
In the article, I use
noise
to refer to signals that change over time in ways that are unpredictable and free of obvious bias. In this sense, phenomena such as mains hum, microphone feedback, or radio interference don’t count: they’re undesirable but not useful as sources of entropy.
Even with this constraint in place, we can still classify noise based on the average magnitude of signal changes and their nature over time. The three most common, named flavors of audio noise can be listened to in the following clip:
The first sample —
white noise
— sounds like old-school AM or FM radio static: not unpleasant, but with a distinctive high-frequency component. In contrast, in the second example —
pink noise
— these high frequencies are attenuated, producing a sound reminiscent of a fast-flowing river. Finally, in
Brownian noise
, the attenuation is even stronger, an effect akin to ambient road noise or wind.
In white noise sampled at discrete time intervals, the voltage readings are independent of each other; that is to say, a sequence of four zeroes is just as likely to be followed by another zero as by 32,767. In other words, any rate of change is equally possible; all frequency components have the same odds. If we use the
Fourier transform
to deconstruct a recording into sine waves running at equally-spaced frequencies, the average amplitude of every constituent sinusoid should be about the same, so the signal has constant intensity per hertz.
Assuming a 16-bit signed audio stream, you can generate pseudorandom white noise the following way:
This is just to illustrate the idea. We’re not using true randomness: despite its name, the C library function
random()
is entirely deterministic. That said, it’s designed to return a sequence of values that’s indistinguishable from uniform randomness under common statistical tests — or when listened to by a human.
Side note: the randomness that underpins white noise doesn’t need to be uniformly distributed; it’s the lack of temporal correlation that matters. A random number generator that only produces even numbers, or that returns uncorrelated but normally-distributed (Gaussian) values, can still produce a flat spectral image.
With this out of the way, let’s jump ahead to the third and final example in the video. Brownian noise differs from the earlier example in that the values are not entirely independent: the change from
t
to
t + 1
is random but can’t exceed a certain preset amount. If we denote this limit as
d
, the maximum swing for rapid fluctuations spanning one time unit is
1 · d,
the maximum across two time units is
2 · d
, and so forth. This proportional relationship between period and attainable signal swing means that in the Fourier view, the amplitude at 10 Hz will be, on average, equal to one-tenth of what we see at 100 Hz.
Brownian noise can be produced in a variety of ways. In software, we can implement it as a random walk that starts at zero and then adds or subtracts a small delta in each step:
To prevent the value from drifting too far from zero, we incorporate small decay factor (0.999) that gently pulls it back over time.
In an analog signal pipeline, the simplest way to produce Brownian noise is to take white noise from a physical source and run it through a first-order R-C low-pass filter that kicks in a bit shy of the range of frequencies we’re interested in. For example, for audio (very generously, 20 Hz to 20 kHz), we could use an R = 1 kΩ / C = 10 µF filter with a corner frequency of 16 Hz. In an
earlier article on signal filtering
, we showed that such a filter will attenuate sine-wave signals in its “stop band” in proportion to their frequency. This is akin to multiplying the constituent amplitudes by 1/
f
.
At this point, some readers may be confused: in the video, I labeled Brownian noise as 1/
f
2
, not 1/
f
. This regrettable convention has to do with the tradition that came from the world of telecommunications, where signals are often described in terms of the
power
they can deliver to a load. In many cases,  power has a quadratic relationship to voltage; for example, for resistors, we have
P = V
2
/
R
. It follows that if the supplied voltage is multiplied by 1/
f
, this has the effect of multiplying power by 1/
f
2
.
This brings us to the in-between case in the video: pink noise, which follows the 1
/f
power formula. This implies that the voltage changes with 1/√
f
. Pink noise is common in physical systems but awkward to deal with in digital and analog signal processing because we almost always manipulate voltages. In the voltage realm, applying simple rate-limiting to white noise gets us straight to a 1/
f
2
power spectrum, with no fractional step in between.
Because of this, pink noise is usually approximated if it can’t be procured from a physical source. For analog circuits, a conceptually simple method is to split white noise into several progressively attenuated copies, pass each copy through a different low-pass filter, and then sum the results. The following diagram illustrates the idea by using 1×, 0.1×, 0.01×, and 0.001× signal copies and R-C filters with corner frequencies of 160 mHz, 16 Hz, 1.6 kHz, and 160 kHz:
A crude approximation of a 1/
√
f response curve.
The effective amplitude of the summed signals produced by the parallel R-C filters is represented by the purple curve; in the target frequency range captured in the plot, it follows the intended “fractional order” curve reasonably well.
In software, pink noise can be constructed by summing white noise streams of equal amplitudes that update at successive power-of-two intervals (1, 2, 4, 8, …). For audio, about ten streams are enough to produce a passable effect. A simple implementation is shown below:
This is known as the Voss-McCartney algorithm. Fun fact: if you instead use a linear progression of update intervals (1, 2, 3, 4, …), and sum more streams, you get Brownian noise (albeit in a computationally inefficient way).
Right. We talked at length about attenuating white noise, be it in software or with analog circuitry, but we still don’t have a good hardware-based source of it in the first place.
In theory, the task is easy: all electronic components, including resistors and plain copper wire, are to some extent noisy because of random thermal fluctuations and the discrete nature of conduction; all we need to do is to build a sufficiently beefy amplifier. Alas, in practice, most of these phenomena are weak enough that they’re easily overcome by interference from power supplies, wi-fi routers, household lighting, and so forth. You can go ahead, but unless you pay considerable attention to PCB design, supply filtering, and circuit shielding, you can’t be sure that you’re amplifying the real deal.
An interesting exception to this rule is avalanche noise produced in higher-voltage Zener diodes. Zener diodes are manufactured to exhibit precisely-calibrated reverse breakdown voltage when connected backwards; this makes them useful as voltage references and circuit protection devices. In diodes designed for reverse breakdown voltages of about 7 V or more, electrons are energetic enough that when they cross the junction in reverse bias, they routinely knock additional charge carriers into the conduction band — a cascade that results in macroscopic current bursts that add up to wideband noise that’s several orders of magnitude “louder” than usual.
The only disadvantage of this way of generating noise is that the diode requires a bias voltage higher than customary in modern portable electronics. That said, because the average current is low — just a milliamp or so — this elevated voltage can be generated with a simple and clean capacitor-based charge pump (I cover charge pumps in an
earlier article
).
Assuming that we have a good supply of somewhere around 11 to 16 V, the following circuit can be used to amplify audio-frequency avalanche noise of a
BZX79-C10
diode, driving a speaker if so desired:
A simple avalanche noise generator.
The design is a nearly textbook implementation of an AC-coupled, single-supply voltage amplifier configured for a gain of about 500× in the bulk of the audio band (about 100 Hz to 20 kHz). The approach should work with almost any modern op-amp that has a bandwidth of at least 10 MHz; I used
MCP6022
, but
OPA2323
is another fine choice.
Note: if the above description of what the circuit does sounds cryptic, I have an accessible primer on op-amp circuits
here
.
There are other approaches we could take if we wanted to save a buck or two; for example, the current flowing through the resistor-limited Zener diode could be fed directly into the base of a bipolar junction transistor, and some online sources take this route. That said, the circuit featured in this article doesn’t require precise biasing and isn’t fussy about supply voltages, so at low frequencies, it’s probably a better pick.
A photo of the circuit assembled on a breadboard.
The following audio sample is a live recording of the output. Please note that it’s a live capture of the sound produced by a small speaker, so some frequencies are attenuated as a matter of mechanical constraints:
I write original, in-depth articles about electronics, recreational mathematics, philosophy, and history. If you like what you see, please subscribe.
