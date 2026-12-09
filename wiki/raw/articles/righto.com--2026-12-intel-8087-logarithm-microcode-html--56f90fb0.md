---
title: "Inside the Intel 8087 chip: logarithm algorithms"
url: "http://www.righto.com/2026/12/intel-8087-logarithm-microcode.html"
fetched_at: 2026-12-09T10:00:48.961707+00:00
source: "righto.com"
tags: [blog, raw]
---

# Inside the Intel 8087 chip: logarithm algorithms

Source: http://www.righto.com/2026/12/intel-8087-logarithm-microcode.html

In 1980, Intel introduced the 8087 floating-point coprocessor chip, a partner to
the 8086 microprocessor that powered the IBM PC and other systems.
The 8087 was highly desirable for numerical applications such as CAD and spreadsheets because
it sped up floating-point operations by a factor of 100.
1
The 8087 provides two logarithm instructions, the slowest and most
complicated of all its instructions.
2
The difficulty is that the logarithm is a transcendental function, so it can't
be computed with elementary functions, but must be approximated.
The challenge for the 8087's designers was to
develop a highly accurate algorithm that was as fast as possible given the hardware at the time.
They developed a complicated hybrid algorithm based on an efficient technique called CORDIC,
combined with a rational polynomial approximation that dramatically improves the accuracy.
In this article, I examine the microcode that implements the logarithm,
which turned out to be much more complicated than I expected.
I'll also discuss the history of the 8087's logarithm algorithm, which dates back to 1617,
as well as an implausible claim that Richard Feynman invented this logarithm algorithm during the Manhattan Project.
To explore the 8087's circuitry, I popped the metal lid off a chip with a chisel
and used a metallurgical microscope to create the high-resolution image below.
The microcode ROM is the large rectangular region in the center of the die, holding the 1648 micro-instructions that control the chip.
The bottom half of the chip (red box) is the datapath, the circuitry that performs floating-point calculations on 80-bit values.
3
A close-up of the 8087's datapath, showing functional blocks that are used by the logarithm instructions. Click this image (or any other) for a larger version.
Zooming in on the datapath shows the relevant functional units.
The exponent ROM holds fixed exponent values.
The constant ROM holds constants, including the logarithm constants used by the CORDIC algorithm.
The shifter is a large component; it shifts a 64-bit value left or right by arbitrary amounts.
The adder is the heart of the 8087's calculations; as well as providing addition and subtraction, it is used in a loop for multiplication, division, and square roots.
The B register holds one input to the adder. The sum register holds the adder's output.
The eight stack registers and the temporary registers hold floating-point numbers.
Finally, the shift register holds 16 quotient bits during the CORDIC calculations.
The history behind the 8087's logarithm algorithm
The 8087's logarithm algorithm has a surprisingly long history, based on the log tables computed by
English mathematician Henry Briggs in the early 1600s.
Briggs was a professor who spent 15 years tediously creating tables of base-10 logarithms by hand,
calculating the values to a remarkable 15 digits.
Briggs' tables were used for centuries, until over 400 "human computers" calculated
new tables
during the Great Depression, part of a public works project to alleviate unemployment under
Roosevelt's New Deal.
The excerpt below from Briggs' 1617 log table shows the 15-digit logs of whole numbers,
ending with log
10
(1000) = 3.
4
A short section from Briggs' 1617 log table
Logarithmorum chilias prima
.
This shows the logs of 964 through 967 and 997 through 1000. The numbers on the left
(4xxx) are the differences between successive logs, scaled by 10
7
,
useful for interpolation.
From
archive.org
.
Briggs was working decades before the invention of calculus, so he didn't
have the benefit of derivatives, Taylor series, and so forth, but needed to invent 
various techniques to compute logarithms.
The technique that led to the 8087 is called the radix method and is described in Latin in his
Arithmetica Logarithimica
,
1624.
First, a number N is decomposed into factors of the form
1+q
i
/10
i
.
Then, the logarithm is computed by adding the logs of each term, which were precomputed
by other means.
(Recall that
log(A⋅B⋅C⋯) = log(A)+log(B)+log(C)+⋯
.)
For instance, to find the log of
2966.82051456
, the number is factored as
2966⋅(1.00002)⋅(1.000007)⋅(1.0000006)⋅(1.00000006)⋯
.
This decomposition isn't obvious, but
because each factor has a single digit, the decomposition can be computed
by a straightforward algorithm similar to long division, with the
q
i
digits analogous
to digits of the quotient.
5
Briggs' radix technique has three important characteristics:
it operates digit-by-digit, uses factors that make multiplication easy, and
uses a table of precomputed values.
Later algorithms, such as CORDIC, share these three characteristics because they
simplify calculation, not only by hand but also by computer.
In 1956, the CORDIC algorithm was developed by engineer Jack Volder to compute
trigonometric functions for a supersonic aircraft, the B-58 Hustler.
6
CORDIC gets its name from the computer that implemented this algorithm: "COordinate Rotation DIgital Computer".
The algorithm operates in binary (rather than decimal), using bit shifts and adds to compute
trig functions by rotating a two-dimensional coordinate.
This algorithm has many important similarities with Briggs' algorithm:
it operates bit by bit, it uses factors to make multiplication easy, and it
uses a table of precomputed values.
The 8087's transcendental functions are said
7
to be computed using the CORDIC algorithm.
However, the 8087's logarithm function is very different from the original CORDIC logarithm,
which was based on the hyperbolic arctangent.
In 1962, John Meggitt at IBM in England developed a technique to compute
log, tan, square roots, and their inverses, inspired by Briggs
(and apparently independent from CORDIC).
His paper,
Pseudo Division and Pseudo Multiplication Processes
,
described how a logarithm could be computed by breaking numbers into factors
of the form
1+10
-n
and then adding up the associated constants
log(1+10
-n
)
.
A key insight was that the factors could be calculated using integer arithmetic, taking
advantage of the ease of multiplying by 10 on a decimal machine.
(Although the paper described decimal arithmetic, Meggitt recognized that the same approach
could be used in binary.)
Meggitt's terms pseudo-division and pseudo-multiplication became widely used;
the 8087's transcendental functions are often described with these terms.
7
Determining how many times each factor 1+10
-n
is used is called pseudo-division,
and generates a sequence of pseudo-quotient digits.
(The algorithm in the paper turns out to be very similar to division.)
For instance, to compute the log of 5.6, pseudo-division yields
5.6 ≈ (1+1)
2
⋅(1+0.1)
3
⋅(1+0.01)
5
,
the pseudo-quotient digits are 2, 3, and 5.
Multiplying the log constants by the pseudo-quotient digits
is called pseudo-multiplication.
For example, using the previous pseudo-quotient digits,
2⋅ln(1+1)+3⋅ln(1+0.1)+5⋅ln(1+0.01) ≈ 1.72
, the natural log of 5.6.
Meggitt used fewer factors than Briggs, but used factors multiple times;
for example, Meggitt could use 1.001
5
, where Briggs would use 1.005.
This reduced the size of the lookup table, important for computers with limited
storage capacity.
The prolific inventor An Wang is best known for obtaining an early patent on magnetic core memory
and then cofounding the computer company Wang Laboratories.
In 1964, Wang received a
patent
on
a base-10 algorithm to compute logarithms through shifts and adds and table lookups.
8
As far as I can tell, this was developed independently of the CORDIC or pseudo-division
approaches.
Amusingly, Wang accused Hewlett-Packard of infringing this patent with their HP 9100 Scientific Calculator; HP's lawyer sent back a note with
a reference to the log tables in Latin that Briggs created centuries earlier, saying, "It looks like prior art to me,"
and didn't hear anything more from Wang (
details
).
Hewlett-Packard developed fast and accurate transcendental algorithms for their
computers and scientific calculators, which directly influenced the 8087.
9
Volder (the inventor of CORDIC) partnered with Malcom MacMillan, a physicist, to develop
a fixed-point calculator called Athena that used the CORDIC algorithms.
They demonstrated the calculator in 1965 and impressed the head of HP Labs with the
potential of CORDIC.
These algorithms were combined with the hardware ideas of another
prototype computer—called the "Green Machine" due to its Cadillac green paint—to
create HP's first calculator, the popular 9100A, introduced in 1968 for $4900 (a jaw-dropping $35,000 in current dollars).
John Walther, an HP engineer, was inspired by the 9100A's CORDIC algorithms to build a
floating point coprocessor for the HP 2116 minicomputer in 1971. (In this era,
a coprocessor was a large box of circuitry, not a chip like the 8087.)
Although the HP 2152A coprocessor project was canceled, Walther wrote an influential
paper on CORDIC,
A Unified Algorithm for Elementary Functions
, considered one of the top computer papers of 1971.
The designers of the 8087 stated that its transcendental functions are based on this paper.
(Curiously, the 8087's logarithm algorithm is completely different from the hyperbolic arctangent approach that Walther used.)
One thing that I find interesting about this history is that CORDIC and pseudo-division are fundamentally
the same, using fast shifts-and-adds to accumulate values from a table of constants.
However, the two techniques were developed independently and were treated as separate
techniques until the 1970s, when the terminology started being used interchangeably.
10
A Feynman connection?
From 1943 to 1945, physicist Richard Feynman worked on the Manhattan Project at Los Alamos.
He ended up running the "IBM group", which used IBM accounting machines to perform numerical
calculations for the atomic bomb project.
These electromechanical machines performed decimal-based additions and subtractions,
aided by devices to multiply and divide. By repeatedly performing simple operations on data stored on
thousands of punch cards, these machines could simulate atomic explosions, although it
took weeks to solve a problem.
IBM punch card equipment at Los Alamos, c. Nov. 1944.
The machines are 031 Duplicating Keypunch (left), 601 Multiplier (back), 601 Multiplier with divide (back right), 513 Reproducing Punch (front right) (
details
).
Photo from
Computing and the Manhattan Project
.
Decades later, Feynman consulted for Thinking Machines, a supercomputer manufacturer.
Among other things, he implemented a logarithm algorithm for the Connection Machine,
a massively parallel computer known for its tens of thousands of LEDs
that dramatically showed the status of each processor.
In 1989, Danny Hillis, the cofounder of Thinking Machines,
claimed
that Feynman invented
the bitwise logarithm algorithm at Los Alamos:
11
The part that he was proudest of was the
subroutine for computing a logarithm. I mention it here
not only because it is a clever algorithm, but also
because it is a specific contribution Richard made to the
mainstream of computer science. He had invented it at
Los Alamos.
Consider the problem of finding the logarithm of a
fractional number between 1 and 2. (The algorithm can be
generalized without too much difficulty.)
Feynman observed that any such number can be uniquely represented
as a product of numbers of the form 1 + 2
-k
, where k is an
integer. Testing for the presence of each of these factors in
a binary representation is simply a matter of a shift and a
subtraction. Once the factors are determined, the logarithm can be computed by adding together the precomputed logarithms of the factors. The algorithm fit the
Connection Machine especially well because the small
table of the logarithms of 1 + 2
-k
could be shared by all
the processors. The entire computation took less time
than doing a division.
I consider this claim to be highly unlikely.
First, Feynman worked with IBM accounting machines that used
decimal
arithmetic.
The machines did not use binary, so the algorithm above wouldn't work on these machines.
For transcendental functions, these machines used table lookup and interpolation, so there
was no reason to implement a logarithm function.
On the contrary, Feynman criticized a coworker for implementing an arc-tangent function, saying that
it was absolutely useless since they had tables of arc-tangents.
Moreover, Feynman wrote in detail about his work on these machines during the Manhattan
Project, but he didn't mention anything about logarithms.
12
Feynman's
Lectures on Physics
(1963)
have a detailed discussion of logarithms, but he didn't mention
this algorithm or that he had invented an algorithm. Instead, he describes Briggs' algorithm
from the 1600s as the way that logarithm tables are computed.
If Feynman had invented a new logarithm algorithm, he surely would have mentioned it.
When Feynman worked on the Connection Machine in 1983, the CORDIC-style logarithm algorithm
was well known and described in multiple publications,
so his use of it in the Connection Machine wasn't any sort of breakthrough.
Ironically,
in 1983 his
HP calculator
was already using this algorithm,
along with
his IBM PC
(assuming it had an 8087 chip).
The claim that Feynman invented the algorithm at Los Alamos is highly dubious since it is second-hand, published after Feynman's death
and over 40 years after the supposed invention of the algorithm.
It's more likely that Hillis misinterpreted something that Feynman said about the algorithm.
Without more evidence, I categorize this as Feynman mythology and
consider the name on Wikipedia—
Feynman's Algorithm
—to be unwarranted;
"Briggs' algorithm" would be more appropriate.
Relevant hardware details of the 8087
Before describing how the 8087's microcode implements the logarithm algorithm,
I'll explain some features of the 8087's internal architecture.
The logarithm algorithm was designed around the strengths and weaknesses of
the 8087.
Specifically,
the 8087 could add or subtract quickly with its wide parallel adder.
Division, however, was much slower, requiring a loop of 64 subtracts and shifts.
Multiplication was faster than division—the Booth multiplication hardware operated on
two bits at a time—but still slow.
However, multiplying or dividing by a power of two was fast due to the hardware shifter.
The 8087's small constant ROM only held 42 constants, limiting how many CORDIC loops
could be performed.
The 8087 supports a variety of data types, but
internally, the 8087 stores numbers in an 80-bit format called "temporary real".
Results are computed as temporary reals and then truncated to smaller sizes if needed.
A temporary real number has a sign bit, a 15-bit exponent, and a 64-bit significand.
The exponent is stored with a "bias" of 16383 added to it, so the stored exponent is always positive, even if the real
exponent is negative. For instance, an exponent of 1 is stored as
0x4000
, and an exponent of -16 is stored as
0x3fef
.
The 80-bit temporary real format and the register formats. The dot indicates the binary point, analogous to the decimal point.
For the programmer, the 8087 has eight internal registers, organized as a stack.
Each register holds an 80-bit floating-point number.
To optimize performance,
each value in the register stack also has an associated "tag" value:
zero, valid, special, or empty.
The 8087 also has temporary registers that it uses internally.
tmpA
and
tmpB
are 80-bit registers, along
with two tag bits.
However,
tmpC
is different: it doesn't have a sign, exponent, or tag.
Moreover,
the significand is 68 bits;
tmpC
has an additional
bit to prevent overflow and three additional low-order bits for rounding, known as
guard
,
round
, and
sticky
.
The 8087's microcode is closer to machine language than most types of microcode.
Each 16-bit micro-instruction performs one low-level operation.
Many of the operations move data from one register to another.
Other operations provide conditional jumps, subroutine calls, and returns.
The heart of the 8087's processing is the 69-bit integer adder, which I discussed
here
.
(The adder has more than 64 bits because it has three rounding bits and a couple of
additional high-order bits for overflow and multiplication.)
Integer addition takes two micro-instructions as well as one extra clock cycle.
The first micro-instruction
specifies the first argument to add and selects various options such as
carry and rounding.
(For subtraction, an option complements the second argument.)
The second argument to the adder always comes from the
B
register, which confusingly is
unrelated to the
tmpB
register.
The result of the addition operation is placed in a special register called the sum register.
A second micro-instruction (which may be many instructions after the first) moves the result from the sum register to a destination.
Floating-point also makes extensive use of the bit shifter, which shifts a 68-bit value
by an arbitrary number of positions, left or right; I wrote about it
here
.
Like the adder, a bit shift operation takes two micro-instructions: the first moves a value to the shifter and
configures the direction and amount of shift. The second micro-instruction
moves the result from the shifter to a destination.
The 8087's logarithm algorithm
The 8087's logarithm algorithm has its origin in Meggitt's pseudo-division and
pseudo-multiplication algorithm described earlier, except that the 8087 uses base 2 instead of
base 10.
Thus, the 8087's factors are of the form 1+2
-k
, so the pre-computed constants are
log
2
(1+2
-k
).
Multiplying by a factor is accomplished by a binary shift and an add, which is
fast in hardware.
The constants are stored in a constant ROM (below) inside the 8087 chip.
Part of the 8087's constant ROM. Two constants are interleaved in each column; the silicon doping pattern creates a transistor for a 1 bit and the absence of a transistor for a 0 bit. The section on the right holds the 14 log constants.
The table below shows (conceptually) how this process calculates the log of .73.
At each step, the current product is multiplied by 1+2
-i
.
If the value exceeds 1, the factor is skipped (crossed out), and the previous value is used.
The quotient bit q is set to 1 if the factor is used, and 0 otherwise.
The last column shows the logarithm of each factor, which comes from a constant table stored in ROM.
At the end, adding up the selected log constants (the ones with q=1) produces the
desired log (negated).
The important thing is that the multiplication step is simply a binary shift and add, not a
slow, real multiplication, so this process is fast.
i
1+2
-i
x prod
q
log
2
1+2
-i
0.730000
2
1.250000
0.912500
1
0.321928
3
1.125000
1.026563
0
4
1.062500
0.969531
1
0.087463
5
1.031250
0.999829
1
0.044394
6
1.015625
1.015451
0
7
1.007812
1.007640
0
8
1.003906
1.003735
0
9
1.001953
1.001782
0
10
1.000977
1.000805
0
11
1.000488
1.000317
0
12
1.000244
1.000073
0
13
1.000122
0.999951
1
0.000176
14
1.000061
1.000012
0
15
1.000031
0.999982
1
0.000044
log sum:
0.454005
With 15 iterations, this algorithm provides roughly 15 bits of accuracy.
The result above is not exact—it should be -0.454032—because
the final product (the remainder) is .999982, not 1.
Unfortunately, we don't know the log of the remainder, but it can be approximated.
While Biggs used a simple linear approximation in the 1600s,
the 8087 uses a ratio of polynomials to
provide more accuracy.
This approximation, called a Padé approximation, will be described in detail below.
The 8087's algorithm uses a variety of additional techniques to provide more accuracy.
First, to minimize rounding error, the log terms are summed starting with the smallest.
Inconveniently, the algorithm above generates the largest terms first, as can be seen
from the table.
The 8087's solution is to first generate all the quotient bits and store them in a
special CORDIC shift
register. (This is the pseudo-division step.)
Next, the quotient bits are shifted out in reverse order, so the log constants are added
starting with the smallest. (This is the pseudo-multiplication step.)
The 8087 has a special 16-bit shift register to support the bitwise transcendental operations.
While the table above shows floating-point values, the logarithm algorithm uses
integer math internally since it is much faster.
The fractional numbers are represented by fixed-point values.
However, note that the constants get smaller at each step, roughly by a factor of two.
To counteract this, each constant is scaled by 2
i
, so the constants take advantage
of the full 67 bits.
The base-10 analogy is that instead of using 0.000044 as the last log constant in the table,
0.440269 is used, scaled by 10
4
to get four more digits of precision.
Similarly, since the product rapidly converges to 1, storing the product as-is would waste
much of the precision. (In the table, .999982 only has two useful digits; it's similar
in the binary representation.)
The solution is to store
1-product
instead of
product
, so the values converge to 0.
As with the constants, the values are scaled by 2
i
, so the full precision
is available.
The base-10 analogy is that instead of having 0.999982 as the last product, the
remainder
1-product
is used (0.000018), but scaled by 10
4
so it
becomes 0.175305, stored with four more digits of precision.
The drawback of this scaling is that the algorithm becomes much harder to explain.
One needs to mentally keep track of the scaling factors, because they are not
physically stored anywhere.
For example,
if the algorithm adds two values, the mathematical meaning depends
on the scaling factors of the two values at that point.
The last optimization that I'll describe is that the starting loop value
i
is selected based on the
size of the argument. If the initial argument is already close to 1, many of the initial
factors can be skipped, speeding up the process accordingly.
(This is one reason why the time to compute a logarithm on the 8087 is highly variable.)
The 8087's logarithm microcode
Like most of the 8087's instructions, the logarithm instructions are implemented in microcode.
In this section, I'll show the microcode and explain how it works. 
A flowchart
13
provides a high-level view.
I've annotated the microcode listing if you want lower-level details.
The 8087 has two logarithm instructions.
The first instruction,
FYL2X
, computes the base-2 logarithm of the value
X
and multiplies
the result by
Y
.
Why is the result multiplied by the constant
Y
?
The direct motivation is that the result of a log operation is usually multiplied
by something. (For instance, if you want the log in a base other than 2, you'd
multiply by a constant to change base.)
The book
The 8087 Primer
mentions a less obvious
reason: performing the multiplication inside the instruction provides more precision,
since it happens before the result gets rounded.
Looking at the microcode, I noticed a third reason: the internal multiplication skips
the special-case code, so it is a few cycles faster.
The second logarithm instruction,
FYL2XP1
, returns the base-2
logarithm of
X+1
(also multiplying by
Y
). 
This instruction may seem redundant, but there is a good reason for it.
Many calculations involve logarithms of values near 1, but the floating-point precision of
a value near 1 is much smaller than the precision near 0.
14
Thus, it is better to pass a value near 0 to
FYL2XP1
than passing a value near 1 to
FYL2X
.
Most of the microcode is shared between the two logarithm instructions.
First, I'll explain the standard
FYL2X
logarithm, and then I'll explain the
specialized
FYL2XP1
code.
The two instructions have almost the same opcodes, distinguished by bit 3.
At micro-instruction
#1259
, the microcode tests this bit to determine which code path to use.
Why bit 3?
The subtraction and division instructions have a "reverse" bit that reverses the
arguments, selecting either A-B or B-A. This is useful since the 8087 is a stack-based machine,
so the top-of-stack value is one of the arguments.
If subtraction and division only operated in one order, programmers would often
find that the wrong value was on the top of the stack and would need additional
instructions to swap the values on the stack.
To support this, the 8087 has circuitry to test the reverse bit of the
instruction—bit 3—so the microcode can take different paths based on this bit.
The
FYL2X
and
FYL2XP1
instructions take advantage of this circuitry at
#1259
.
FYL2X, FYL2XP1:
#1257 st(0) -> tmpA
get argument
#1258 1 -> expConv
initialize exponent converter
#1259 jmp #1285 if reverse bit
jump if FYL2XP1
#1260 constant -> Breg/rnd
sqrt(2)
#1261 adder: tmpA:frac - Breg cin=1
compare arg to sqrt(2)
#1262 jmp #1271 if not adder pos
jump for significand < sqrt(2) case
#1263 jmp #1284 if not Sum register is zero
jump to 1310 significand > sqrt(2) via 1284
#1264 call EXP_TO_FLOAT
significand == sqrt(2) case
#1265 expconst 0x3ffe
assemble the constant 0.5
#1266 high bit -> tmpA:frac
#1267 expConst -> tmpA:sign,exp
#1268 call ADD/SUB
add .5 to the result for the sqrt
#1269 tmpA:frac -> tmpC
#1270 jmp END_FYL2X
finish up
#1271 shift tmpA:frac L 0 bytes, 1 bits
significand < sqrt(2) case
#1272 shift L -> sumreg:frac,rnd
sumreg = significand * 2
#1273 jmp #1277 if not Sum register is zero
jump if not exact power of 2
#1274 call EXP_TO_FLOAT
convert exponent to float
#1275 xchg tmp
#1276 jmp #1269
#1277 call NORMALIZE_INT
significand < sqrt(2) case
#1278 tmpA:frac -> Breg/rnd
Breg = argument
#1279 adder: shiftcount + 0 cin=1
#1280 sumreg:frac -> tmpA:frac
tmpA:frac = norm shift + 1
#1281 shift L -> sumreg:frac,sign,rnd
sumreg = significand - .5
#1282 call DIV_INT
compute (arg - .5) / arg
#1283 jmp #1310
#1284 jmp #1313
jump to significand > sqrt(2) path
#1285 expconst 0x3fff
FYL2XP1 path
#1286 tmpA:exp -> Breg
#1287 jmp END_FYL2X if tmpA:tag ZERO
handle 0 as a special case
#1288 expConst -> tmpB:exp
#1289 adder: tmpB:exp - Breg cin=1
#1290 call CREATE_DENORM
shift before adding 1
#1291 zero -> st(0)
Use 0 as argument's exponent
#1292 tmpA:frac -> tmpC
Store argument in tmpC
#1293 jmp #1311 if tmpA sign
if argument is positive...
#1294 adder: zero + Breg cin=0, roundmode, 1 -> bit63
add 1 by setting high bit
#1295 sumreg:frac,rnd -> Breg/rnd
#1296 tmpA:frac -> sumreg:frac,rnd
#1297 call DIV_INT
compute x / (x+1)
#1298 sumreg:frac,rnd -> tmpC
result in tmpC for CORDIC loop
#1299 zero -> Breg
#1300 jmp #1308 if reg bit 63
#1301 shift sumreg:frac,rnd L 0 bytes, 1 bits
normalize by shifting left
#1302 shift L -> tmpC
#1303 1 -> Breg
#1304 adder: shiftcount + Breg cin=0
increment shiftcount
#1305 sumreg:frac -> shiftcount
#1306 jmp #1308 if not exponent[6:14] != 0
jump if value very small
#1307 sumreg:frac -> expConv
will adjust exponent later
#1308 tmpA:exp -> sumreg:frac
#1309 jmp #1336
go to regular CORDIC loop
#1310 jmp #1321
#1311 zero -> Breg/rnd
negative argument: 0 adjustment
#1312 jmp #1308
#1313 adder: tmpA:exp + 0 cin=1
significand > sqrt(2) case
#1314 sumreg:frac -> tmpA:exp
inc tmpA exp
#1315 shift tmpA:frac R 0 bytes, 1 bits
#1316 shift R -> Breg/rnd
Breg = tmpA shifted right one bit
#1317 high bit -> tmpB:frac
tmpB = 1
#1318 adder: tmpB:frac - Breg cin=1, roundmode
1 - (aligned) significand
#1319 1 -> tmpA sign
#1320 zero -> tmpA:frac
tmpA frac = 0 (no shift on this path)
#1321 sumreg:frac,rnd -> tmpC
tmpC = 1 - arg significand
#1322 call EXP_TO_FLOAT
tmpB = tmpA:exp as a float
#1323 tmpB -> st(0)
put on top of stack
#1324 tmpC -> sumreg:frac,rnd
see if 1-arg rounded to zero
#1325 jmp #1330 if not Sum register is zero
#1326 NaN -> shiftcount
all 1's (63) to shiftcount
#1327 shift tmpC L 7 bytes, 7 bits
shift left by 63: use rounding bits
#1328 shiftcount -> Breg/rnd
Breg holds shiftcount
#1329 jmp #1333
#1330 call NORMALIZE_INT
Align 1 - significand
#1331 adder: tmpA:frac + Breg cin=0
div shift (if any) + norm shift
#1332 sumreg:frac -> shiftcount
and put in shiftcount
#1333 shift L -> tmpC
tmpC = normalized 1 - significand
#1334 adder: tmpA:exp - Breg cin=1
#1335 tmpA:frac -> Breg
div shift (if any)
#1336 expconst 0x3ff0
#1337 adder: sumreg:frac - Breg cin=1
subtract shift value
#1338 sumreg:frac -> tmpA:exp
and update exponent
#1339 expConst -> Breg
compare (biased) exponent with 3ff0
#1340 adder: tmpA:exp - Breg cin=1
exponent - 3ff0
#1341 jmp #1345 if adder pos
if exponent is very small...
#1342 adder: tmpA:exp + 0 cin=1
increment exponent
#1343 sumreg:frac -> tmpA:exp
#1344 jmp #1370
and skip the CORDIC loop
#1345 sumreg:frac -> loopcounter
initialize CORDIC loop counter
#1346 expconst 0x3ffe
constant to unbias exponent
#1347 tmpA:exp -> Breg
get exponent
#1348 expConst -> tmpB:frac
#1349 adder: tmpB:frac - Breg cin=1
calculate unbiased exponent
#1350 sumreg:frac -> shiftcount
and use as shift count
#1351 expconst 0x0010
#1352 shift tmpC R count byte bit
shift value based on exponent
#1353 tmpC -> Breg/rnd
#1354 adder: shift R + Breg cin=0, roundmode
#1355 sumreg sign -> cordic, shl
store first quotient bit in shift reg
#1356 jmp #1359 if not sumreg[64]
skip if quotient bit 0
#1357 sumreg:frac,rnd -> tmpC
otherwise update current value
#1358 expAdj--
update expAdj to adjust exponent at end
#1359 jmp #1360
pointless jump?
#1360 shift tmpC R loopcount
CORDIC pseudo-divide
#1361 shift R -> Breg/rnd, 1 -> bit63
#1362 adder: tmpC + Breg cin=0, roundmode
add to calculate term product
#1363 sumreg sign -> cordic, shl
store quotient bit in shift register
#1364 jmp #1366 if not sumreg[64]
skip if quotient bit 0
#1365 sumreg:frac,rnd -> tmpC
otherwise update current value
#1366 shift tmpC L 0 bytes, 1 bits
multiply value by 2 to scale
#1367 shift L -> tmpC
#1368 jmp #1359 if not const latch zero
loop if counter not zero
#1369 expConst -> shiftcount
#1370 0 -> constSel
#1371 except:precision
set precision exception
#1372 jmp #1376 if exponent[6:14] != 0
#1373 tmpC -> sumreg:frac,sign,rnd
very small residual so skip most of Padé
#1374 NaN -> Breg/rnd
divide by constant 1.5
#1375 jmp #1395
#1376 tmpC -> tmpB:frac
compute Padé approximation
#1377 tmpC -> Breg/rnd
#1378 call MUL_INT
square residual (x)
#1379 shift sumreg:frac,rnd R count byte bit
#1380 shift R -> Breg/rnd
Breg = .5*x^2 (scaled)
#1381 adder: tmpC - Breg cin=1, roundmode
#1382 shift tmpC R count byte bit
#1383 sumreg:frac,rnd -> tmpC
tmpC = x - .5x^2
#1384 NaN -> tmpA:frac
tmpA = 1.5 (NaN = top two bits set)
#1385 shift R -> Breg/rnd
Breg = x (unscaled)
#1386 adder: tmpA:frac - Breg cin=1, roundmode
1.5 - x
#1387 shift sumreg:frac,rnd L 0 bytes, 1 bits
times 2
#1388 shift L -> sumreg:frac,sign,rnd
sumreg = 3 - 2x
#1389 shift tmpC R count byte bit
#1390 shift R -> Breg/rnd
Breg = x - .5x^2 (unscaled)
#1391 adder: sumreg:sign,frac,rnd - Breg cin=1, roundmode
(3-2x) - (x-.5x^2)
#1392 shift sumreg:sign,frac,rnd R 0 bytes, 1 bits
scale
#1393 shift R -> Breg/rnd
Breg = (3-2x) - (x-.5x^2)
#1394 tmpC -> sumreg:frac,sign,rnd
sumreg = x - .5x^2
#1395 call DIV_INT
divide sumreg by Breg
#1396 sumreg:frac,rnd -> Breg/rnd
#1397 constant -> tmpB:frac
constant 3/ln(2)
#1398 call MUL_INT
multiply by constant
#1399 shift sumreg:frac,rnd L 0 bytes, 1 bits
multiply by 2 to rescale
#1400 shift L -> sumreg:frac,rnd
and store log(x) approx in sumreg
#1401 #15 -> loopcounter
set up loop counter for pseudo-multiplication
#1402 jmp #1405 if not cordic[0]
loop: if CORDIC bit set in shift register...
#1403 log const -> Breg/rnd
get CORDIC log constant
#1404 adder: sumreg:frac,rnd + Breg cin=0, roundmode
add to result
#1405 cordic shr
shift CORDIC shift register
#1406 shift sumreg:sign,frac,rnd R 0 bytes, 1 bits
shift right to scale
#1407 jmp #1410 if cordic==0
exit if CORDIC shift register is all zeros
#1408 shift R -> sumreg:frac,sign,rnd
#1409 jmp #1402 if not const latch zero
loop if loop counter not zero
#1410 jmp #1414 if not sumreg[64]
if overflow bit of result set...
#1411 shift sumreg:sign,frac,rnd R 0 bytes, 1 bits
shift right to make result fit
#1412 shift R -> sumreg:frac,rnd
#1413 expAdj--
and adjust exponent by 1
#1414 call NORMALIZE_INT
normalize the result
#1415 shift L -> tmpC
tmpC = normalized significand
#1416 adder: tmpA:exp - Breg cin=1
adjust exponent of result for scale factors
#1417 expAdj -> Breg
#1418 adder: sumreg:frac - Breg cin=1
#1419 adder: sumreg:frac + 0 cin=1
#1420 sumreg:frac -> tmpA:exp
tmpA:exp = tmpA:exp - Breg - expAdj + 1
#1421 st(0) -> tmpB
get exponent of original argument
#1422 jmp #1446 if tmpB:tag ZERO
if nonzero, add to the logarithm...
#1423 tmpA:exp -> Breg
#1424 adder: tmpB:exp - Breg cin=1
#1425 sumreg:frac -> expConv
#1426 sumreg:frac -> shiftcount
to add, must shift tmpC to line up
#1427 jmp #1431 if exponent[6:14] != 0
#1428 zero -> Breg
#1429 shift tmpC L 0 bytes, 0 bits
#1430 jmp #1435
#1431 shift tmpC R count byte bit
shift tmpC to compute the sticky bit
#1432 shift R -> Breg
#1433 shift tmpC L ~count byte bit
#1434 NOP
#1435 rounding(h) -> Breg[grs]
get the rounding bits
#1436 jmp #1439 if unsigned sub
check signs
#1437 adder: tmpB:frac + Breg cin=0, roundmode
add if signs are equal
#1438 jmp #1444
#1439 adder: tmpB:frac - Breg cin=1, roundmode
subtract if signs are unequal
#1440 call NORMALIZE_INT
normalize the result
#1441 adder: tmpB:exp - Breg cin=1
#1442 sumreg:frac -> tmpB:exp
#1443 shift L -> sumreg:frac,rnd
shift left to normalize
#1444 sumreg:frac,rnd -> tmpC
and store in tmpC
#1445 tmpB:sign,exp -> tmpA:sign,exp
#1446 empty -> SP(0) tag
pop stack
#1447 stackPtr++
#1448 st(0) -> tmpB
get multiplier argument
#1449 tmpABsign -> tmpA sign
get sign of tmpA⋅tmpB
#1450 jmp #1454 if not tmpB:tag ZERO
if multiplying by 0:
#1451 tmpA sign -> tmpB sign
return signed zero
#1452 tmpB -> st(0)
store result in top of stack
#1453 RNI
done: Run Next Instruction
#1454 jmp #1459 if tmpA:tag ZERO
if log is 0, skip the multiply
#1455 tmpC -> Breg/rnd
#1456 call MUL_INT
multiply result by argument
#1457 call MUL_END
calculate exponent, etc.
#1458 call NONNORMAL_RESULT if not exp normal
handle non-normal result
#1459 tmpA -> st(0)
store the result
#1460 RNI
done: Run Next Instruction
Next, the
FYL2X
path splits into four cases based on the
input value:
15
significand = 1
,
1 < significand < sqrt(2)
,
significand = sqrt(2)
, and
sqrt(2) < significand < 2
.
The comparison gets the constant
sqrt(2)
from the constant ROM at
#1260
.
(The exponent of the floating-point value is ignored for this comparison; since the logarithm is
base-2, the exponent can simply be added at the end.)
I'll start with the case 
where
sqrt(2) < significand < 2
, at address
#1313
.
First, the microcode does some shifts and adds to compute the first scaled remainder,
1-significand/2
, and stores this in the
tmpC
register.
Next, at
#1322
, a microcode subroutine that I call
EXP_TO_FLOAT
converts the argument's exponent into
a floating-point number.
16
This is more complicated than you might expect, since the exponent is a biased integer.
It must be unbiased, normalized, and converted to a floating-point number with a
different exponent.
The microcode then stores the exponent on the stack for use at the end of the logarithm
process.
17
Pseudo-division
Next is the CORDIC pseudo-division code, which multiplies by the factors (using shift-and-add)
and determines the quotient bits.
The first step is determining how many CORDIC cycles to perform: the closer the starting
value is to 1, the fewer cycles are needed.
At
#1330
, the micro-subroutine
NORMALIZE_INT
is called on
1-significand
;
this subroutine determines how many leading zeros the value has, which indicates how
small it is, and how many CORDIC cycles can be skipped.
The normalized remainder is stored in temporary register
tmpC
and the exponent
is updated accordingly.
If the remainder is less than 2
-16
, it is too small for the CORDIC loop
to matter, so the loop is skipped at
#1342
.
The heart of the CORDIC algorithm is the pseudo-division loop from address
#1359
to
#1368
.
This loop does the shift-and-add, stores the resulting quotient bit in the CORDIC shift register,
and updates the
tmpC
register if 1 has not been reached yet.
The loop continues until the loop counter reaches 0.
(The first CORDIC cycle is handled separately from
#1345
to
#1358
.
18
)
This loop takes advantage of hardware features:
the CORDIC shift register stores the quotient bits and
the special loop counter automatically decrements each cycle.
The Padé approximation
After performing the CORDIC pseudo-division loop, the algorithm is left with a small
remainder.
Handling this remainder is the key to the accuracy of the logarithm;
the CORDIC algorithm provides accuracy of about 2
-16
, but handling the remainder
improves the accuracy to about 2
-64
.
19
As described earlier, the logarithm of the remainder needs to be added to the result.
The 8087 uses a complicated logarithm approximation,
a ratio of polynomials called a
Padé approximation
.
(These approximations form a family; the 8087 uses the [2,2] approximation, which uses
x
2
in the numerator and denominator.)
The Padé [2,2] approximation for ln(1-x) is (-6x+3x
2
)/(6-6x+x
2
).
The approximation above is expensive to calculate, requiring squaring, division, and
multiplication, all slow operations.
For a typical
20
logarithm, this approximation takes about 38% of the instruction's total time, but
it is worthwhile due to the massive increase in accuracy of the result.
The microcode to compute the Padé approximation is from
#1376
to
#1398
.
This microcode is rather confusing, since it uses the formula below, which
looks like a mess, but it is algebraically equivalent to the Padé formula
above and is slightly faster to calculate.
It avoids multiplying by 6, instead using
quick shifts to multiply by 2 or 0.5.
The value on the right,
3/ln(2)
, is a constant stored in the ROM; multiplying by this
constant both provides the factor of 3 for the multiplication by 6, and converts from
the Padé approximation's natural logarithm (base e) to the desired base-2 logarithm.
How the 8087 computes the Padé approximation. This equation is a rearrangement of the previous equation.
In more detail, at
#1378
,
the integer multiplication routine
MUL_INT
multiplies x by itself to compute x
2
.
The shifter and adder compute
x-.5x
2
, a value used in the numerator and the
denominator.
There's an interesting trick to obtain the constant 1.5; since this is 1 + 1/2, it is
represented by setting the top two bits.
Coincidentally,
an NaN (Not-a-Number) value also has the top two bits set, so the
circuit that generates an NaN significand is reused to obtain 1.5.
21
The fixed-point division subroutine
DIV_INT
22
divides the numerator by the denominator.
The result is multiplied by
3/ln(2)
23
using the subroutine
MUL_INT
.
As an optimization, most of the calculation is skipped at
#1372
if
x
is very small.
24
Pseudo-multiplication
After the approximate logarithm of the remainder is computed, the
microcode
performs the "pseudo-multiplication" loop,
adding the appropriate log constants from the ROM to form the logarithm.
For a typical logarithm, this loop takes about 16% of the total time.
This code, from
#1401
to
#1409
, is simpler than pseudo-division:
it checks the quotient bit and adds the associated constant
log
2
(1+2
k
)
if the quotient bit is set.
Like the pseudo-division process, this process takes advantage of some specialized hardware:
the CORDIC shift register that holds the quotient bits, and the loop counter that
controls the looping.
One important feature of the CORDIC shift register is that quotient
bits are extracted in the reverse order from when they were inserted (i.e., last-in-first-out).
Thus, the smallest logarithm values are summed first, minimizing rounding error.
The code doesn't need to index into the constant ROM: the hardware automatically extracts
the right constant based on the value of the loop counter and type of instruction that
is executing.
As an optimization, the loop ends early if the shift register is empty, since there
are no more values to add.
Finishing up
At this point, the logarithm of the significand has been computed, but much work remains
to be done (17% of the cycles for a typical operation).
The CORDIC algorithm produces a fixed-point result, which must be converted to floating point.
Next, the exponent of the original argument must be added in.
Because this is a floating-point addition, it requires a lot of
manipulation—shifting the values to align them, determining if the unsigned values are added or subtracted, handing rounding, and normalizing the results—24 micro-instructions in total
(
#1421
to
#1444
).
As an optimization, the microcode skips this addition if the original exponent was zero.
Recall that the
FYL2X
instruction multiplies the result by the
Y
argument; this
takes place next, using micro-subroutines
MUL_INT
,
MUL_END
, and
NONNORMAL_RESULT
(if the result is an extremely small denormalized value).
Yet another optimization skips the multiplication if either the logarithm or
Y
is zero,
but ensures that zero has the proper sign, since the 8087 implements both positive and
negative zero.
The result is put on the stack, and the logarithm instruction is finally finished.
Special cases for accuracy
I've described the main logarithm path above, but there are three more paths.
The case where
1 < significand < sqrt(2)
needs special handling to avoid losing
precision for complicated reasons.
25
(The short explanation is that computing
1-x
loses precision if
x
is close to 1,
so this must be avoided. As a decimal example, if you have 3 digits of accuracy, 1-.999
yields 0.001, which has just one digit of accuracy.)
The solution is to apply the CORDIC algorithm to the reciprocal of the significand and then
negate the result.
26
There's one more complication, though. Since the CORDIC algorithm uses
1-X
instead of
X
,
the microcode computes
(X-1)/X
(which equals
1-1/X
) instead of computing
1-1/X
directly,
which again risks cancellation when
X
is near 1.
The point is that risks to accuracy lurk everywhere, but the microcode carefully
avoids them.
(This microcode starts at micro-address
#1277
.)
The final two special cases are logarithms that are easy and exact: powers of two and
powers with the square root of two.
If the argument's significand is 1, then the
argument is a power of 2, so the logarithm is simply the argument's exponent, avoiding
all the calculations.
The 8087 handles this specially as an optimization, with the
microcode at
#1274
.
If the significand is sqrt(2), then the base-2 logarithm will be exactly .5 plus the
argument's exponent.
This case is handled similarly to the previous case, with
code starting at
#1264
.
The difference is that the subroutine
ADD/SUB
adds .5 to this value to yield the
desired logarithm. (This is the same subroutine that is used for the 8087's floating-point
addition and subtraction instructions, so it has a fair bit of overhead.)
One important thing about these two cases is that the result is exact.
The 8087 has a curious feature, the precision exception, which is triggered whenever
the result of an operation isn't mathematically exact, but must be rounded.
(This is extremely common, so programmers usually ignore the precision exception.)
The special cases above don't trigger the precision exception (at
#1370
), while other
logarithms do.
FYL2XP1: log of x+1
As mentioned earlier, the 8087 has a second logarithm instruction,
FYL2XP1
, that computes the log of
X+1
, providing more accuracy for logarithms near 1.
This instruction uses most of the same microcode as the regular log instruction,
but has separate code
(starting at
#1285
) to generate the input value for the CORDIC cycle.
If
X
is negative, the starting value for the CORDIC cycle is simply
-X
.
If
X
is positive, the starting value is
X/(X+1)
, for algebraic reasons.
27
The microcode then rejoins the regular logarithm code at
#1336
to perform the CORDIC loop
and the rest of the computation.
Moreover, as described earlier, to improve precision, the END FYL2X algorithm uses the distance from
1, scaled.
Putting this together, the starting value turns out to be
x/(x+1)
(scaled), which the microcode computes
by calling the
DIV_INT
subroutine at
#1297
.
The result is normalized, and then the microcode jumps to the
FYL2X
microcode to
run the CORDIC pseudo-division loop. From that point, the logarithm is computed as before.
The
FYL2XP1
microcode handles one special case at
#1287
. If the input
x
is 0,
a zero result is returned directly; since this value is exact, a precision exception
is not triggered on this path.
Conclusions
The 8087 uses a surprisingly complicated algorithm to determine logarithms.
While the underlying CORDIC-like algorithm is straightforward, the 8087's microcode is
carefully designed to achieve as much accuracy as possible.
This is largely due to the influence of William Kahan, who provided "strong guidance" to
Intel's 8087 team, driving them to make the 8087 as mathematically correct as possible.
In the
words
of the 8087's
architect: "We did not do as well as he wanted, but we did better than he expected."
Kahan ended up receiving the
1989 Turing Award
for his work on floating point.
The 8087 itself was declared an
IEEE Milestone
in 2023: "Its data types and arithmetic were the basis of the IEEE 754 Floating-Point Standard, and revolutionized computing."
I plan to continue reverse-engineering the 8087 microcode;
for updates, follow me on
 Bluesky (
@righto.com
),
Mastodon (
@
[email protected]
),
or
RSS
.
I've been working on this with the members of the "Opcode Collective", especially Smartest Blob and Gloriouscow, who converted the
ROM images to microcode data and extensively analyzed the contents.
See the
8087 repository
on GitHub for more.
AI statement: Despite the presence of the em dash, no AI was used in the writing of this article (
details
).
The Opcode Collective used old-school ML to classify each ROM cell and extract the microcode from die images.
Notes and references
