---
title: "Dragon Labs CR-8 8-channel SDR is great for RF experiments"
url: "https://www.jeffgeerling.com/blog/2026/dragon-labs-cr8-sdr/"
fetched_at: 2026-12-12T10:00:17.395126+00:00
source: "jeffgeerling.com"
tags: [blog, raw]
---

# Dragon Labs CR-8 8-channel SDR is great for RF experiments

Source: https://www.jeffgeerling.com/blog/2026/dragon-labs-cr8-sdr/

This is the Dragon Labs CR-8. It's a receive-only 8-channel SDR designed for coherent phase-aligned reception, meaning you can use it for RF direction finding (wayfinding), diversity reception, and other interesting RF experiments.
The
CR-8 is on Crowd Supply
right now for $650 (crowdfunding caveats apply), and Dragon Labs sent a board to me a few months ago for testing.
But quick aside: if you're new to the world of SDR (Software Defined Radio), start with an RTL-SDR. A good starter kit with
one
radio is
$50 on Amazon
, and if you grow tired of the hobby, you won't have buyer's remorse (especially since the things are so darn useful!).
This blog post is a lightly edited transcript of today's video on my YouTube channel:
The board is a good value (on a per-channel basis) compared to most other multi-channel SDRs available to the general public; here's the feature comparison chart from the Crowd Supply page:
Hardware Specs
What do you get for $650?
For all the specs,
check out the Crowd Supply page
. I don't believe the CNC enclosure ships with the base model you can purchase right now, though it is pictured on the page.
This board was designed by the creator of the popular
SDR++
software, as an offshoot of
this thesis paper
. The paper has a
ton
of background on the board design (and multi-channel SDRs in general).
The board is designed with a stable TCXO and stability to keep the 8 channels phase-locked down to sub-nanosecond levels. This is what allows for interesting techniques like beamforming and diversity reception.
The board warms up substantially over time, and
temperature affects frequency
, so it's a good idea to re-calibrate once the board is warm (the Wayfinding Demo app I was provided has a button for this purpose).
But for ultimate stability, an external reference (most often a GPSDO) can be used, plugging its outputs into the 10 MHz and 1 PPS SMA reference inputs.
If you don't care about phase and coherent RF signals, you can also just use the 8 individual tuners separately. At my house, I have two RTL-SDRs receiving different frequencies for weather and power monitoring. The CR-8 could do that, plus ADS-B, plus FM radio, and more, all through one USB-C connection. It would certainly be a cleaner setup than
this
!
Test Setup
At my desk I plugged in eight
Krakentennas
. These are phase-matched antenna sets from KrakenRF
. Technically, they're made to match up with a 5-channel
KrakenSDR
, but this was the quickest way to get a full set of high quality receive antennas.
Convenience comes at a price: I paid
$500
for two sets. You could make your own, but these are pre-crimped at the right lengths, and include strong magnetic bases for mounting on a car roof or metal plate. The ends also telescope to better tune different frequencies.
For power, I tested a few different power supplies, and found the board uses between 2-10W depending on how many channels are active. It has a separate USB-C power input, since many computers won't supply adequate power over all their USB-C ports.
My Mac was having issues (for some reason only 5-6 of the 8 channels would work at a time, and they were not in phase at all), so I switched gears to my Framework 13 laptop running Ubuntu 26.04:
I tested the Wayfinding Demo app provided by Dragon Labs, and after calibrating with a reference frequency (see the centered dot above), I tuned in a local FM broadcast radio station. When starting out, it's easiest to choose RF sources that transmit continuously, and the FM stations in St. Louis have incredible signal strength compared to many other sources.
I also tested the nightly build of SDR++, which supports the CR-8 out of the box, and it worked fine with one channel at a time. Support for GNU Radio, SoapySDR, and SatDump are coming, and other SDR apps may add support, too.
One caveat: the radio firmware and board layout won't be open source because of NDAs. But: drivers, utilities, and integrations should be open source under GPL, and schematics will be made available, according to Dragon Labs.
Field Test
The main thing I wanted to do with this board is take it in my car and drive around to test whether I can find a radio signal using wayfinding.
I mounted the Krakentennas on my car's roof in a circular pattern, measured the diameter, and input that into the Wayfinding app. I put the CR-8 inside
this 3D printed enclosure
, powered it from a battery in the car, and plugged it into the laptop, which my Dad was holding in the passenger seat:
Their app didn't include an integrated view with a map and signal direction, so I threw Claude Opus 5.5 at it for a few minutes, and it came up with this:
We drove east on Gravois towards south St. Louis, and then up north along River Des Peres, to see how things worked, and as it turns out, the vibecoded estimate based on our short drive was only a few hundred meters away from the actual tower location!
I think with a little more effort toward refining the data, it could be even better—I didn't even realize
elevation
was already calculated for me! I based the map estimate code only on azimuth and very poor GPS motion estimates, leading to the off-to-the-right yellow marker above.
If the code accounted for elevation, and I used a
GPS with RTK
and a roof-mounted antenna, I could pinpoint the tower
much
more quickly.
STL Weather Radio
We switched gears to the St. Louis NWS radio station (
KDO89
), at 162.55 MHz. I thought it was on the same tower as KEZK-FM (102.5 MHz), but apparently it is not! The phased array quickly pointed us a bit northwest of the 'Supertower' location, and we found the tower behind a Walmart:
The CR-8 is sensitive enough to provide an accurate elevation angle (the rings around the plot, with the center straight up and the outer edge at the horizon), and when we drove up close to that tower, we found the antenna pretty high up the mast, as predicted!
Conclusion
In conclusion, the CR-8 offers a
lot
of possibility for $650. It's cheaper than a KrakenSDR (with 5 channels), but more expensive than a QuadRF (with 4).
The frequency range is on the lower end compared to more expensive options, so you can't measure Wi-Fi or microwave frequencies, but it's generous enough for GPS and some satellite work.
I think the board could find the best niche in the 'advanced amateur' use case: use 3-4 channels for single purpose receivers (ADS-B, rtl_433, and broadcast FM or TV), then the other 4-5 for phased array experiments.
Gone are the days you needed to be a three-letter agency to have access to accurate phased array receivers. Between the CR-8, KrakenSDR, and QuadRF, this tech is now squarely in the hands of the hobbyist.
