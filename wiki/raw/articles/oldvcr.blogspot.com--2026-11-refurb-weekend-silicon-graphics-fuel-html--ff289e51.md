---
title: "Refurb weekend: Silicon Graphics Fuel ... times two"
url: "https://oldvcr.blogspot.com/2026/11/refurb-weekend-silicon-graphics-fuel.html"
fetched_at: 2026-11-30T10:09:45.299676+00:00
source: "oldvcr.blogspot.com"
tags: [blog, raw]
---

# Refurb weekend: Silicon Graphics Fuel ... times two

Source: https://oldvcr.blogspot.com/2026/11/refurb-weekend-silicon-graphics-fuel.html

We refurbished
a big purple Silicon Graphics machine
recently. Now it's time for a red minitower one that won't turn on.
Even though SGI was then on the brink of boarding the Itanic with the McKinley Itanium 2-based Altix (released in 2003), the company was still making
some
effort to wring more out of its legacy MIPS line, and in 2002 introduced a new fire-engine red workstation with the MIPS R14000A: the Fuel. Nothing less than a single-node version of the big beefy Origin 3000 crammed into a PC-style tower, it was more than it needed to be yet less than it ought to have been, providing solid computing power but with some curious compromises due to its form factor, aging technology and SGI's intended market placement.
As a result the Fuel elicits sometimes polarized opinion from SGI enthusiasts, and its tendency to blow chips and gobble power supplies and timekeeper batteries endears it even less to its detractors, particularly those who favour the later Tezro. However, I've already got enough hot and noisy machines in my office without one of those, and the fact that the Fuel
is
more like a PC than any other MIPS SGI means certain kinds of replacements and upgrades are more feasible — and I really like the colour too.
So, when my top-spec 4GB 900MHz V12 DCD chewed through yet another NOS power supply, I took the opportunity to convert it to a standard ATX. This will require a few steps and a custom interposer board, but at the end we should be able to quell its hunger for power (supplies). While we're at it, let's also look at the similarly inert spare 800MHz system and see what's going on there too. It's time for a Refurb Weekend.
For how the Fuel came to be, we need to rewind back a few years to Silicon Graphics' misfortunes in the mid-1990s. Under Ed McCracken, CEO since 1984 (and also chairman in 1994), the company had swelled to a billion-dollar enterprise. Like many major RISC vendors it competed against, SGI built their systems from the ground up, even the CPUs with their acquisition of MIPS Computer Systems (becoming subsidiary MIPS Technologies) in 1992 for $333 million [about $800 million in 2026 dollars]. This buyout was not without controversy as existing MIPS customers saw the purchase as SGI's attempt to corner the market, and many — notably DEC — bolted to other architectures. Later, attempting to expand to the high-tier HPC world, SGI bought iconic supercomputer designer Cray in 1996 for $740 million [$1.6 billion], unloading Cray's existing SPARC line to Sun shortly afterwards. Investors were dismayed because Cray was still in recovery from its 1995 Chapter 11 bankruptcy and substantial management resources would be needed to rehabilitate it. The 50,000-foot roadmap for the integration proposed a common architecture between Cray supercomputers and SGI workstations and servers, also based on MIPS, as well as source code and eventually binary compatibility in a process industry observers expected to take half a decade or more.
As it happened, McCracken's timing turned out to be even worse because of the rising spectre of Windows NT and falling prices for proprietary RISC hardware. In January 1997 SGI introduced the Octane as the successor to the popular
Indigo² family
, cutting prices from ten to twenty percent on the older models and the low-end O2 previously introduced in October 1996. Octane's design strongly derived from the multinode Origin 2000 server and appropriately became SGI's new midrange workstation. However, earlier that same January Digital had already slashed prices on AlphaStations by thirty to forty percent, Hewlett-Packard did the same with their PA-RISC Visualize systems, and IBM and Sun announced similar reductions to come on POWER and SPARC hardware later that quarter. Meanwhile, sales of less-expensive Windows NT machines on commodity PC hardware tripled over the past year. Although such systems had made notable inroads into visual effects houses, contrary to popular belief that industry had never been one of SGI's most profitable market segments, but the upstarts were also becoming just as popular in defense, CAD and manufacturing — which were.
The engineering and cashflow needed to keep SGI competitive was sizable, requiring years of development time for the R8000 and R10000 processors, and SGI's board was increasingly unhappy with how slowly products got to market and how poorly demand was forecasted. In May McCracken tried to mollify them by merging engineering and manufacturing into a single division, and announced a new processor roadmap (here reproduced from
Microprocessor Report
May 12, 1997). This roadmap started with an enhancement of the R10K called the R12000, expected to hit at least 300MHz with just ten percent more die space; it would be built on a 250nm process size, enlarge the number of instructions in-flight, add a new pipeline stage, implement a new branch target address cache a la contemporary PowerPC, and expand the branch history table to compensate for the longer pipeline's larger mispredict penalty. Further into the future, the previously-announced "Beast" H1 core was scheduled for 1999 at 250nm and 2000 at 180nm, to be followed by a NUMA high-bandwidth "H2" core codenamed "Alien" (likely for the next Cray systems) somewhere around 2001. However, in September McCracken abruptly cancelled Beast and announced SGI would play for both teams, planning to introduce a parallel line of Intel-based NT systems in 1998, and set up a disastrous October in which SGI warned first-quarter results would be well below Wall Street expectations. SGI's stock price duly plunged over forty percent and McCracken was summarily ejected, with the company posting a $31 million [$65.1 million] loss at the end of the calendar year.
McCracken's successor in January 1998 was Rick Belluzzo, lured from a near-sure thing at HP where as exec VP and general manager of computer systems he was on the short list of successors for then-CEO Lewis Pratt. Few industry figures would become more reviled among SGI dweebs when Belluzzo announced the company's new strategy in April, and its name was Intel. At least initially, his plan envisioned a line of x86 workstations on the "low" end running Windows NT, with high-end hardware running IRIX, Silicon Graphics' proprietary Unix, ported to Itanium. Internally the company would turn its 25 business units into just six, namely NT workstations, Unix workstations, high-end graphics hardware development, Origin servers, Cray servers and supercomputers, and service operations, spinning MIPS back off as MIPS Technologies to concentrate on the embedded market. Alien was officially cancelled as a result, though the company reassured buyers it would still ship the R12K, and possibly others to follow.
SGI had no ready Intel hardware in the wings, however, and the Cray merger was stuck in neutral for want of a roadmap. As such Belluzzo's announcement was premature at best and reckless at worst, resulting in the company experiencing its own Osborne effect when legacy MIPS customers reduced further investment and potential new customers had little to buy. In July Silicon Graphics, facing a whopping $460 million [$938 million] loss for FY 1997-8, slashed prices up to 35 percent on the Octane and 45 percent on the Onyx2 visualization system, bringing the price down to "just" $75,000 [$153,000] for a deskside dual 250MHz R10000.
In January 1999 SGI finally announced the first of the promised Intel workstations, the Visual Workstation family. Based on one or two Pentium IIs (the VW 320) or up to four Pentium II Xeons (the VW 540), it maintained the SGI's unique PROM GUI (we'll show the Fuel's spin of it when we get this working), and had custom hardware in the form of the Cobalt graphics architecture (a descendant of the O2's unified system and video memory scheme), Arsenic video chip and Lithium bus crossbar. SGI provided Windows NT 4.0 and the necessary Windows HAL components as it could not run IRIX, but it did start at just $3395 [$6930] for the base VW 320 and $5995 [$12230] for the base VW 540. Ars Technica was
fascinated by the unit
in their early preview, calling it "hard-core." "Sure, a normal PC can do these things [Windows applications and games]," the reviewers concluded, "but by the time you have completed your task, a Vis PC user will be your new boss." Reality was less rosy when units officially started shipping in February: the PCI slots were only 3.3V, limiting expansion options; its custom RAM was pricey; and while it came with integrated USB, composite/S-video and FireWire ports, FireWire never worked on the 320 and SGI ended up shipping them with an Orange Micro card instead. And that was assuming you could actually
get
one, which due to manufacturing delays was nearly impossible for months.
Belluzzo's questionable judgment continued with his resolution, of sorts, to SGI's Nvidia lawsuit. In April 1998 SGI sued the young company, alleging their GPUs infringed on SGI's texture mapping patents. (It should be noted that SGI didn't sue ATI over similar infringement until 2006.) SGI was a bigger company with meaner lawyers and a plausible case, and under ordinary circumstances could have extracted significant terms from Nvidia, but no doubt to his legal department's profound outrage Belluzzo had other ideas. In July 1999, he unexpectedly unveiled a strategic alliance between the companies where, via a surreal announcement in which Jensen Huang publicly admitted Nvidia relied on SGI's innovations, Belluzzo unironically fountained effusive praise for Nvidia's "industry-leading technology" and the two companies' new and thoroughly asymmetric arrangement. In return for licensing SGI's patents, SGI would license Nvidia's, purchase GPUs from them,
and
give Nvidia fifty of SGI's graphics engineers as a technology staff transfer. The upshot was SGI's practical withdrawal from the growing modern GPU market, all but ending the Graphics part of Silicon Graphics in one swooping stroke.
But what really roiled the market was the announcement he made in August: both the NT division and the ailing Cray were to be spun off as well, the company would cut 1500 jobs and narrow its focus to Linux hardware (like the new SGI 1400, a Pentium III Xeon server), and most controversially, even IRIX itself would be completely phased out. Only high-end Origins, still the company's primary bread and butter to Belluzzo's obvious chagrin, would still be MIPS, and MIPS would only be offered to those markets where, in his words, "we have competitive advantage." At this the board of directors had finally had enough and Belluzzo decamped for Microsoft within weeks, but the damage was done.
Upon Belluzzo's precipitous exit Robert Bishop was quickly installed as CEO, an SGI veteran since 1986 who had built their international sales apparatus and later joined the board of directors in 1993. Bishop's long history with the company made him more understanding of legacy MIPS in the product line, though Belluzzo's strategic mismanagement unavoidably hung heavy: the depletion of the graphics team to Nvidia left SGI's once-storied 3D hardware cursed to never again lead the industry, and Belluzzo's all-in bet on IA-64 stalled out the company when the first-generation Merced was badly delayed, making the CPU designers tread water by iterating on merely incremental improvements to the R12000 core. Nevertheless, in June 2000 Bishop reversed Belluzzo's mic drop with the Octane2 and the new "Odyssey" VPro graphics architecture, succeeding the upgraded IMPACT series introduced in the Indigo² and enhanced for the original Octane, and in July came the new R12000 Origin 3000 server and Onyx 3000 visualization systems, multinode rackmounts based on "bricks" wired by an improved NUMAlink interconnect descended from the Origin 200/2000 and Onyx2. "We are committed more than one hundred percent to the future of MIPS/IRIX and to development on that platform," Bishop declared to
Computerworld
, adding, "We'll be putting Linux only on the Intel platform, not on MIPS."
Although the O3Ks notched immediate sales wins, already sending eighteen Origin 3000s and 27 Onyx 3000s to the U.S. Air Force by November, Bishop was still forced to hedge his bets on the low end. In May 2000 came the next generation of PC Visual Workstations; the first generation with its unusual crossbar bus and O2-derived graphics had not sold well and was aging worse, and required yet another custom HAL for Windows 2000. For the second try with the VW 230, 330 and 530, there would be
no
custom hardware: these were off-the-rack Pentium III PCs running regular Windows NT/2K or Linux, and as part of the lawsuit "settlement," came equipped with Nvidia GeForce and Quadro GPUs that were confusingly sold as part of the VPro line despite having nothing to do with the Odyssey chips (other than what Nvidia ripped off, of course). When new interest failed to quickly materialize, just one month later SGI cut the starting list price on the VW 230 eleven percent from $2725 [$5340] to $2420 [$4745], largely to no avail.
Meanwhile, true to Bishop's word, the first 500MHz R14000s were announced in July 2001 for the O3Ks, fabricated by NEC on a smaller 130nm process and modestly boosted with support for DDR SDRAM and a 200MHz bus. On the MIPS workstation side, the second generation O2+ was itself announced in August 2001 with its own 400MHz R12000A option, plus CPU and graphic upgrades (including the new VPro V10 and V12) for the Octane2. However, management saw little payoff in a future low-end successor to the O2+ when the ailing PC VW line had been intended to assume that market role, and didn't. Rather than amp the Octane's older architecture up further or develop new glue silicon for a completely different design, it would be both more feasible yet more economical to instead produce a new midrange workstation the same way Octane was, only this time based on the Origin 3000. And that system, codenamed "Asterix", was the Fuel.
The Fuel, introduced January 2002, was a conscious attempt to build a new family of PC-like IRIX workstations around a PC-style case and logic board, with proper 5.25" bays in front, PCI slots and even a physically similar power supply, but MIPS guts inside merging the market philosophy of the doomed PC Visual Workstations with technology from the latest Origin systems. Initial prototypes were blue before settling on an arresting shade of scarlet, the first red Silicon Graphics system since the Crimson. SGI's marketing called it "the first in a powerful new line of next-generation workstation products ... designed to maximize the performance of desktop applications while offering unprecedented price/performance value."
Even so, although Fuel was deliberately designed to be less expensive to build, it was never intended as a low-end system, and upon Fuel's introduction the O2+ and PC Visual Workstations were in fact removed from the market (which were). Indeed, its initial price of $11,495 [$21,380] for the basic 500MHz R14000A and VPro V10 graphics cemented its midrange position despite being 35 percent cheaper than the original base Octane2. On the other hand, Octane2
was
still on the market, so to avoid cannibalizing sales Fuel was artificially limited to a single processor and "just" 4GB of RAM — even though being effectively a single-node Origin 3000 it was absolutely capable of more. If you wanted 8GB of RAM or dual CPUs, you bought an Octane2 instead, and just put up with the fact that its oversized case had nowhere to put an optical drive.
Although customers groused about its limits, the Fuel was a tractable workstation design that fit well in offices, and while it failed to attract much new business from those who didn't have existing SGI-MIPS hardware it did sell in some numbers to those who did. It also received upgrades; the R16000 (codenamed "N0") appeared in January 2003, primarily a die shrink to 110nm with larger caches, and was offered for the Fuel initially as a 700MHz part. The Octane2 notably didn't get this chip, which hinted at its imminent replacement later in July not by a new Fuel-derived system but rather by a
different
Origin 3000-based machine, the Tezro. Tezros started at $20,500 [$37,100], comparable to the Octane2 they replaced, and came both as NUMAlink-able rackmount nodes — an option never offered for the Fuel and blurring the line between a Tez and a basic Origin/Onyx system — or in its own symmetrically warty case as a standalone workstation (but hey, hypercube). Each node or workstation could have four CPUs and up to 8GB of RAM, configurations never available for the Fuel either, which subsequently came to bring up the moderately expensive rear.
Silicon Graphics systems
mog
, uh, fellow kids, and even the Fuel's cheaper visage is unmistakable. This is my regular Fuel and the fastest SGI system I personally own. Near the end of Fuel's sales lifetime R16000A systems and upgrades appeared, basically SGI's term for R16K chips faster than the base 700MHz. Of those configurations, the Fuel topped out at 900MHz and never got the fastest 1GHz R16000A, which was only available for Tez and Origin/Onyx systems and then only to selected customers. I cobbled this one together from a 900MHz card and multiple other upgrades I collected over time. When it failed to power on recently, I was pretty sure that the PSU had blown once again, and now it's time to deal with that once and for all.
Octane and Octane2 have certain advantages over Fuel, notably multiple processors, built-in audio and a higher RAM ceiling — though also note that Fuel has faster CPUs, faster SCSI, faster RAM and faster bus speeds overall — but in my view their case, which is bulky, heavy and awkward, is definitely not one of them. Besides the size and weight, Octanes have no conventional 5.25" bays, while the Fuel has two. Here they are occupied by a DVD-ROM drive which I used to replace the original CD-ROM, and a rebadged Sony SDT-11000 4mm DAT/DDS tape drive which was factory-installed but isn't currently working. The bays are accessed by a hinged door which is often broken off or won't stay shut in secondhand units, and I put in some time and a bit of bread a while back to find a couple spare NOS front fascias in good condition (nerd looksmaxxing, um, fellow kids). This door also exposes the power, reset and (accessible by pin) NMI buttons, while the general status of the system is communicated by the clear LED bar next to the door which shows either red or white, flashing or solid.
Other than the plastic front fascia, the case is steel, with the red applied as a coating which is not particularly durable. The rear clearly shows the PC Visual Workstation influence; a casual glance would not distinguish Fuel much from the era's typical minitower PC, though there are a few unusual features.
The first is the PCI card door. Instead of the usual screw-in-the-frame arrangement for individual cards, the door secures all of them at once. The only card installed here is an audio card, a M-Audio Revolution 7.1 and the OEM version of the SGI DM8, as Fuel notoriously lacks onboard audio. Specific Audigy cards and 3.3V-modified RAD digital audio cards will also work and are a common upgrade. Certain FireWire cards can substitute for the SGI DM10, the Adaptec AFW4300B
in the red PCB form
being popular, and of course
various SCSI, Ethernet and USB cards can be used
, but IRIX only supports a very small number of USB devices. The bottommost two slots are 64-bit 66MHz slots, though any 33MHz card installed there will drop both slots to 33MHz. The top two accept 32 or 64-bit cards at 33MHz, and the topmost one can only be half-height due to internal space limits, so I put the audio card there. The Post-It on the door is a reminder to me about connecting to the L1 service processor. More about that later.
The second is the VPro video module at the bottom, using standard DVI ports. These were officially BTO options and SGI never supported Fuel users upgrading their own video cards, though of course many did so. Although Fuel internally uses the XIO bus like Octane, the Fuel VPro module is not a "regular" XIO card and doesn't use Octane's obnoxiously delicate compression connectors. VPro (specifically the "Odyssey" architecture) was the last of the SGI in-house "OpenGL on a chip" lines and is better considered a geometry accelerator than a full GPU, even by the standards of the time. The first generation V6/V8 VPros had 32MB and 128MB of video RAM respectively, of which 8MB and 104MB were available for textures, and had a curious flaw that prevented using many common desktop resolutions. The second generation V10/V12 corrected this flaw and can be coerced to run at 1920x1080 or 1920x1200, but it has only the same amount of VRAM and was basically the same chipset with a die shrink and a faster clock. VPro supports 48-bit RGBA and had some then-advanced features like hardware specular shading with per-pixel normal interpolation, and combined with relatively powerful geometry and raster engines it was adept at the solid-model rendering tasks it was primarily intended for. Unfortunately, it was also seriously limited by memory bandwidth and poorly performing texture mapping, features that were to soon become more relevant, and it was quickly surpassed in the market. None of this applies to the odd-numbered VPro chips, which are Nvidia designs and never supported on any SGI MIPS hardware.
This particular video module is a V12 DCD ("Dual-Channel Display"), shipped as a special configuration of the video module, though a standalone DCD upgrade card was also available for Octane. The DCD is not a second video card, which is not possible with Fuel, but it does enable one video card to drive and span two displays. Although a DCD is not required for stereoscopic 3D shutter glasses support, it substantially facilitates it, something (being a 3D enthusiast) I'd like to set up one of these days. The DCD does have some limitations: it is only supported on the V12, and the video memory is essentially divided between the displays, meaning a single display connected to a DCD when a dual channel mode is active ("2@" configurations) gets only half the VRAM (and TRAM). On the other hand, certain display resolutions are easier to configure on a DCD than on a single-channel V12.
I only have one V12 DCD and we won't need to dig it out for this task, but here is my spare V12 card. There isn't much to see; the board is dominated by just two ASICs, the Buzz ASIC (big heat sink) and the PB&J "pixel blaster and jammer" ASIC (little heatsink), with scattered SDRAM chips and other logic. Buzz is a single-chip graphics pipeline running at 266MHz that SGI describes as "very similar to a RISC architecture." It is compliant to OpenGL 1.2 and provides hardware accelerated geometry, transformation, lighting, clipping and texture mapping. The SDRAM is directly accessible to it on a 133MHz bus. After rendering a frame, Buzz uses PB&J to output it to the display device, which is only accessible through Buzz (only Buzz appears on the system bus, and all operations must pass through it).
The V12's case anchor is on the underside along with the attachment point for the DCD option. Some of the SDRAM is scattered here too (Samsung K4S643232F, a 2 megaword x 32-bit SDRAM).
The top half of the Fuel's rear is even more PC-like, with a regular-looking I/O plate for the ports. There are two USB ports and two PS/2 ports for keyboards and mice, two RS-232 serial ports, one IEEE-1284 parallel port and 10/100 Ethernet. The only unusual port is a USB-B port for the L1, but this requires special software, and we have an easier way to connect (again, read on). The large case fan and top-mounted power supply would look familiar to any PC builder in the early 2000s. This unit is serial #0800691073D5. All Fuels are model ("compliance model number") CMN017.
We have two tasks for this refurb: overhaul the power supply, and then replace the snaphat lithium NVRAM battery, since it is also almost certainly dead. Fuel uses a modified WTX power supply, a short-lived attempt by Intel at a unified workstation supply standard, with an
Intel 860
(
not
i860)
compatible P1 connector
and an 6-pin P3 in an 8-pin shell. They were produced by several OEMs but all were of uniformly low quality and with this one's death every single one I have ever had in stock has perished. They have also been heavily implicated as the cause of "ENV disease" where the Fuel's DS1780 environmental monitoring chips get blown out and prevent the system from starting, which can be tedious to repair.
The machine will refuse to stay powered on if expected fan signals from the power supply are not present, but it's possible to get around this by disabling the Fuel's internal environmental monitoring. However, doing so is inherently risky since
all
fan speeds will no longer adjust to temperature and a few unlucky people have wrecked their VPro boards this way when the chips overheated. In 2010 Kuba Tyszko developed an adapter set for ATX supplies that routes the proper power pins and synthesizes acceptable fan signals, and later offered a revised draft of this design for purchase (in the Ziploc bag) which I nabbed with the intent of doing the conversion when I ran out of spare power supplies. I didn't get around to it at the time, and he later refined it further into a one-board design with some additional features which
he offers for sale
(I don't get a cut, I just know he does good work), so I bought one of those. That unified board is what we'll install.
From my discussions with him it's worth noting that the OEM supplies provided more amps on +3.3V and +5V than many modern power supplies which tend to emphasize +12V for GPU power, and in that regard higher watt modern supplies are not necessarily better. Looking at the three known power supplies for Fuel, which ranged from 430W (NMB) to 460W (Sparkle and HIPRO) and assuming the manufacturer specs are at all accurate, the lowest rated current bounds are +3.3V 27A, +5V 27A, +12V I/O 15A, +12V CPU 15A, standby +5V 2A and -12V 0.6A. Notice that they have independent +12V rails. The Rosewill 650W I'm using here is rated to +3.3V 18A, +5V 18A, +12V (total) 54.1A, standby +5V 3A and -12V 0.3A, with a common +12V rail. For comparison, I also have a Rosewill 1000W on the shelf, and the only difference is the +12V rail, which now goes up to 83.3A — the additional 350W went entirely to that and
none
to any of the other rails. Note from the future: So far in practise it seems fine, but my config may not be your config, so your mileage may vary.
Access to the interior is easily furnished by removing the side panel. This is attached by thumbscrews.
The inside of the Fuel is pretty cramped and another complaint of its detractors is the heavy use of cabling, again like a PC, but not like other SGI MIPS workstations (compare with
the interior of the Indigo2
, where there is relatively little cabling). However, you can also visually parse where everything is immediately: the logic board in the back, the power supply up at the top left/northwest, the 5.25", internal drive bays and spare mounting rails at the top and mid right/northeast, and the PCI card slots and video module at the bottom. The (HIPRO 460W, in this case) power supply sits on a little shelf with a lip that holds it from the top. The video module is covered by a sheet metal shell ostensibly to reduce electrical interference and facilitate airflow, and the entire graphics module assembly is secured in place with a hidden anchor on the case bottom.
Cooling is an obvious problem in this design, so there are six fans in total for which SGI helpfully used a bright blue plastic to mark much of the airflow path. Airflow goes front to back, pulling cool air in through the grating in the front fascia and exhausting hot air out the rear
Blazing Saddles
-style. The primary cooling mechanism is the large case fan we saw at the back serving as exhaust; a big plastic baffle directs air past the logic board, the RAM and the CPU. The PSU has its own monitored fan, the VPro module has
two
, and then one fan each for the PCI slots and the hard disk bays. Surprisingly, in normal operation the Fuel is not a very noisy system, compared to, say, my Power Mac G5 Quad or MDD G4.
On top of the VPro module is a coiled DE-9 ("DB-9") cable. This is the null modem connection for the L1 service processor, which is an RS-232 port directly on the logic board, and I just leave it connected so I don't have to go mucking around with the inside as much. Again, more on that shortly.
The first step to removing the power supply is to swing out the lower hard disk bay. The single drive here is a 10Krpm Fujitsu MAW3073NP, a 73GB Ultra320 LVD and a fast hard disk for the era. After removing the hard disk(s)'s SCSI and power connectors, a single screw ...
... frees the bay to come out (a little lock tab under it is pulled to rotate it back in).
Next, we reach in and pull out the baffle straight out from its securing clips and tabs. This exposes much of the upper logic board. If we wanted to access the full logic board, the next step would be to remove the stiffener bar the hard disk bay attaches to, but we don't need to do that to work on the power supply.
Fuel is officially an IP34 ("Inhouse Processor") system, though to software it appears as an IP35 — the same as the O3Ks — making it in practice a single-node Origin 3000/Onyx 3000. The O3Ks are organized around various sorts of
bricks
, for which an exact and exhaustive list would be beyond the scope of this article, but in the Fuel's case is effectively presented as a single
C-brick
where the CPU, Bedrock interface ASIC and RAM live. Tezro rackmount nodes and workstations (IP53 and IP59) are also logically single C-bricks, and also look like an IP35 to IRIX, but Tezro supports additional CPUs and RAM in each brick.
In this view, below/south of the four RAM DIMM slots, are Xbridge (left/west) and Bedrock (right/east). Xbridge in Fuel contains both the southbridge to PCI and Super I/O devices and the Xbow crossbar for XIO, the Fuel's internal bus, which is also used in the Octanes, later Origin/Onyx servers and Tezro. XIO is 16-bit and runs at 400MHz. It is implemented as a set of two unidirectional packet-switched channels over which high-speed microtransactions are conducted between up to eight fully symmetrical devices. These devices are typically arranged in a star topology, and in Fuels the embedded Xbow's XIO endpoints ("widgets") are the Buzz chip on the VPro module, Bedrock, and the Xbridge's embedded southbridge. (The Fuel Diagnostic Reference Manual refers to the Fuel DCD as another embedded brick, an
X2-brick
.) Bedrock is the memory controller for the C-brick, making it more or less analogous to a PC northbridge, but in multinode Tez and O3K systems Bedrock also handles NUMAlink connections either directly to another C-brick or to a router. This functionality doesn't exist in Fuel, so here it serves as "just" a northbridge and the CPU's gateway to XIO.
A few other landmarks are also worth pointing out. Between Xbridge and Bedrock is the other end of the SCSI LVD connector going to one of the two onboard SCSI channels provided by an QLogic ISP12160A (hidden behind the cable). This controller is attached as a PCI device and has its own proprietary 16-bit RISC CPU that runs from external ROM and RAM. Its second SCSI channel is used for the slower 50-pin single-ended narrow SCSI bus to the DAT and optical drive so that LVD devices on the other channel can run full speed. Also visible between Xbridge and the first PCI slot is a Dallas DS1742W timekeeper. Like all Dallas timekeeper chips, it has an embedded lithium battery and many have or will die. We'll come back to this. It augments system ID information stored in the 8-pin Atmel EPROM next to it. The bright yellow "chip" next to the DIMM slots is the snaphat battery for system settings and we'll come back to that too when we fire all this up.
Fuel uses the same exceptionally bulky and expensive DDR RAM DIMMs as the O3Ks and subsequently the Tezro. These monstrous RAM sticks fit into two banks of two large slots with outer restraining clips. At least one bank must be filled, all DIMMs in a bank must match, and the only produced DIMMs came in 256MB, 512MB and 1GB sizes, so from this we get the minimum supported RAM of 512MB and maximum supported RAM of 4GB. (Counting from the top, sockets 0 and 2 form one bank, and sockets 1 and 3 form the other.) This pair was the two 256MB sticks my Fuel originally came with (which is why I wrote "512MB" on them). O3K DIMMs include not only system RAM but also
directory memory
, used to manage cache coherence between local and remote memory. However, these lowest-tier DIMMs have only the
standard directory
complement and are not recommended for systems with more than 128 processors, though of course no Fuel ever supported more than one.
The sticks (sticks! more like plates) in the system now are all 1GB DIMMs like these, and all 1GB DIMMs came with
premium directory
memory (512MB DIMMs swung both ways). With four installed our RAM is maxed out.
The CPU is here on a PIMM ("processor integrated multi-module") board that connects to the main logic board via a screw-down compression connector next to Bedrock. This PIMM is the top-spec 030-2023-001, a 900MHz R16000A with 8MB of L2 cache, to which the CPU has its own direct interface at half the clock speed (thus 450MHz). The 900MHz is the only PIMM to have 8MB of L2; all other PIMMs have 4MB, or 2MB in the very weakest 500MHz R14K. Rather few of the 900MHz PIMMs were ever made and it took me awhile to arrange getting this one. If these speeds seem slow, well, they are, but that appears to have been deliberate on SGI's part to reduce heat and power usage. Notice that the PIMM's heatsink is intentionally rotated 90 degrees compared to Xbridge and Bedrock to aid in airflow.
For a better view, here is the original PIMM my Fuel came with, a 600MHz R14000A with 4MB of L2. The cache is provided by the four IBM 09K0767 (0436A8CBLBB) 8Mbit (1MB) SRAMs surrounding the CPU heatsink, with tags stored in the 4Mbit (512K) 06K3517 (0436A4CBLBB) located slightly further out.
I have no idea if this PIMM still works and I will probably never be able to find out with the systems I have here, because one other big flaw with Fuel is that the logic board runs at a fixed speed. Installing a PIMM faster than what the board is flashed to will work, but the system won't run it at the faster speed until the logic board is reflashed. This can be done in IRIX (the magic command is
flash -o
), and once the board is flashed up, it will run the new PIMM at the proper speed — but
then
it won't be able to use the original PIMM anymore, or any PIMM slower than the speed it's now configured for. You can
down
flash the board from IRIX too, but that process is not nearly so simple and if my 900MHz PIMM dies, the only way I can do so is ... to find another 900MHz PIMM. Since my other system board and other spare PIMMs are 800MHz, this 600MHz PIMM is pretty much just a display piece now. Oh well, we ride the bleeding edge here at Floodgap.
Finally, the PCI slots. The M-Audio card is in the top slot and you can also see the QLogic ISP12160A dual-channel SCSI controller. What you can't see is a QFP hidden under the VPro's metal shroud at the bottom. This is a Motorola XCF5206EFT54, a 54MHz MCF5206e second-generation ColdFire CPU serving as the L1 service processor. This chip implements an onboard DUART to provide serial port access and has its own external ROM and ROM. We'll be talking to it soon.
So, that power supply. We'll install the Rosewill 650W ATX supply here (black unit), which is smaller than the modified WTX HIPRO 460W PSU it will be replacing (plain metal unit, previously deceased power supply for comparison purposes). We can't transplant the stabilizer lip to it but since it's smaller and lighter it should sit just fine on the shelf.
Here is the 24-pin P1 main power connector. The Fuel OEM supply is the white plastic shell. Both connectors will mate, but an ATX supply is decidedly not electrically compatible, as the pinout on the Fuel supply corresponds to
the WTX variant used with Intel 860 PC chipsets
. Kuba's board puts the right ATX rails in the right WTX places and provides the necessary phony fan signal to satisfy the service processor, or if you actually
do
have a power supply that generates and responds to fan control signals, you can jumper it in instead.
A further divergence is the 8-pin plug, which superficially resembles an ATX 2x4 processor power connector (e.g., two P4s lashed together), but notice that two of the pins are missing on the Fuel OEM supply's. That's because, as mentioned, it's actually an
Intel 860-compatible WTX P3
. It only carries +12V and ground, and only on six of the eight lines.
To avoid any damage to the DIMM slots, which aren't all that sturdy, we'll take those out first.
Next the P1 ...
... and P3, itself next to the connector for the front panel, which we'll pull off here also because it will make things a little easier later on.
Then we'll remove the mounting screws ...
... and extract the old and busted.
The 650W new hotness is smaller than the old supply, so it fits easily.
Fortunately the mounting holes are the same, since the original wasn't a true WTX form factor. I just used the same mounting screws the old supply was using. Make sure the power supply's cutoff switch (if any)
is off
before proceeding.
The logic board side of Kuba's adaptor board has the six populated elements of the 8-pin P3, so it aligns with the top, and the 24-pin P1 beneath.
Installed, or at least I thought it was (big heaping bowl of foreshadowing).
Before we start things up, we'll also pull and replace the snaphat battery. The snaphat is a proprietary lithium battery and crystal combination that clips onto various STMicroelectronics timekeepers (yes, there are two on the Fuel board, the Dallas DS1742W and this one). The Fuel can operate with a dead or missing snaphat, but obviously it will have a preposterous time value and certain other settings will not be retained either.
A little spudger action — nylon only! — was required to loosen the old one up by freeing its clips from the top and bottom edges of the chip. This bent the pins a bit but it's going to the recycler anyway. Note the holes on the chip where the pins go.
The idea is that the battery and crystal need not be exposed to high temperatures during surface mounting and can be attached at final assembly, which is done by lining up the bottom pins with the bottom holes on the SOIC chip, then snapping the top clip on the top of the chip and rotating it down to insert the contacts in both holes and snap the bottom chip onto the bottom edge. Nominal voltage for the snaphat's embedded battery is 2.8V, so this replacement checks out good. The Fuel shipped with a 48mAh M4T28-BR12SH1, but I am using a 120mAh M4T32-BR12SH1, which is compatible and lasts substantially longer, though being bigger it's a little more fiddly to position on the SOIC. Fortunately there are third-party replacements for these now. When installing it, make sure the corner with the dot on it points towards the power supply (and away from the capacitors it sits next to).
Putting the RAM back.
Finally, we put back on the front panel connector and plug the ATX supply's P1 connector into the interposer board. From there, we'll connect a null modem to the L1 service processor's internal serial port, start
picocom
at 38400bps 8N1, and fire up the new power supply. Immediately a bright orange light illuminates on the interposer and the L1 prompt appears. We are now talking to the little ColdFire chip.
ALERT: Unknown PSC: 2


