---
title: "Wake-on-LAN on a Raspberry Pi 5 (macOS only)"
url: "https://www.jeffgeerling.com/blog/2026/wake-on-lan-on-a-raspberry-pi-5-macos-only/"
fetched_at: 2027-01-01T10:00:35.917030+00:00
source: "jeffgeerling.com"
tags: [blog, raw]
---

# Wake-on-LAN on a Raspberry Pi 5 (macOS only)

Source: https://www.jeffgeerling.com/blog/2026/wake-on-lan-on-a-raspberry-pi-5-macos-only/

Pectin
and
Project Malum
(which let you run macOS on a Pi 5) both added
Sleep
and
Wake-on-LAN
support.
Wake-on-LAN (WoL) allows computers to be woken from sleep (or in some cases, booted from poweroff) when a 'magic packet' is sent to the computer's Ethernet port.
The Raspberry Pi 5's RP1 chip can be powered even when the main SoC is powered down, and is where the Ethernet 'GEM' is located, which responds to these packets.
Unfortunately, even though a
pin exists to wake the BCM2712 from RP1 GPIO47 (
2712_WAKE
)
, it looks like firmware support is needed for that pin to do anything
.
Over on the Pi forums,
cleverca22 suggested a workaround for WoL support
, and that's precisely
what Pectin did
. Basically, leave the power-hungry BCM2712 powered up, but in idle, and wake it over PCIe instead of the
2712_WAKE
pin.
Raspberry Pi never implemented WoL in Pi OS (you can check with
ethtool eth0 | grep Wake-on
), but Pectin has, so I'm testing it.
Testing Sleep
The first test of sleep didn't go so well. I selected 'Sleep' from the Apple menu, and the external display went off, and I couldn't SSH into or ping the Pi anymore... but power measured at the wall read
higher
than when the Pi was idle:
The problem is—especially on my Pi with multiple USB peripherals and an eGPU off the PCIe bus—the CPU is only one part of the power draw, and that's basically the only thing being put in idle. I did find a
bug
that held CPU0 at 100% utilization during sleep. And with a couple more fixes from cosmo, Pectin shaves off about 0.5W compared to idle.
Unlike the Pi's
Suspend-to-RAM
mode, Pectin's sleep is more like a 'light nap', and in my case, it doesn't save much power—except in the case of an external monitor going into its powersave mode. But that can be done by having the screen go blank after a while,
without
sleep.
However, I was more interested in the headline feature: Wake-on-LAN.
Testing Wake-on-LAN
To test Wake-on-LAN, you can send a magic packet to the MAC address of the computer you're trying to wake:
python3 -c 'import socket; s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM); s.setsockopt(socket.SOL_SOCKET,socket.SO_BROADCAST,1); s.sendto(b"\xff"*6+bytes.fromhex("b827ebae743b")*16,("10.0.2.255",9))'
You could also use a utility like
wakeonlan
or an app like
WakeOnCommand
if you want something a little simpler.
The magic packet is received by the RP1 and triggers a wake, which looks like this in the Pi's UART:
[EL2 sleep] woken by interrupt 0x00000000000000a6
[BREADCRUMB] id=0x0000000000006100 a0=0x000000010800ffff a1=0x00000061000000f0
[[LBREADCRUMB] id=0x00000000000006100 ua0=x0xf000000010800ffff[BRE0xw0R0M0061d=00000f0
000006100 a0a=0x000000010800fffff a1=0x000000e6MB1u000000f0
000000003 0t a0==x0ff0ffffffffffff a
=0x00000061000000f0
It doesn't wake up any connected displays, though; if you want to do that remotely, you also need to SSH in and run something like:
In testing, I also discovered sleep will not start if you have an active SSH session going. To override that setting in macOS:
sudo pmset -a ttyskeepawake 0
Why is this not in Pi OS?
The first question I had when I saw WoL support added in Pectin was 'why is this feature not supported in Pi OS?'
After testing the feature for a few hours, I think the answer's obvious: without the firmware supporting the RP1-to-BCM2712 wake over GPIO, there's no substantial power benefit, since almost everything on the Pi remains powered up.
The Pi's new Suspend-to-RAM mode is much better for power savings, but AFAICT will never support Wake-on-LAN, due to the wake pin problem highlighted earlier.
Hopefully the Pi 6 (which is likely
not coming until 2028
) will support it out of the box.
