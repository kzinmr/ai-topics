---
title: "A Lean introduction to dependent types"
url: "https://eli.thegreenplace.net/2026/a-lean-introduction-to-dependent-types/"
fetched_at: 2026-12-17T10:00:45.977599+00:00
source: "eli.thegreenplace.net"
tags: [blog, raw]
---

# A Lean introduction to dependent types

Source: https://eli.thegreenplace.net/2026/a-lean-introduction-to-dependent-types/

This post is a brief introduction to
dependent types
,
using Lean 4. This topic is very deep, and the goal of the
post is just to provide a brief taste with a bit of motivation for why such
capabilities are useful. I hope to elaborate on these subjects much more in
future posts.
Motivating example: zipping two sequences
Suppose we want to
zip
two sequences together. This is a very common
operation; for example, in Python:
>>>
list
(
zip
(
range
(
3
),
[
'fee'
,
'fi'
,
'fo'
]))
[(
0
,
'fee'
),
(
1
,
'fi'
),
(
2
,
'fo'
)]
Seeing this, an experienced programmer will immediately wonder "what happens
if the two sequences have different lengths?"; according to the
Python documentation
,
this is detected at run-time and the behavior can be controlled with
a named parameter. By default, the length is trimmed to the shorter sequence:
>>>
list
(
zip
(
range
(
3
),
[
'fee'
,
'fi'
,
'fo'
,
'fa'
]))
[(
0
,
'fee'
),
(
1
,
'fi'
),
(
2
,
'fo'
)]
But when
strict=True
is passed, an exception is raised instead:
>>>
list
(
zip
(
range
(
3
),
[
'fee'
,
'fi'
,
'fo'
,
'fa'
],
strict
=
True
))
---------------------------------------------------------------------------
ValueError
Traceback
(
most
recent
call
last
)
There's also a third variant of this behavior:
itertools.zip_longest
can
be used to pad the shorter sequence with a configurable value until it matches
the length of the longer sequence.
Python is a dynamically typed language in which these semantics are to be
expected. Let's talk about something more strict now: Rust.
Rust's standard
zip
behaves like Python's default, trimming to the shorter
input:
let
pairs
:
Vec
<
_
>
=
(
0
..
3
).
zip
([
"fee"
,
"fi"
,
"fo"
,
"fa"
]).
collect
();
println!
(
"{pairs:?}"
);
// [(0, "fee"), (1, "fi"), (2, "fo")]
For stricter behavior, we can reach for the popular
itertools
crate:
use
itertools
::
Itertools
;
let
pairs
:
Vec
<
_
>
=
(
0
..
3
)
.
zip_eq
([
"fee"
,
"fi"
,
"fo"
,
"fa"
])
.
collect
();
// Panics: itertools: .zip_eq() reached end of one iterator before the other
But what if we want to reject such mismatches earlier? Can we somehow encode
the size of the sequence in the type, so that the type checker can help us
reject invalid
zip
calls?
Yes, using dependent types!
zipping in Lean with dependent types
Let's begin by defining a new type
Vect
: a list whose length is part of
its type:
inductive
Vect
(
α
:
Type
)
:
Nat
→
Type
where
|
nil
:
Vect
α
0
|
cons
:
α
→
Vect
α
n
→
Vect
α
(
n
+
1
)
deriving
Repr
The
Vect
type is parameterized by
α
- the type of its element, and
a
Nat
representing its length. For example, here's a function that creates
a
Vect
by replicating
n
instances of the value
x
:
def
replicate
{
α
:
Type
}
(
n
:
Nat
)
(
x
:
α
)
:
Vect
α
n
:=
match
n
with
|
0
=>
.
nil
|
n
+
1
=>
.
cons
x
(
replicate
n
x
)
We'll also add a function that makes
Vect
s easier to print out using
Lean's
#eval
directive:
def
toList
:
Vect
α
n
→
List
α
|
.
nil
=>
[]
|
.
cons
x
xs
=>
x
::
toList
xs
Now we can implement a
zip
function; let's make it a bit more generic,
taking any function to apply to each pair of elements from the input
Vect
s:
-- Both inputs must have the same length n; the result also has length n.
def
zipWith
(
f
:
α
→
β
→
γ
)
:
Vect
α
n
→
Vect
β
n
→
Vect
γ
n
|
.
nil
,
.
nil
=>
.
nil
|
.
cons
x
xs
,
.
cons
y
ys
=>
.
cons
(
f
x
y
)
(
zipWith
f
xs
ys
)
Here,
zipWith
enforces -
at compile time
- that the two input
Vect
s
have the same length
n
and - moreover - guarantees that the returned
vector also has the same length:
def
nums
:
Vect
Nat
3
:=
.
cons
0
(
.
cons
1
(
.
cons
3
.
nil
))
def
fs3
:
Vect
String
3
:=
.
cons
"fee"
(
.
cons
"fi"
(
.
cons
"fo"
.
nil
))
#
eval
(
Vect
.
zipWith
Prod
.
mk
nums
fs3
)
.
toList
-- [(0, "fee"), (1, "fi"), (3, "fo")]
But if we try to zip two
Vect
s with different lengths, we get a type error
at compile time:
def
fs4
:
Vect
String
4
:=
.
cons
"fee"
(
.
cons
"fi"
(
.
cons
"fo"
(
.
cons
"fa"
.
nil
)))
#
eval
(
Vect
.
zipWith
Prod
.
mk
nums
fs4
)
.
toList
-- Application type mismatch: The argument
--   fs4
-- has type
--   Vect String 4
-- but is expected to have type
--   Vect ?m.7 3
These examples demonstrate Lean's
dependent typing
: types can depend on
values. Here, the vector types appearing in function signatures depend on the
length
n
.
Hold on, you may be thinking, doesn't Rust enable the same capability with
its const generics? We can write:
struct
Vect
<
T
,
const
N
:
usize
>
{
data
:
[
T
;
N
],
}
fn
zip_with
<
A
,
B
,
C
,
F
,
const
N
:
usize
>
(
a
:
Vect
<
A
,
N
>
,
b
:
Vect
<
B
,
N
>
,
f
:
F
,
)
->
Vect
<
C
,
N
>
where
F
:
FnMut
(
A
,
B
)
->
C
;
// ... implementation here
This works - the shared
N
in
zip_with
enforces input lengths and
preserves that length in the output. However, it also requires
N
to be
a compile-time constant, whereas in Lean,
n
does not have to be known at
compile time. Consider:
def
makePairs
(
n
:
Nat
)
:
Vect
(
Nat
×
Nat
)
n
:=
let
a
:=
Vect
.
replicate
n
10
let
b
:=
Vect
.
replicate
n
20
Vect
.
zipWith
Prod
.
mk
a
b
Note that in
makePairs
,
n
is a regular argument. It's not a compile
time constant. We can write a program like this one:
def
main
(
args
:
List
String
)
:
IO
Unit
:=
do
let
n
:=
args
.
head!
.
toNat!
IO
.
println
(
repr
((
makePairs
n
)
.
toList
))
n
is taken from the run-time argument of the program, and yet it
can be passed to
makePairs
to generate a
Vect (Nat × Nat) n
, etc.
To further consider what dependent types are capable of in the context of our
Vect
type, consider this function:
-- Duplicate each element: each input cons produces two output cons cells.
def
duplicate
{
α
:
Type
}
{
n
:
Nat
}
(
xs
:
Vect
α
n
)
:
Vect
α
(
2
*
n
)
:=
match
xs
with
|
.
nil
=>
.
nil
|
.
cons
x
rest
=>
.
cons
x
(
.
cons
x
(
duplicate
rest
))
It takes each element of
xs
and emits it twice:
def
ys
:
Vect
Nat
3
:=
.
cons
10
(
.
cons
20
(
.
cons
30
.
nil
))
#
eval
ys
.
duplicate
.
toList
-- [10, 10, 20, 20, 30, 30]
Note that the computed length of the returned
Vect
is
2 * n
. Doing
arithmetic on values in types is supported! Now Lean knows that the length
of the
Vect
returned by
duplicate
is twice the length of the input
Vect
:
#
eval
(
Vect
.
zipWith
Nat
.
add
ys
.
duplicate
(
Vect
.
replicate
6
1
))
.
toList
-- [11, 11, 21, 21, 31, 31]
But this won't work:
#
eval
(
Vect
.
zipWith
Nat
.
add
ys
.
duplicate
(
Vect
.
replicate
5
1
))
.
toList
-- Application type mismatch: The argument
--   Vect.replicate 5 1
-- has type
--   Vect Nat 5
-- but is expected to have type
--   Vect Nat (2 * 3)
Proving properties on type bounds
Let's look at a more advanced example now. Suppose we want to have an inner
layer of some library where out-of-bounds access on a
Vect
is impossible;
not just behaving safely (by raising an error or returning
none
), but
actually
impossible to represent
. We can write the following function to
obtain an element from a
Vect
:
def
getAt
{
α
:
Type
}
{
n
:
Nat
}
(
xs
:
Vect
α
n
)
(
i
:
Nat
)
(
h
:
i
<
n
)
:
α
:=
match
xs
,
i
with
|
.
nil
,
_
=>
nomatch
h
-- No natural number is less than 0.
|
.
cons
x
_
,
0
=>
x
|
.
cons
_
rest
,
i
+
1
=>
-- A proof of i + 1 < k + 1 gives i < k for the recursive call.
getAt
rest
i
(
Nat
.
lt_of_succ_lt_succ
h
)
Here,
h
is a
proof
for the proposition that
i < n
, meaning that
the access is in-bounds. Whenever
getAt
is invoked, this proof has to
be provided. Then,
getAt
will never perform an out-of-bounds access.
Consider something like:
def
lookupScore
{
n
:
Nat
}
(
names
:
Vect
String
n
)
(
scores
:
Vect
Nat
n
)
(
i
:
Nat
)
:
Option
(
String
×
Nat
)
:=
if
h
:
i
<
n
then
some
(
names
.
getAt
i
h
,
scores
.
getAt
i
h
)
else
none
Names and scores are kept in two parallel
Vect
s with the same length.
This function then performs a single run-time check that
i < n
and returns
none
if not. If this condition is true,
getAt
can be invoked with
h
as proof, and we know that
getAt
never performs an out of bounds
access. This lets us layer our code:
Internal parts that are safe by design (and verified by the type checker)
External-facing parts that treat failure conditions explicitly (using
Option
or some other mechanism)
Note that propositions and their proofs are
erased
during compilation in Lean
- they have no run-time representation. Once the type checker is satisfied,
these constructs have finished their jobs. The run-time check in
lookupScore
remains, and its presence makes it possible for the type checker to assume
i <
n
inside the
then
branch.
Case study: Lean's own
Vector
type
Lean 4 already has a type like our
Vect
that's implemented more efficiently:
structure
Vector
(
α
:
Type
)
(
n
:
Nat
)
where
toArray
:
Array
α
size_toArray
:
toArray
.
size
=
n
The
Vector
is an
Array
, with a proof that its size is equal to the
type parameter
n
. In Lean, the type
toArray.size = n
is a (dependent)
proposition
, and whenever a
Vector
is constructed, it has to be passed
a proof that the size of the given array is equal to
n
. For example,
when constructed with the
#v[]
macro, this is provided automatically:
def
xs
:
Vector
Nat
3
:=
#
v
[
1
,
2
,
3
]
Which is equivalent to this, more explicit construction:
def
xs
:
Vector
Nat
3
:=
{
toArray
:=
#
[
1
,
2
,
3
]
size_toArray
:=
rfl
}
Here the internal array is initialized, and the proof is done by
rfl
, which
is Lean's "reflexivity" proof tactic. Since
#[1, 2, 3]
has compile-time
known size 3, the proof needs to show that
3 = 3
, which
rfl
can do.
Vector
already has a
zipWith
method, so we can do:
#
eval
Vector
.
zipWith
Prod
.
mk
xs
#
v
[
"a"
,
"b"
,
"c"
]
-- #v[(1, "a"), (2, "b"), (3, "c")]
And zipping
Vector
s of different sizes will be rejected at compile time.
Types like
Vector
can be useful in many contexts; for example, when dealing
with binary data they can represent buffers of fixed lengths:
def
readU16BE
(
bytes
:
Vector
UInt8
2
)
:
UInt16
:=
let
high
:=
bytes
[
0
]
.
toUInt16
let
low
:=
bytes
[
1
]
.
toUInt16
high
*
256
+
low
#
eval
readU16BE
#
v
[
0
x12
,
0
x34
]
-- 4660, i.e. 0x1234
#
eval
readU16BE
#
v
[
0
xFF
,
0
xFF
]
-- 65535
The indexed accesses
bytes[0]
and
bytes[1]
are proven correct by Lean
at compile-time, expanding to a
getElem
that's similar to the
getAt
we've defined before. Here's a sketch (though the details inside Lean are a bit
more involved due to implementing common interfaces):
def
vectorGetElem
{
α
:
Type
}
{
n
:
Nat
}
(
xs
:
Vector
α
n
)
(
i
:
Nat
)
(
h
:
i
<
n
)
:
α
:=
have
arrayBound
:
i
<
xs
.
toArray
.
size
:=
by
rw
[
xs
.
size_toArray
]
exact
h
getElem
xs
.
toArray
i
arrayBound
In the case of our
readU16BE
function, Lean automatically proves that
indices 0 and 1 are within bounds of
Vector UInt8 2
, so no explicit proofs
are required.
Advanced case study: matrix dimensions
You could plausibly claim that in the previous example, typically the binary
protocol is known at compile time; therefore, the same functionality
(compile-time checking of bounds) could be accomplished by languages with
advanced generics capabilities .
So let's see something much more involved and interesting. We can define a
Matrix
type using
Vector
, employing dependent types to represent the
matrix dimensions:
structure
Matrix
(
α
:
Type
)
(
rows
cols
:
Nat
)
where
data
:
Vector
α
(
rows
*
cols
)
As with
Vector
earlier,
rows
and
cols
need not be compile-time
constants: they can come run-time user input, and Lean can still enforce
relationships between these dimensions through the function signatures. For
example, matrix multiplication:
def
mul
{
rows
inner
cols
:
Nat
}
(
a
:
Matrix
Int
rows
inner
)
(
b
:
Matrix
Int
inner
cols
)
:
Matrix
Int
rows
cols
:=
-- ... implementation ...
The types encode the invariant of matrix multiplication, multiplying a
m1 x n1
matrix by a
m2 x n2
only works if
n1 == m2
, and the
resulting dimensions are
m1 x n2
. Lean has a library called
hex-matrix
that implements
exactly this (as well as other familiar matrix operations, like transposes,
matrix-vector products and so on). The
accompanying code sample
for this post shows some examples of using it.
But there's more. The
nullspace
(a.k.a. "Kernel")
of a matrix is the vector subspace of all the vectors that give 0 when
left-multiplied by that matrix . The dimension of the nullspace (number of
basis vectors required to span it) for a matrix
M
with
m
rows and
n
columns is:
\[n - \operatorname{rank}(M)\]
A Lean function to compute the basis for the nullspace of a given matrix can be
expressed as:
def
nullspace
{
rows
cols
:
Nat
}
(
M
:
Matrix
Rat
rows
cols
)
:
Vector
(
Vector
Rat
cols
)
(
cols
-
Matrix
.
rowReduce_rank
M
)
-- ... implementation ...
Note that the return type is a
Vector
of
Vector
s, and its size is
computed from the value parameter
cols
but also from the actual input
M
! This would be extremely challenging to accomplish in a language that
doesn't have dependent types.
This is not magic, however. The
hex-row-reduce
library,
where this functionality is implemented, carries a
proof
that for any
matrix
M
, the returned
Vector
has the appropriate length.
The proofs establishing these properties are erased during compilation, so they
introduce no run-time proof processing overhead. Computing the nullspace itself
still happens at run time.
Appendix: the Curry-Howard correspondence
A key insight closely related to the inner workings of Lean is the
Curry-Howard Correspondence
,
also known as "propositions as types". It connects mathematical logic with
computation in general and type checking specifically.
The most basic example to think about is:
Establishing the implication
P → Q
amounts to defining a function of type
P → Q
: one that takes a value of type
P
and returns a value of type
Q
.
Going slightly further, the logical conjunction
\land
is equivalent to
a
product type
(like a structure or a tuple), while the logical disjunction
\lor
is equivalent to a
sum type
(like an enumeration). Here's an
example of a logic theorem expressed and proven in Lean:
theorem
and_left
(
P
Q
:
Prop
)
:
(
P
∧
Q
)
→
P
:=
fun
(
h
:
(
P
∧
Q
))
=>
h
.
left
How to read this:
The theorem named
and_left
posits that for any two propositions
P
and
Q
,
(P ∧ Q)
implies
P
Following
:=
we provide a proof of the proposition
The proof is an anonymous function that takes a value of type
(P ∧ Q)
(which is a product type in Lean), and returns its left element
Since the function can be type-checked to verify its signature is correct,
Lean considers this a proof of the theorem
and_left
.
A proof is a program, and the formula it proves is the type for the program.
If you've encountered the adage that in some programming languages with strong,
static typing "if the code compiles, it's probably correct" , the idea is
related, but taken much further. By supporting dependent types, Lean
extends the mathematical correspondence from simple propositional logic to
first-order logic which includes quantifiers like
\forall
and
\exists
. For example, a trivial theorem stating that for every
natural
n
, there exists a vector of natural numbers of length
n
:
theorem
allLengths
:
∀
n
:
Nat
,
Nonempty
(
Vector
Nat
n
)
:=
fun
n
:
Nat
=>
Nonempty
.
intro
(
Vector
.
replicate
n
0
)
Here,
Nonempty (Vector Nat n)
says that the type
Vector Nat n
has at
least one value implementing it.
The theorem is proved by providing a function / program that takes
n
,
creates a
Vector
of length
n
by using
replicate
, and then supplies
this vector as a witness to
Nonempty
. This function can prove the
property for any
n
, therefore the theorem works
∀ n
.
As a somewhat more advanced example of these concepts in action, look back
at the
vectorGetElem
function shown before. It takes a proof of
i < n
,
transforms it to a proof of
i < xs.toArray.size
and uses that to invoke
getElem
, which itself requires a proof that the index is within the array
bounds.
The Curry-Howard correspondence is a deep subject - many articles and several
books have been written about it; Lean synthesizes decades of research, so it's
difficult to cover in an introductory blog post. If you're interested, the
semi-official book
Theorem Proving in Lean 4
has a chapter on
Propositions and Proofs
that
covers this material in more depth.
struct
Buffer
<
const
N
:
usize
>
([
u8
;
N
]);