SGI SN1 L1 Controller
Firmware Image B: Rev. 1.18.3, Built 11/22/2002 10:24:40


001a01-L1>help
Commands are:
*                  autopower|apwr     junkbus|jb|bedrock brick              
partdb             cpu                nia|ni|ctc         nib                
iia|ii|cti         iib                iic                iid                
config|cfg         debug              display|dsp        env                
fan                help|hlp           history|hist       l1dbg              
link               log                ioport|ioprt       istat              
l1                 leds               margin|mgn         network            
pimm               port|prt           power|pwr          reset|rst          
nmi                softreset|softrst  select|sel         serial             
eeprom             uart               usb                verbose            
router|rtr         date               nvram              security           
nextgen            flash              reboot_l1          version|ver        
pbay               test|tst           scan               pci                

enter 'hlp <cmd>' for more help on a single command.
The prompt
001a01-L1>
is invariant on the Fuel. On multinode systems there are multiple L1s chosen with the
select
command, and the identifier in the prompt would break down as the rack number, brick type and slot position within the rack so you know which one you're talking to. Since the Fuel only has its single integrated C-brick ("A") and it is always in "rack" one "slot" one, the prompt is the same on any Fuel system. Some commands are self-explanatory, some commands aren't obviously relevant, and some commands shouldn't be touched by mortal man (SGI engineers are not mortal men). We're mostly interested in the current state of the power and environment sensors, so let's see how standby is looking.
001a01-L1>env
Environmental monitoring is enabled and running.

