---
title: "Final cheap Altera USB Blaster clones follow-up: where did their CPLD bitstream come from?"
url: "https://www.downtowndougbrown.com/2026/12/final-cheap-altera-usb-blaster-clones-follow-up-where-did-their-cpld-bitstream-come-from/"
fetched_at: 2026-12-07T10:10:29.350755+00:00
source: "downtowndougbrown.com"
tags: [blog, raw]
---

# Final cheap Altera USB Blaster clones follow-up: where did their CPLD bitstream come from?

Source: https://www.downtowndougbrown.com/2026/12/final-cheap-altera-usb-blaster-clones-follow-up-where-did-their-cpld-bitstream-come-from/

Up-front disclosure: this post is going to discuss how I used an LLM to quickly slice through an extremely tedious reverse engineering project that would have otherwise been way too crazy to work on (even by my standards), and in the process discovered what I believe are two GPL violations. If you don’t enjoy reading about things performed with AI, I completely respect that and wanted to be clear about it from the start so you don’t waste your time.
A couple of years ago, I wrote some posts about fixing flawed Altera USB Blaster clones (
part 1
,
part 2
). In short, all of the devices I looked at had significant problems. The CH552G-based one was just completely broken and didn’t work at all. Even better, it caused Windows to blue-screen. I fixed this by porting new firmware to it and fixing a bug in the process. The CPLD-based ones were a little better. They worked okay in Windows, but they did not like Linux at all. I found
someone’s open-source design for a CPLD-based USB Blaster
, adapted it for the clones I bought, fixed a subtle bug in it, and then they all worked great in Linux.
At the time, I was very happy with getting all of these USB Blaster clones fully working, but one thing left me a little curious and not fully satisfied. When I first got the existing open-source CPLD design up and running, it exhibited the exact same symptom the problematic devices had with their stock bitstreams. It worked okay in Windows but not in Linux. It only worked correctly in Linux after I added my bug fix for delaying the readback of TDO and ASDO by a clock cycle.
In part 2, I pointed out that this similarity was likely not a coincidence, but I couldn’t prove it:
By the way, this left me suspicious that this generic blaster from AliExpress may have been running this exact same open-source CPLD design. What are the chances that some other independent design has the same bug? I played around to try to validate that guess, but I was never able to generate a bitstream identical to my readout of the original firmware, so I can’t say for certain.
I also mentioned that it would theoretically be possible to reverse-engineer the original CPLD bitstreams to answer the question for real, but that it would just not be worth the time or effort involved:
I pretty quickly ruled out the possibility of reversing the original bitstreams. It would have taken way too long. In a life or death situation, I probably could have done it if I had infinite time. For the purposes of my experimentation, though, it would have been a huge waste of effort.
Recently, I’ve been thinking a lot about things like this that I never finished due to being impractical, and realized the final step here would be an excellent application for an LLM: a really annoying and time-consuming iterative process that I never would have attempted, which has verifiable results so I don’t need to worry about hallucination. Something that I know is possible but far too tedious to do by hand. So yes, this is the story of how I used Claude Code to figure out the origin of the Waveshare and cheap AliExpress stock CPLD bitstreams that didn’t work in Linux.
To start out, I asked Claude Fable 5.1 to use Quartus II 13.0sp1 to figure out a fuse map for the Altera EPM3064A, and then use the fuse map to try to turn the original Waveshare and AliExpress bitstreams back into HDL code. My prompt:
In this folder I have a couple of readbacks from CPLDs, both EPM3064A.
What would it take to figure out what these CPLDs actually do? I don’t think the actual file format of EPM3064A bitstreams has been reversed yet, has it? I have Quartus II 13.0sp1 web edition installed in
~/altera/13.0sp1
, so you could in theory create a project and change the design iteratively to determine the meaning of various bits in the CPLD image.
This should be possible to do. Once we know what each bit means, it should be possible through a second pass to actually turn it back into some kind of equivalent VHDL or Verilog that results in an identical bitstream (except of course for any pieces of it that might change due to date or other environment variables). Let me know if you need me to install anything else to assist with this. Maybe focus on just one of these files for now, but I am giving you both files in case you need multiple examples for understanding.
Claude absolutely cut through this task like butter at first. It ran a boatload of formulated designs through Quartus and looked at how the bitstream changed. It was the same general idea I had in my head for how I would figure it out if I was chained into a basement and forced to decode it by hand, but it did it all so fast and painlessly. It mapped out what all the fuses meant, and which ones didn’t seem to be controllable at all by changes in Quartus. I had it review its own work several times. I also had it fact-check itself against the MAX 3000A datasheet. It even found one detail that Quartus and the datasheet appear to disagree on, which is way too specific to really go into depth about here.
Before long, it recognized that the designs contain a 4-bit state machine and 8-bit data bus with tristate capabilities. It even figured out that they were likely for a USB Blaster, although one of the files was called GenericBlasterReadback.pof so maybe that gave it an idea of what it was. Heck, Claude has probably been trained on my past posts too, so the other file named WaveshareReadback.pof was likely a context clue too.
It honestly was not able to figure out source code that would result in a 100% identical bitstream on the first attempt. Yes, AI is not perfect. It created a design that it deemed to be equivalent logic, but the bitstream was not the same. It differed by 90 fuses (out of 30,682 total). Also, the Verilog that it came up with was
ugly
. It wasn’t readable at all. It was instantiating a bunch of unorganized primitives with terrible names. This was a little disappointing, but not necessarily unexpected. It probably would have needed more passes to turn it back into typical human-readable logic. As for the goal of an identical bitstream, I didn’t even know what version of Quartus the other products had been built with, so there was a chance that the achievement I was hoping for would be impossible using my particular version.
I had another idea though. I pointed it toward
my GitHub repo with the CPLD bug fix
:
For reference, here is some background info on why I’m asking you to look into all of this. I borrowed code from someone’s project to port their design over to these same boards to fix what I believe is a bug in both of these that prevents them from working correctly with quartus programmer on Linux.
~/Downloads/altera-blaster-clone-cpld-firmware
This seemed to be the key that unlocked everything. I did have to prod it a few more times to keep looking deeper, but it eventually figured out that the ordering of items in the source file mattered, and with enough iteration and testing, it was able to create 100%-fuse-identical bitstreams so I could finally see the exact logic that Waveshare and the generic AliExpress seller had originally programmed onto the problematic USB Blasters. In other words, it successfully “decompiled” both CPLD designs.
The result was not surprising. Both designs are almost definitely derived from the original
ixo-jtag project
. The differences from the ixo-jtag design:
Waveshare
Pin mappings were changed to match their PCB design
The
output_enable
and
set_WR_low
states were swapped in the
states
enum. The logic is still exactly the same; they were just reordered in the state list.
Unused pins are set as tri-stated inputs in the .qsf file
Generic AliExpress
Pin mappings were changed to match their PCB design
There’s an inverted copy of
B_OE
brought out to pin 21 on the CPLD, which isn’t routed anywhere on the PCB
That’s it. With those small tweaks to the original jtag_logic.vhd file and a matching .qsf file (pin remapping plus 2-3 lines added/changed), I can now use Quartus II 13.0sp1 to generate bitstreams that have all 30,682 fuses identical to what originally shipped on both USB Blaster clones.
What does this tell me? Well, first of all, my fix was 100% correct for both of these devices, and now I have proof. Whether the unused pins are tri-stated or driven doesn’t matter. The ordering of the state enum also doesn’t functionally matter. The extra inverted copy of B_OE is pointless because it isn’t brought out to anywhere else on the PCB. Why did they add these small tweaks anyway? Just to make the bitstream come out a little different? It’s probably not fair for me to immediately assume malicious intent, but it’s suspicious.
The other thing it tells me is that unless Waveshare and the generic AliExpress seller have some kind of agreement in place with the original developer of the ixo-jtag design, I lean toward believing they violated the GPL. I find it hard to believe that these vendors ended up with that close of a design, with the exact same Linux compatibility bug, by implementing it independently from scratch. I guess there is the possibility that an agreement was made. I really doubt it though. The original jtag_logic.vhd file is licensed as GPL 2.0 or newer. If I’m correct, I probably should have received a copy of the license when I received my devices, and I should have been able to request the source code for the CPLD bitstream.
I’m not blind to the realization that there’s some irony in all of this: I used an LLM, which was controversially trained on a bunch of open-source code itself, to do the underlying reverse engineering work that led to this determination. Two wrongs certainly don’t make a right, but it was still interesting to be able to reach an ultimate conclusion about the design of these USB Blaster clones.
The other question that I keep asking myself is: if I ask Claude to design a CPLD-based USB Blaster from scratch, and it has been trained on a bunch of existing repos, how can I be sure about the licensing of the code it spits out? The LLM was likely trained on GPL code. What does that mean about the license of the final code it gives me? Is this ever going to be tested in court? Are we past the point of no return at this point with how much AI is being adopted everywhere?
I took the resulting MAX 3000A fuse map a step further and turned it into a months-long (off and on) research project culminating in the documentation of
fuse maps for the entire Altera MAX 3000 and MAX 7000 family of CPLDs
. Hopefully this will be a useful reference for other people and their future reverse engineering efforts. Also, if you missed it, I now have
a GitHub repository with some Linux jtagd fixes
for annoying Altera bugs that I encountered during my research.
