---
title: "Should auld lld be forgot?"
url: "https://maskray.me/blog/should-auld-lld-be-forgot"
fetched_at: 2026-12-31T10:01:11.160747+00:00
source: "Fangrui Song (MaskRay)"
tags: [blog, raw]
---

# Should auld lld be forgot?

Source: https://maskray.me/blog/should-auld-lld-be-forgot

Should auld lld be forgot,
And never brought to mind?
I match its output byte for byte,
For auld lang syne.
auld
is an ELF linker that takes lld's command line and writes the same output, byte for byte.
It is a rewrite of lld/ELF by coding agents under my close direction: linking a release build of clang with 8 threads takes lld 119 ms and auld 50 ms.
I have worked on lld/ELF since 2018 and maintained it for years, much of that in my spare time.
I knew many of the optimization ideas but never had the energy to implement them, and coding agents let me find out which ones work.
I consider this a responsible way to use AI: I know the code being rewritten, and every output can be checked against lld's.
The code has not ballooned either: about 36K lines, against 33K for the same scope in lld, plus 8.2K that replace LLVM libraries.
This doesn't count vendored code, such as LLVM's demanglers and BLAKE3.
"Auld" is Scots for "old", and its last two letters are
ld
.
lld is the auld acquaintance, not forgotten: auld stays close to lld's structure, and I hope the ideas that mature in it will make their way back to lld.
A second linker,
yauld
, gives up that structure to see how much more time it can save.
In 2021 I wrote
Why isn't ld.lld faster?
, after the
mold
linker reached 1.0 and showed how much parallelism lld was leaving unused.
In April 2026,
Recent lld/ELF performance improvements
ended with a list of places where lld still lost time to mold and
wild
, a linker written in Rust.
The mold and wild linkers resolve archives, garbage-collect sections, and lay out the output by their own rules, so a comparison with lld mixes speed with semantics.
auld follows lld's rules and has the same output, so any time it saves comes from how it represents data and schedules work, and lld could in principle do the same.
This post goes through the gaps the earlier posts named: for each one, what it cost in lld, what auld does, and what lld does now.
It also covers lld's other performance work in 2026.
Same bytes, less time
Writing a linker that is almost compatible is easy to get wrong slowly: a section ends up in a different order, a symbol gets a different binding, and it's difficult to tell whether the difference matters.
Requiring identical bytes settles the question.
Every difference is a bug until shown otherwise. It also keeps the benchmark honest, because auld can't get faster by leaving something out of the output.
Identical includes
.comment
, where auld signs its output as lld:
ld.lld
a.o
-o
a.lld
;
auld
a.o
-o
a.auld
cmp
a.lld a.auld
# no output
readelf
-p
.comment a.auld
# Linker: LLD 24.0.0
The reference is lld at commit
e834e03d4118
(2026-12-23).
auld passes 1809 of its
lld/test/ELF
tests.
A passing test only shows that the
FileCheck
patterns match, so the suite also runs with a wrapper that invokes both linkers on every link and compares the exit status, diagnostics, and output files.
A clang link with various options must match as well, with 1 and 8 threads.
auld supports x86, AArch64, ARM, RISC-V, and PowerPC, including the 32-bit and big-endian variants, and LTO through a plugin.
It lacks lld's other targets,
--bp-*
section ordering, and
SHT_LLVM_DYNDBG_ELF
.
A few niche options, such as
--branch-to-branch
and split stacks, pass lld's tests but may differ in corner cases.
Where lld crashes or its output depends on thread timing, there is nothing to match; auld's output doesn't depend on
--threads
.
Where the time went
--time-trace
on the clang link,
--threads=8
, median of 25 runs, in ms:
lld
auld
Load and parse inputs, resolve symbols, initialize sections
23.5
11.0
Assign output sections, merge strings, parse
.eh_frame
23.8
8.5
Scan relocations
13.9
4.3
Build symbol tables, finalize synthetic sections, assign addresses
15.4
3.6
Write the output
34.7
23.0
Total
112.0
51.0
The rows group several trace events each, because the two linkers overlap their phases differently.
No single phase explains the gap; every one of them reads sections, symbols, and relocations, so the layout of those three matters everywhere.
Symbol resolution
The 2021 post listed what could be parallelized here, and why it is hard: whether an archive member is extracted depends on the order of the inputs.
auld splits the work.
Worker threads hash each global name and insert it into a lock-free hash table.
One serial pass then goes through the files in lld's order and applies lld's rules to symbols that already exist.
The semantics are still serial, but most of the cache misses are not.
COMDAT signatures share the same table, and while the serial pass runs, the workers initialize the sections of the files it has finished.
lld now does the first part:
9baf701723ec
interns names in a sharded map ahead of the serial loop, which took the clang link from 181 to 151 ms and Chromium from 1767 to 1412 ms.
e834e03d4118
(
#254809
) does the same for COMDAT signatures (Chromium: 1138 to 958 ms).
With it, the algorithm is:
workers, any order                      main thread, command-line order
------------------                      -------------------------------
internSymbols(file):                    for each file:
for each global symbol:                 wait until the file is interned
symbols[i] = intern(name)               (meanwhile, intern later files)
for each COMDAT group:                  if lazy: parseLazy(file)
record {section, signature}           else:    parse(file)
parse(file):
for each COMDAT group g:
g.kept = !g.signature->comdatKept     # the first file in order wins
g.signature->comdatKept = true
resolve all definitions, then all references
resolve(reference to a lazy symbol):
parse(the archive member)               # immediately, may recurse
after the loop, on workers:
create sections, discarding members of groups that were not kept
intern
only finds or creates a
Symbol
; the main thread makes every decision.
Would it be faster to resolve symbols in parallel as well?
I have tried it in lld since April, with one model after another: Opus 4.6, 4.7, 4.8 and 5, then Fable 5 and Fable 5.2, and Gemini 4 Neon.
The Opus and Fable 5 patches, some of them modeled after the wild linker, grew to 1000 to 1350 lines net.
One that kept lld's output was about 20% slower with
--threads=1
.
Two options kept causing trouble.
--warn-backrefs
is defined in terms of the order in which lld processes the files, and
--trace-symbol
prints every resolution step in that order.
A parallel resolver has to replay those steps serially afterwards, or give something up.
Fable 5.2's patch
is much smaller, at about 400 lines net (better than Neon's).
It gives something up:
--warn-backrefs
is removed, and
--trace-symbol
turns the parallelism off.
Its algorithm is close to mold's.
Each symbol keeps the candidate with the lowest rank, a pair of definition kind and command-line position.
Taking a minimum gives the same answer in any order, so the files can be resolved concurrently, and archive members are extracted in rounds between barriers:
rank = (tier, file position)
tier: strong def < common < weak def < shared < lazy < undefined
lazy files offer their lazy definitions                  # parallel
frontier = all non-lazy files
while frontier is not empty:
offer definitions; lowest file position wins a COMDAT  # parallel
--- barrier ---
offer references; note those that hit a lazy symbol    # parallel
--- barrier ---
frontier = the archive members needed                  # serial, file order
sort the loaded files by position; build the symbol list
#254809
Parallel resolution
Picking a definition
serial, file order
parallel, lowest rank
Archive extraction
immediate, recursive
in rounds
Same output as lld
yes
no
--warn-backrefs
kept
removed
--trace-symbol
kept
kept, but resolution is serial
Diff in lld/ELF
+188/-95
+1023/-633
clang, 8 threads
114.7 ms
113.6 ms
Chromium, 8 threads
948 ms
964 ms
The clang difference is within the noise, and Chromium is no faster.
Once names and COMDAT signatures are interned on worker threads, the serial loop has little left to do.
The
framework from 2022
, parallel work around a serial resolution loop, holds up, and it keeps lld's archive semantics.
auld has the same shape.
Relocations are read twice, not stored
lld's scan turns each relocation into a 32-byte
Relocation
appended to
InputSection::relocations
, and the write phase reads it back.
This link has about three million relocations in allocated sections, so that is close to 100 MB to allocate, fill, and read again.
auld stores none of them, except for branches that a thunk redirects.
The scan reads
Elf64_Rela
records from the mapped input and sets flags on symbols (needs a GOT entry, needs a PLT entry).
The write phase reads the same records again.
The price is that the two passes must reach the same decision independently.
If a linker script assignment makes a symbol absolute in between, the scan may have reserved a dynamic relocation that the write phase no longer emits; auld had exactly this bug.
lld's vector rules it out, and it gives thunks and linker relaxation a place to record their changes.
lld has finished moving the scan loop into each target, and it reads ELF64LE RELA records in place (
0e27acf92b49
).
The vector remains.
sizeof(InputSection)=64
auld's
InputSection
is 64 bytes:
class
alignas(64)
InputSection
{
InputFile
*
file;
OutputSection
*
parent;
uint64_t
size;
uint64_t
outSecOff;
const char *
nameData;
// NUL-terminated, in the input file
uint32_t
flags, type;
uint32_t
relSecIdx;
// relocation section
uint32_t
shndx;
// contents, sh_link, sh_info: read from the header
uint32_t
entsize;
Kind
kind;
std
::
atomic
<
uint8_t
> live;
uint8_t
compressed :
1
, bss :
1
, nopFiller :
1
, ordered :
1
;
uint8_t
p2align;
};
lld's was 152 bytes in the LLD 23 release and is now at 96 bytes.
Of the remaining 32 bytes, 16 are the
relocations
vector and 8 are the pointer to the contents.
Symbol
is at most 64 bytes in both.
The difference is that auld creates no
Symbol
for a local symbol; a relocation refers to it by file and symbol index.
One ELF layout
lld supports ELF32 and ELF64 in both byte orders by making much of the linker a template over
ELFT
, instantiated four times.
auld has one layout.
When an input is not ELF64LE, its section headers, symbols, and relocations are converted to ELF64LE copies as the file is loaded, and the rest of the linker doesn't know.
An ELF64LE input is used in place and pays nothing.
lld took the same direction in mid-December 2026:
ObjFile
,
Writer
,
MarkLive
, and ICF are no longer templates.
template <class ELFT>
appears 58 times in lld/ELF, down from 203 in February 2026, and the
Writer
change alone removed 137 KiB of
.text
(
5770ad535c02
).
Output and exit
In
Linker I/O tricks and their downsides
I described two tricks of mold and wild, and said I don't plan to overwrite the output in place in lld.
auld uses a guarded version of both.
Reusing the old output.
auld does it only if the file has one hard link and no extended attributes, all its pages are in the page cache (
cachestat
), and no process has it open or mapped (a write lease succeeds). Otherwise it creates a new file. This avoids the hard-link and cold-cache problems in that post, at the cost of a page of Linux-specific code.
Deferring teardown.
A helper process sharing the address space releases memory after the linker has exited. It saves nothing on the clang link and about 60 ms on a debug link that uses 6 GB of memory.
--no-fork
turns it off.
lld takes the plain route: since
5ff948abce19
it unmaps its inputs in parallel before exiting, which saves 5 ms on clang and 162 ms on a clang debug link.
Benchmarks
Intel Core i7-14700K, output to a new file on tmpfs,
--build-id=none
, median wall time in ms.
The workloads are release builds of clang and Chromium, and a debug build of Godot, whose 1 GB output is mostly debug info.
bald
is another linker written in Rust.
8 threads, one per performance core:
lld
mold
wild
bald
auld
yauld
clang
119
87
70
68
50
43
Godot debug
650
562
493
406
326
263
Chromium x86-64
1028
732
629
592
441
393
Chromium AArch64
2202
1071
1036
1002
710
667
clang, peak RSS (MiB)
1060
989
793
882
733
784
Godot debug, peak RSS (MiB)
6474
6517
6368
7086
5976
6261
The next table uses 1 thread, or 16 threads, two per performance core.
Every linker except lld runs with
--no-fork
, so that none of them hands the release of its memory to another process (see "Exit" below):
lld
mold
wild
bald
auld
yauld
clang, 1 thread
361
388
406
332
256
223
clang, 16 threads
111
90
59
62
45
40
Godot debug, 16 threads
562
522
402
395
355
312
Chromium x86-64, 16 threads
973
818
640
640
461
468
Chromium AArch64, 16 threads
2314
1130
951
1053
720
724
auld is faster than lld, mold, wild, and bald on every link, and its output is identical to lld's.
The 1-thread row shows how much work auld removed rather than spread out: 29% compared with lld.
yauld
, described below, is faster still, except on Chromium with 16 threads, where the two are about equal. It uses more memory than auld and does less.
Exit.
mold and wild link in a child process, and the parent exits before the child has released its memory. The exit helper of auld and yauld has the same effect. On the Godot link with 8 threads, this saves 64 ms for auld, 28 ms for wild, and little for mold.
--no-fork
turns it off, but the kernel can still report the exit before it has freed the memory: until that is done, the clang link takes 80 ms with auld, 74 ms with wild, 88 ms with mold, and 122 ms with lld.
Allocator.
mold uses mimalloc by default; lld, wild, and auld use glibc malloc. Switching between the two changes the clang link by at most 5%.
Options.
wild gets
--no-gc-sections
ahead of the options of the link, because it collects unused sections by default. bald runs without its cache and its incremental layout.
Noise.
lld's time on Chromium AArch64 with 16 threads varies: three runs of the benchmark gave medians from 2.09 to 2.31 s.
Versions.
lld is
e834e03d4118
, auld 8dd11aa (cccfb01 in the second table), and yauld 9d91d52 (9b07ac2 in the second table), all built with the same Clang at
-O3
, without LTO or PGO. mold 7a88ce3f8, wild 7481fb03 (both 2026-12-24), and bald 8f15a32d36 are release builds.
yauld: the same bytes from another design
auld keeps lld's structure: much the same passes,
Symbol
and
InputSection
objects, and mostly the same names.
yauld
is a second linker, which gives that up to see how much time it costs.
"Yauld" is Scots for vigorous or nimble; in 1787 Burns called his mare "
a yauld, poutherie Girran
".
Symbols.
A symbol is a 32-bit index into parallel arrays: its state (kind, binding, visibility), its definition (file and symbol index), the flags set by the relocation scan, and its address. There is no
Symbol
object, and a pass reads only the arrays it needs. Resolution is still serial and in lld's order, while other threads read the files.
Sections.
A section is a 32-byte record: where its contents and relocations are in the file, its output section, type, flags, and alignment. Whether it is live and its offset in the output section are in arrays of their own.
Marking and scanning.
--gc-sections
marking and the relocation scan are one walk. For most relocations, one look at the type and the symbol's flags tells what they need. A section with any other relocation is left to a second, exact scan.
Addresses.
The final address of every symbol, global or local, is computed once, into an array. For most relocations, the write phase reads one word there instead of going from the symbol to its section. Spare high bits of the word mark the exceptions, such as symbols in merged sections.
Debug strings.
Large debug string sections are merged in one hash table shared by all threads, and written in the order of their hashes. Strings with equal hashes (80 bits) count as equal and are not compared.
On the release links, lld, auld, and yauld write the same bytes.
On Godot, yauld's
.debug_str
has the same strings in another order, so the offsets into it differ as well.
yauld is younger and does less: it has 31K lines, supports fewer targets, has no LTO, and passes 1307 of lld's tests to auld's 1809.
With 8 threads, auld gets 91% to 97% of the time that yauld saves over lld on the release links, with objects that lld also has.
The rest is hard to take over piece by piece: yauld's address array made auld no faster on clang and slower on Chromium, because there it comes on top of the objects instead of replacing them.
On Godot, yauld leads because of the debug strings; an earlier version that kept lld's order took 421 ms, behind auld.
So auld is the more useful one for lld: its ideas can become ordinary patches, while yauld's would amount to a new linker.
lld in 2026
lld/ELF had a lot of performance improvement in 2026.
The
April post
and
lld 23 ELF changes
cover the work up to July: parallel input loading, parallel
--gc-sections
marking, and relocation scanning specialized for each target.
These are the main performance changes since then, which will ship in LLVM 24. Timings are with
--threads=8
, except the macOS one.
Less serial work.
Version script patterns are matched in parallel, which took a TensorFlow link from 4.8 to 1.8 s (
6ad887ba7827
).
--icf=all
sorts its sections in parallel (
0d55d0bf81ce
) and hashes relocations up front, so that far fewer sections need a pairwise comparison (
6ceff48b8184
). The first took a Chromium link from 4.47 to 3.18 s, the second from 3.46 to 2.08 s.
.eh_frame
and
.eh_frame_hdr
are written in parallel (
0a510fc57ac7
,
ba6c0ce2bc5d
). Giuseppe Cesarano did the same for finalizing
.gnu.hash
and RELR (
5f752dca07cf
) and tail-merged strings (
b5fc07d8a439
).
Threads claim files one at a time instead of in chunks, because the cost per file is very uneven (
6a07457c2327
). The thread that calls
parallelFor
now works too, instead of waiting (
27acde03e1b1
).
Less work.
Finding the piece of an
SHF_MERGE
section that a relocation refers to is now a branchless binary search. The old search suffered from branch mispredictions; one large link went from 5.07 to 4.49 s (
1c403fd3e714
).
When strings are deduplicated in shards, each thread no longer scans every string to find those of its own shards. A clang debug link went from 3.20 to 2.89 s (
b0ce4ad773fb
).
Input section patterns in linker scripts are looked up in a prefix trie, instead of trying every pattern on every section (
eee0abf536fe
).
On macOS hosts, the output is built in memory and written with
write
instead of through
mmap
, which spends much more time in the kernel there. Linking clang on Apple Silicon went from 153.7 to 123.1 ms (
39f68c05a98f
).
December went mostly to the data model, described in
sizeof(InputSection)=64
and
One ELF layout
.
Most of those commits are marked NFC (no functional change).
lld's other object file format ports are getting faster too.
Nico Weber posted a
plan for ld64.lld
in September, and Liza Burakova has been landing much of that work.
Jez Ng, who started the Mach-O port in 2020, is back contributing to it.
In December, Alexandre Ganea
proposed a series for the COFF port
that more than halves the time of several large links.
Ideas move between the ports.
COFF adopted ELF's ICF hashing (
f1ae6ffe91c0
).
Jez's parallel marking for Mach-O (
7505762fe5df
) started from ELF's and improved on it by walking depth-first, and ELF then took the improvement back (
b66895ba8d44
).
How it was written
The work started from a written design rather than a prompt to "write a fast linker": the 64-byte symbols and sections, the relocations that are read twice, which passes run in parallel, and which must stay serial to keep lld's order.
Agents then ported lld one area at a time, such as linker scripts, thunks, or a target.
I decided the scope, the data structures, and which trade-offs to accept.
lld is the oracle.
Before a change lands, both linkers run on about 5000 links from lld's test suite and 2000 small links written for corner cases, and any difference blocks it.
The extra links matter: they found bugs that lld's own tests don't cover.
Sanitizer builds run the same links.
Identical bytes say nothing about speed or code quality, so these need their own rules:
A change to a hot path needs a before-and-after measurement. Many plausible ideas failed it: prefetching the symbols of upcoming relocations made writing sections slower, from 18.5 to 19.0 ms.
A feature that is off must not slow down the default link.
An unimplemented feature is an error, never silently wrong output.
After a feature works, a separate pass only makes the code smaller. The one after the PowerPC port added 80 lines and removed 127.
In
Cheap patches, expensive review
I complained about generated patches that leave the hard part to the reviewer.
auld is the easy case for agents: the right answer already exists, a script can check it, and the person directing the work maintains the original.
A new feature in lld has no such oracle, and still needs a design discussion and a careful review.
Without an oracle
lld, auld, and yauld have three data models.
They can be compared at all because they share things that belong to no single implementation: the command line, the file formats, the tests.
Most of LLVM has no such reference.
I have also let agents write a C and C++ compiler,
lamvil
.
It compiles sqlite3.c at
-O2
in 612 ms, against 3210 ms for clang.
No human has reviewed most of it, and there are no bytes to compare with: passing tests shows that those programs work, not that the next one will.
I trust auld's output. I would not ship lamvil's.
A miscompile may surface months later in someone else's product, and only people who understand the code can tell whether a patch will cause one.
Code has become cheap, and that judgment has not.
In
Dune
, ships dare not fly without spice, and spice comes from sandworms, which take years to grow.
Reviewers grow the same way, by writing patches and having them reviewed.
I follow the metaphor further in
LLVM and Dune
.
The more of LLVM is written down outside its implementation, as IR semantics, file formats, tests, and verification tools, the more of it can be rewritten the way auld was.
This applies to bringing auld's ideas back to lld, too.
auld can show that an idea is fast and gives the right bytes.
Whether lld should carry the code is still for people to judge.
Thanks to mold and wild
Rui Ueyama wrote much of lld/ELF before starting mold, so mold is an auld acquaintance too.
It showed that symbol resolution and relocation scanning, which lld did serially, can run in parallel, and how much time that saves.
wild, started by David Lattimore, then showed how much was left in the constant factors: in April 2026 it loaded and parsed the same inputs in less than half of lld's time, though that phase was already parallel in lld.
It also showed that a fast linker doesn't depend on a fast
malloc
: wild uses glibc's by default, and preloading mimalloc makes the clang link no faster.
Without them I would have had less reason to believe that lld could be this much faster.
Both also made linker speed something people talk about, and lld is better for the competition.
Thank you!
Auld Lang Syne
I do worry that lld will be forgotten: when people discuss fast linkers these days, they discuss mold and wild.
auld is my answer.
It takes its options, its semantics, and its tests from lld, and every check in this post compares it with lld's output.
If lld were forgotten, auld would have nothing to match.
So here is the song, after Robert Burns (1788), with auld singing to lld.
lld
is sung as three syllables.
The three versions are in Scots, modern English, and Chinese.
Should auld lld be forgot,
And never brought to mind?
I match its output byte for byte,
For auld lang syne.
Chorus:
For auld lang syne, my jo,
For auld lang syne,
We'll link our arms in kindness yet,
For auld lang syne.
My sections are but wee bit things,
Ilk ane fits ae cache line;
And still I tak thy auld commands,
For auld lang syne.
We twa hae parsed the self-same files,
And bound the symbols fine;
But I've shaved off mony a weary tick,
Sin' auld lang syne.
We twa hae paidl'd in the ELF,
Frae morning sun till dine;
Through seas o' relocs we hae sail'd,
Sin' auld lang syne.
And there's a patch, my trusty fiere,
And gie's a patch o' thine;
Ye'll find your ain in a' I write,
For auld lang syne.
Final chorus:
For auld lang syne, my jo,
For auld lang syne,
We'll ring the New Year in wi' clang,
For auld link time.
Should old lld be forgot,
And never brought to mind?
I match its output byte for byte,
For auld lang syne.
Chorus:
For auld lang syne, my dear,
For auld lang syne,
We'll link our arms in kindness yet,
For auld lang syne.
My sections are but little things,
Each fits in one cache line;
And still I take your old commands,
For auld lang syne.
We two have parsed the self-same files,
And bound the symbols fine;
But I've shaved off many a weary tick,
Since auld lang syne.
We two have paddled in the ELF,
From morning sun till dine;
Through seas of relocs we have sailed,
Since auld lang syne.
And here's a patch, my trusty friend,
And give me a patch of thine;
You'll find your own in all I write,
For auld lang syne.
Final chorus:
For auld lang syne, my dear,
For auld lang syne,
We'll ring the New Year in with clang,
For auld link time.
旧日lld怎能忘，
心中能不怀想？
我的输出字节相同，
为那旧日时光。
副歌：
旧日时光，朋友，
旧日时光，
挽臂相连情谊依旧，
为那旧日时光。
我的节区小巧玲珑，
各占缓存一行；
你的命令行我照收，
为那旧日时光。
我俩解析同样文件，
符号绑定妥当；
我已省下无数周期，
自那旧日时光。
我俩也曾终日逍遥，
戏水在ELF上；
同渡重定位的重洋，
自那旧日时光。
我有补丁送你，老友，
也请回我几行；
我写下的处处有你，
为那旧日时光。
尾声副歌：
旧日时光，朋友，
旧日时光，
敲响clang声迎接新年，
为那链接时光。
Notes
What changed from Burns, stanza by stanza:
Should auld lld
: lld takes the place of "auld acquaintance". Burns repeats the question in the next two lines; here auld answers it.
Chorus
: "tak a cup o' kindness yet" becomes "link our arms in kindness yet". People link arms when they sing this song, and linkers link Arm objects too.
My sections
: this replaces the stanza in which each friend pays for his own pint-stoup (tankard). "Wee bit" is from another Burns poem,
To a Mouse
("Thy wee-bit housie"), and puns on bits. Burns repeats the cup line here; the "auld commands" are lld's command line, which auld accepts. The cache line holds an
InputSection
and not a
Symbol
, because a
Symbol
fits in lld too.
We twa hae parsed
: Burns has "We twa hae run about the braes, / And pou'd the gowans fine; / But we've wander'd mony a weary fit" (pulled the daisies; foot). Here the friends bind symbols, and the weary ticks are clock ticks.
We twa hae paidl'd
: "in the burn" (stream) becomes "in the ELF", and "But seas between us braid hae roar'd" (braid: broad) becomes "Through seas o' relocs we hae sail'd": Burns's friends were parted by the seas, and these two cross them together. "Frae morning sun till dine" (dinner-time) is unchanged. In the Chinese version, 重定位 (relocation) and 重洋 (the seas) share the character 重.
And there's a patch
: "hand" becomes "patch", twice. "Ye'll find your ain" replaces the line about a "gude-willie waught" (a hearty goodwill drink): lld's code is in auld's source, and lld's bytes are in auld's output.
Final chorus
: this one is not in Burns. clang is the program linked in the benchmarks, and the last line turns "auld lang syne" into "auld link time".
"Auld lang syne" is literally "old long since", the days gone by. The modern English version keeps the phrase, as English singers do, because "syne" has to rhyme with line, fine, and dine.
The song is known in Chinese as 友谊地久天长 ("may friendship last forever"); the Chinese version here follows Burns's words instead.