Description    State       Warning Limits     Fault Limits       Current
-------------- ----------  -----------------  -----------------  -------
           12V   Wait Pwr  10%  10.80/ 13.20  20%   9.60/ 14.40    0.00
        12V IO   Wait Pwr  10%  10.80/ 13.20  20%   9.60/ 14.40    3.25
            5V   Wait Pwr  10%   4.50/  5.50  20%   4.00/  6.00    0.00
          3.3V   Wait Pwr  10%   2.97/  3.63  20%   2.64/  3.96    0.58
          2.5V   Wait Pwr  10%   2.25/  2.75  20%   2.00/  3.00    0.00
          1.5V   Wait Pwr  10%   1.35/  1.65  20%   1.20/  1.80    0.00
        5V aux   Wait Pwr  10%   4.50/  5.50  20%   4.00/  6.00    5.07
      3.3V aux   Wait Pwr  10%   2.97/  3.63  20%   2.64/  3.96    3.29
PIMM0 12V bias   Wait Pwr  10%  10.80/ 13.20  20%   9.60/ 14.40    3.25
  Asterix SRAM   Wait Pwr  10%   2.25/  2.75  20%   2.00/  3.00    0.04
   Asterix CPU   Disabled  10%   0.00/  0.00  20%   0.00/  0.00    0.00
    PIMM0 1.5V   Wait Pwr  10%   1.35/  1.65  20%   1.20/  1.80    0.04
