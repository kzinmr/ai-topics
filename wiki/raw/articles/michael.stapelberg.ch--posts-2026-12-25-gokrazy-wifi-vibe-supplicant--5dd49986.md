---
title: "My vibe-coded Go WiFi supplicant gets me online!"
url: "https://michael.stapelberg.ch/posts/2026-12-25-gokrazy-wifi-vibe-supplicant/"
fetched_at: 2026-12-25T10:01:02.474561+00:00
source: "michael.stapelberg.ch"
tags: [blog, raw]
---

# My vibe-coded Go WiFi supplicant gets me online!

Source: https://michael.stapelberg.ch/posts/2026-12-25-gokrazy-wifi-vibe-supplicant/

Table of contents
gokrazy is my Linux-based
Go appliance platform
for the
Raspberry Pi and other computers (PCs, Cloud VMs, other single-board computers,
…). On top of this platform, I have built and am running projects like
router7
, which runs my
25 Gbit/s FTTH
connection
, or
scan2drive
to digitize my incoming
paper mail, or
regelwerk
which
orchestrates my smart home automation devices with a few Go loops on top of
MQTT. For a long time, WiFi support was a gap on gokrazy: because all software
(except for the Linux kernel itself) is written in Go, parts of the Linux stack
that required C software were not usable. In this blog post, I want to tell you
about how the community originally made WiFi work (❤️) and how coding agents can
be used to implement a more durable solution (more WiFi standards, more device
support) from now on.
gokrazy WiFi history
When I started the project back in March 2017, I figured encrypted WiFi support
was impossible without using C software: the Linux WiFi stack requires a
“wireless supplicant”
in
userspace, meaning a program which implements the gnarly bits related to
cryptographic key exchange.
At that time, the only existing open source supplicants I could find were
projects like
iwd
or
wpa_supplicant
and after exploring them for a while I
concluded that supplicants are too complex (gokrazy issue
#13)
to re-implement from scratch
in Go.
Ethernet, then open WiFi (starting May 2020)
For a few years, gokrazy was mostly used over wired ethernet. Joining
unencrypted (open) WiFi networks was always stated as a theoretical possibility,
but in practice was not recommended / possible until 2020, when multiple puzzle
pieces came together:
Janis Streib
contributed support for
self-signed TLS certificates, see
gokrazy PR
#53
.
WireGuard
became more popular (and
part of the Linux kernel), thereby establishing another alternative for
secure updates over unencrypted WiFi.
I implemented connecting to open WiFi networks in May 2020, see
gokrazy
issue #57
.
The 2022-2026 era: firmware-provided supplicant
Way back on 2017-07-03,
Tony Kao
had already
shared a promising
discovery
:
Have you looked into directly using the nl80211 interface from the Linux kernel
and bypassing wpa_supplicant? I’ve done some search and these projects
seem promising and actively maintained:
And then, a day later:
Right, I’ve spent a few hours looking into this and apparently the BCM43438
on the RPi3 supports hardware WPA/WPA2 authentication at the hardware level,
but it seems no one has ever tried using it without wpa_supplicant.
Over 4 years later,
Justin Azoff
had enough
motivation to take a much deeper look at the situation and discovered that
we “just” need to send one correct nl80211 message to establish connectivity.
It took a few weeks to get everything together, and as of March 1st 2022,
gokrazy could be used to connect to WPA-PSK networks! 🥳
This made gokrazy significantly more useful and versatile: Previously, most
users were running wired Raspberry Pi 3 or Pi 4 devices, meaning their setups
were constrained to locations with ethernet cables.
Now, even WiFi-first devices like the Raspberry Pi Zero 2 W (which consumes only
about 1W!) could be used comfortably with gokrazy. This means you just need a
spare USB plug somewhere (e.g. your internet router) and you can run your Go
code on a Pi with gokrazy. Amazing!
The 2026 Raspberry Pi kernel breakage
This setup, where gokrazy devices rely entirely on the firmware supplicant,
worked fine until November 2026, when Raspberry Pi kernel 6.18.65
switched off
the firmware
supplicant
for chips
like the one on the Pi Zero 2 W, to fix WPA3 with
wpa_supplicant
.
To keep gokrazy devices working, I added a temporary patch to the
gokrazy/kernel.rpi repository
which
reverts that change, but I am worried that relying on the firmware supplicant is
not a good long-term solution, and clearly upstream does not intend to keep
it working.
gokrazy/vibe-supplicant
As evidenced in the history section above, the main bottleneck in making WiFi
work was motivation, or patience, to explore how to use the existing APIs.
In reaction to the kernel breakage, I decided to use the infinite patience of
coding agents to explore how much work it would be to implement a minimal WiFi
supplicant in Go.
My first exploration gathered the relevant documentation and researched where
the Go ecosystem stands: luckily, the required cryptography is available in the
standard library, the
x/crypto
module and a few
filippo.io
modules
. Very promising! :)
The next exploration step was to implement a supplicant without testing against
real hardware. My agent used
Linux’s
mac80211_hwsim
and
hostapd
to simulate enough
infrastructure to develop a supplicant from scratch, entirely in the virtual
machine it’s running in.
At this point, I figured I needed a better way for the agents to validate their
work and that it was realistic to get a working supplicant out of this project,
so I started planning a small lab. The goal was to give Claude (or Gemini, or…)
enough access and control that it could verify its work and iteratively fumble
its way to a working supplicant.
The WiFi test lab
Here is the high-level lab plan (generated using Claude Opus 5.5 and Nano Banana 3):
The lab controller is a NixOS VM, running on my Proxmox hypervisor. I passed
through the USB host controller (passing through the device itself didn’t work)
so that the VM can use an Alfa AWUS036ACH-C (rtw88) USB WiFi stick, which
functions as a (non-Broadcom) client.
The lab devices are:
Raspberry Pi 4B with BCM43455 chipset (same as the Pi 3B+ or Pi 5)
Raspberry Pi Zero 2 W with BCM43430 (b0) chipset
OpenWrt One
WiFi access point (MediaTek Filogic 820, mt76 driver)
I connected each device to an Athom smart plug I flashed with my own
ESPHome
config. I only needed to tell my agent which MAC
address corresponds to which lab device and it figured out the rest. The agent
used the smart plugs to test that the devices recover correctly, and to check
how much power they use (whether power saving is effective).
Here is a photo of the earliest prototype:
The process and result
With the WiFi lab set up, and the results of the earlier explorations as a
starting point, I had Claude Opus 5.5 work on making the prototype supplicant
work on real hardware. Explicitly encouraging the agent to review and improve
its setup often seems to yield good results.
The first AI result is rarely good enough and usually contains significant
errors and/or surprises.
My next step therefore usually is to have the agent move the created commits
onto a separate branch and start over, this time implementing a clean supplicant
in logical, small steps.
This cleaned-up version I then have another AI agent review, in this case Gemini
4 Neon in Antigravity (
agy
CLI). The feedback goes back to the implementing
agent, which I switch to Claude Fable 5.2 at high effort, and then the review
agent does another pass, and so on, until they (mostly) converge.
After a few days, I had the first version that deserved a closer look: about 13k
lines of Go code and another 14k lines of tests (see
github.com/gokrazy/vibe-supplicant
),
which implement the following features:
Connecting to WPA2-PSK and WPA3-Personal (SAE) networks
Note that the firmware supplicant only supports WPA2-PSK.
…and WPA2/WPA3 enterprise networks, i.e. RADIUS (PEAP, TTLS, EAP-TLS)
PMF (Protected Management Frames) against deauth attacks
Roaming between APs when the signal gets weak, and honoring BSS transition management
Not a gimmick: some APs disconnect you periodically if you ignore their steering.
Scanning with randomized MAC addresses for privacy
Fast reconnect after resume from suspend-to-RAM
The architecture is documented in detail at
docs/architecture.md
if you are curious.
I read through all the (non-test) Go code and it seems reasonable to me. That
being said, I want to caution: reviewing code is not the same thing as
understanding code. In other projects, I have experienced it countless times
that only when implementing my own version
instead of an agent’s generated
code
did I truly find the gaps in my own understanding, despite having
carefully reviewed the generated code before.
Does it work? Is it safe?
Empirically, yes, it works: I have been using
vibe-supplicant
on my laptop for
the last few weeks with various WiFi networks (including a train WiFi from
Deutsche Bahn), and it successfully connected to all of them! As usual, when
using vibe-coded software, you find inconsistencies and gaps. For example, I
only implemented BSS transition management when encountering a WiFi AP which
disconnected me every 90 seconds.
More generally, I can identify the following verification layers:
Matches the simulation: The keys which vibe-supplicant configures in the
kernel are verified against what
hostapd
computes. If the key was computed
incorrectly, no traffic would flow.
Works on real hardware: The supplicant gets all my test devices connected,
both the Pis as well as the WiFi USB stick and my Linux laptops.
Passes all the various test vectors from the RFCs and from Google’s
Project
Wycheproof
.
Survives its fuzz tests.
Regarding safety, these are the classes of attacks relevant for a WiFi
supplicant, and what vibe-supplicant does:
Memory safety bugs can result in code execution for attackers in radio range.
Because
vibe-supplicant
is written in Go, which is a memory-safe
programming language, the worst that can happen is a
panic
, meaning the
program stops, which in this case means your WiFi will drop for a moment.
Bugs in the crypto implementation. Almost all cryptography comes from the Go
standard library, from
x/crypto
or from Filippo Valsorda’s modules. Only
AES-CMAC and AES Key Unwrap are implemented in
vibe-supplicant
itself.
Not checking the authenticity of the remote AP can leak credentials to an attacker.
You can hard-code the RADIUS server in the
vibe-supplicant
config.
Connecting to an evil twin network. That cannot be prevented for
password-protected networks (anyone who knows the password can start their
own network), it can only be prevented by authenticating the WPA-enterprise
RADIUS server.
Key reinstallation attacks (
KRACK
):
vibe-supplicant does not ever install the same key twice.
Timing side channel attacks (
Dragonblood
):
the SAE code runs in constant time.
Downgrade attacks: vibe-supplicant supports the “Transition Disable” feature.
Denial of service: vibe-supplicant implements PMF and beacon protection,
which help against deauth attacks, but need access point support.
See
docs/security.md
for more details about the cryptography.
When comparing the security posture of vibe-supplicant against
wpa_supplicant
or
iwd
, many vulnerabilities do not apply to vibe-supplicant because it has
far fewer features (= minimal attack surface) and because it uses Go, a
memory-safe language. Additional layers (defense in depth) like systemd-based
sandboxing reduce the impact of any remaining vulnerabilities. This matches the
experience I had in my
gokrazy/rsync
project, see my May 2026 blog post:
Project cost
I used the following three models over a few days, all covered by my flat-rate
subscriptions:
Claude Opus 5.5 (Claude Code): 5.7M output, 23.3M cache write, 1.3B cache read
Claude Fable 5.2 (Claude Code): 3.9M output, 13.1M cache write, 0.6B cache read
Gemini 4 Neon (Antigravity CLI,
agy
): 0.7M output, 4.7M uncached input, 44M cache read
I am listing cache reads/writes explicitly because these are heavily discounted
and make up almost all the volume, which is normal in agentic usage. Without a
subscription, paying for these tokens at API rates would have cost about 1000 USD.
Aside from the LLM token costs, I spent about 200 CHF on the WiFi lab: 130 CHF
on the OpenWrt One, and about 67 CHF on the USB WiFi stick. The Raspberry Pis
and other equipment I still had lying around from previous projects.
Maintenance
I’ll aim to keep the hardware in the WiFi lab somewhat current, meaning I’ll
replace the access point with a WiFi 7 capable one, and might add a Pi to
extend chipset and/or firmware coverage if needed.
For now, it looks like the supplicant should work as-is for years, and if
something does not work (reproducibly), I am sure the agents will fix it. In
case you run into hardware issues: feel free to file an issue. I much prefer a
detailed report over a pull request: the real work is in validating the change
in my WiFi lab, which I will do in my own setup anyway.
When new vulnerabilities are found, of course I’ll investigate fixing them. In
practice, it seems like access points are often the limiting factor when it
comes to WiFi security features. Therefore, my guess is that major changes are
only required for major new WiFi versions, and there probably will not be more
than a handful of issues which require action.
Trying it out
For your gokrazy devices, follow
the steps in the
README
to take over from
gokrazy/wifi
.
If you happen to be heading to
Chaos Communication
Congress
, for the
first time, you can connect your gokrazy devices to their
WiFi
network
with the following
wifi.json
:
{
"networks"
: [
{
"ssid"
:
"40C3"
,
"eap"
: {
"method"
:
"ttls"
,
"phase2"
:
"pap"
,
"identity"
:
"40C3"
,
"password"
:
"40C3"
,
"server_names_exact"
: [
"radius.c3noc.net"
],
}
}
]
}
This cumbersome configuration protects you against rogue access points: while
the credentials are public (“40C3” as user and password), your traffic could be
captured or interfered with. By verifying the server name and its certificate,
vibe-supplicant
will fail verification on a rogue AP and connect to the next
AP to get you online.
For your NixOS systems,
there is a
flake
you can pull into
your system config.
On
other Linux
systems
, you can
either use
vibe-supplicant
with NetworkManager (→ keep using your
existing config!), or directly on the command line for one-off tests.
Conclusion
This project was a nice demonstration of a pattern I have seen in various
agent-assisted projects in the past: Setting up a good development environment
and efficient, automated verification are the main things you need to do in many
projects nowadays, and with a bit of steering, agents rapidly fill in all
remaining blanks.
For me, this project made a part of the modern world (WiFi networks) more
accessible than it ever was. Now, I can read Go code and ask my coding agent
questions and have it fix issues.
That being said, I want to highlight that projects like this one stand on the
shoulders of giants. In particular, Jouni Malinen (and contributors) have
written
hostapd
,
wpa_supplicant
and
mac80211_hwsim
, and Johannes Berg (and
contributors) maintain the Linux 802.11 stack with all of its nice features and
testing support. In fact, without Open Source in general, this project would not
have been possible at all. Thank you, everyone!
I was already a strong believer and supporter of Open Source. But after
witnessing how powerful coding agents can be when they have full source access,
I realized that Open Source is an even greater benefit than I had thought. Being
able to inspect and modify (or have an agent modify) the source code makes
computer systems
vastly more accessible and malleable
.
Did you like this
    post?
Subscribe to this
      blog’s RSS feed
to not miss any new posts!
I run a blog since 2005, spreading knowledge and experience for over 20 years! :)
All of my content is human-authored. I do use LLMs for research and
    knowledge work, and even to review my posts, but all writing is my own,
    every word is my own voice.
