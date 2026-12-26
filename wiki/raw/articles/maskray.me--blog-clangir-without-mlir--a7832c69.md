---
title: "ClangIR without MLIR"
url: "https://maskray.me/blog/clangir-without-mlir"
fetched_at: 2026-12-26T10:00:31.385953+00:00
source: "Fangrui Song (MaskRay)"
tags: [blog, raw]
---

# ClangIR without MLIR

Source: https://maskray.me/blog/clangir-without-mlir

ClangIR
(CIR) is an IR between Clang's AST and LLVM IR, built as an MLIR dialect.
It is expensive: at
-O0
,
clang -fclangir
does almost three times the work of classic CodeGen, and building CIR and the parts of MLIR it needs takes ten minutes of CPU time.
How much of that comes from having another IR, and how much from MLIR?
To find out, I replaced MLIR in CIR with a small native IR.
The
branch
does 5% more work than classic CodeGen, uses about as much memory, and takes two minutes of CPU time to build.
It passes the
clang/test/CIR
tests, except those of removed features, and thousands of random C and C++ programs behave the same as with classic CodeGen.
The branch is an experiment.
I don't maintain it or propose it for upstream.
An LLM agent (Claude Code) wrote it under my direction, computed the numbers, and drafted this post, which I then edited.
What changes
classic   AST -> LLVM IR
CIR       AST -> CIR -> CIR passes -> flat CIR -> MLIR llvm dialect -> LLVM IR
branch    AST -> CIR -> CIR passes -> LLVM IR
CIRGen, which lowers the AST, is mostly a mechanical port, because it uses little of MLIR beyond
Value
,
Type
,
Location
, and
OpBuilder
.
The CIR passes stay.
The IR itself and its lowering to LLVM IR are new.
Results
The table compares classic CodeGen, CIR as it is in the LLVM tree ("MLIR version"), and the branch at commit
4e4f347de42d
.
Classic
MLIR version
Branch
Instructions to compile, relative to classic
sqlite3
-O0
1
5.7
1.10
kimwitu++
-O0
1
2.5
1.05
tramp3d-v4
-O0
1
2.4
1.01
Bullet
-O0
1
1.3
1.01
Eight CTMark programs
-O0
, geomean
1
2.8
1.05
c-t-t
-O0
, geomean
1
2.3
1.05
c-t-t
-O3
, geomean
1
1.4
1.03
One function with 4,000
int
variables,
-O2
1
200
0.9
One function with 6,000
int
variables,
-O2
1
crash
0.8
Peak memory in MB
sqlite3.c
-O0
38
96
30
sqlite3.c
-O2
55
113
50
Clang's
Expr.cpp
-O0
348
413
343
tramp3d-v4
-O3
220
366
188
Building the CIR part of clang
CPU time
619 s
131 s
C++ files
489
129
TableGen runs
444
6
MLIR libraries linked
77
0
The MLIR version is slowest on C programs such as sqlite3, where parsing is cheap.
Part of its cost is a verifier that also runs in release builds; without it, 2.8 becomes 2.4.
The branch's worst program is kimwitu++ at
-O3
, with 9% more instructions than classic.
c-t-t is llvm-compile-time-tracker.com, which
measured
without debug info.
Its max-rss is 1.3 times that of classic for the MLIR version, and 1.02 times for the branch.
It also builds clang itself: the MLIR version takes 42% more instructions than classic, and the branch 4%.
The rows for one large function leave out LLVM's passes, and their numbers for the MLIR version are from a build with assertions.
Memory is private memory, in builds with assertions.
In release builds, the branch's max-rss is between 4 MB above classic (sqlite3.c) and 19 MB below (tramp3d-v4).
The build numbers cover the MLIR and CIR files that
clang
depends on.
Between 90 and 180 of the 619 seconds are OpenACC and OpenMP support.
The branch supports OpenMP, for about 6 of its 131 seconds, but not OpenACC.
The IR
The IR keeps MLIR's structure: operations, regions, blocks, and uniqued types and attributes.
The textual form is unchanged except for cleanups, OpenMP, and one attribute of
cir.atomic.fence
.
A closed set of operations
The set of operations is fixed when clang is built.
Take the
i < n
of a loop:
%9 = cir.cmp lt %7, %8 : !s32i
In MLIR, any library can register a dialect at run time.
Here clang-tblgen reads the same
.td
files and lists every operation in one enum:
enum class
OpKind
:
unsigned
{
ACosOp
, ...,
CmpOp
, ... };
A pass or the lowering can
switch
on the kind, and a trait check is a bit test instead of a virtual call.
Simple fields are stored by value.
MLIR stores the comparison kind as a pointer to a uniqued attribute, so setting it is a hash table lookup:
// MLIR
void
setKind
(
CmpOpKind
v
) {
getProperties
().kind
=
CmpOpKindAttr
::
get
(ctx, v); }
// Branch
void
setKind
(
CmpOpKind
v
) {
setField
({
32
,
8
,
false
}, v); }
A field is a range of bits, here 8 bits from bit 32 on, and the last argument says whether it refers to a type or attribute.
A flag takes one bit, most enums a byte, and an attribute four bytes.
Each operation has a static table of its fields, so printing and parsing are mostly shared code driven by tables instead of code generated for each operation.
For the operations, mlir-tblgen generates 9.8 MB of C++ and clang-tblgen 1.1 MB.
The IR takes 18.5K lines, plus 4K for the TableGen backends.
Data model
A context reserves 4 GiB of address space (512 MiB on a 32-bit host), aligned to its size, and uses pages as it grows.
Operations, values, and operands are in an array each:
Size in bytes
MLIR
Branch
Contents in the branch
Operation
64
44
kind, block, neighbors, source range, references to operands, results, and fields
Result
16
12
type, definition, number of uses
Operand
32
4
the value
Another part of the range has the fields, regions, and blocks, and a last one the types and attributes.
All in all,
cir.cmp
above takes 76 bytes, where MLIR takes 176.
A reference between two objects in the range needs only the lower half of the address:
template
<
typename
T
>
class
Ref
{
uint32_t
offset;
T
*
get
()
const
{
return
offset
?
(T
*
)((
uintptr_t
(
this
)
& ~0x
ffffffff
ull
)
|
offset)
:
nullptr
;
}
};
Code outside the IR library does not see any of this.
Operation
,
Block
, and
Region
are handles, passed by value.
A
Value
is only a 4-byte position in the array of values, so whoever looks into it passes something that knows the array, usually the operation at hand:
cir
::Value addr
=
load.
getAddr
();
cir
::Type type
=
addr.
getType
(load);
cir
::Operation def
=
addr.
getDefiningOp
(load);
The position also serves as a dense index, so an analysis can keep its facts about values in a vector instead of a hash table.
There are no use lists.
A value counts its uses, which is enough to tell whether it is dead or has a single use.
A pass that needs the users themselves creates a
Users
object, which collects the uses of a function at the first lookup.
If the IR changes behind its back, the number of uses it finds no longer matches the count, and it collects them again.
An operation stores its source range as Clang encodes it, two 4-byte
SourceLocation
s.
The MLIR version creates a uniqued attribute with the file name, line, and column.
MLIR could not easily follow.
Operation *
,
Value
, and the use lists are its public API, which out-of-tree dialects depend on, and it allocates each operation with
malloc
.
Lowering
The MLIR version first flattens structured control flow to a CFG, then converts the module to the
llvm
dialect, then translates that to LLVM IR.
The
llvm
dialect is a second copy of the module in LLVM IR's terms, built only to be translated.
MLIR's
ModuleTranslation
accepts functions and globals only as
llvm
dialect operations, so skipping the copy takes a translator written for CIR.
The branch emits LLVM IR directly from structured CIR, one function at a time.
A stack of scopes records where control and exceptions leave a region:
cir.cleanup.scope {
cir.cleanup all { cir.call @_ZN4LockD1Ev(%l) }
cir.for : cond {..} body { .. cir.return %x } step {..}
cir.return %y
}
leave(exit):
for each scope, innermost first:
if it has a cleanup to run: queue the exit there and stop
if it is the target:        branch to it and stop
Both returns are queued on the cleanup, which emits the destructor once for them, and once more in a landing pad if a call may throw.
That is how classic CodeGen's cleanup stack works, and the resulting IR is close to classic CodeGen's.
A
cir.cleanup
covers what follows it in the scope, so the variables of a block share one scope.
In the MLIR version, each variable that needs a cleanup nests one level deeper.
From
-O1
on that is every variable, because of the lifetime markers.
This is why it is so slow for a function with 4,000 variables, and overflows the stack at 6,000.
The branch compiles 50,000 with a fifth of the instructions of classic CodeGen.
The nesting is a choice of CIR's design and does not depend on MLIR, so it could change there too.
Freeing memory
CIR is in memory together with the AST and then with LLVM IR, so it can add to the compiler's peak twice.
The branch avoids both.
It frees the AST once the CIR of the whole file exists, since the passes and the lowering use only CIR.
Classic CodeGen needs the AST until the LLVM IR is complete and then frees it.
So with the branch the AST and the LLVM IR are never in memory together, which is a benefit of a second IR.
It frees the CIR of a function once its LLVM IR exists.
The lowering first finds the last function that needs each page, and then returns the pages to the system as it goes.
The MLIR version keeps both the AST and the CIR until the backend is done, which it does not have to.
For tramp3d-v4 at
-O3
, the AST alone is 85 of the 146 MB that it adds, as classic CodeGen shows with
-Xclang -no-clear-ast-before-backend
.
OpenMP
The MLIR version uses the
omp
dialect, shared with Flang, which MLIR translates to LLVM IR with
OpenMPIRBuilder
.
OpenMPIRBuilder
itself is part of LLVM and does not depend on MLIR, so the branch calls it directly.
void
f
(
int
n
) {
#pragma
omp parallel num_threads
(
4
)
body
(n);
}
%0 = cir.alloca "n" align(4) init
%1 = cir.const #cir.int<4> : !s32i
cir.omp.parallel num_threads(%1) {
cir.try {
%2 = cir.load align(4) %0
cir.call @_Z4bodyi(%2)
cir.yield
} catch all (%arg1) { cir.eh.terminate %arg1 }
cir.yield
}
OpenMPIRBuilder::createParallel
takes a callback that emits the body at a given insertion point.
Lowering a structured region at an insertion point is what the branch does anyway, so the callback reuses the code above.
Data sharing needs no operation: a variable defined outside the region is shared, and a private copy is a
cir.alloca
inside it.
OpenMP support takes 5.9K lines.
The counts below are from an earlier commit,
d3556f3883a7
.
Of 40 small snippets that cover common constructs and clauses, the branch compiles all 40 and the MLIR version 9.
The MLIR version reports the others, such as
reduction
,
task
, and
simd
, as not yet implemented.
With the CPU as the offload device, 264 of the 280 offload runtime tests that classic CodeGen passes also pass with the branch.
Code for GPUs has been compiled but not run, and reductions on GPUs are not implemented.
Definite initialization
One analysis on the branch is not in upstream's CIR: definite initialization, which Swift's SIL is known for.
With C++26's rule, a compiler has to initialize a local variable unless it can prove that no read sees the uninitialized value, so the analysis decides which stores to emit.
-ftrivial-auto-var-init=pattern
approximates the rule by initializing every such variable.
Classic CodeGen supports it, while the MLIR version reports it as not yet implemented.
int
g
(
bool
b
) {
int
x;
// cir.auto_init pattern %x
if
(b) x
=
1
;
else
x
=
2
;
return
x;
// no read sees the pattern, so the marker is erased
}
CIRGen marks each variable, a pass walks the structured CIR forward once and erases the markers that no read can see, and the lowering turns the rest into stores.
-ftrivial-auto-var-init=pattern
Classic
Branch
sqlite3.c
initializations emitted at
-O0
2,411
1,028
code size at
-O0
+7.7%
+4.4%
code size at
-O2
+1.8%
+1.7%
LLVM's
APInt.cpp
initializations emitted at
-O0
110
54
code size at
-O0
+3.8%
+1.6%
code size at
-O2
+1.9%
+1.6%
At
-O2
LLVM removes most of the stores anyway, so the gain is mostly at
-O0
.
Compiling does not get faster: the option adds about 3% to the compiler's instructions for sqlite3.c at
-O0
in both.
The structured walk is the easy part.
The bugs that random testing found were in jumps past or back to a declaration, padding, and reads beyond a member such as
memcpy(d, &s.a, sizeof s)
.
What is lost
OpenACC.
Its lowering lives in MLIR's
acc
dialect, shared with Flang, and nothing outside MLIR does the same job.
Mixing CIR with other dialects, and generic MLIR passes.
In the MLIR version, apart from OpenMP and OpenACC,
cir
is the only dialect with operations between the AST and the
llvm
dialect, and the only generic pass it runs is
llvm-simplify-cfg
, at
-O1
and up.
The flat form (
-emit-cir-flat
), bytecode, and the language server.
What made the difference
Without its verifier, the MLIR version executes 2.4 times the instructions of classic CodeGen at
-O0
.
Replacing the IR, skipping the
llvm
dialect, and not repeating work brought that to 1.12, not flattening to a CFG to 1.06, and the denser data model to 1.05.
I did not measure the first three separately.
So the large gains came from doing less, not from better data structures.
Memory tells the same story.
For sqlite3.c and
Expr.cpp
, the 32-bit references took far more work than freeing the CIR early, and saved 7 to 11 MB against 7 to 25 MB.
Freeing the AST is a change of about 40 lines, and saved 92 MB of max-rss for tramp3d-v4 at
-O3
.
Only the build time needs MLIR to go.
The MLIR version could skip the verifier in release builds, the flattening, the
llvm
dialect, and the repeated walks, and free the AST and the CIR early.
What it could not easily change is the data model, because
Operation *
,
Value
, and the use lists are the API that every dialect depends on.