PIMM0 3.3V aux   Wait Pwr  10%   2.97/  3.63  20%   2.64/  3.96    3.29
  PIMM0 5V aux   Wait Pwr  10%   4.50/  5.50  20%   4.00/  6.00    5.07
  XIO 12V bias   Wait Pwr  10%  10.80/ 13.20  20%   9.60/ 14.40    0.00
        XIO 5V   Wait Pwr  10%   4.50/  5.50  20%   4.00/  6.00    0.03
      XIO 2.5V   Wait Pwr  10%   2.25/  2.75  20%   2.00/  3.00    0.00
  XIO 3.3V aux   Wait Pwr  10%   2.97/  3.63  20%   2.64/  3.96    3.29

Description    State       Warning RPM  Current RPM
-------------- ----------  -----------  -----------
FAN 0  EXHAUST   Wait Pwr          920            0
FAN 1       HD   Wait Pwr         1560            0
FAN 2      PCI   Wait Pwr         1120            0
FAN 3    XIO 1   Wait Pwr         1600            0
FAN 4    XIO 2   Wait Pwr         1600            0
FAN 5       PS   Wait Pwr         1600            0

                           Advisory   Critical   Fault      Current
Description    State       Temp       Temp       Temp       Temp   
-------------- ----------  ---------  ---------  ---------  ---------
NODE 0           Wait Pwr   60C/140F   65C/149F   70C/158F   27C/ 80F
NODE 1           Wait Pwr   60C/140F   65C/149F   70C/158F   27C/ 80F
NODE 2           Wait Pwr   60C/140F   65C/149F   70C/158F   27C/ 80F
PIMM             Wait Pwr   60C/140F   65C/149F   70C/158F   26C/ 78F
ODYSSEY          Wait Pwr   60C/140F   65C/149F   70C/158F   25C/ 77F
BEDROCK          Wait Pwr  Not currently available
Most of these are self-explanatory, though some are hangovers no longer relevant to current systems like "Asterix CPU." We see all six fans and multiple voltages, plus the six temperature sensors ("NODE" in this case does not refer to a processor node). The L1 runs anytime there is standby power ("5V aux" and "3.3V aux") so that much must be up, and those voltages in particular look okay. However, as the system is not powered on there are no active fans and the machine is at room temperature (I was doing this inside the home server room where it's a bit warmer), and because we have not connected the ATX's P4 lines (used to generate the WTX P3), we don't have +12V everywhere yet. Let's power it off at the rear switch and plug that in now.
Up we go:
ALERT: Unknown PSC: 2


SGI SN1 L1 Controller
Firmware Image B: Rev. 1.18.3, Built 11/22/2002 10:24:40


001a01-L1>env
Environmental monitoring is enabled and running.

Description    State       Warning Limits     Fault Limits       Current
-------------- ----------  -----------------  -----------------  -------
           12V   Wait Pwr  10%  10.80/ 13.20  20%   9.60/ 14.40    3.06
        12V IO   Wait Pwr  10%  10.80/ 13.20  20%   9.60/ 14.40    3.06
            5V   Wait Pwr  10%   4.50/  5.50  20%   4.00/  6.00    0.03
          3.3V   Wait Pwr  10%   2.97/  3.63  20%   2.64/  3.96    0.55
          2.5V   Wait Pwr  10%   2.25/  2.75  20%   2.00/  3.00    0.00
          1.5V   Wait Pwr  10%   1.35/  1.65  20%   1.20/  1.80    0.00
        5V aux   Wait Pwr  10%   4.50/  5.50  20%   4.00/  6.00    5.07
      3.3V aux   Wait Pwr  10%   2.97/  3.63  20%   2.64/  3.96    3.29
PIMM0 12V bias   Wait Pwr  10%  10.80/ 13.20  20%   9.60/ 14.40    3.06
  Asterix SRAM   Wait Pwr  10%   2.25/  2.75  20%   2.00/  3.00    0.04
   Asterix CPU   Disabled  10%   0.00/  0.00  20%   0.00/  0.00    0.00
    PIMM0 1.5V   Wait Pwr  10%   1.35/  1.65  20%   1.20/  1.80    0.03
PIMM0 3.3V aux   Wait Pwr  10%   2.97/  3.63  20%   2.64/  3.96    3.29
  PIMM0 5V aux   Wait Pwr  10%   4.50/  5.50  20%   4.00/  6.00    5.07
  XIO 12V bias   Wait Pwr  10%  10.80/ 13.20  20%   9.60/ 14.40    3.06
        XIO 5V   Wait Pwr  10%   4.50/  5.50  20%   4.00/  6.00    0.03
      XIO 2.5V   Wait Pwr  10%   2.25/  2.75  20%   2.00/  3.00    0.00
  XIO 3.3V aux   Wait Pwr  10%   2.97/  3.63  20%   2.64/  3.96    3.29

Description    State       Warning RPM  Current RPM
-------------- ----------  -----------  -----------
FAN 0  EXHAUST   Wait Pwr          920            0
FAN 1       HD   Wait Pwr         1560            0
FAN 2      PCI   Wait Pwr         1120            0
FAN 3    XIO 1   Wait Pwr         1600            0
FAN 4    XIO 2   Wait Pwr         1600            0
FAN 5       PS   Wait Pwr         1600            0

                           Advisory   Critical   Fault      Current
Description    State       Temp       Temp       Temp       Temp   
-------------- ----------  ---------  ---------  ---------  ---------
NODE 0           Wait Pwr   60C/140F   65C/149F   70C/158F   27C/ 80F
NODE 1           Wait Pwr   60C/140F   65C/149F   70C/158F   27C/ 80F
NODE 2           Wait Pwr   60C/140F   65C/149F   70C/158F   27C/ 80F
PIMM             Wait Pwr   60C/140F   65C/149F   70C/158F   26C/ 78F
ODYSSEY          Wait Pwr   60C/140F   65C/149F   70C/158F   26C/ 78F
BEDROCK          Wait Pwr  Not currently available
A couple more power lines are now alive and everything else looks stable. It's time for the moment of truth. I put back on the main blue air baffle and started power manually from the L1.
001a01-L1>power up
001a01-L1>env
Environmental monitoring is enabled and running.

Description    State       Warning Limits     Fault Limits       Current
-------------- ----------  -----------------  -----------------  -------
           12V    Enabled  10%  10.80/ 13.20  20%   9.60/ 14.40   12.06
        12V IO    Enabled  10%  10.80/ 13.20  20%   9.60/ 14.40   12.12
            5V    Enabled  10%   4.50/  5.50  20%   4.00/  6.00    5.04
          3.3V    Enabled  10%   2.97/  3.63  20%   2.64/  3.96    3.35
          2.5V    Enabled  10%   2.25/  2.75  20%   2.00/  3.00    2.46
          1.5V    Enabled  10%   1.35/  1.65  20%   1.20/  1.80    1.47
        5V aux    Enabled  10%   4.50/  5.50  20%   4.00/  6.00    5.04
      3.3V aux    Enabled  10%   2.97/  3.63  20%   2.64/  3.96    3.29
PIMM0 12V bias    Enabled  10%  10.80/ 13.20  20%   9.60/ 14.40   12.12
  Asterix SRAM    Enabled  10%   2.25/  2.75  20%   2.00/  3.00    2.51
   Asterix CPU   Disabled  10%   0.00/  0.00  20%   0.00/  0.00    0.00
    PIMM0 1.5V    Enabled  10%   1.35/  1.65  20%   1.20/  1.80    1.49
PIMM0 3.3V aux    Enabled  10%   2.97/  3.63  20%   2.64/  3.96    3.29
  PIMM0 5V aux    Enabled  10%   4.50/  5.50  20%   4.00/  6.00    5.04
  XIO 12V bias    Enabled  10%  10.80/ 13.20  20%   9.60/ 14.40   11.94
        XIO 5V    Enabled  10%   4.50/  5.50  20%   4.00/  6.00    5.04
      XIO 2.5V    Enabled  10%   2.25/  2.75  20%   2.00/  3.00    2.46
  XIO 3.3V aux    Enabled  10%   2.97/  3.63  20%   2.64/  3.96    3.29

Description    State       Warning RPM  Current RPM
-------------- ----------  -----------  -----------
FAN 0  EXHAUST    Enabled          920         1237
FAN 1       HD    Enabled         1560         2337
FAN 2      PCI    Enabled         1120         1618
FAN 3    XIO 1    Enabled         1600         2337
FAN 4    XIO 2    Enabled         1600         2259
FAN 5       PS    Enabled         1600         2457

                           Advisory   Critical   Fault      Current
Description    State       Temp       Temp       Temp       Temp   
-------------- ----------  ---------  ---------  ---------  ---------
NODE 0            Enabled   60C/140F   65C/149F   70C/158F   27C/ 80F
NODE 1            Enabled   60C/140F   65C/149F   70C/158F   27C/ 80F
NODE 2            Enabled   60C/140F   65C/149F   70C/158F   27C/ 80F
PIMM              Enabled   60C/140F   65C/149F   70C/158F   27C/ 80F
ODYSSEY           Enabled   60C/140F   65C/149F   70C/158F   26C/ 78F
BEDROCK           Enabled   70C/158F   75C/167F   80C/176F   26C/ 78F
Our fans are on and the power is up, and everything looks like it's in range.
The front LED properly showed red as it would initially, and a little green LED was now lit on the interposer. I gave it about 30 seconds and checked the status again.
001a01-L1>env
Environmental monitoring is enabled and running.

Description    State       Warning Limits     Fault Limits       Current
-------------- ----------  -----------------  -----------------  -------
           12V    Enabled  10%  10.80/ 13.20  20%   9.60/ 14.40   12.00
        12V IO    Enabled  10%  10.80/ 13.20  20%   9.60/ 14.40   12.12
            5V    Enabled  10%   4.50/  5.50  20%   4.00/  6.00    5.07
          3.3V    Enabled  10%   2.97/  3.63  20%   2.64/  3.96    3.35
          2.5V    Enabled  10%   2.25/  2.75  20%   2.00/  3.00    2.46
          1.5V    Enabled  10%   1.35/  1.65  20%   1.20/  1.80    1.47
        5V aux    Enabled  10%   4.50/  5.50  20%   4.00/  6.00    5.04
      3.3V aux    Enabled  10%   2.97/  3.63  20%   2.64/  3.96    3.29
PIMM0 12V bias    Enabled  10%  10.80/ 13.20  20%   9.60/ 14.40   12.06
  Asterix SRAM    Enabled  10%   2.25/  2.75  20%   2.00/  3.00    2.51
   Asterix CPU   Disabled  10%   0.00/  0.00  20%   0.00/  0.00    0.00
    PIMM0 1.5V    Enabled  10%   1.35/  1.65  20%   1.20/  1.80    1.49
PIMM0 3.3V aux    Enabled  10%   2.97/  3.63  20%   2.64/  3.96    3.29
  PIMM0 5V aux    Enabled  10%   4.50/  5.50  20%   4.00/  6.00    5.04
  XIO 12V bias    Enabled  10%  10.80/ 13.20  20%   9.60/ 14.40   11.94
        XIO 5V    Enabled  10%   4.50/  5.50  20%   4.00/  6.00    5.07
      XIO 2.5V    Enabled  10%   2.25/  2.75  20%   2.00/  3.00    2.46
  XIO 3.3V aux    Enabled  10%   2.97/  3.63  20%   2.64/  3.96    3.29

Description    State       Warning RPM  Current RPM
-------------- ----------  -----------  -----------
FAN 0  EXHAUST    Enabled          920         1246
FAN 1       HD    Enabled         1560         2354
FAN 2      PCI    Enabled         1120         1618
FAN 3    XIO 1    Enabled         1600         2354
FAN 4    XIO 2    Enabled         1600         2290
FAN 5       PS    Enabled         1600         2475

                           Advisory   Critical   Fault      Current
Description    State       Temp       Temp       Temp       Temp   
-------------- ----------  ---------  ---------  ---------  ---------
NODE 0            Enabled   60C/140F   65C/149F   70C/158F   35C/ 95F
NODE 1            Enabled   60C/140F   65C/149F   70C/158F   31C/ 87F
NODE 2            Enabled   60C/140F   65C/149F   70C/158F   28C/ 82F
PIMM              Enabled   60C/140F   65C/149F   70C/158F   39C/102F
ODYSSEY           Enabled   60C/140F   65C/149F   70C/158F   27C/ 80F
BEDROCK           Enabled   70C/158F   75C/167F   80C/176F   34C/ 93F
That all looked good, so let's see if we can do it again before we close everything up and do a full power on.
001a01-L1>power down
001a01-L1>
And ... uh oh:
001a01-L1>power up
001a01 ATTN: XIO 2.5V low fault limit reached  0.585V.

001a01 ATTN: brick auto power down in 30 seconds

001a01-L1>
001a01 ATTN: brick auto power down in 25 seconds

001a01 ATTN: brick auto power down in 20 seconds

001a01 ATTN: brick auto power down in 15 seconds

001a01 ATTN: brick auto power down in 10 seconds

001a01 ATTN: FAN 0 warning limit reached @ 0 RPM.

001a01 ATTN: FAN 0 fault limit reached @ 0 RPM.

001a01 ATTN: brick auto power down in 5 seconds

001a01 ATTN: brick is powering down now!
Not only did one of the voltage lines suddenly take a dump, but fan 0 is the main exhaust and it had abruptly stopped turning. Following its programming, the L1 immediately (and appropriately) interpreted this as a critical failure and took the system back down.
Kuba's board has a kickstart button you can use to force power through the system for debugging purposes when the L1 won't cooperate. With the kickstart button on the power board held in, the voltages no longer looked nice:
001a01-L1>env
Environmental monitoring is enabled and running.

Description    State       Warning Limits     Fault Limits       Current
-------------- ----------  -----------------  -----------------  -------
           12V   Wait Pwr  10%  10.80/ 13.20  20%   9.60/ 14.40    3.31
        12V IO   Wait Pwr  10%  10.80/ 13.20  20%   9.60/ 14.40   12.12
            5V   Wait Pwr  10%   4.50/  5.50  20%   4.00/  6.00    5.07
          3.3V   Wait Pwr  10%   2.97/  3.63  20%   2.64/  3.96    3.35
          2.5V   Wait Pwr  10%   2.25/  2.75  20%   2.00/  3.00    0.01
          1.5V   Wait Pwr  10%   1.35/  1.65  20%   1.20/  1.80    0.00
        5V aux   Wait Pwr  10%   4.50/  5.50  20%   4.00/  6.00    5.07
      3.3V aux   Wait Pwr  10%   2.97/  3.63  20%   2.64/  3.96    3.29
PIMM0 12V bias   Wait Pwr  10%  10.80/ 13.20  20%   9.60/ 14.40   12.12
  Asterix SRAM   Wait Pwr  10%   2.25/  2.75  20%   2.00/  3.00    0.40
   Asterix CPU   Disabled  10%   0.00/  0.00  20%   0.00/  0.00    0.00
    PIMM0 1.5V   Wait Pwr  10%   1.35/  1.65  20%   1.20/  1.80    0.00
PIMM0 3.3V aux   Wait Pwr  10%   2.97/  3.63  20%   2.64/  3.96    3.29
  PIMM0 5V aux   Wait Pwr  10%   4.50/  5.50  20%   4.00/  6.00    5.07
  XIO 12V bias   Wait Pwr  10%  10.80/ 13.20  20%   9.60/ 14.40    3.31
        XIO 5V   Wait Pwr  10%   4.50/  5.50  20%   4.00/  6.00    5.07
      XIO 2.5V   Wait Pwr  10%   2.25/  2.75  20%   2.00/  3.00    0.59
  XIO 3.3V aux   Wait Pwr  10%   2.97/  3.63  20%   2.64/  3.96    3.29

Description    State       Warning RPM  Current RPM
-------------- ----------  -----------  -----------
FAN 0  EXHAUST   Wait Pwr          920            0
FAN 1       HD   Wait Pwr         1560         2244
FAN 2      PCI   Wait Pwr         1120         1587
FAN 3    XIO 1   Wait Pwr         1600         2244
FAN 4    XIO 2   Wait Pwr         1600         2185
FAN 5       PS   Wait Pwr         1600         2493

                           Advisory   Critical   Fault      Current
Description    State       Temp       Temp       Temp       Temp   
-------------- ----------  ---------  ---------  ---------  ---------
NODE 0           Wait Pwr   60C/140F   65C/149F   70C/158F   32C/ 89F
NODE 1           Wait Pwr   60C/140F   65C/149F   70C/158F   32C/ 89F
NODE 2           Wait Pwr   60C/140F   65C/149F   70C/158F   29C/ 84F
PIMM             Wait Pwr   60C/140F   65C/149F   70C/158F   32C/ 89F
ODYSSEY          Wait Pwr   60C/140F   65C/149F   70C/158F   29C/ 84F
BEDROCK          Wait Pwr  Not currently available
More of the +12V lines looked bad, and as that readout would indicate, the exhaust fan had just plain quit: there was no rear fan activity at all. I turned off the system and checked the PSU with an ATX tester, and all the measurements looked good, so I asked Kuba what he thought about the voltages and the symptoms. His worry was that somehow in the process of bringing it up I had blown one of the DS1780s, like,
right then
, and directed me to Josh Kravitz for a second opinion, who is familiar with their repair. (This is sounding like my actual office profession.)
Just to determine my fallback position, I got the 800MHz spare out. Unsurprisingly its power supply was also dead, so I put the interposer and another tested-good ATX supply into it. The orange light came on, but there was no answer from its L1 on the serial port, and no response to any presses on the front panel buttons.
Since that wasn't very encouraging, I removed the interposer and went back to work on the 900MHz. Josh hadn't seen this exact pattern before, but pointed out that none of the +12V or +12V-derived lines on the main logic board were correct. It seemed very unlikely to him that the DS1780s were bad, because they monitor different sections of the board yet seemed to be reporting consistently low values in agreement with each other, suggesting that the voltages really
were
low. On top of that, the fans are also powered by the main board's +12V, and the exhaust fan, the largest in the system, almost certainly needs more than three volts to turn. The +12V lines that
were
good, such as the PIMM's, come in through the P3 — not the P1. And where are these +12V lines on P1? On the 860 variant of WTX, they're all on one side of the connector.
So Josh's proposed next step? Pound that sucker in harder. I don't remember it being loose or getting caught on the front panel wires under it before, but I duly reseated the interposer board and this time practically mashed it into the logic board connectors. That got me an audible thunk when it settled in that I didn't get the first time.
A white front LED — that's looking better already! It must have wormed itself out of the connector during the bring-up. When this LED appears, the L1 has successfully started the C-brick.
001a01-L1>env
Environmental monitoring is enabled and running.

Description    State       Warning Limits     Fault Limits       Current
-------------- ----------  -----------------  -----------------  -------
           12V    Enabled  10%  10.80/ 13.20  20%   9.60/ 14.40   12.06
        12V IO    Enabled  10%  10.80/ 13.20  20%   9.60/ 14.40   12.12
            5V    Enabled  10%   4.50/  5.50  20%   4.00/  6.00    5.04
          3.3V    Enabled  10%   2.97/  3.63  20%   2.64/  3.96    3.35
          2.5V    Enabled  10%   2.25/  2.75  20%   2.00/  3.00    2.46
          1.5V    Enabled  10%   1.35/  1.65  20%   1.20/  1.80    1.47
        5V aux    Enabled  10%   4.50/  5.50  20%   4.00/  6.00    5.04
      3.3V aux    Enabled  10%   2.97/  3.63  20%   2.64/  3.96    3.29
PIMM0 12V bias    Enabled  10%  10.80/ 13.20  20%   9.60/ 14.40   12.12
  Asterix SRAM    Enabled  10%   2.25/  2.75  20%   2.00/  3.00    2.51
   Asterix CPU   Disabled  10%   0.00/  0.00  20%   0.00/  0.00    0.00
    PIMM0 1.5V    Enabled  10%   1.35/  1.65  20%   1.20/  1.80    1.49
PIMM0 3.3V aux    Enabled  10%   2.97/  3.63  20%   2.64/  3.96    3.29
  PIMM0 5V aux    Enabled  10%   4.50/  5.50  20%   4.00/  6.00    5.04
  XIO 12V bias    Enabled  10%  10.80/ 13.20  20%   9.60/ 14.40   12.00
        XIO 5V    Enabled  10%   4.50/  5.50  20%   4.00/  6.00    5.04
      XIO 2.5V    Enabled  10%   2.25/  2.75  20%   2.00/  3.00    2.46
  XIO 3.3V aux    Enabled  10%   2.97/  3.63  20%   2.64/  3.96    3.29

Description    State       Warning RPM  Current RPM
-------------- ----------  -----------  -----------
FAN 0  EXHAUST    Enabled          920         1237
FAN 1       HD    Enabled         1560         2337
FAN 2      PCI    Enabled         1120         1618
FAN 3    XIO 1    Enabled         1600         2337
FAN 4    XIO 2    Enabled         1600         2274
FAN 5       PS    Enabled         1600         2457

                           Advisory   Critical   Fault      Current
Description    State       Temp       Temp       Temp       Temp
-------------- ----------  ---------  ---------  ---------  ---------
NODE 0            Enabled   60C/140F   65C/149F   70C/158F   28C/ 82F
NODE 1            Enabled   60C/140F   65C/149F   70C/158F   27C/ 80F
NODE 2            Enabled   60C/140F   65C/149F   70C/158F   26C/ 78F
PIMM              Enabled   60C/140F   65C/149F   70C/158F   29C/ 84F
ODYSSEY           Enabled   60C/140F   65C/149F   70C/158F   25C/ 77F
BEDROCK           Enabled   70C/158F   75C/167F   80C/176F   26C/ 78F
I switched the serial connection to port 1 on the rear at 9600bps 8-N-1, connected an LCD to DVI port 1 of the V12 DCD and plugged in a USB keyboard-mouse combo.
IP35 PROM SGI Version 6.210  built 02:33:51 PM Aug 26, 2004
Running in DDR mode
Testing/Initializing memory ...............		DONE
Copying PROM code to memory ...............		DONE
Discovering local IO ......................		DONE
Discovering NUMAlink connectivity .........		
Local hub NUMAlink is down.
*** Local network link down
DONE
Found 1 objects (1 hubs, 0 routers) in 30361 usec
Waiting for peers to complete discovery....		DONE
No other nodes present; becoming global master
Global master is /hw/rack/001/bay/01
Intializing any CPUless nodes..............		DONE
Checking partitioning information .........		DONE
No other nodes present; becoming partition master
Loading BASEIO prom .......................		DONE

BASEIO PROM Monitor SGI Version 6.210  built 02:30:38 PM Aug 26, 2004 (BE64)
1 CPUs on 1 nodes found.
NVRAM checksum is incorrect: reinitializing.
Automatic update of PROM environment disabled

PS/2 Keyboard & Mouse diagnostics
    No keyboard found, skipping keyboard test
    No mouse found, skipping mouse test

    Missing PS/2 device(s) AND console set to "g"
PS/2 Keyboard & Mouse diagnostics passed with a possible problem

Graphics diagnostics

Odyssey board #0 found on nasid 0
Running Odyssey xtalk sanity diag...
        Board version 1 - Buzz revision 3B
        On board sdram size: 128 Mb
        Cas latency: CAS 3
        4 banks by sdram module
Running Odyssey Buzz registers diag...
Device passed diagnostics

Installing PROM Device drivers ............             
Base I/O Ethernet set to /dev/ethernet/ef0
Installing Graphics Console...
graphics install: searching for pipe 0

Walking SCSI Adapter 0, (pci id 1)
1- 2- 3- 4- 5- 6- 7- 8- 9- 10- 11- 12- 13- 14- 15- = 0 device(s)


Walking SCSI Adapter 1, (pci id 1)
1- 2- 3- 4- 5- 6- 7- 8- 9- 10- 11- 12- 13- 14- 15- = 0 device(s)

Initializing PROM Device drivers ..........             DONE
None of the SCSI devices were connected, so I expected it not to boot, but it did get into the PROM monitor just fine. Let's plug in everything on the SCSI buses and hook it up to the capture rig for some victory shots. These are direct grabs from the V12 DCD's DVI port. Compare them to
the corresponding screenshots from the Indigo2
.
Again, one of the unique features of SGI MIPS systems (and the first-gen VWs) is the PROM monitor, designed to be graphically congruent with IRIX, and descended from the Advanced RISC Computing (ARC) specification modified for SGI's usage ("ARCS"). It provides a simple diagnostic menu on bootup and can also be run over a serial port when the graphics aren't present or working. ARC was developed by the Advanced Computing Environment consortium, an attempt at developing x86 and RISC reference platforms for Unix and Windows NT, though it was never a harmonious industry union and several notable absences, IBM, Sun, HP and Intel being the most significant, meant it lacked big-enough names to hold it together. ACE consequently splintered within a year, but while no computer, not even SGI MIPS systems, was ever fully compliant with the specification,  ARC remained the boot device specification in Windows NT until Windows Vista.
The main menu is basically the same as the Indigo2's. Unlike that system, however, we have a fully bootable install of IRIX ready to go and we're just using the PROM monitor to verify the system is working as expected.
From the PROM monitor's simple shell we query the system with the embedded
hinv -v
command to make sure everything is back up, and it is. Note that while the L1 called it an A-brick, it's still functionally an IP35 C-brick, and the module is now identified as
001c01
, i.e., a C-brick in "rack" one "slot" one. We see our 900MHz R16000A, 450MHz 8MB L2 cache and integrated FPU, and all 4GB of "premium" (directory) RAM. The single Bedrock is enumerated, running at 200MHz. The two other XIO widgets are an apparent phantom one (this is actually Buzz on the V12 DCD) and then the southbridge, with the PCI-attached SCSI controller (and the optical drive and hard disk, but not the dopey DAT), a PCI device identified as
1412:1724
(the audio chip on the M-Audio card), the SuperIO and Ethernet controllers, and the USB OHCI controller. Finally, XBow and the presence of Odyssey graphics are noted.
Everything we expect has shown up and the system appears to be ready to go, so let's return our attention to the 800MHz spare and figure out why I can't get an L1 prompt. I bought a second ATX board from Kuba and cracked the spare back open.
My immediate suspect was the
other
timekeeper, a Dallas DS1742W next to the Xbridge, which like most Dallas chips has its own embedded lithium battery. In other SGI systems, the death of the Dallas can corrupt or blank critical system settings (e.g., the Indy will forget its Ethernet MAC address), so that put it at the top of my list to check. I found varying reports on what a dead Dallas would do to a Fuel and the small EEPROM nearby is supposed to hold some of these critical settings, but there are third-party replacements available (don't bother trying to find an NOS chip, the Chinese counterfeiter scum have made finding a real one impossible) that expose a replaceable external battery, so I bought one to try out from an unaffiliated eBay seller.
Mercifully, this timekeeper chip is socketed, and can be extracted very easily without a chip puller. Just pull straight up.
This seller provides their homegrown substitute with a 3V Panasonic BR2477A, a much bigger battery than the Dallas' original (1000mAh), and externally replaceable. Now that I had a chance to look at it, I was worried it wouldn't clear the Xbridge's heatsink, but at worst we could clip off the battery and run wires from its terminals to an external holder if necessary. A second socket is included which I figured I could also try to gain it extra height.
The replacement chip on this substitute is a Maxim DS1558D, functionally equivalent in every respect that matters.
Although it's possible to do the installation "deep," it's easier to take off the stiffener bar (rotate out the lower drive bay, then remove one screw) ...
... and free up and remove the rear exhaust fan. When reconnecting it to the logic board, orient the black wire on its connector towards the rear ports.
Pin 1 goes next to the Xbridge (not next to the 8-pin EEPROM). To my delight it
just
fit, and I didn't need to use the spare socket after all.
I confirmed the fit was still good with the blue shroud installed, and it was: the battery does not prevent the air intake from contacting the heatsink. This is also good reassurance that the heatsink won't get hot enough to ignite the battery's rim — that would certainly be enough to melt the shroud's plastic as well, and the L1 should shut us down long before that happens.
I installed the second ATX interposer and got another Rosewill supply off the shelf in the stock room, plugged in the P1 connector and ...
SGI SN1 L1 Controller
Firmware Image B: Rev. 1.38.11, Built 09/14/2005 14:20:35


001a01-L1>
Yay! It lives! ... except
then
it decided to try to auto-power itself up unbidden.
I knew this would fail since there is no rear fan and no RAM, and I haven't even plugged in the P3 connector, but I decided to see how far it would get. Notice that the L1 firmware image on this machine is rather newer than the one in the 900MHz.
INFO: 001a01 will power up system in  5 seconds...
INFO: 001a01 powering up the system.

001a01 ATTN: 12V low fault limit reached @  0.750V.

001a01 ATTN: brick auto power down in 30 seconds

001a01 ATTN: brick auto power down in 25 seconds

001a01 ATTN: brick auto power down in 20 seconds

001a01 ATTN: brick auto power down in 15 seconds

001a01 ATTN: FAN 0 warning limit reached @ 0 RPM.

001a01 ATTN: FAN 0 fault limit reached @ 0 RPM.

001a01 ATTN: brick auto power down in 10 seconds

001a01 ATTN: brick auto power down in 5 seconds

001a01 ATTN: brick is powering down now!
Okay, so let's add RAM, reconnect the fan and plug in P3. I pulled out two 1GB sticks from the parts box and put them in sockets 1 and 3.
001a01-L1>env
Environmental monitoring is enabled and running.

Description    State       Warning Limits     Fault Limits       Current
-------------- ----------  -----------------  -----------------  -------
           12V   Wait Pwr  10%  10.80/ 13.20  20%   9.60/ 14.40    2.688
        12V IO   Wait Pwr  10%  10.80/ 13.20  20%   9.60/ 14.40    2.688
            5V   Wait Pwr  10%   4.50/  5.50  20%   4.00/  6.00    0.000
          3.3V   Wait Pwr  10%   2.97/  3.63  20%   2.64/  3.96    0.602
          2.5V   Wait Pwr  10%   2.25/  2.75  20%   2.00/  3.00    0.000
          1.5V   Wait Pwr  10%   1.35/  1.65  20%   1.20/  1.80    0.000
        5V AUX   Wait Pwr  10%   4.50/  5.50  20%   4.00/  6.00    5.148
      3.3V AUX   Wait Pwr  10%   2.97/  3.63  20%   2.64/  3.96    3.285
 PIMM 12V BIAS   Wait Pwr  10%  10.80/ 13.20  20%   9.60/ 14.40    2.688
          SRAM   Wait Pwr  10%   2.25/  2.75  20%   2.00/  3.00    0.130
          VCPU   Wait Pwr  10%   1.13/  1.38  20%   1.00/  1.50    0.071
     PIMM 1.5V   Wait Pwr  10%   1.35/  1.65  20%   1.20/  1.80    0.000
 PIMM 3.3V AUX   Wait Pwr  10%   2.97/  3.63  20%   2.64/  3.96    3.268
   PIMM 5V AUX   Wait Pwr  10%   4.50/  5.50  20%   4.00/  6.00    5.122
  XIO 12V BIAS   Wait Pwr  10%  10.80/ 13.20  20%   9.60/ 14.40    2.688
        XIO 5V   Wait Pwr  10%   4.50/  5.50  20%   4.00/  6.00    0.000
      XIO 2.5V   Wait Pwr  10%   2.25/  2.75  20%   2.00/  3.00    0.000
  XIO 3.3V AUX   Wait Pwr  10%   2.97/  3.63  20%   2.64/  3.96    3.302

Description     State       Warning RPM  Current RPM
--------------- ----------  -----------  -----------
FAN  0  EXHAUST   Wait Pwr          920            0
FAN  1       HD   Wait Pwr         1560            0
FAN  2      PCI   Wait Pwr         1120            0
FAN  3    XIO 1   Wait Pwr         1600            0
FAN  4    XIO 2   Wait Pwr         1600            0
FAN  5       PS   Wait Pwr         1349            0

                              Advisory   Critical   Fault      Current      
Description       State       Temp       Temp       Temp       Temp       
----------------- ----------  ---------  ---------  ---------  ---------  
 0 NODE 0           Wait Pwr    [Autofan Control]    80C/176F   22C/ 71F
 1 NODE 1           Wait Pwr    [Autofan Control]    80C/176F   23C/ 73F
 2 NODE 2           Wait Pwr    [Autofan Control]    80C/176F   22C/ 71F
 3 PIMM             Wait Pwr    [Autofan Control]    80C/176F   23C/ 73F
 4 ODYSSEY          Wait Pwr    [Autofan Control]    80C/176F   22C/ 71F
 5 BEDROCK          Wait Pwr  Not currently available
Looks good, let's try it!
001a01-L1>power up
001a01-L1>env
Environmental monitoring is enabled and running.

Description    State       Warning Limits     Fault Limits       Current
-------------- ----------  -----------------  -----------------  -------
           12V    Enabled  10%  10.80/ 13.20  20%   9.60/ 14.40   12.125
        12V IO    Enabled  10%  10.80/ 13.20  20%   9.60/ 14.40   12.188
            5V    Enabled  10%   4.50/  5.50  20%   4.00/  6.00    5.018
          3.3V    Enabled  10%   2.97/  3.63  20%   2.64/  3.96    3.388
          2.5V    Enabled  10%   2.25/  2.75  20%   2.00/  3.00    2.470
          1.5V    Enabled  10%   1.35/  1.65  20%   1.20/  1.80    1.466
        5V AUX    Enabled  10%   4.50/  5.50  20%   4.00/  6.00    5.122
      3.3V AUX    Enabled  10%   2.97/  3.63  20%   2.64/  3.96    3.285
 PIMM 12V BIAS    Enabled  10%  10.80/ 13.20  20%   9.60/ 14.40   12.125
          SRAM    Enabled  10%   2.25/  2.75  20%   2.00/  3.00    2.496
          VCPU    Enabled  10%   1.13/  1.38  20%   1.00/  1.50    1.241
     PIMM 1.5V    Enabled  10%   1.35/  1.65  20%   1.20/  1.80    1.480
 PIMM 3.3V AUX    Enabled  10%   2.97/  3.63  20%   2.64/  3.96    3.268
   PIMM 5V AUX    Enabled  10%   4.50/  5.50  20%   4.00/  6.00    5.096
  XIO 12V BIAS    Enabled  10%  10.80/ 13.20  20%   9.60/ 14.40   12.063
        XIO 5V    Enabled  10%   4.50/  5.50  20%   4.00/  6.00    5.018
      XIO 2.5V    Enabled  10%   2.25/  2.75  20%   2.00/  3.00    2.470
  XIO 3.3V AUX    Enabled  10%   2.97/  3.63  20%   2.64/  3.96    3.302

Description     State       Warning RPM  Current RPM
--------------- ----------  -----------  -----------
FAN  0  EXHAUST    Enabled          920         1214
FAN  1       HD    Enabled         1560         2250
FAN  2      PCI    Enabled         1120         1577
FAN  3    XIO 1    Enabled         1600         2327
FAN  4    XIO 2    Enabled         1600         2265
FAN  5       PS    Enabled         1349         2518

                              Advisory   Critical   Fault      Current      
Description       State       Temp       Temp       Temp       Temp       
----------------- ----------  ---------  ---------  ---------  ---------  
 0 NODE 0            Enabled    [Autofan Control]    80C/176F   22C/ 71F
 1 NODE 1            Enabled    [Autofan Control]    80C/176F   23C/ 73F
 2 NODE 2            Enabled    [Autofan Control]    80C/176F   22C/ 71F
 3 PIMM              Enabled    [Autofan Control]    80C/176F   23C/ 73F
 4 ODYSSEY           Enabled    [Autofan Control]    80C/176F   22C/ 71F
 5 BEDROCK           Enabled    [Autofan Control]    85C/185F   22C/ 71F
We have a white LED, so we have liftoff. There is no bootable device in this system but we should get to the PROM monitor, at least. I switched to port 1 on the rear at 9600bps.
IP35 PROM SGI Version 6.210  built 02:33:51 PM Aug 26, 2004
Running in DDR mode
Testing/Initializing memory ...............	*** Swapping bank 0 with bank 2 on module 001c01 (nasid 0)
*** All other banks on the node are remapped as well.
	DONE
Copying PROM code to memory ...............		DONE
Discovering local IO ......................		DONE
Discovering NUMAlink connectivity .........		
Local hub NUMAlink is down.
*** Local network link down
DONE
Found 1 objects (1 hubs, 0 routers) in 30357 usec
Waiting for peers to complete discovery....		DONE
No other nodes present; becoming global master
Global master is /hw/rack/001/bay/01
Intializing any CPUless nodes..............		DONE
Checking partitioning information .........		DONE
No other nodes present; becoming partition master
Loading BASEIO prom .......................		DONE

BASEIO PROM Monitor SGI Version 6.210  built 02:30:38 PM Aug 26, 2004 (BE64)
1 CPUs on 1 nodes found.

NVRAM checksum is incorrect: reinitializing.
Automatic update of PROM environment disabled

PS/2 Keyboard & Mouse diagnostics
    No keyboard found, skipping keyboard test
    No mouse found, skipping mouse test

    Missing PS/2 device(s) AND console set to "g"
PS/2 Keyboard & Mouse diagnostics passed with a possible problem

Graphics diagnostics

Odyssey board #0 found on nasid 0
Running Odyssey xtalk sanity diag...
        Board version 1 - Buzz revision 3B
        On board sdram size: 128 Mb
        Cas latency: CAS 3
        4 banks by sdram module
Running Odyssey Buzz registers diag...
Device passed diagnostics

Installing PROM Device drivers ............             
Base I/O Ethernet set to /dev/ethernet/ef0
Installing Graphics Console...
graphics install: searching for pipe 0

Walking SCSI Adapter 0, (pci id 1)
1- 2- 3- 4- 5- 6- 7- 8- 9- 10- 11- 12- 13- 14- 15- = 0 device(s)


Walking SCSI Adapter 1, (pci id 1)
1- 2- 3- 4- 5- 6- 7- 8- 9- 10- 11- 12- 13- 14- 15- = 0 device(s)

Initializing PROM Device drivers ..........             DONE
Cannot connect to keyboard -- check the cable.
Cannot open /dev/input/ioc3pckm0 for input
Cannot connect to keyboard -- check the cable.
Cannot open /dev/input/ioc3pckm0 for input
Checking hardware inventory ...............              
WARNING: hardware inventory is invalid.  Reinitializing...
Writing 3 records... DONE
Updated new configuration. Wrote 3 records.

**** System Configuration and Diagnostics Summary ****
CONFIG:
         No. of NODEs enabled    = 1
         No. of NODEs disabled   = 0
         No. of CPUs enabled     = 1
         No. of CPUs disabled    = 0
         Mem enabled             = 2048 MB
         Mem disabled            = 0 MB
         No. of RTRs enabled     = 0
         No. of RTRs disabled    = 0

DIAG RESULTS:
         ALL DIAGS PASSED.
**** End System Configuration and Diagnostics Summary ****
That all sounded good ... until it added this:
*** Module 001c01 CPU configuration values mismatch.

The CPU configuration values from board EEPROM/PSC did not match
on 1 module(s). Please reflash the PROM image on the above listed module(s).
This ominous-sounding message is actually fine. What it means is ... I must have never flashed the board to 800MHz, so it's still at its original slower speed. This is a
good
thing, because if need be I could put a slower PIMM in it. How slow? Well, let's ask the PROM monitor, which we can do from the serial port.
System Maintenance Menu

1) Start System
2) Install System Software
3) Run Diagnostics
4) Recover System
5) Enter Command Monitor

