---
title: "Another Southern Hemisphere classic computer Christmas"
url: "https://oldvcr.blogspot.com/2026/12/another-southern-hemisphere-classic.html"
fetched_at: 2026-12-25T10:01:02.124766+00:00
source: "oldvcr.blogspot.com"
tags: [blog, raw]
---

# Another Southern Hemisphere classic computer Christmas

Source: https://oldvcr.blogspot.com/2026/12/another-southern-hemisphere-classic.html

You know, I could get used to this down under business of Christmas in summer, even though much of Australia is currently experiencing its coolest Christmas in years (around 20 C/68 F, so basically Christmas in Southern California but more daylight hours). Here we are again with my wife's family in regional New South Wales, where once again there is visible, tangible Christmas proof I married well:
And these new additions will get on famously with the new toys and old friends to be worked on from this side of the Pacific: the Dick Smith VZ-300 a/k/a VTech Laser 310, which I have now relocated back to its native land; another go at fixing our ailing PAL Commodore 128DCR; and a new arrival — a Dick Smith Wizzard, known elsewhere as the VTech CreatiVision, with an actual CreatiVision to go with it. Let's dig in.
I got the Dick Smith VZ300 set up with my wife's old(er) HDTV, which still has analogue aerial and composite inputs, and ensures the entire house can see its munificence. This was DSE's 1985 followup to the highly successful Dick Smith VZ-200 (an 8K version of
the original VTech VZ200
which VTech sold outside Australia and New Zealand as the VTech Laser 210) with a substantially better keyboard, a cost-reduced design by combining much of its logic into a couple custom gate arrays, and 18K of RAM divided up as 16K for BASIC and 2K video RAM for the Motorola 6847 VDG. And that means we have enough memory for those 16K-required DSE cassettes my wife got me!
The VZ-300 is definitely better to use than the VZ-200 (the keyboard alone is a huge improvement), but it is not an unalloyed upgrade. Being PAL-only there was no video-related reason to preserve the 3.57954
54
MHz (i.e., 315/88 NTSC colourburst) CPU frequency of the VZ-200, so the VZ-300 runs slightly slower by dividing its 17.734475MHz master crystal (i.e., four times the PAL colourburst) by five to yield 3.546895MHz. VTech also missed some chances to make other meaningful upgrades: the VZ-300 has no reset button despite being a common hack by VZ-200 users, and it also still lacks support for lowercase, a serious omission given that its better keyboard makes productivity applications plausible. Such an upgrade could easily have been implemented with a switchable VDG piggyback font ROM (cf.
the Super Micro Script
, which has one). If VTech didn't want to add any extra logic to the video latch register for toggling the ROM — though we already know they didn't care
that
much about backwards compatibility — they could have simply added a physical switch, and they didn't even do that. On the whole the VZ-300 is only as much as it needed to be and thus less than it really should have been.
The project here was to see if
the Bush Food Loader
, my cycle-counted high speed serial autoloader from our long read on
the American VTech VZ200
, would work on the lower-speed Australian VZ-300 because of its clock speed difference. That meant assembling another
BennVenn SD card loader
with an expansion header, and
that
meant a trip to Jaycar in Wagga with a shopping list. Why don't we have stores like this in the United States anymore? When I was growing up we had Radio Shack and Heathkit, and later we had Fry's, and now all we have are dropshippers and Shenzhen crap on eBay. You can't just pop down to the store most places and grab some wire and a pushbutton switch. Where did we go wrong?
I soldered on the expansion header and wires to the ground and reset lines, connected a button to the ground and reset wires, and plugged in a USB-to-TTL serial adapter. The expansion header fortunately was wired the same way as my VZ200's.
I was able to confirm it was connected properly with
the "bits" sample
.
The "ASCII" sample
, which is a ASCII receive test at 300bps, indeed needed modification. On the VZ-200 with a 3.58MHz CPU, cycle-counting for 300bps is 11931 cycles per bit (rounded down), which minus the time to clock in a bit is 5953 and 5954 cycles on either side. Using this value on the VZ-300 yielded mangled characters. Recalculating for its lower clock speed, the VZ-300 should be 11822 cycles per bit, 5899 cycles per side. That worked.
But interestingly enough, adjustment was
not
necessary for the Bush Food Loader. On the VZ-200, 57.6kbps is ~62.144 cycles per bit, rounded down as 19 cycles per side. For the VZ-300, this figure is ~61.578 cycles per bit. If we round that down, that would be 18 and 19 cycles per side, but subtracting that one cycle messed everything up. So I just ran it at the same speed of the VZ-200 ... and it worked. In fact, it was enough to transfer my cobbled-together version of VZ-300 Wordpro in its entirety with no errors. (My wife found Wordpro's use of inverse video to distinguish capital letters notable. How much of a difference lower case might have made!)
I'm guessing that the figures are so close and the half-duplex packet nature of Xmodem conducive enough to self-synchronisation that the half-cycle difference between systems doesn't matter practically
for this application
. For other cycle-counted work, however, we've shown here we'll have to at least test both ways. At any rate, I altered the BFL documentation to say it works on the VZ-300 and pushed that along with my "ASCII" sample change to
the Github project
.
The second project was to continue the long-playing, long-distance rehabilitation of this PAL Commodore 128DCR, a gift from a family member (if I could fix it) and the
best 8-bit computer Commodore ever made
.
When I first got it
, it had really squirrely colour RAM that looked like bus noise and froze on any IEC serial bus access, including to the internal 1571 disk drive. The 128 dead test set looked like the above.
For the colour RAM, the obvious first suspect was the RAM chip itself. On the 128, this is an Oki 2128 2K SRAM (located on the 128DCR board at U19), their version of the 6116.
I replaced it
and while the onscreen appearance became stable, it arguably looked worse.
I took the 2128 back to test it since I hadn't verified it was working, and of course it was fine, so that wasn't the (entire) problem.
The schematics
show two closely associated chips at U56, a 74LS74 flip-flop controlled by the MMU that controls its chip select and output enable lines, and a 4066 quad analogue switch at U20 that switches colour RAM onto the low four data lines when enabled. I brought over (tested!) samples of both. Another less likely possibility was the 74F205 octal bus transceiver at U55, but I don't have any of those in stock right now.
The very useful
Pictorial C64 Fault Guide
has a fault not unlike what we're seeing here
for the 64's 4066
(the 74LS74 is specific to the 128), so I decided to start with that one.
I don't know what I did wrong this time, but I lifted an incredible number of traces trying to get the 4066 out and a socket in. This required multiple bodge wires on the underside which I'm too embarrassed to show you. I also forgot to bring the 2128 back with me so I had to use a real 6116 that I happened to have here. Still, both chips are in, and both chips' connectivity matches the schematic.
And the payoff? A clean display and a good test for colour RAM. I therefore conclude that both chips had failed, and with their replacement our video problems appear to be solved.
Now for the CIAs, which the dead test cartridge still claims are bad. I don't believe it for CIA #1 because the timer, IRQ, keyboard and joystick tests were fine, and if it marked it bad because of some irregularity with the lines CIA #1 exposes on the user port, I don't particularly care about that.
However, it might be right for CIA #2 (at U4). On the one hand, the VA14/15 VIC-II banking bits
are
working correctly; in C64 mode I can switch to a hi-res screen at $5c00/$6000 with
POKE 53272,120:POKE 56576,6:POKE 53265,59
and clear and manipulate the screen normally. On the other, even with the internal 1571's ROM pulled and its ATN pin clipped, the machine still hangs on accessing any IEC serial device — even one that isn't present.
When I check CIA #2 Port A (i.e., 56576, $dd00) from C64 mode, the normal value should be 151: VIC bank 0 (bits 0 and 1 set), clock on bit 4 set and data on bit 7 high. If you change 56576 to 255 and
PEEK()
it, you get 63, for VIC bank 0, user port M, and clock and serial data outputs high (but inputs low);
POKE
ing it to 3 yields 195. Here, the startup value is 23: VIC bank 0, but user port M also set
and
clock, but not data.
POKE 56576,255
yields the expected 63, but
POKE 56576,3
yields three, not 195.
Testing the IEC port with a multimeter,
POKE 56576,3
reads +5V on ATN, 0V on clock and +5V on data;
POKE 56576,255
reads 0V on ATN, 0V on clock and +5V on data. However, all three of those lines go through U30, a 74LS06 hex inverter. I modified the dead test user port dongle to expose an accessible wire from pin M, which is directly connected to PA2 on CIA #2. On startup that pin is +5V, as predicted from the value 23, but
both
255 and 0 make it 0V.
POKE
ing it to 23 makes it +5V again. That kind of inconsistent behaviour suggests the CIA itself is busted, since there's nothing between that pin and the user port, not even a diode or pull-up.
I think I'm going to have to bite the bullet and replace the CIA, which isn't going to be fun
at all
to extract and I don't have one handy here anyway, but I'm also wondering if the 74LS06 is shot too. Unfortunately both of these chips are very hard to debug in a running 128D(CR) because the power supply sits right over them. I'll track down working samples of both for the next trip. Jaycar has a hot air rework station on sale so I shouldn't need to schlep one over in my luggage. Anyone know if it's any good?
The third project was a new arrival: a Dick Smith Wizzard, in its box, their rebadge of the VTech CreatiVision. The Wizzard/CreatiVision was a then-unusual pairing of a 2MHz 6502 CPU and a TMS9929 VDP, the 50Hz PAL version of the Texas Instruments 9918A (and TI SN76489AN sound chip). The 9918(A) is well-known for its complete ownership of video memory; there is no memory-mapped direct access, and all VRAM reads and writes must go byte-by-byte through its two control ports. While lately the 6502 and 9918A have become a more popular combination due to NOS chips and clones like the F18A, back in the day the Z80 was a far more common companion (e.g., MSX, ColecoVision/ADAM), even though the VDP's port method greatly constrained access to video RAM. None of the major 6502 machines (Commodore, Apple, Atari, Acorn) ever used the chip contemporarily except in various uncommon add-ons. For yours truly, the 9918A is very familiar to me as the video chip in my beloved
Tomy Tutor
, which strongly derives from the unreleased TI 99/8.
This Wizzard was already known to have video defects, for which I strongly suspected bad VDP RAM, but the fact it powered up at all suggested the power supply was good (a wackjob wallwart taking mains 50Hz 240VAC and emitting 9VAC at 1A and 16VAC at 250mA that I'd prefer not to
build from scratch
). We already know from
our VZ200 article
just how craptastic VTech logic boards of the era were and I wasn't relishing working on this one, so I also bought a pig-in-a-poke CreatiVision with no power supply to see if it worked (or to use for parts). The Wizzard didn't come with a manual, but it did come with a mess of cartridges, and the controllers looked like they were in good shape. I also found the BASIC cartridge for it.
This is what the Wizzard did (here with
Crazy Chicky
), consistent with its description from the seller, so this is not a reflection on them. This
could
be a bad 9918A, but I'm still betting on video RAM, and I'll show you stronger proof in a moment. The Wizzard has no composite output and emits strictly on Australia VHF channel 1, which fortunately this TV accepts.
But the CreatiVision didn't do anything other than play a tone, emit a carrier signal (on a different channel, indicating it's not an Aussie unit), and just sit there. I cracked it open as shown. The 16K of video RAM is the eight 4116 16Kx1 DRAMs on top (Hitachi HM4716AP clones). Other points of interest include the same TBA 520 colour encoder we saw in the VZ200, the same sort of voltage-regulator-on-heat-sink nonsense across the top, the ASTEC RF modulator with detachable cord and inputs we should be able to tap, and more of those miserably cheap cardboard washers. Near the bottom we see the SN76489AN sound chip, 6821 PIA (Hitachi HD6821 clone) for the controller inputs, an NEC D2716D EPROM containing the "BIOS," and two 2114 SRAMs making up the 1K used by the 6502 for zero page, stack and work RAM.
Interestingly the 6502 is socketed
but glued in place
, a new reason for VTech to burn in hell, while the 9929 is heatsinked, glued
and
soldered in. I did peel off the glue and managed to swap CPUs with the Dick Smith, but this didn't make a difference, suggesting it's not at fault. Since I got a carrier signal and an organized audio tone on the TV, I'm thinking the 9929 is probably okay too, so as a first guess I'm leaning towards one or both of the 2114s or possibly the system EPROM. (Unfortunately "Leaded" Mike "Solder"'s
DerivaVision
is NTSC and doesn't use the controllers, so it wouldn't be a direct board-swap substitute.)
That's why the Wizzard could be an easier repair, since the 6502 can start up and games appear to work, just garbled. Dick Smith stuck the VRAM under a can (grr) but with this actual screen photograph of CreatiVision BASIC we should be able to guess which bit is bad. Hint: the text isn't some obscure Slavic language and should read "CREATIVISION BASIC BY VTL COPYRIGHT 1983" and then "PRINT 5." Post your guesses in the comments. If you get stuck, run the following Perl script, but no glory for you, cheater!
#!/usr/bin/perl

@right = map { ord }
        split(//, "CREATIVISION BASIC BY VTL COPYRIGHT 1983 PRINT 5");
@wrong = map { ord }
        split(//, "CRAAPIRISIKJ BASIC BY RPH CKPYRICHP 1983 PRIJP 1");

foreach(@right) {
        $j = shift @wrong;
        printf("%08b %c %c %08b\n", $_, $_, $j, $j);
}
Armed with this we can continuity-test the 9929's data bus lines and find out which chip has which bit. I'd do this now but I need to order some 4116s. Once we fix that, I can get into that book she got me.
Finally, we'll close with some
Simpsons
-themed Telstra telephone booths.
Magpies vs. Moleman!
However, this Sideshow Bob one is my favourite. Die bot, die.
Merry Christmas to those of you who celebrate it, and a very happy holiday to all, especially to those who have and continue to support the blog. Your kindness is almost as good a gift as hers.
