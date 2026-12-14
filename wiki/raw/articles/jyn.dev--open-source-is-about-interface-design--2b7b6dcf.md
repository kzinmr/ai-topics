---
title: "Open Source is about design work"
url: "https://jyn.dev/open-source-is-about-interface-design/"
fetched_at: 2026-12-14T10:10:48.354746+00:00
source: "jyn.dev"
tags: [blog, raw]
---

# Open Source is about design work

Source: https://jyn.dev/open-source-is-about-interface-design/

This post is part 3/4 of
What should Rust do about AI reimplementations?
.
The next  and last post is
Rust needs to decentralize
.
There's one thing Jeff [Bezos] can't do, and that's make a simple, easy to use interface.
Evan Czaplicki
What is open source's comparative advantage?
Why is it that dozens of the biggest tech companies in the world, with ~infinite LLM tokens and compute, tens of thousands of engineers, and more money than God, are paying a group of volunteers to build software?
Design work.
LLMs are good at prototyping and drudge work
LLMs are really good at writing code, and they're getting better.
As
the price of tokens goes to zero
, it's becoming easier and easier to throw projects together at a fraction of the time and cost .
You can vibe-code a
custom app for a single recipe
,
build a Terraria clone in a few days
, or
port a complicated language runtime from Zig to Rust in 3 months
.
Software can be
situated
and
malleable
in a way it never was before.
In many ways I think this is very
empowering
.
LLMs still generate a lot of bad code
But this isn't the whole story.
We're also seeing plenty of software that is, frankly, garbage.
And even excluding the garbage, there's plenty more that is "write-only"—in practice, you need an LLM even to read it, let alone modify it.
I see this as a resurgence of "source-available" code, as opposed to Open Source in the sense of a community around a shared technical artifact.
What makes the difference?
Why are some LLM outputs useful and us
able
, while others aren't?
I think it's quite simple: useful outputs have had a lot of effort put into them by the person driving the LLM.
The problem is the
effort shows up in different ways
than it did a year ago.
You can't trust a flashy website, extensive  tests, or detailed documentation.
Instead, effort shows up through play-testing; careful comparison of tradeoffs; and building on prior art rather than rewriting the world.
Often, this is operationalized as a specification that an LLM builds from, but it can be docs or well-designed tests as well, or just a codebase that's been through many iterations.
In particular, I think effort is most visible in large programs.
And I mean large in a very specific sense here:
Large enough that you can't hold the whole program in your head, or in this case, an LLM's context window.
At that point, garbage write-only code comes back to bite you, because you have to play whack-a-mole with all the bugs.
It doesn't help to have a
magic bug-finding AI
if every fix makes the program
harder to modify
.
We as programmers know this!
As Rich Hickey
says
:
We actually can't get much smarter. We're not going to move our brains closer to the complexity. We have to make things near by simplifying them.
[...] The average juggler can do three balls. The most amazing juggler in the world can do, like, 9 balls or 12 or something like that. They can't do 20 or 100. We're all very limited. Compared to the complexity we can create, we're all statistically at the same point in our ability to understand it, which is not very good.
LLMs are bad at interface design
For the sake of argument, let's grant that frontier LLMs can juggle 12 or 15 balls at once, and maybe in a year they'll be able to juggle 20 or 30.
This doesn't actually help them build large programs!
The "traditional" way (as much as anything can be called that in this crazy new fast-moving world) to get LLMs to build large programs is to
give them a massive test suite
and tell them to get it to pass.
I think this has a lot in common with what Hickey calls
"guardrail programming"
:
We're like: I can make change because I have tests. Who does that? Who drives their car around banging against the guardrail saying, "Whoa! I'm glad I've got these guardrails because I'd never make it to the show on time."
[...] Do the guardrails help you get to where you want to go? Like, do guardrails guide you places? No. There are guardrails everywhere. They don't point your car in any particular direction.
Normally, we can at least assume that a program is
mostly
right.
If it passes the tests, it's probably right in other similar cases nearby, even if it's wrong in some trickier cases.
For LLMs, we
cannot
assume this.
In other words, if even a single test case is missing, the program is likely to be broken in some way on that case, because the LLMs aren't designing programs, they're min-maxing the test suite.
You can tell them "write good code, make no mistakes", but they have no idea what good code is .
And their code is
liable to be much slower
than before unless you explicitly tell them to optimize performance.
“Bad code” is different from “bad style”.
Code written in a bad style
is hard to read. Code that's badly architected, in the sense I mean it here, is
brittle
.
LLMs tend to write code
that is both. In other words, I think there is a sense in which their code is
objectively
worse than a human’s, not just off-putting, even if you never read it.
Let’s look at some examples of what I mean by brittle. You can skip this if you're already convinced LLMs are bad at interface design, but I think the exact ways they fail are instructive.
LLMs are not lazy
LLMs being dumb about APIs (summarized)
This is an exchange I had about a month ago, with
gpt-6.1-sol
.
For context, I have a skill called
$session-closeout
that says "make sure that all the changes from this session are committed, and tell me all the hacky workarounds you did during this session so we can fix them going forward".
The exchange went something like this (summarized):
jyn:
$session-closeout
Sol: Done. The hard part was keeping track of all the files I changed in this long session. Next time I would carry exact file+hunk references across session compaction.
jyn: wat. that would clog up your context with useless info for literally the whole session until the very end. what about a tool call instead.
Sol: Yes. I would extend the existing
read_session
with a "changes" view that groups by repo+file, allows querying for specific files or session ranges, and fetches the actual edit with context.
jyn: seems promising, propose an API
Sol:
read_session
(
{
sessionId
:
"
...
"
,
view
:
"
changes
"
,
pathContains
:
"
skills/autonomous-work/SKILL.md
"
,
maxChanges
:
20
}
)
jyn: don't you already have
codemode
lol. why are you baking
pathContains
and
maxChanges
filters directly into this tool when you can filter them in JavaScript afterwards? revise your plan around
codemode
.
Sol: I wrote a 120 line plan describing this change.
jyn: uh huh. sure buddy. what are the hard parts.
Sol: [long list of caveats, including pagination, read receipts, schema compatibility, and additional filters].
jyn: ...
jyn: can't we just delete
pathContains
and
maxChanges
from the call
Sol: Oh yeah, you're totally right.
In particular, LLMs constantly
solve problems that
do not need to be solved
.
Here, it seemed to think the problem to solve was "a tool API based around
codemode
", losing track of the overall goal of "keep track of which files have been modified in this session".
This
sometimes
happens with humans, but generally not, because humans are lazy (/positive) and
LLMs are not
.
LLMs have no concept of writing for an audience
As Abelson et al.
say in SICP
,
programs must be written for people to read,
and only incidentally for machines to execute.
There have been
formal studies
about how LLMs do not actually write for anyone to read, not even in prose, not even for themselves.
Several times I have told them to refactor a piece of slop code to make it more readable, and after doing so they realize the code has a pre-existing bug.
This despite the code going through multiple rounds of review!
They simply do not realize the correlation between readability, understanding, and preventing bugs .
If you tell them "fix this bug in the type system by making it
impossible to represent
", they can absolutely do it, but they'll never take the initiative unless you ask.
LLMs do not design for change or reuse
LLMs love to hard-code constants, file paths, etc. etc. etc. in code.
If you tell them to make it reusable, they usually respond by becoming architecture astronauts and handling absurd cases no one cares about.
In general they are bad at handling tradeoffs and tend to swing between extremes unless you intentionally tell them to reconsider holistically.
Some programs require interface design
You might say, well, sure, but I don't really care about all that stuff.
Does it matter if it's bad code if it works?
I tested the cases that matter to
me
.
Sometimes not. The Terraria clone can probably work just fine with continued prompting that fixes the bugs that pop up.
But sometimes it does; sometimes the interface is critical to it working.
Libraries
Fundamentally, libraries are only as good as their API.
You can be the most brilliant programmer in the world, but there's no way to implement
gets
without allowing buffer overflows.
Instead, you have to cut your losses, deprecate it, and migrate people to
fgets
.
Actually implementing
fgets
is pretty simple in comparison.
There are
many, many considerations
that go into designing an API.
Most of them have tradeoffs that have to be considered for each new change, and if you're not careful, the features interact in a combinatorial explosion.
This is work! In particular, it is
design work
, even though it will never be seen by anyone except other programmers.
It is similar to, but not exactly the same as, language design.
If you don't do this work, your library will be bad and
people will stop using it
.
This is regardless of how clever/performant/readable the implementation is; the interface is itself the product.
OSS projects
Unlike corporate products, which can be
vertically integrated
,
open source projects are forced to interact over standardized protocols: syscall ABIs, libc, HTTP, etc. etc.
If a protocol doesn't support a feature you want, you have to extend it or
make your own
.
Companies generally only have to do this when they interface with other parties, e.g. when contacting the public internet, building software that runs on consumer machines, or releasing open-core projects.
In this case, you very much care that the protocol was well-designed.
Again, the interface itself is the product, not the implementation.
Controlling the implementation doesn't help if the protocol sucks
.
Soundness
Earlier, I talked about how some projects are too large to hold in your head,
and if you aren't careful, you end up playing whack-a-mole with bugs.
The main tool we have as programmers to combat this is interface design:
to introduce intentional boundaries
within
the program that guide or force you to use it correctly .
Sometimes you are ok with shipping bugs.
Skyrim, for example, is known for constantly glitching and crashing (especially when it was first released), but this didn't make it any less beloved.
Sometimes you aren't.
If you write a bit of C code, you expect the runtime behavior to match the source.
If it doesn't, you get very very confused, and sometimes you go on the bug tracker and you
call the compiler writers unprofessional and a disgrace for implementing the language rules
(another case where the interface is the product).
But sometimes, shipping bugs is an implementation concern and not just a design concern.
It's just
very very hard
.
Take
this example
, where the Rust developers discovered that all versions between 1.24 and 1.52.0 could silently miscompile your code due to incorrect incremental caching.
This was a cross-cutting bug, where:
Rustc was designed across a
pull-based model
rather than a traditional push-based set of passes.
Clever compiler hackers had inserted caching boundaries between these pulls, including durable cross-process caching.
This caching depends on "purity" for correctness: Given the same input, the code must always return the same output, or the cache will be wrong.
A particular part of the compiler (
super_predicates_that_define_assoc_type
) iterated trait predicates in a different order
between compilations
.
The on-disk cache returned an incorrect result, giving you a program that didn't match the source code.
This is really really hard to catch by inspection!
You have to reason about process lifetimes, durable state, complicated type system internals, complicated query system internals, and hashing algorithms, all at once.
How did the Rust developers react?
By changing the API so that the bug wasn't possible in the first place.
Now, looking at cached collections requires you to
first sort them
.
This eliminates the whole problem class at once, by letting you reason locally about the
unord
API rather than globally about cache lifetimes.
What's interesting is that this kind of interface design helps
both
reliability and extensibility.
Rather than narrowing the amount of code that touches the query system, or declaring that only people who were deeply specialized in caching could touch query implementations, we were able to make it so that this was correct
and
easy to use.
We don't need constant vigilance if the library itself promotes the right behavior.
Open Source should refocus around design work
And this gives us a natural new niche for open source: design work!
This is work that we were already doing; let's do more of it, and let's be more ambitious!
Implementations matter to the extent that we need to design their interfaces, but we don't need to fill in every
typed hole
to have a program that's sound and well-designed.
Design work is exactly what LLMs are bad at, which means that companies aren't going to solve it by throwing more tokens at the problem.
Moreover, companies don't have any incentive to solve this problem as long as they're able to get things done on time and within budget using vertical integration.
We have lots of experience seeing how large codebases evolve over years and decades, something that LLMs can't get , and even many professional engineers don't get unless they stick around at the same company for a long time.
We can use that to guide our choices; ask the right questions; think about the important tradeoffs.
Open source, done well, is a beautiful collaboration between many stakeholders that forges a small reliable core out of a vast array of perspectives.
Thinking about the long term, rather than the next contract that's due, helps us find that core.
That's
our comparative advantage.
But it's not an inherent advantage.
Done poorly, design work can result in decision paralysis, where work can't start until after dozens of rounds of review, and so nothing gets done.
Alternatively, it can result in too
many
features being added, choking the language and making it
impossible to tell how everything interacts
.
We need to find a good balance: adding the right features at the right times, without being afraid to add features when they're needed.
Beyond that, LLMs can even help us with that design work:
We can use them as a
medium for thought
that helps us consider use cases and tradeoffs that we hadn't thought of before.
This doesn't require showing anyone LLM slop, nor offloading your work to the LLM:
it's about asking for the review that LLMs are so good at, but from a different perspective each time, quickly iterating through possible designs and poking holes in them
before
you spend a bunch of time and effort on implementation.
In other words,
using LLMs to increase rigor
, not ship faster.
What do you mean by design work?
When I say "design work", I'm focusing on two main things: reliability and interfaces.
I already talked about soundness above, and I think the Rust community in particular has a strong sense of how to design for reliability with things like
Parse, Don't Validate
and
Typestate Patterns
.
Let's talk more about interfaces.
I've
written
many
times
about how I want
software
to be
simple
,
composable
and
extensible
.
Here, I want to argue that it's not only good practice, it's the main way that OSS can distinguish itself from LLM slop.
Monoliths are self-defeating
Let's take compiler toolchains as an example.
One way to build a toolchain is as a monolith distributed and packaged as a single unit.
For example, Stallman
wrote
about GCC in the year 2000:
Companies often try to make software non-free, and some would write
non-free add-ons to GCC if we let them.  The reason we have free C++
and Objective C support is because the companies which wrote these
front ends had no
feasible
way to use them without making them part
of GCC, where the GPL required them to be free.  It is vital that we
preserve this situation.
This didn't work; Chris Lattner (first at U of Illinois Urbana-Champaign, then at Apple) built LLVM, and nowadays most new compiled languages are built on LLVM, not GCC.
And while LLVM is a monumental human feat, it's not the only codegen library: Cranelift and Binaryen both exist.
This was done in the early 2000s, when software was orders of magnitude harder to build;
today, with LLMs, I don't think any software has much of a moat if someone is determined enough to replace it.
Just look at all the
Photoshop rewrites
.
These rewrites are, so far, unmaintainable and unreliable messes—but that’s because the people building them aren’t putting in the design work, not because of some inherent limitation of LLMs.
Decoupled extensibility
Instead, we can be more ambitious. In particular, I want us to design products that have good defaults
and
are highly extensible.
Let's consider
Roslyn
as an example.
Roslyn is a C# compiler that describes itself like so: “The core mission of Roslyn [is] opening up the black boxes and allowing tools and end users to share in the wealth of information compilers have about our code. Instead of being opaque source-code-in and object-code-out translators, through Roslyn, compilers become platforms—APIs that you can use for code related tasks in your tools and applications.”
For example, it allows you to build:
These are things that would simply not be possible if they had to live in the compiler core!
They're deeply specialized, and other projects wouldn't want them, nor would Microsoft want to maintain them.
But because Roslyn is
decoupled
and extensible, people can build these tools without needing to change the core itself.
In my opinion, this is a really good model, and I would love to see other open source projects adopt it.
In particular, I want more projects that are
composable libraries
, where you can pick-and-choose which parts of the defaults you actually use.
Most projects have a false dichotomy between extensibility and good defaults.
I think it's possible to have both, and more than ever, I think that design work is what distinguishes open source projects.
Extensibility and LLMs
Ok, you might say, but this only works because AI didn't exist when Roslyn was built.
If you're on one side, you might say "No one is going to write Roslyn from scratch when they could just vibe-code a parser";
or if you're on the other, "AI ruins things and now that Microsoft is using AI everywhere Roslyn is going to get worse".
You could imagine a world where programming "atomizes" and everyone builds their own mutually conflicting thing without talking to anyone else except on Bluesky.
I think it's possible to avoid this.
To see why, consider a third example,
Pi
.
Pi describes itself as a "minimal agent harness"; imagine it as the Vim to Codex's IntelliJ.
It has no built-in sandbox, subagents, goal tracking, or various other things you might expect from a harness.
What it does have is extensibility: nearly every part of the harness is built as a TypeScript extension that has deep access to the harness internals.
This allows you, the person running the harness, to add your own extensions, just like someone using Vim can write their own plugins.
For example, I have plugins that:
send me a notification when an agent ends its turn;
tell the agent when it's late at night and it should nudge me to go to bed;
avoid compaction by removing tool calls from the history; and
rewrite parts of Pi's own system prompt to my liking, while still keeping the majority of the prompt (unlike
--system-prompt
in Claude Code).
Does this work? Do people reuse Pi instead of rewriting their own harness from scratch? Does it form a community?
I think so! Pi has a Discord server, allows anyone to open issues and PRs, and people regularly build off of it.
There are forks, but those forks are "
fuzzy clusters
" around the main project, not hard-forks that draw away the community.
All this is despite the fact that harnesses are constantly changing and everyone is using LLMs to move quickly.
Pi allows people to move quickly on top of an existing framework.
Every new beginning comes from some other beginning's end
LLMs are rapidly changing the software industry, and what it means to be a professional programmer.
They make it easier than ever to create disposable write-once code, but they also make it easier to do the design work that makes programs maintainable.
If open source projects stay on their current path, I think there is a real risk that people build around them, rather than in collaboration with them.
But this is not inevitable: we can redesign our projects to be extensible frameworks rather than monoliths, which again encourages people to work with us.
To do that, we need to focus even more on design work than we are already, and to welcome extensions and forks rather than discourage them.
In particular, we should build code that is simple, composable, and extensible, and leave the integration to applications.
This post is continued in
Rust needs to decentralize
.