Option? 5
Command Monitor.  Type "exit" to return to the menu.
>> hinv -v
IP35 Node Board, Module 001c01
    ASIC BEDROCK Rev 2, 200 MHz, (nasid 0)
    Processor A: 700 MHz R16000 Rev 2.2
          Secondary Cache 4MB 350MHz Tap 0xa , (cpu 0)
      R16010FPC Rev 2.2
    Memory on board, 2048 MBytes (Standard)
      Bank 2, 1024 MBytes (Premium)  <-- (Software Bank 0) 
      Bank 3, 1024 MBytes (Premium)  <-- (Software Bank 1) 
IBRICK Bridge, Module 001c01
    ASIC BRIDGE Rev 2, (widget 14)
IBRICK Bridge, Module 001c01
    ASIC BRIDGE Rev 2, (widget 15)
    adapter PCI (SCSI interface) Rev 6
          (pci id 1)
    adapter IOC3 Rev 1
          (pci id 4)
        controller multi function SuperIO
        controller Ethernet Rev 1
    adapter USB (OHCI interface) 
          (pci id 5)
ASIC XBOW Rev 2, on CBrick, Module 001c01
ODYSSEY Graphics Board, Module 001c01
So it's a 700MHz board, and since it's the spare I'm just going to keep it that way (though I still can't use that 600MHz PIMM after all). We now have a working second unit, and I have ordered another one of those replacement timekeepers for when the 900MHz blows through its own. The spare will now go back to the stock room and the dud Dallas went in the recycle bin.
Let's finish up with the 900MHz and give it a good dusting and scrub of the outside before it goes back in service. I also made a bitwise image of the disk for backup purposes.
This machine's name is
bigred
, as shown here booted up to the IRIX login screen. It's no dual-CPU Tez, but it's quiet and does what I need it to, which is test MIPS binaries I build on the Indy and play a few games. I removed the other default logins previously; we'll log in now and switch to direct framebuffer grabs with
scrsave
.
The IRIX 4Dwm desktop at 6.5.30, the last version available (I'll explain this when we finish the history). IRIX is a true Unix originally descended from UNIX System V, though it wasn't actually badged as IRIX until 1998 with 3.0, which corresponded to SVR3 with components from 4.3BSD. IRIX 4.0 introduced the Motif-based 4Dwm window manager shown here, designed to be an X11R4-based continuation of its earlier NeWS-based 4Sight. When people talk about using IRIX, most of the time they really mean this interface, a notable contrast with other proprietary Unices which largely used the
HP VUE-derived
CDE. IRIX 6.0 made the jump to 64-bit, and 6.5 was the last major version, based on SVR4 and released in 1998. Versions after 6.5.22, which we have on the Indigo2, were technically only available with a service contract and don't support earlier hardware.
In the side window, I'm checking that the temperatures are still good with
l1cmd env
(as
root
; other L1 commands also work). After working it hard I did get an overtemp warning on the PIMM, but it stabilized at 61 C, just over the advisory threshold. It's in a relatively stuffy part of the room so I might work on improving the ventilation.
And, of course, we'd like to make sure the VPro V12 is fully operational, so let's run the old Nekoware build of ioquake3. Frame rate is pretty good, considering.
This machine is mostly maximally upgraded. I'd like to fix the DAT and I've thought about adding some sort of RAID, but I'd rather convert this to solid state, assuming that I can find a solution as performant as the 10K hard disk and the SCSI controller it's got. Otherwise it's the Rodney Dangerfield of SGI workstations: it's a good performer that gets no respect from its peers, and I still dig the colour. Let's finish the story before we conclude.
Far from being the foundational model of PC-influenced MIPS workstations originally envisioned, there was only ever one Fuel, and for that matter only one (or, arguably, two) Tezro, which would be the last MIPS workstation SGI would make. Still, even though Merced had finally made it to market in the meantime as our new IA-64 overlord, it was an all but universally disappointing chip, its idiosyncrasies with VLIW rendering it uncompetitive even with SGI's own low-clocked MIPS designs, let alone higher-performance RISC like SPARC or POWER. Not until the second-generation McKinley was Itanium credible in the market, substantially improving on Merced by greatly expanding L2 and L3 cache and relaxing many of Merced's limits on instruction combinations, though a serious critical path erratum in certain chips limited stable clock speeds. In January 2003 SGI introduced the Altix large server line, starting with the 3000 series, using NUMAlink and an upgraded Super-Bedrock but otherwise based on Itanium 2.
Throughout the Itanium rollout Bishop nevertheless took pains not to upset legacy customers too greatly, who still relied on the MIPS line for certain applications and served as an important, albeit shrinking, source of revenue. Altix did not displace the Origin 3000, which remained in the SGI catalogue, and neither did the April 2005 Prism, SGI's one and only Itanium 2 workstation, terminate the Fuel or Tezro. Prism, like Tez, Fuel and Octane before it, was implemented as a workstation form factor of Altix, and like Tezro it came as a desktop system or in rackmounts, supporting anywhere from two to 256 Madison Itanium 2 CPUs starting at 1.3GHz. The only MIPS line to be ended early was the Onyx visualization tier, a sales niche that now either racked Tezros or Prisms could effectively fill, and it was cancelled shortly before the Prism launch. On the other hand, Prism's data sheet revealed Rick Belluzzo's ultimate failure as his flawed arrangement with Nvidia had since unraveled — Prism used ATI FireGL cards.
Although there were some wins for Altix, notably NASA's 2004 Columbia supercomputer that maxed out at 10,240 processors, SGI was unable to reinvent itself as a supercomputer vendor and the dot-com crash turned server sales into a buyer's market. Worse, the company was firmly in the red with no significant in-house CPU or GPU work of its own to sustain it when Intel's dual-core Montecito was delayed into 2006. SGI was delisted from the New York Stock Exchange in November 2005 and Robert Bishop was replaced as CEO (though he remained vice chairman of the board) by Dennis McKenna, a company outsider with management experience in semiconductor production, in January 2006.
McKenna's singular brief was to restore positive cashflow at any cost. The company filed for Chapter 11 bankruptcy in May and reorganized, afterwards completely ending development and sales of IRIX and the MIPS line in September — still consisting of Fuel, Tezro and the Origin 3000 — with extended support through December 2013. In October McKenna filed suit against ATI for patent infringement as well, a case not settled until 2011. Altix was converted to Xeon and Virtu, a new conventional Xeon-based workstation, was introduced in April 2008, but it was not enough to reverse the company's descent back into insolvency and a second Chapter 11 filing in April 2009. The graphics patents were spun off into a separate holding company Graphics Properties Holdings, Inc. functioning as a blatant patent troll, not only continuing the action against ATI but also Apple, Sony, HTC, LG and Samsung; the remaining assets were bought by Rackable Systems for $42.5 million [$66.7 million in 2026 dollars] in May. Rackable, renaming itself to Silicon Graphics International, was itself purchased by Hewlett Packard Enterprise in 2016.
