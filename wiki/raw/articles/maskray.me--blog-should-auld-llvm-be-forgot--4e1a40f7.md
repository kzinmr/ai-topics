---
title: "Should auld LLVM be forgot?"
url: "https://maskray.me/blog/should-auld-llvm-be-forgot"
fetched_at: 2027-01-02T10:00:58.902628+00:00
source: "Fangrui Song (MaskRay)"
tags: [blog, raw]
---

# Should auld LLVM be forgot?

Source: https://maskray.me/blog/should-auld-llvm-be-forgot

Should auld LLVM be forgot,
And never brought to mind?
Its passes rin in a' I build,
For auld lang syne.
The past two weeks have been hard on many people who have spent years on compilers.
People who appear to have no compiler background have used LLMs to produce compilers that are faster than Clang and GCC.
I have contributed to LLVM since 2017 and maintain several of its components.
For the past few months I have been thinking about how LLVM has to change to survive the LLM wave, keep thriving, and win the next decade.
lamvil
has every letter of llvm, in a different order.
That is how much I love LLVM: the passes were picked from LLVM, the options are Clang's, and the behavior tries to match Clang's.
It builds a Linux kernel that boots in QEMU: of the 2893 compilations of an x86-64 defconfig of 6.18, 44 go to clang.
PostgreSQL, git, OpenSSL, and Perl build with no fallback and pass the same tests as when clang builds them; CPython, Ruby, and Redis need clang for two to four files each.
In
Should auld lld be forgot?
I asked whether auld lld should be forgot, and could answer by construction: auld matches lld byte for byte.
A lot has happened since, and I feel I have to publish this post today.
It may change over the next few days; please bear with me.
What lamvil is made of
I put lamvil together in a hurry from several unfinished components I had built, the way cartoon robots combine into one.
The C++ parser is built from scratch, but the attribute table comes from Clang, generated from
Attr.td
.
A typed, resolved form of each function, the HIR: an array of 32-byte nodes. Templates are instantiated by analyzing the same syntax tree again with other arguments. Constant evaluation runs on the HIR.
The IR representation is new, but the semantics match LLVM IR. A function has a few arrays for operands/use lists/predecessors (where LLVM has pointers). It may be the SSA IR that many long-time LLVM contributors have wished for.
-emit-llvm
prints it as LLVM IR.
The optimizer is a handful of LLVM's passes, simplified.
The code generator is separate from LLVM's but it borrows LLVM's knowledge of X86.
-O0 and -O1 use my
-O0
code generator, which started as an LLVM patch
-O2 has its own instruction selector, scheduler, and SSA register allocator. Is table of x86 opcodes is mostly generated from LLVM's
X86.td
. A script reads the
llvm-tblgen
output and writes the operand constraints, implicit registers, and encodings as a C++ table, which is then checked in.
The object file emitter drops LLVM's AsmPrinter and MC. It emits machine code on a path optimized for
-c
, and
-S
decodes that machine code back into assembly. This makes
-S
slower, but the speed of
-S
doesn't matter.
Compile speed
FTLC
is one of the new compilers, and like lamvil it does not use LLVM.
I measured both against Clang on 8 programs of CTMark, the compile-time benchmarks of llvm-test-suite.
Clang is a development version of Clang 24, a Release build without PGO or LTO. lamvil is the main branch of 2026-12-31, with
-fno-clang
so that no file goes to Clang. FTLC is 0.6.1.
Times are user+sys CPU time on one P-core of an i7-14700K, so this leaves out an advantage of FTLC, which compiles on all cores by default.
FTLC compiles all the files of a command together: it reads each header once and compiles only what
main
reaches. That is the "whole program" column. FTLC_TU is not a mode of FTLC but my local patch, which compiles one file per process, as a CMake build does. At
-O2
it loses the bodies of 24 of 3001 functions, so its time may be slightly low.
"Whole program" includes linking. The other columns don't; linking adds 0.07 s to Clang's and lamvil's totals.
Bullet, kimwitu++ and beman-execution are left out because FTLC fails to compile them.
Build CPU s, -O0
Clang
lamvil
FTLC_TU
FTLC
whole
program
7zip
15.28
1.90
0.73
0.22
ClamAV
1.32
0.29
0.21
0.09
SPASS
1.14
0.26
0.20
0.10
consumer-typeset
0.87
0.19
0.17
0.11
lencod
0.96
0.21
0.17
0.09
mafft
0.52
0.11
0.10
0.04
sqlite3
0.24
0.05
0.05
0.05
tramp3d-v4
1.35
0.27
0.21
0.20
Total
21.68
3.28
1.85
0.90
Geomean
(Clang = 1)
1.000
0.200
0.155
0.085
Build CPU s, -O2
Clang
lamvil
FTLC_TU
FTLC
whole
program
7zip
25.28
3.04
1.58
0.87
ClamAV
5.10
0.81
0.54
0.51
SPASS
4.30
0.78
0.57
0.41
consumer-typeset
3.04
0.65
0.42
0.39
lencod
4.78
0.75
0.48
0.45
mafft
3.19
0.52
0.35
0.18
sqlite3
3.23
0.42
0.30
0.33
tramp3d-v4
10.86
0.89
0.67
0.68
Total
59.77
7.86
4.92
3.82
Geomean
(Clang = 1)
1.000
0.146
0.097
0.078
By total, FTLC_TU takes 0.57 of lamvil's time at
-O0
and 0.63 at
-O2
.
Most of that gap is headers.
FTLC keeps its library headers preprocessed in an image inside the compiler: for a C++ file that includes
<string>
it opens no header file, and lamvil opens 154.
To take the image away, I gave both compilers the output of
clang -E -P
.
The tables cover the 472 files that FTLC accepts this way, which leaves out sqlite3 and tramp3d-v4:
Preprocessed, CPU s, -O0
lamvil
FTLC_TU,
no header image
7zip
3.90
4.58
ClamAV
0.23
0.26
SPASS
0.24
0.26
consumer-typeset
0.14
0.16
lencod
0.17
0.19
mafft
0.08
0.11
Total
4.75
5.57
Geomean (lamvil = 1)
1.00
1.18
Preprocessed, CPU s, -O2
lamvil
FTLC_TU,
no header image
7zip
5.03
5.80
ClamAV
0.73
0.58
SPASS
0.76
0.60
consumer-typeset
0.54
0.36
lencod
0.66
0.46
mafft
0.37
0.30
Total
8.10
8.09
Geomean (lamvil = 1)
1.00
0.80
On the same text, lamvil is faster at
-O0
on all 6 programs.
At
-O2
the totals are equal, but only because of 7zip: FTLC_TU is faster on the other 5 programs.
This compares the compilers, not normal builds. Preprocessed text no longer says what came from headers, so both do more work: on these files the
-O0
total rises from 2.90 s to 4.75 s for lamvil, and from 1.50 s to 5.57 s for FTLC_TU.
The programs built at
-O2
, for the 5 that run long enough to time:
Run CPU s, -O2
Clang
lamvil
FTLC
7zip
3.77
3.73
3.92
SPASS
2.71
2.77
2.17
lencod
1.39
1.41
1.49
mafft
6.64
6.88
8.50
sqlite3
0.76
0.79
0.84
Total
15.27
15.57
16.92
Geomean (Clang = 1)
1.000
1.020
1.048
Clang's programs are still the fastest.
Where the
-O2
build time goes, from
perf
samples assigned to stages (the stages of the three compilers do not correspond exactly):
Stage, CPU s, -O2
Clang
lamvil
FTLC_TU
FTLC whole program
Preprocess, lex
4.35
1.36
0.33
0.10
Parse, sema
11.26
0.88
0.71
0.36
IR generation
1.27
0.16
0.09
0.08
IR optimization
22.11
0.71
2.35
2.41
Instruction selection
4.20
0.28
0.38
0.34
Register allocation
2.21
1.66
0.49
0.47
Other machine passes
5.90
1.62
0.00
0.00
Encoding, object
0.35
0.14
0.02
0.01
Unclassified
1.79
0.09
0.02
0.00
User total
53.44
6.89
4.39
3.77
System
3.12
1.06
0.63
0.11
IR optimization takes 22 s in Clang, 2.4 s in FTLC and 0.7 s in lamvil.
The three do different optimizations, so the difference can't all be credited to the IR.
lamvil loses its time elsewhere: register allocation and the other machine passes take almost half of it, and it has nothing like FTLC's header image.
Building clang and lld
Nico Weber
built clang and lld with FTLC
, after 98 patches to FTLC and 7 to LLVM.
I repeated that build with Nico's two branches on an Apple M4 Max, and built the same tree with Apple clang 21 and lamvil:
FTLC (Nico's branch)
Apple clang
lamvil
Clean build of clang, wall
137 s
285 s
60 s
Clean build of clang, CPU
922 s
3388 s
708 s
Clean build of lld, wall
54 s
183 s
39 s
Clean build of lld, CPU
375 s
2161 s
453 s
Rebuild lld after one object changes
29.0 s
3.6 s
0.8 s
Peak memory of one process, building clang
39.7 GB
1.9 GB
0.8 GB
CPU time of the built clang at
-O2
(Apple clang = 1)
1.73
1.00
1.17
The setup is Nico's: GN,
-O3
, AArch64 as the only target, assertions on; here with
ninja -j12
. Each clean build ran once.
FTLC here is Nico's branch, 0.5.3 plus 98 commits, and not the 0.6.1 measured above. I have no numbers for building clang with a newer FTLC. It compiles the whole program at link time, which explains the rebuild time and the memory.
lamvil passed 2 of the 2644 files to Apple clang.
The price is the speed of the result: the clang that lamvil built uses 17% more CPU time at
-O2
and 21% more at
-O0
, and its lld links clang 8% slower.
The three clangs wrote identical objects for the 8 compile jobs I compared. I have not run LLVM's test suites on them.
FTLC's times here are close to the ones Nico reported (133 s for clang and 50 s for lld).
An earlier lamvil build, with CMake and without assertions, is
in the same thread
; its times can't be compared with these.
What turned out to be cheap
lamvil is 136K lines, 52K of them a C++20 front end with concepts, constant evaluation, and exceptions.
Many projects I admire are about 50K lines. A frontier model now rewrites one when asked.
My feelings about this are mixed, and I would rather list them than pick one.
Loss.
For years I reviewed patches line by line, and wrote mine the same way. The lines were the cheap part.
Joy.
For years I wanted to learn every important middle-end pass and never had the energy. Now I can learn them much faster.
Unease.
I wrote
Cheap patches, expensive review
. In
LLVM and Dune
I called cheap code the water that poisons the sandworms. lamvil is 136K lines of that water, and I poured it. Its README opens with "AI slop: do not rely on it", and I mean it.
No right to sneer.
When someone's new compiler beats clang by 5x, I know what the number leaves out, because mine leaves out the same things: years of other people's programs, and anyone who has read the code.
The next decade
I believe lamvil can be better.
LLVM is a name people trust, and under it there should be a new user-facing product, polished by experts in every area, that users and the community can rely on.
LLVM IR and formal verification should be the cornerstone. A working group is already discussing a formal specification.
I hope the LLVM community can form a small group of experts to build, in an incubator project, a new representation on that cornerstone.
We need a very robust IR core.
Such a project needs a way in for code that no person has reviewed line by line.
The code has to be of high quality, and it has to come from experts who care about LLVM and want it to thrive.
This does not fit LLVM's current
AI tool policy
, under which contributors must read and review all AI-generated code before asking others to review it.
I think it is crucial all the same, and an incubator project may be the place to allow it.
For whoever takes this up
This work needs people with passion and energy, and I am not the one leading it.
If you want to take it up, this is what I think needs doing.
Start with the IR core.
Take LLVM IR's, and work with the people formalizing them.
Find an expert for each area early.
IR semantics, the C++ front end, register allocation, debug info, and each target have mistakes that someone has already made once. Ask before the design hardens.
Propose an incubator project, with its own rule for AI-generated code.
One possible rule: a named expert answers for each component, and tests, fuzzing, and proofs carry what line-by-line review can't.
Build real programs from the start.
The Linux kernel, PostgreSQL, and CPython find bugs that small tests don't. Compare the results with Clang's, and publish what fails along with what is fast.
Ask employers for time.
Many companies build on LLVM, and a healthy LLVM brings them more software, more users, and more demand for their hardware. That return rarely shows up in a quarter's results, so the case for design, review, and leadership has to be made explicitly.
Learn from lamvil, including its mistakes.
It is an experiment: it shows that LLVM's passes can run much faster on a different representation, and its code has not been reviewed line by line.
Auld Lang Syne
Here is the song, as I sing it to LLVM.
LLVM
is sung as four quick syllables.
Should auld LLVM be forgot,
And never brought to mind?
Its passes rin in a' I build,
For auld lang syne.
Chorus:
For auld lang syne, my jo,
For auld lang syne,
We'll rin a pass o' kindness yet,
For auld lang syne.
We twa hae run the use-def chains,
And pou'd the dead code fine;
But we've chas'd pointers mony a mile,
Sin' auld lang syne.
I've tended lang thy spreading tree,
Frae morning sun till dine;
But ne'er sic storms as thir twa weeks,
Sin' auld lang syne.
Let ithers praise a swifter lad,
Wi' prompts, nae kin o' thine;
I'd rather see thee rin as fast,
For auld lang syne.
The code may come, the code may go,
But no thae friends o' mine
Wha fix'd my faults and taught me how,
In auld lang syne.
We'll clear the debt, rethink the core,
Let auld and new combine;
What canna change winna be kept
By love o' auld lang syne.
And there's a hand, my trusty fiere,
And gie's a hand o' thine;
We'll big thee new for ten years mair,
For auld lang syne.
Final chorus:
For years to come, my jo,
For years to come,
We'll mak the auld things new again,
For auld Clang syne.
Should old LLVM be forgot,
And never brought to mind?
Its passes run in all I build,
For auld lang syne.
Chorus:
For auld lang syne, my dear,
For auld lang syne,
We'll run a pass of kindness yet,
For auld lang syne.
We two have run the use-def chains,
And pulled the dead code fine;
But we've chased pointers many a mile,
Since auld lang syne.
I've tended long your spreading tree,
From morning sun till dine;
But ne'er such storms as these two weeks,
Since auld lang syne.
Let others praise a swifter lad,
With prompts, no kin of thine;
I'd rather see you run as fast,
For auld lang syne.
The code may come, the code may go,
But not those friends of mine
Who fixed my faults and taught me how,
In auld lang syne.
We'll clear the debt, rethink the core,
Let old and new combine;
What cannot change will not be kept
By love of auld lang syne.
And here's a hand, my trusty friend,
And give me a hand of thine;
We'll build you new for ten years more,
For auld lang syne.
Final chorus:
For years to come, my dear,
For years to come,
We'll make the old things new again,
For auld Clang syne.
旧日LLVM怎能忘，
心中能不怀想？
它的优化我仍在跑，
为那旧日时光。
副歌：
旧日时光，朋友，
旧日时光，
再跑一遍情谊依旧，
为那旧日时光。
我俩曾跑遍use-def链，
死代码都拔光；
追过多少疲惫指针，
自那旧日时光。
这棵大树我久照看，
从朝阳到晚上；
两周风雨前所未见，
自那旧日时光。
任人夸他快人一步，
不出你的门墙；
我愿见你一样飞快，
为那旧日时光。
代码有来，代码有去，
老友不会散场；
改我的错，教我门道，
在那旧日时光。
还清旧债，重思核心，
新旧合为一堂；
不能改变的留不住，
单凭旧日时光。
我伸出手，忠实老友，
请你也来相帮；
为你重建，再兴十年，
为那旧日时光。
尾声副歌：
未来岁月，朋友，
未来岁月，
让旧物再焕然一新，
为那Clang旧时光。
The last verse, in prose:
(Should this “lamvil” experiment prove successful, I hope a small team can form, supported by experts across various relevant fields, to build a new system that will make LLVM thrive for the next decade.)
What changed from Burns:
Should auld LLVM
: LLVM takes the place of "auld acquaintance", and the third line answers the question: the passes lamvil runs were picked from LLVM.
Chorus
: "tak a cup o' kindness yet" becomes "rin a pass o' kindness yet". In Chinese, 一遍 is both "once more" and a pass.
We twa hae run
: Burns has "We twa hae run about the braes, / And pou'd the gowans fine; / But we've wander'd mony a weary fit" (pulled the daisies; foot). "Run" and "pou'd" stay: the two run use-def chains and pull out dead code. The weary walk becomes a chase after pointers, the part of LLVM's data model that lamvil gave up.
I've tended lang
: Burns has "We twa hae paidl'd in the burn, / Frae morning sun till dine; / But seas between us braid hae roar'd" (paddled in the stream; dinner-time; broad). The second line is unchanged. The tree is LLVM's source tree, and the storm is two weeks old. "Sic" is such, and "thir" is these.
Let ithers praise
: this one is not in Burns.
The code may come
: this one is not in Burns either. It comes from
Values of LLVM
, a thread where many people put the community first and one wrote that "the code comes and goes". "Thae" is those.
We'll clear the debt
: nor is this one. "Winna" is will not.
And there's a hand
: Burns's first two lines are unchanged, since many hands are what LLVM needs. "Big" is Scots for build, as in Burns's
To a Mouse
: "An' naething, now, to big a new ane".
Final chorus
: this one is not in Burns. "Auld lang syne" looks back, so the last chorus starts by looking ahead, and it ends on Clang.
写“任人夸他快人一步”这一节时，我想的是《天龙八部》第四十一回，少室山上的英雄大会。
曾是天下第一大帮的丐帮，在前帮主萧峰（乔峰）离开后群龙无首，帮主换成了庄聚贤（真名游坦之）。庄聚贤不会丐帮的镇帮绝学“降龙十八掌”，使的是星宿派的毒功，还为了救阿紫，当众向星宿派掌门丁春秋下跪拜师。星宿派门人趁势喧哗，扬言星宿派武功远胜丐帮的降龙十八掌。
这时山下传来一个雄壮的声音，清晰地压过了全场的喧闹：
谁说星宿派武功胜得了丐帮的降龙十八掌？
话音刚落，马蹄如雷，萧峰率十余名玄衣骑士（燕云十八飞骑）卷上山来，以降龙十八掌逼退丁春秋，又以一己之力迎战丁春秋、庄聚贤与慕容复三大高手。
借这一问只是玩笑，我没有那么大影响力，取的是萧峰的底气，并不是把 FTLC 比作星宿派。FTLC 的速度是实打实的：内置预处理好的头文件镜像，自己完成链接，都是聪明的工程。我想说的只是，LLVM 常被说成天生就慢，而从 LLVM 整理出来的原型 lamvil 已经很接近：单文件编译、去掉头文件镜像之后，
-O0
比 FTLC 快，
-O2
稍慢。降龙十八掌并没有过时。
For non-Chinese readers: the passage above retells a scene from Jin Yong's wuxia novel
Demi-Gods and Semi-Devils
.
At a gathering on Mount Shaoshi, followers of the Xingxiu Sect boast that their kung fu beats the Eighteen Dragon-Subduing Palms, the signature technique of the Beggars' Sect.
Then the sect's former leader rides up and asks: "Who says the Xingxiu Sect's kung fu can beat the Beggars' Sect's Eighteen Dragon-Subduing Palms?"
I borrow the question tongue-in-cheek, for its confidence, and not to cast FTLC as the Xingxiu Sect.
FTLC's speed is real: its built-in image of preprocessed headers and its own linking are clever engineering.
My point is only that LLVM gets written off as inherently slow, while lamvil, a prototype derived from LLVM, comes close: with files compiled one at a time and without the header image, it is faster than FTLC at
-O0
and somewhat slower at
-O2
.
The Palms are not obsolete.
