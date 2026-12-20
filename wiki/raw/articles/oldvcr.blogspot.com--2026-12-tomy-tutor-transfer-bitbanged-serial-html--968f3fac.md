---
title: "Tomy Tutor Transfer: a bitbanged serial port in TMS9995 assembly (plus: the Tomy Tutor schematic!)"
url: "https://oldvcr.blogspot.com/2026/12/tomy-tutor-transfer-bitbanged-serial.html"
fetched_at: 2026-12-20T10:00:49.973286+00:00
source: "oldvcr.blogspot.com"
tags: [blog, raw]
---

# Tomy Tutor Transfer: a bitbanged serial port in TMS9995 assembly (plus: the Tomy Tutor schematic!)

Source: https://oldvcr.blogspot.com/2026/12/tomy-tutor-transfer-bitbanged-serial.html

(No AI was used in this article or this project's development.)
We didn't have much money to buy our first family computer, so my parents picked on price, meaning this one — the Tomy Tutor — would become
my first computer ever
. This is, in fact, that exact machine, and it still works. It was proudly 16-bit (whatever that meant), designed especially for children and available for cheap from Federated, and we got it for Christmas.
Unfortunately, it all went downhill from there. To us American users Tomy promised many peripherals and options, just like
every other 1983 crap home computer
did, but in the end there were just cartridges, joysticks and joy controllers (better than the Intellivision's, though not by much), and a tape recorder. We didn't get a printer, though Tomy BASIC was perfectly capable of supporting one and users figured out printer interfaces to do so. Japanese users were even promised a modem, but they never got one either and we never even got one on offer, and the voice synthesizer was utter vapourware on either side of the Pacific. The next year our family got a Commodore 64 instead, and the rest is history.
But I still have it, and it's still in good shape, and ... wait a second, did I say a cassette recorder? You know, something that sends bits to tape and receives bits from tape, at a fixed defined rate? Subtract "to/from tape" from that sentence and you have ... a serial port. What if we hijack the cassette interface with a few wires, bitbang the signals in TMS 9995 assembly (now that we
know how
), and make
that
into our promised serial link? It turns out that only solves part of the problem, but with a minimum of extra hardware — and an assist from hoodwinking the Tomy BIOS and the actual Tomy Tutor schematic, which I managed to find in my archive — we can easily solve the rest. That takes us from cutting up some veroboard ...
... to cutting up a case ...
... and this real composite video grab from a real Tomy Tutor, showing it really works (using Telnet forwarded over the serial connection):
Sound crazy? Well, we bought it from Fred R. Rated, so
he started it
.
Like similar low-end home computers, the Tomy Tutor's ancestor, the Japanese-only
Tomy Pyuuta
(ぴゅう
太
), made many promises to its users in 1982 that it didn't end up keeping. As originally shown in
its own store demonstration cartridge
(this is its システム
展開図
"system deployment diagram" rendered as システムテンカイズ
shistemu tenkaizu
because the Pyuuta character set is limited to katakana), besides the set of joy controllers it shipped with and software on cartridges, peripheral options were to include — from top to bottom — a voice synthesizer (
boisu shinsesaiza
) and a cassette tape data recorder (
deeta rekooda
) that both connected directly to the computer, and then to a interposing orange "motherboard" (
mazaaboodo
) a line printer (
rain purinta
), a floppy disk drive (
furopii disuku
), and an
音響
カプラ (rendered in katakana as オンキョウカプラ
onkyou kapura
) — an acoustic coupler (i.e., for those of you unfamiliar, a primitive sort of modem providing serial data communication through a telephone handset for sound only).
When the Tomy Tutor came to American shores at Summer CES '83, the domestic American demonstration cartridge made some notable changes (besides the language). The major difference was no more interpolating "motherboard" — devices all connected directly, somehow, to the Tutor. Besides cartridges, joy controllers and the new joystick, three of the other devices (the voice synthesizer, tape recorder and line printer) remained, but the acoustic coupler did not. Tomy did plan to rebadge a modified TI Peripheral Expansion Box as the "TI Adapter," and some sort of modem or serial port might have been available for it. However, I'm only speculating since the exact features of the TI Adapter never appeared in Tomy advertising, despite the fact that
various mockups of it and the other devices
did. Of these devices, only the joystick, joy controllers and data recorder shipped, and Tomy lost so much money on the Tutor that the computer and subsequent peripherals under development were hastily cancelled in early 1984. Even in Japan where the Pyuuta itself was reasonably successful, its two English-only successors were not, causing its own peripheral set to be likewise abandoned before Tomy gave up completely there as well in 1985.
While there's obviously no way to know exactly how the acoustic coupler was implemented, we're taking a much more economical approach in this project by shunting much of the work to software which will manually "bang bits" back and forth over the serial link — the single extra chip we'll end up using just routes signals. (Though do keep the voice synthesizer in mind, because even though it was unreleased, it turns out to have a critical role in this project.) For this article we're even going to do the most difficult type of bitbanging, a full-duplex asynchronous terminal with simultaneous send and receive. If you have the luxury of waiting on your bits with a half-duplex connection, or merely handling one side of the transaction like a send-only or receive-only routine, bitbanging becomes considerably easier because you don't have to walk and chew gum at the same time. In fact, we've already written several examples before on this blog, such as this
9600bps transmit routine for the KIM-1 and a DECtalk
, or this
19200bps receive routine for the Scriptovision Super Micro Script
. But when you're handling
both
sides at once, timing becomes substantially more critical because your send and receive phases are rarely in sync, and timing can be tricky to fine-tune because naïvely adjusting one side could affect the other.
The reason it's worth us doing this hard part first is because if we can get this to work, or at least work most of the time, we've simultaneously proven a more limited application like a fast file receiver is totally feasible — if we can do full-duplex, then we can definitely do half-duplex. What we want from this project is to prove this simple means of connection works and with the right software can do something useful.
First a brief review of serial communications. This diagram is an idealized representation of how a byte is sent under the most common "8N1" scheme, i.e., eight data bits, no parity bit and one stop bit. (Note that the grey mark, space and clock lines are aligned on the black lines; I just offset them slightly for visibility.)
The normal state of the serial line between bytes is high (
mark
). The receiver runs at some multiple of the selected baud rate, often eight or sixteen times on modern UART chips, watching for the line to go low (
space
) to indicate the start of a new byte (
start bit
). Eight bits follow clocked out at the agreed rate, from least significant to most significant; the receiver samples the line at intervals of the baud rate starting from when it first saw the start bit. Transmission terminates with the line returning to high for at least one bit's time (
stop bit
), though it can remain high for an arbitrarily long period after that. Fortunately the protocol is generally self-synchronizing as long as your stop bits are long enough.
Typically this process is handled for you by a UART or ACIA chip, where you just program the rate and parameters, but the Tutor has absolutely
no
hardware to support anything like this. We can do it in software, though it goes without saying that serial bitbanging requires fairly precise timing. We need to be accurate about the interval to send or receive any single bit
and
when within that bit time we do our work. And, of course, the Tomy Tutor has its own specific attributes that make this already tricky task a bit more complicated.
The first is the complexity in counting CPU cycles. The Tomy Tutor has a TMS9995 CPU, a refinement of the Texas Instruments 99/4A's TMS9900 CPU, ultimately derived from the TI 990 minicomputer. Both CPUs are fairly complex pieces of silicon for the era with a substantial amount of microprogramming. Although counting machine cycles per instruction on the 9995 is not impossible, it's much harder than simpler ones like, say, the 6502 or 6800, or even the Z80: cycle count depends not only on the instruction itself and its addressing mode(s), but also where the pieces of the instruction are (external memory or the CPU's internal RAM), where its operands are, and any wait states that got inserted. On top of that, we must account for execution changes due to its prefetch, where the CPU can be writing out the previous instruction's results at the same time it starts decoding the next one (a hazard for self-modifying code).
The second is its small amount of directly addressible RAM — just 256 bytes. This RAM is entirely internal to the TMS 9995 and we don't even get all of it because four bytes are allocated to the non-maskable interrupt (NMI) vector. Like its cousin Texas Instruments home computers (the Tutor is in fact closest to the TI 99/8), its advertised "16K" of memory actually refers to the
video
memory completely controlled by the TMS9918A VDP, which is only accessible to the CPU in a serial fashion through two memory-mapped ports. That means screen updates are rather slower than systems like Commodores or Ataris where screen memory is directly manipulable by both the processor and the video chip, nor do we have enough CPU-addressable memory to do any meaningful sort of buffering. (Note from the future: in fact, merely clearing the screen will take more than one bit time, so we'll have to do some fancy footwork to not miss our marks, and things like scrolling up the display are even slower because you have to read it out first.) Regardless, we obviously need to show text and do basic screen updates, and we'll end up consuming a substantial part of our available time slice doing so, which reduces available time for reading and writing the actual bits.
The third is the poorly documented Tomy BIOS, though in fairness Tomy didn't intend for users to run machine code directly, so officially the internal operating system was never supposed to offer any programmer conveniences. There's no periodic keyscan, for example, so we have to do that ourselves to get a key — even more work per bit time — and Tomy's ROM routines for reading the keyboard suck anyway (bad debounce and no n-key rollover even though the hardware is absolutely capable of it). Our program will end up relying on only a small portion of the Tomy BIOS for a very specific purpose, to be discussed in just a moment.
The fourth is its inconvenient 10.73863
63
MHz (i.e., 945/88) master crystal, from which all other clocks are derived: the 3.57954
54
NTSC colourburst subcarrier frequency by dividing it by three (315/88), and the 2.6846590
90
CPU clock by dividing it by four (945/352). This crystal can't be turned into any standard bit rate with an integer divisor, which is why crystals like 1.8432MHz, 3.6864MHz or 4.9152MHz are preferred in serial applications. For example, the bit time for a 19.2kbps serial link can be generated exactly by dividing a 4.9152MHz oscillator by 256, or using a smaller factor to sample more often (UARTs commonly sample 16 times per bit time, so for this speed we need only divide the frequency by 16). In this case, given our video-specific clock rate, we
know
our bit times will never be exact even with a perfect cycle count, and we
must
sample the line regularly since we will inevitably go in and out of sync.
When your own clock speed is unhelpful, an alternative way to ensure proper bit timing might be a periodic interrupt from a more precise source. On the Commodore 64, for example, the Kernal's "mock 6551 ACIA" implementation is driven by regular NMIs generated by one of the on-board CIA I/O chips. Unfortunately, even if we
could
trigger such an IRQ on the Tomy, we don't control any of its interrupt vectors — with the exception of the NMI vector, the vectors themselves and all their service routines are in low memory in the Tomy BIOS ROM — nor do they call out through a modifiable RAM vector like, say, the C64. Although the NMI vector
is
in the 9995's internal RAM, a quick probe with your multimeter will show the Tutor CPU's NMI pin is disabled by wiring it straight to +5V, so on an unmodified machine there's no way to generate one anyway. (At least we get those four bytes back!)
Parenthetically, doing this project the "right way" (i.e., in hardware) is no picnic either. The Tutor has an I/O expansion connector you could hook up a board to and with some handwavy glue logic map an ACIA or UART into the CPU's addressing space. There's even a free IRQ line for this on the connector, namely INT1 (INT4 is for the tape recorder), which the Tomy BIOS doesn't otherwise use. However, we don't control this interrupt's service routine either which by default ... resets the computer, so to make this at all functional, you'd
also
have to map out the Tomy BIOS and replace it with your own. That's absolutely possible and such devices exist, like the BASIC-1 upgrade for the original Tomy Pyuuta, but it turns what was supposed to be a simple project into a bigger undertaking. Potentially you could run a line to the NMI pin of the 9995 instead, but this will require internal modifications to a soldered-in CPU, something we'd like to avoid.
An software alternative might be to busy-wait on a clock source and synchronize to that, but the Tutor has no discrete clock or I/O chips that might contain one. However, there is a feature of the 9995
itself
that might work: its internal decrementer, an on-board peripheral which can be programmed to act as a timer or event counter. Although the decrementer generates an internal IRQ of its own, and as we mentioned before its vector and service routine are likewise immutable in ROM, it turns out the ROM routine it triggers can be manipulated — and
that
is what makes this hack possible.
Recall from our previous discussion on 9900/9995 assembly language that the 9900 family keeps almost all of its so-called "registers" (i.e., R0-R15) in RAM. Only the program counter, status word and workspace pointer (PC, ST and WP) are true registers, with the workspace pointer being the memory address where the "R" registers are presently located. The WP may be changed at will, allowing for things like fast context switches and subroutine calls, and in a fashion not unlike the later concept of register windows. The TI 99/4A has a small scratchpad RAM at $8300 for this purpose, but the Tutor just uses the 9995's own internal RAM, which is mapped to $f000-$f0fb (and $fffc-$ffff).
The decrementer word lives at $fffa and is internal to the 9995. We'll get to how the OS sets it up shortly, but in timer mode the word is counted down by one every four clock cycles, after which an IRQ is fired when it gets to zero and the counter word resets anew. 9900 family CPUs have multiple interrupt levels. When an interrupt other than an NMI occurs — the reset vector is considered a "level zero" interrupt and is handled the same way — the 9995 fetches that vector from its location in low memory, which on the Tutor is ROM from $0000 all the way to $c000. (The topmost 16K from $8000 to $c000 is bank-switched with the cartridge ROM, if present.) 9900/9995 interrupt vectors are four-byte, providing a new PC but also a new WP so that the current registers are not overwritten by the interrupt service routine. The full set of vectors in the Tomy BIOS show these service routines only store registers from $f07a up, though some higher locations are used explicitly.
In this case, the decrementer is considered a level three interrupt with its vector at $0008, which in the standard Tomy BIOS has a PC of $1814 and a WP of $f0c0. Here's that routine with my annotations.
1814: 0300 0000          LIMI @>0000           ; IRQs off
1818: 058C               INC R12               ; tick up R12
181A: 028C 2EE0          CI R12, >2EE0         ; if over >2EE0, tick up R11
181E: 1A02               JL >1824
1820: 04CC               CLR R12
1822: 058B               INC R11
1824: D220 F0F3          MOVB @>F0F3, R8       ; check "something"
1828: 0A78               SLA R8, 7
182A: 1703               JNC >1832             ; branch out of routine
182C: 0300 0004          LIMI @>0004           ; otherwise IRQs on
1830: 0380               RTWP                  ; and exit
The Tomy BIOS needs a free-running timer just as much as we do, so it uses this decrementer interrupt service routine for pretty much any asynchronously timed task, e.g., flashing the cursor, key repeat, background system sounds in the menu and GBASIC, etc. It starts by turning off further interrupts using the "mask" (actually an upper bound on the interrupt levels allowed to fire, not a bitmask), ticks up a register, checks if it exceeds a maximum value, ticks up another register if it does, then checks "something" in the upper range of internal RAM that the Tomy OS uses for non-register storage (likely a flag or accumulated time, depending on the situation). If that condition is satisfied, it branches out of the routine for new code. If not, it turns interrupts back on and exits the service routine, with the
RTWP
instruction restoring PC, ST and WP from their temporary storage places in R13-R15.
Since we know where this routine will be depositing its registers (from its vector), and we know how to keep it from branching away, this can now be our clock source to busywait upon. We put $ffff at $f0f3 so that the shift at $1824/8 will always set carry and short out the test at $182a, then zero $f0d8 to short out the test at $181a/e, which in this routine is referenced by R12 ($f0c0 plus 12 16-bit words is $f0d8). When the decrementer fires, this routine will increment R12 from zero to one, fail the test at $181e, then set carry with the shift and fail the next test at $182a, and then consequently exit. Meanwhile, in our code we busy-watch R12's memory location until it ticks up, at which point we set it back to zero, and continue on knowing we're at the beginning of the next time slice.
The decrementer mode is set through its internal flag register, but instead of conventional memory-mapped I/O this register is in fact mapped into the 9995's
CRU
space. The Communications Register Unit, which is also present on the 9900, generates what is in effect a parallel "address space" for bit-serial communications. In practise the CRU is used for GPIO, multiplexing the I/O address over the address lines which serve as 32,768 "wires" to single-bit external devices. A single pin (CRUOUT) shared with the address bus is used for output, a single pin (CRUIN) is used for input, and one more (CRUCLK) for clocking signals. We'll have a lot more to say about the CRU, but like the 9995's memory address space, the 9995 CRU's addressing space also has reserved locations and the flag register is one of them. Its location in CRU-space is $1ee0, which means we can use a disassembly to find the ROM routine that configures the decrementer by looking for this specific address. The CRU address is always specified in R12.
% grep -i 'LI R12, >1EE0' tutor_disassembly.txt
15BC: 020C 1EE0          LI R12, >1EE0
26DA: 020C 1EE0          LI R12, >1EE0
2982: 020C 1EE0          LI R12, >1EE0
29D0: 020C 1EE0          LI R12, >1EE0
8DD0: 020C 1EE0          LI R12, >1EE0
8E70: 020C 1EE0          LI R12, >1EE0
8FC2: 020C 1EE0          LI R12, >1EE0
The first result turns out to be entirely suitable for our purposes, so we'll just use that. Here's that complete subroutine, with my annotations.
15B8: 0300 0000          LIMI @>0000           ; IRQs off
15BC: 020C 1EE0          LI R12, >1EE0         ; change FLAG registers
                                               ; (CRU >1EE0)
15C0: 1E00               SBZ >00               ; decrementer to timer mode
15C2: 1E01               SBZ >01               ; disable decrementer
15C4: C803 FFFA          MOV R3, @>FFFA        ; store to decrementer from r3
15C8: 1D01               SBO >01               ; enable decrementer
15CA: 0300 0004          LIMI @>0004           ; decrementer IRQ on
15CE: 04E0 F0D8          CLR @>F0D8            ; clear image of r12
15D2: 045B               B *R11
When called, it turns off interrupts, sets the decrementer to timer mode and turns it off, loads the new countdown value into the decrementer word, then turns the decrementer and its IRQ back on. Notice it also clears the future R12's location for us, and then exits (R11 is the link register). In fact, this routine is used so often that it has an entry in the BIOS' jump table (
), with a number of call sites:
% grep -i 'BL @>026C' tutor_disassembly.txt
02B8: 06A0 026C          BL @>026C
2964: 06A0 026C          BL @>026C
29AA: 06A0 026C          BL @>026C
2A26: 06A0 026C          BL @>026C
8E64: 06A0 026C          BL @>026C
8F54: 06A0 026C          BL @>026C
8F9C: 06A0 026C          BL @>026C
... so we'll call through the same vector too.
Do note the decrementer doesn't solve
all
our problems. Since it counts an integer multiple (i.e., four) of discrete clock cycles, we have to be mindful that we'll go constantly in and out of synchronization because, as above, our clock speed can't be divided by any integer to generate a standard bit rate. On the other hand, we'll no longer need to worry about counting a precise number of clock cycles as the CPU can now do that for us.
Using our divided clock crystal frequency, the decrementer value is calculated by (945'000'000/(352*4*speed)), or 945M/(1408*speed). This computation will inevitably yield a non-integral number for all standard bit rates, but if we take the integer portion we end up sampling only a little bit faster, which is generally okay as long as we never do it slower. The largest value that can be stored in the 16-bit decrementer word is of course 65,535, which solving for bitrate at the Tutor's clock speed would be about 10.24 baud, or a maximum time interval of 97.64 milliseconds. Similarly, the smallest value of 1, solving again for bitrate, would be 671,164.772
72
bps, though of course we could never clock in a bit in just four machine cycles.
This was enough for me to build a simple breakout interface on perfboard. The Tomy cassette cable is a 5-pin DIN terminating in two 1/8" TRS jacks, one for tape output and one for tape input. This breakout board just routes signals from the 1/8" jacks to pin headers for transmit, receive and ground, and I also added an Adafruit FT232H (hi guys!) in case I wanted to do any analysis of the signals. The pin headers then attach to something like an HW-597 or similar USB-to-TTL dongle for the serial link, since the Tutor uses TTL voltages both internally and on the cassette port.
After that it was time for a first draft of the software, which I wrote by hacking
our previous Tello World example
into a simple receive test, using the 40-column version. Superficial disassembly of the Tomy BIOS had long ago been made, which was enough to implement early emulators like TutorEm and subsequently the modern MAME driver, and MAME also has support for an emulated Data Recorder. From this disassembly work it was believed that there are soft switches in the
CPU
addressing space for setting mark and space on the cassette output line (any memory access to $ee20 and $ee00 — note from the future: read on for which actually does which), and
CRU
registers for reading the keyboard (CRU $ec00-$ec7e) and reading the tape input level (CRU $ed00). The Tutor uses a strictly digital tape system — it's all pulses, not different frequencies.
Initially I wasn't sure how fast it could run, but 300bps is in my view the slowest practical serial speed on modern systems and I was confident at least that much was achievable. I accordingly hacked the Tomy Tutor MAME driver to redirect the tape output over an emulated RS-232 transmit line at that speed, and likewise to fetch the CRU tape level from  the receive line. Recall from
our Scriptovision Super Micro Script driver
that you can make a single-driver MAME with something like
% make SUBTARGET=stutor SOURCES=tomy/tutor.cpp REGENIE=1 -j8
which builds a Tomy Tutor-only MAME. We'll next need an emulated serial source. You could run a shell on port 4444 with something like
% socat TCP-LISTEN:4444,fork EXEC:"/bin/tcsh -l",pty,ctty,stderr,sigint,sane
but I wasn't even sure that I could receive
any
character, so I decided to test with a repeated "U" character, which is byte 85 in ASCII, or in binary
01010101
.
% cat testu.csh
#!/bin/csh -f
top:
echo -n 'U'
sleep 2
goto top
% socat TCP-LISTEN:4444,fork EXEC:"./testu.csh",pty,ctty,stderr,sigint,sane
Finally, to start the single-driver MAME using our custom ROM (here
~/src/ttrans/ttrans.rom
) connected to that TCP port,
./stutor tutor -cart ~/src/ttrans/ttrans.rom -rs232 null_modem -bitb socket.127.0.0.1:4444
And here we are. For our decrementer value, 945M/(1408*300) rounded down is 2237 ticks — 0.0097% faster than the proper rate, mind you, but still close enough. Unfortunately, if we simple-mindedly sample only every 2237 ticks, we'll miss transitions occurring in the middle of the bit time, and consequently mangle a lot of characters.
To reduce this risk, I used a value of 1118 (i.e., 600bps), interleaving a skeletal send routine with an independent receive routine so they could be at different phases of a byte, and bouncing back and forth thus puts the send at the beginning of a total 300bps bit time and the receive in the middle of it. I still got a duff character every now and then, but it basically worked. With the skeleton operating, I lastly modified its send routine to also send a U, which also seemed to come through great. It was time to try it on the real thing.
Jim "Ksarul" Fetzner is another long-time Tutor collector who put together his own cartridge circuit boards. For Tello World I turned it into a "cartridge" by reflashing the flash ROM of one of my multicarts, but subsequently I got a few of his boards printed up for testing at PCBWay before all this tariff nonsense and decided to use one here. I took the EPROM off this one and hooked it up to my ROM simulator, connected a real USB-to-TTL serial dongle at 300bps, and started firing U characters at it.
The cartridge code ran, but nothing appeared. My "U" sender seemed to be working in the other direction, so I was pretty sure the timing was correct, but adding some debugging code showed that the sensed level of the receive line was always high.
CRU bits are accessed with special instructions and I wondered if I had simulated the signal wrong in MAME. What finally broke the log jam was a look at some
partial schematics
hand-drawn for the Pyuuta and some kind technical advice
from Stuart Connor
, an exceptionally knowledgeable individual about interfacing to the TMS9995.
On that schematic, Stuart noticed that the 74LS138 at position B6 on the Pyuuta mainboard, one of the address decoders, had a latch set up between two gates of a 74LS00 on pins 10 and 11. This 74LS138 decodes the $ee00 range in
CPU
space based on the input address lines, and indeed the tape output softswitches at $ee00 and $ee20 are implemented with a two-gate 74LS00 latch of their own. (Another set at $ee40/$ee60 uses an explicit flipflop to control whether interrupt 4, which the BIOS uses for tape read timing, is enabled or not.) The pin 10/11 latch, counting the pins, maps to $ee80 and $eea0. Remember that although there is only one CRU input pin, both the keyboard
and
the cassette are read through the CRU. Tracing it out, he suspected this latch effectively selects whether the keyboard or the cassette output is connected to the processor CRUIN line. And he was right! Accessing this newly discovered softswitch at $ee80 turned on the cassette input and finally the bit data was visible. $eea0 then re-enabled the keyboard.
I could now receive characters, but I then noticed that "U" was the
only
character I could actually
send
. It turns out that the MAME driver is wrong: $ee00 is mark and $ee20 is space. Or, rather, it's wrong as to what actually comes out on the port, because $ee00 gives you a TTL high value and $ee20 gives you a TTL low. But since U is
01010101
, sending a couple sequences of
10101010
could get framed that way if we paused between them (since we would get multiple spaces instead of marks).
With those corrections I could get characters going back and forth, though I had to modify Tello World further: the linear search used to turn a 64-bit keyscan into an ASCII value sometimes took too much of the timeslice, so given that only one key bit must eventually be set (because there's one bit per key), I reworked the keyboard read routine to count leading zeroes on the 64-bit keyscan instead and used that leading zero count as an index into an ASCII table. That eliminated the linear search completely and could now read the keyboard in near-constant time.
The new arrangement worked on the real machine as well, at least part of the time. However, although we'd expect to get a bad character now and then from our known synchronization issues (something I did indeed observe in emulation), on the real machine it would also intermittently read random spurts of multiple garbage characters between normal ones. Initially I thought the timing had been fouled by unexpected tape interrupts on INT4, but flipping the softswitch addresses around for INT4 like I did for mark/space didn't make any difference. Similarly, I also pondered if I was hitting a timing edge case somewhere, but introducing increasing amounts of intercharacter delay didn't correct it either.
To see if it was a hardware fault, I tried the build on all three American Tomy Tutors I have here, including my original one. Although my original had the least amount of noise (the "beater" test units had more), it still spewed garbage characters on receive now and then as well.
I even cracked the case open on one of the beaters, traced things back from the cassette port with a continuity tester and ran probes closer to the chips to see if there was some bad component in between that was causing a noisy read. It didn't break anything, but it didn't make any noticeable difference either and I couldn't find anything wrong with my code.
My current working theory is that the unavoidable constant switching back and forth of CRUIN between keyboard and cassette seems to introduce transients in the system which get picked up as data. After all, the Tutor was a very cheaply made computer, and the existing design was probably just good enough for loading from the Data Recorder, which doesn't need to constantly poll the keyboard as we do. That's something emulation just doesn't easily model. Eventually I decided I'd have to use the I/O port after all, and put the project away for several months while I considered how I could build something small to connect to it yet still use the decrementer trick to avoid having to swap out the BIOS.
And then I found something in the closet.
Here's why I need to do inventory more often — this is nothing less than a real handwritten "whiteprint" schematic of the Tomy Tutor (i.e., reproduced by the diazotype process, as opposed to a classic blueprint done on the cyanotype process), on real diazonium-coated paper, and without a doubt originating from Tomy themselves. It was in an envelope with some copies of the Tomy Tutor User Club newsletter I'd been sent in 2013, but I don't remember having it or seeing it when I looked at the newsletters back then. Diazo whiteprints are prone to fading with prolonged exposure to UV light, but this one had only seen the inside of a manila envelope for over a decade, so it was absolutely still legible.
In with the schematic was a letter from Eugene Dinovo, who ran the TTUC users' group until it wound down around 1985. TTUC's mailing address was in Sepulveda, in the Los Angeles west San Fernando Valley. Gene and I have corresponded intermittently over the years and I reached out to him to see if he recalled where it came from. Although Gene doesn't have any Tomy documents anymore himself (he upgraded shortly thereafter to an IBM PCjr), he does recall contacts among some of Tomy's representatives, then based at their 1980's headquarters at 901 E. 223rd St, Carson, also in the L.A. area. The letter makes reference to these contacts, who told him unequivocally (there is no date but other references place it from late 1984) that Tomy was exiting the computer business completely. Most likely the schematics were given to him by one of those same contacts, and then got to the person I received it from. Tomy
no longer has an office
in California.
Since the paper schematic was fragile and difficult to work with without causing wrinkles or tears, and I wanted to minimize its exposure to light as much as possible, I carefully scanned the sheet segment by segment with my Canon flatbed scanner, put the schematic back in a double envelope, and then labouriously lined the slices up and stitched them all together in Krita.
This is a reduced version (I have posted a larger composite to the
Floodgap Little Orphan
site, please don't rip off my hard work putting this together) but I'll show important pieces at higher resolution. Although the small amount of companion text on it is written in Japanese, which I'll translate, the chips and wiring are fortunately labeled in English.
As we will see, the schematic's consistency in pen strokes and letter forms suggests it was draughted by a single person. In the title block at its lower right, interestingly "Pyuta" seems to have been crossed out and "Tutor U.S.A" [sic] written in black ink as a manual post-duplication correction, the only portion of the whiteprint so inscribed. Tomy is listed as
Tomy Industries Co. Ltd.
, トミー
工業
株式会社
. The fields, which are not otherwise filled in, read left to right and top to bottom, product number, product name, material, shape/dimensions, number of pieces and summary; then fields for the name of the approver, inspector, draughter and diagrammer, then the title; and on the bottom, Tomy's corporate name, scale, and figure number.
In the top right corner of the schematic is written
third-angle projection
第
三角
図法
and to the left of that
reference diagram
参考
図
. Below that are three fields for
revisions
訂
正
, but none are populated.
Despite that, there are at least two documented changes, both handwritten next to the title block. Both notations have the characters
Yamaguchi
山
口
, which is almost certainly a name, and is the only name anywhere on the sheet. (Unfortunately, this is also a very common family name in Japan.) These dates are from the
Shōwa era
, so revision "G" from "6/17/58" indicates 17 June 1983 (with the opaque remark "D17"), and revision "H" from "7/25/58" indicates 25 July 1983. These revisions therefore took place after the Tomy Tutor was
officially announced at Summer CES 1983
, which was in Chicago from June 5 to June 8 of the same year.
The revisions are marked with "G" or "H" in various places throughout the schematic. "H" deals with banking signals from the cartridge port and "G" with the cassette and CRU logic, and near as I can tell they both correlate with these hand-placed bodge wires present in every known American Tutor. Most likely the bodges were necessary because production had already commenced and it would be cheaper to fix the defects by reworking the boards instead of taking them back. Production examples of the Pyuuta, Pyuuta Jr. and Pyuuta mk II don't have any of these wires, and the poor sales of the Tutor in the United States suggest there may have only been a single production run. Thus, if you have an American Tutor without them (or a Grandstand Tutor of any sort), I suspect you probably have a pre-production unit, and I'd love to have a look — ckaiser at floodgap dawt com.
In this logic board photo also note the silkscreened coordinate system for the chips, labeled (top to bottom/north to south) A-E and (left to right/west to east) 1-8. For example, the cartridge port is at A8, the SN76489AN Programmable Sound Generator is at B3 and the Tutor-1 ROM is at D8. (Socketed, too! Perhaps we mess with this later.) This coordinate system is used on the schematic to mark which chip provides which gate(s). In the middle from columns 3 to 8 is a whole bunch of discrete 74LSxx logic chips that years ago I termed the "Custom Logic Array," since the entirety of the Tutor banking and system logic (plus the SN76489AN sound chip) lives there. There are no PALs and the only custom chips present are the two mask ROMs; everything else is off-the-shelf.
Armed with our freshly scanned schematic, let's now have a look at how the CLA decodes addresses in CPU-space. This is mediated by three 74LS138 3-to-8-line decoders at C3, C7 and B7. 74LS138s have three enable gates, G1 (active high), G2A (active low) and G2B (active low), all of which must be active to enable the chip. When active, the chip then looks at lines A, B and C (active high), which are enough to represent 0-7 in binary, and based on that value enables (active low) the corresponding line on D0-D7.
We'll start with the unlabeled one on the left/west side, which is in fact B7, and you can verify that by checking continuity between the "test pad" next to it and pin 12. G1 is pulled high, so it is always active. G2A and G2B are both connected to
MEMEN
, which is active (low) when the CPU is performing an external memory access but
not
a
CRU
access. Thus, B7 is active when external memory, i.e., external to the CPU, not its internal RAM, is being directly addressed. A is connected to address line A1 (the 9995 is big-endian, so this is $4xxx), B is connected to A0 ($8xxx) and C is either connected to the EXMEM line on the I/O port or pulled low by the resistor at R9. This is one potential way to do a RAM expansion, but that's a topic for
a future article
.
Based on that, B7 selects which of the four 16K address ranges is active ($0000, $4000, $8000, $C000) and pulls D0, D1, D2 or D3 low (or, if EXMEM is high, D4, D5, D6 and D7, all of which also go to pins on the I/O port). For the purposes of this article we'll concentrate just on the $C000 range. This is the "test pad," its exact purpose undocumented with a partially-erased notation above the title block referencing it. I can make out "TEST PADは" but none of the other characters are legible. My guess is the "test pad" is used for checking when the I/O range is being accessed (active low), because that goes to the G2A enable line (active low) on C7; C7's G1 (active high) goes to address line A2 ($2xxx) and its G2B (active low) goes to A3 ($1xxx).
C7 thus is the first stage decoder for the memory-mapped I/O range at $e000: we can only be enabled for $c000 to $ffff and we must have the $2000 line set (so $e000), but
not
$1000 (so
not
$f000). A, B and C are on A6 ($x2xx), A5 ($x4xx) and A4 ($x8xx) respectively, which select D0 for $e0xx/$e1xx (both to the I/O port and selecting either the internal VDP or an external one on the I/O port), D1 for $e2xx/$e3xx (selecting either the internal PSG or an external one on the I/O port), D2 for $e4xx/$e5xx going to another I/O port line (labeled "GROM SEL" even though the Tutor doesn't use TI GROMs), D3 to $e6xx/$e7xx which I'll come back to, no connection at all for D4-D6 and then D7 to $eexx/$efxx, which goes to the G2A enable line of the 74LS138 at C3. This is what handles the cassette output, CRU and interrupt latches. (Parenthetically, $e1xx is also simultaneously decoded by D5, D6 and a flipflop at D4. This logic is part of the "H" revision, and is used to select between the cartridge ROM and the BASIC ROM. The process is a bit complicated and we don't need to discuss it for the purposes of this article.)
So where does that mystery $e6xx/$e7xx line go? It goes to pin 6 on the cartridge port, which is labeled ... VOICE SEL. Yes, you guessed it — it's the unreleased speech synthesizer! There is a voice input on cartridge port pin 33 which goes back to pin 9 of the PSG, clearly modeled on the
the 99/4A's speech synthesizer
, which uses a TMS5220 speech chip and sends its audio output to pin 9 of the 99/4A's TMS9919. Don't get too excited, though, because TI nerds will have already noticed the problem: the SN76489AN doesn't have an audio input. It was probably cheaper than an SN76496 or a real TMS9919, which do.
But the voice synthesizer's enable line still persists on the cartridge port, no doubt because it was also cheaper just to leave it there. I thought this was too good to be true, so I got out the continuity tester and checked all three units, and on all three units continuity indeed exists between pin 6 on the cartridge port and pin 12 of the 74LS138 at C7. It's real, and it's spectacular.
(An unusual thing I noticed is that the schematic labels the data and address lines reversed with respect to how they're connected to the CPU — e.g., what the schematic calls A0 is actually A15/CRUOUT, what it calls D0 is actually D7, and so on. This doesn't affect this project since Jim's boards are wired correctly, but it's something you should keep in mind when using Tomy's schematic to design your own hardware upgrades.)
The plan was to use the USB-to-TTL converter again, the output of which should hook straight up to one of the CPU's data lines (as we did for the
VTech/Dick Smith VZ200
), sharing the cartridge port with the EPROM at $8000 containing our asynchronous terminal program. What I needed was some sort of solid state switch, preferably a single chip, where either the EPROM or the receive line of the USB-TTL converter was on the data bus depending on whether $e6xx was selected. My first draft used a 74LS157 multiplexer to switch D0 between the USB-TTL converter or the EPROM, but smarter people than me proposed a simpler solution with a 74LS125 bus buffer. With the 74LS125, if the select line is enabled then the EPROM must not be — because their address ranges don't overlap — so the USB-TTL converter receive line can safely go on D0 and be readable by the CPU anywhere between $e600 and $e7ff. Otherwise the 74LS125 tristates its bus lines and electrically removes itself (and the USB-TTL converter) from the bus when the select line is disabled, the EPROM's D0 never needs to be switched, and the CRU keyboard-cassette latch never needs to be moved from the keyboard.
Rather than me trying vainly to do a whole new board in KiCad (perhaps this can be a later refinement), Jim Fetzner had meanwhile evolved his cartridge designs into bigger 16K and 32K boards, and these were of a size physically large enough that I could simply mount a "piggyback" on one for prototyping. His 16K board uses two 8K 2764 EPROMs switched by a 74LS00 quad-NAND gate, but I only needed one 8K ROM, so I didn't mount the 74LS00 and based on his suggestion instead ran a bodge between the through-holes for pin 1 and pin 8 (in this design continuous with U1 ROM's chip enable line on its pin 20) to bring the Tutor's CS/CROM0 line directly to U1.
I did the piggyback board on veroboard (stripboard), which reduced the amount of soldering and screaming I had to do and probably improved my marriage as a result. This board went through a couple rework cycles and I'll show you a more refined process in a little bit when we construct a second one, but the major features are a socketed 74LS125, a 1/8" TR(R)S headphone jack for the cassette output plug, pinheaders for the USB-to-TTL's jumper connections, and connector wires to Jim's board. The wire colours are red for +5V, black for ground, white for bodges, yellow for control lines, and blue for D0 (first from the pinheader to the 74LS125's first input, then from the 74LS125's first output to D0 on the cartridge board). I put control lines on both the $e6xx line on pin 6 and write-enable on pin 32, though I ended up not using it (but it's nice to know it's there). The $e6xx line goes to the 74LS125's first gate.
The piggyback board then mounts using Velcro. It doesn't interfere with the EPROM in its own socket because the EPROM is on the other side. I made the wires a bit long for this first try and routed some through the cuts I made in the metal layer to segregate sections on the piggyback. Both the Velcro and a small rubber bumper standoff keeps the veroboard's conductive layer from contacting the cartridge board. I then tested everything for correct continuity and made sure +5V hadn't gotten shorted to ground somewhere.
And here's how it looked installed in the Tutor. The back is going to
the ROM simulator
(no affiliation, just a satisfied customer). The piggyback is in the front, with the cassette output plug in the 1/8" jack and the USB-to-TTL converter plugged into the piggyback board's pin headers.
The first test was a short program to flash the border based on the current value of $e600. The receive line is wired to D0, which is the high bit (remember, we are big-endian, as G-d intended), and everything else on reading that address would be open bus. I isolated that bit and we should see a pattern flash — but more importantly, we shouldn't see random flashes when we
aren't
tapping on our keyboard. Happily, we were able to read the bit — and no spurious noise! It works!
Of course, the real challenge when you build one is ... to build another. It's no good if it's not reproducible! Now that I had a good idea of how I wanted the board laid out, let's demonstrate a more streamlined process.
From the prototype we know where the Velcro pad would go, so I marked that off (10 holes by 7). We need to split the strip under where our socket for the 74LS125 will be, so I used the Dremel to cut the copper there, and then cut another shorter section where the 1/8" jack and pinheaders will go.
Next, after soldering on the socket, I pushed the TRS jack's pins into the holes with a set of pliers and soldered it and the pinheaders in place.
Next was the EPROM socket on Jim's board. I added the bodge wire to the 74LS00 footprint and marked off where the Velcro pad would go.
On the back of the piggyback I then ran a blue "D0" wire from pin 2 of the 74LS125 to the input pin, and placed a black ground wire and a couple solder bridges to both ground on the pinheaders and to the single strip for ground running also to the 74LS125. With these solder bridges in place, we now have the cassette output, the input from the dongle and the common ground on the pinheaders so you can just use straight-thru female-female Dupont jumpers to connect the dongle. I next attached the yellow control wire to the $e6xx line on pin 6 of the cartridge port, added another blue "D0" wire to the D0 line of Jim's board, and then ground and +5V wires.
Finally, the yellow control wire goes to pin 1, the blue "D0" wire from the cartridge board goes to pin 3, and ground and +5V to the usual places. I mounted the piggyback on the cartridge board with its own Velcro pad and its own bumper, and now we're ready to go. Everything checks out and functioned the same on this board.
To finish the software, I next needed to know how much CPU budget I had for each time slice, and that meant implementing more of the screen handler. As I mentioned earlier, real UARTs sample the line multiple times during the start bit period. While we were sampling during the most likely part of the bit, our effective tick count of 1118 is 0.054% faster than the precise tick value required. In any long-running system, "rare" is a synonym for "inevitable." If we happen to have gone out of phase during a bit transition, we'll unavoidably clock in at least one bogus character before we resynchronize. Indeed, this was still happening intermittently, and enough to be obnoxious. Did we have enough overhead to sample more often?
I added a very simpleminded handler for ANSI terminal sequences (screen clear and home), true tabs, and support for delete/backspace. However, it turned out that even clearing the screen took more than one timeslice, and scrolling required multiple cycles which was completely unworkable. I dealt with the screen clearing problem by only clearing a single screen line each timeslice, but scrolling was double the work (read
and
write back), consumed 40 bytes (we're in the 9918A's 40-column mode) of our precious 256 to buffer each line in CPU-addressable memory, and spreading the scroll over multiple time slices in the same way introduced periodic tearing.
After making a big mess of the code with various failed experiments, I decided the best way to win was not to play: we just don't scroll at all. Instead, we go to the top of the screen, clearing new lines as we encounter them (which essentially got ANSI clear-line for free). I might think of a better way to do this later but I got used to it pretty quickly, and it looked better than the deferred scroll approach anyway.
With that, I tried reducing the timeslice to 559 ticks (the equivalent of 1200bps), thus letting us sample at least twice during the start bit time for 300bps. I was pleased to note that while I still got a bad bit once in awhile, it was much less frequent.
Since that was an obvious improvement, I tried going down again again to 279 ticks (the equivalent of 2400bps) to make receiving characters even more reliable. Instead, it started dropping them. Running the decrementer at 559 ticks appears to be as fast as we can do with the code as written.
I did notice that the most common error was to have the high bit of the character set. I'm not sure why that would be since oversampling the start bit should be more likely to get zero bits back to back, but since we can only display 7-bit ASCII anyway using the Tello World character set, I just strip the top bit off
every
character. This now made spurious characters appear very rarely.
Finally, I reworked the character set and key combinations to support pipe, backslash, backtick and tilde characters, which aren't present on the Tutor keyboard.
The last step was to build it a case.
Jim's recommendation to me was
these cartridge shells from Hoskbrew
(not affiliated, just satisfied). Although these shells are intended for the TI 99/4A, they fit the Tutor's cartridge slot just fine, and because they're injection-moulded they look very sharp. Spring, closing screw and cartridge edge protector are included.
I eyeballed where the 1/8" jack and pin headers stick out and cut an opening on the side with the rotary tool.
Jim's cartridge PCB mounts in such a way that the ROM chips face the back. This is fine if the ROM is directly soldered to the board (i.e., no socket), but a socket adds too much height, and I still wanted to connect the ROM emulator for testing. For this I got out the straightedge and marked off the corner, and cut that off as well.
I did end up having to widen the hole for the ports a bit, but in the end the ROM socket is now directly accessible from the rear ...
... and the port and pinheaders are accessible from the side. It all fits perfectly in the cartridge slot, and leaves the I/O port free for other expansions.
The finished product, as shown above with the ROM emulator, the cassette output and the USB-to-TTL dongle connected. Let's take it for a spin. These are all real composite screen captures from a real, unmodified Tomy Tutor.
I should note that this software only works with American Tutors with the last v2.3 ROMs. It
might
work with original Pyuutas with the BASIC-1 upgrade, or the Pyuuta mk II, which uses the same ROMs, but I haven't tested this yet.
The Tutor Transfer ROM appears as a cartridge from the Tutor's main menu.
Our terminal then opens and is immediately online.
I redirected Telnet over the serial port
using
usb2ppp
from
the BURLAP project
for the
Brother GeoBook
. Here we're using our hardworking Sawtooth Power Macintosh G4 server as the remote host, running Mac OS X Tiger 10.4.11; something like
./usb2ppp /dev/ttyUSB0 300 telnet remotehost
will do the trick. No problem with basic tasks, including screen clearing.
This is how the "no-scroll scrolling" works: when we run out of space on screen, we just jump to the top, clearing lines as we go. You get used to it pretty quickly.
Keyboard notes: MOD+keys allows you to send control characters, MON is mapped to ESC (i.e., 0x1b), RT is mapped to LF 0x0a (or use DOWN for CR 0x0d), LEFT is mapped to DELETE 0x7f (SHIFT-LEFT sends BS 0x08), and RIGHT is mapped to TAB 0x09. Backslash replaces degree (handaku) and pipe replaces musical flat; tilde is entered as SHIFT-DOWN and backtick is entered as SHIFT-UP.  LOCK is not implemented in this version. To exit back to the main menu, leaving the connection live, hold down MOD and press MON. Be advised that returning to an already-open connection may send a spurious character when resetting the cassette output line to a known state.
For a proof-of-concept, I'm pretty happy with the final result: it works and it doesn't even look too bad. There are improvements to be made to the terminal code and I would like to support line-drawing characters and some greater subset of ISO-8859-1, but as a basic terminal it's fine. I intend to add support to my simple Tutti II emulator for Tutor Transfer applications once I patch the emulator core up for 64-bit platforms.
I also hope the schematic will lead to more great Tutor hardware projects. In particular, this newly uncovered $e600 line should make simple Tomy Tutor upgrades much more tractable since $e600-$e7ff is decoded for you for free, and there is a write enable line you can use as well. An obvious sort of upgrade might be a paged RAM expander with control registers at $e600 and the current 256-byte page at $e700. This approach might sound limited on first blush, but actually that's almost
exactly
how the geoRAM and its widely available clones work on the Commodore 64, just at $de00 and $df00. With a simple switch of the workspace pointer you could point the 9995 into the current expansion RAM page, or add some extra RAM into the remainder of $e600 for that purpose. The only wrinkle here is that the Tomy BIOS actually
does
have support for the voice synthesizer and seems to test for its existence by sending an apparent command sequence and checking the reply. Our simple device here is too stupid to provide anything resembling an expected response, but a more complicated device should be specifically tested to make sure it doesn't do so inadvertently.
The next frontier for the Tutor Transfer system is to move binary data. The transfer part is easier: if we implemented something like XMODEM we could do it half-duplex and consequently do so a lot faster and more reliably.
We did this already for the VZ200
, which runs its own CPU at the serial-odd speed of 3.58MHz, and I would template off its basic notion. Instead, the trickier part is figuring out
what
we should transfer — should it be BASIC programs? GBASIC? in what format? — and then how to set up the 9995's scratchpad RAM and call into the ROMs to actually run it while using that very same scratchpad to read in data. More to come on that
in the near future
.
The source code for the Tutor Transfer Terminal (and future upgrades to the Tutor Transfer ROM) and the MAME patch I used to implement it is
on Github
. The source code is under a BSD license. The hardware design is "request-a-unit-ware": if you design your own product implementing a Tutor Transfer-compatible serial port, I would like a fully assembled working copy for compatibility testing. See the repo for more details.
