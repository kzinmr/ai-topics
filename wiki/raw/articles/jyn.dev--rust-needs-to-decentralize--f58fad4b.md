---
title: "Rust needs to decentralize"
url: "https://jyn.dev/rust-needs-to-decentralize/"
fetched_at: 2026-12-14T10:10:48.516309+00:00
source: "jyn.dev"
tags: [blog, raw]
---

# Rust needs to decentralize

Source: https://jyn.dev/rust-needs-to-decentralize/

This post is part 4/4 of
What should Rust do about AI reimplementations?
.
And always, he fought the temptation to choose a clear, safe course, warning 'That path leads ever down into stagnation.'
Frank Herbert, Dune
The easier it is to fork the software, the more difficult it is to fork the community.
Bryan Cantrill
Earlier in this series, I talked about how OSS depends on funding; how LLMs are changing funding incentives; and how OSS projects can react to this by emphasizing design work and extensible interfaces.
In this post, I want to talk about how this applies to Rust specifically.
Rust is too monolithic
The Rust Project is, in many ways, in the same position as GCC in 2000.
It's the de-facto standard for the language (unlike GCC, it even holds the trademark!);
it's highly monolithic and centralized;
and there is strong cultural resistance to decentralizing.
The reasoning is different—usually it's along the lines of "let's not fragment the ecosystem with incompatible implementations", rather than "let's force all implementations to be GPL"—but the outcomes are similar.
Rust is stagnating
How has that been working out for us?
OK, I guess.
I started using Rust in 2019.
By
far
the best improvement to the toolchain since then, at least for my personal use, has been having a fast and reliable IDE, and that was done by going around
rustc_driver
altogether and writing a second compiler frontend.
The biggest language changes were (IMO) async-fn-in-trait, GATs, and a few syntax sugar things like
let else
and let chains.
Precise closure captures were nice.
I don't think we've solved most of the problems we knew about in 2019.
I don't think we're living up to "stability without stagnation".
Librarification has not really panned out (next-trait-solver is a giant step in the right direction, though).
Rustdoc-JSON and Cargo Semver-Checks exist, but Rustdoc-JSON is too sparse to build anything interesting on top of unless you
reimplement your own name-resolution pass
.
The Never type and Allocator API have been stabilized after 11 (!) years, but things like build-std, custom targets, build.rs sandboxing, a stable ABI, specialization, variadic generics, reflection, polonius, async drop, C++ interop, proc macro diagnostics, etc. etc. etc. are still just a giant question mark.
We've had 7 years to fix these.
Why has it taken so long?
I'm not saying "what have we been doing for 7 years?"
I know what we've been doing!
I've been doing some of it; I've been watching other people do parts of it.
I know everyone has been pouring time, energy, and tears into this project.
My question is deeper than that: Why is it so hard for us to make changes?
Why are RFCs exhausting?
Why do initiatives get dropped when someone takes a break from the project?
Why do we hardly have any cross-team design sessions, and so little project-wide policy?
Why are the same 10 people wearing a hundred different hats, over and over throughout the project's history?
We aren't able to respond quickly
I've directly asked this question to the Rust council and to team leads.
The response I got at the time was along the lines of "open-source requires handling edge cases, performance bottlenecks, refactoring for maintainability, backwards compatibility, etc."
This is true, but it's not a complete explanation.
I did some research: Rust is slower than EVERY other language I measured at deciding on RFCs.
I don't mean "accepts fewer RFCs", I mean it doesn't decide at all.
This isn't just because I'm grouping into year-long buckets; the pattern shows up at all timescales, and it gets more pronounced the longer the timescale.
Nearly half of lang RFCs opened in 2023 have been waiting for a decision for more than 3 years.
What we can see from this is that Rust takes
remarkably
longer to decide than other similar languages, years longer.
Moreover, language RFCs specifically (as opposed to toolchain RFCs) are the slowest to decide, and they're getting slower over time.
My point is not to call out T-lang.
My point is that
the process isn't working
.
We simply cannot keep doing the same thing and expecting better outcomes.
I've brought this up many, many times.
I've talked to the Council; I've talked to Moderation; I've talked to individuals; I've written blogs; I've posted on social media; I've influenced the creation of the new LLM policy team.
I don't think anything I've done has had much of an effect on the governance process.
Each time I get roughly the same answer:
"Things are bad, we don't know how to make them better, but it does seem like things are improving over time."
People generally don't have a
sense
of what's wrong, so I've put together lists of
governance issues
and
process issues
.
I have not seen anything come of that work
.
Often I'm told that just looking at the list is overwhelming.
Why?
Well, here's a summary then:
Rust is too centralized.
Too much goes through the same 5 people in T-lang; too much requires a review approval for you to even experiment with it; too much is locked down in a
rustc_driver
that's perma-unstable.
Open source is a social endeavor, but it's not
only
a social endeavor.
Why are we so paternalistic about changes to the compiler?
I don't mean "lower our review standards", I mean "why are Rustdoc-JSON and Rust-Analyzer the only ways to get structured information about a program?"
C#, Go, Java, Python, and Racket all have reflection and structured analysis.
Even C++ has clang-tidy plugins.
We're running out of time
Until now, we've been to some extent resting on our laurels.
We're improving the language and toolchain—sometimes a lot!—but we are not fixing the underlying issues that make improvements so slow and painful.
Dirkjan Ochtman, maintainer of rustls,
wrote about this in
2018
!
Companies put up with this because Rust is the only language that's both memory safe and extremely performant, and the language as-is solved their needs.
People are vibe-coding Rust compilers
But things are changing.
I'm aware of
5
vibe-coded
compilers
so
far
.
Most of them are toys or proofs-of-concept—rustd doesn't have borrow-checking, Blaze's borrow-checker is incomplete, Relax's name-resolution is busted, rustc-php doesn't have lifetimes, Lust doesn't have
async
or
unsafe
.
None of them are going to change anything, in a broad sense.
But what this
does
mean is that you can throw an LLM at the whole Rust language with not much more than
/goal reimplement rustc and cargo using the test suite to cross-check
and get something pretty close to working out.
Why should we care?
Why does this matter?
Even if LLMs get smarter and cheaper, I don't believe they'll be able to build a compiler unattended that's
sound
in as many cases as Rustc is; certainly not in the next 3–5 years .
Companies aren't going to
spend a million dollars on CI
to check correctness on every platform.
Why should we care if these prototypes exist?
Because people are getting frustrated.
It's not just that people are now
able
to build competing implementations, it's that they're also
motivated
to do so.
Relax was built out of frustration that no one had spearheaded hot-reload in the last decade.
Rustd was built out of frustration at how long builds take, especially between workspaces.
We're not solving our users' needs
.
Now, I'm not saying we need to move as fast as a swarm of agents.
What we
do
need to do is address those needs without taking 11 years each time.
Otherwise, companies will get fed up.
They don't need to have a better
real alternative
to
cut off their nose to spite their face
.
Eventually someone will put in an
ungodly amount of design work
in order to not be tied to
rust-lang/rust
and make changes without going through the RFC process.
Right now, a large problem the Rust project has is that people are spamming LLM-created PRs at us.
I talked about this in quite some detail in my post
introducing Rust's LLM policy
.
This is a
good
sign!
It means that people think it's worth their while to contribute to Rust, despite us being hostile and suspicious towards LLMs.
If people stop sending those PRs, it doesn't mean they've stopped using LLMs, it means they've given up on improving Rust.
We've put up all these barriers to make sure PRs only get merged if the people authoring them plan to stick around long term.
What happens when no one is interested in putting in that much effort?
A decentralized Rust
So what can we do about this?
I don't think moving faster is very realistic, not without sweeping changes to the project's culture.
What we can do instead is to
encourage
forks, rather than discouraging them.
I talked earlier about how forks are no longer destructive: they form "fuzzy clouds" rather than sucking up all the air.
Let's encourage forks! Let's make it easier for people to experiment without making their implementation canonical.
Even a fork by a large company isn’t a problem as long as it doesn’t take funding away from the Rust project.
And in a decentralized and librarified project, people will create a
soft
fork rather than a hard fork, which keeps the incentive to fund upstream rather than pull it for a company's own team of engineers.
Then, let’s take those ideas and feed them back into our design process.
We don’t need to guess the best design for hot-reloading, or a long-lived daemon, or incremental linking—we can experiment instead.
Forks let us experiment without having to worry about backwards compatibility.
We can imagine custom drivers built on top of these libraries:
just like people can experiment with APIs on crates.io today before merging them into std, they’d be able to experiment with custom drivers before merging them into rustc.
I don’t want Rust the language to be forked, I think there’s value in interoperability. I do want Rust the
toolchain
to be forked.
Librarification, redux
Niko Matsakis published a post 6 years ago titled “
Library-ification and analyzing Rust
”. Let’s revisit that. Why didn’t librarification happen?
It’s hard. Polonius never merged because of perf issues; the trait solver rewrite had dozens of considerations around backwards compatibility.
It’s cross-cutting. It needs someone to take initiative, to feel empowered to make giant refactors without being second-guessed on every PR.
It needs a lot of design work. What should a library API even look like? How can we extract things from rustc while still making them usable by the compiler itself, without massive perf regressions or endless generics?
The good news is that in the intervening 6 years, the rest of the toolchain has matured.
The trait solver rewrite is stable!
RA exists and is reliable, although maybe not yet sound.
rustc_codegen_cranelift exists and doesn’t require building all of LLVM.
There are many missing pieces, but they’re closer to “a year or two of hard work” than to “rewrite a Rust compiler from scratch”.
Why isn't
rustc_public
enough for a custom driver?
It's the wrong level of abstraction and the wrong level of granularity.
Its level of detail is both unnecessary
and
insufficient.
There's too much data—you probably don't want to think about de Bruijn indexes—but at the same time it's too inflexible, you can't say "compile this twice with different
cfg
s active and show me which items are in both subsets".
It has a similar problem to REST APIs,
cargo metadata
, and Rustdoc-JSON, which is that it's very hard to predict ahead of time all the info that someone might want to have.
In particular, these are the pieces I think are currently missing:
a way to add custom annotations on stable with
#![register_tool]
(implemented, accepted RFC, not yet stable)
operational semantics for MIR (there's some in-progress work on this, in particular wg-MIR-formality)
language-level reflection for libraries (there's an
open project goal
for this)
rustc_drivers
a
rustc_private
that builds on stable (after the stage redesign we're already mostly there) and doesn't require dynamic linking
hooks for injecting custom data into .rlib/.rmetas in a future-compatible way
user-defined queries, including sound caching
more granularity than
-Zalways-encode-mir=yes/no
remove the random print!/abort() calls that don't go through a custom diagnostic emitter
stop using
Steal
everywhere, or at least make it configurable by the driver. right now
Steal
breaks query invariants in a way that's ~impossible to work around from outside the monorepo.
custom MIR transformations
ideally, expose something between optimized_mir and hir_body so that it's possible to look at desugarings without reverse engineering the inlining algorithm
librarified name-resolution, macro expansion, and syntax desugaring
librarified drop elaboration and MIR lowering
soundness and reliability work in Rust-Analyzer
an executable specification
Custom lints
What about extensible lints?
Are we really going to make everyone use a
dylint
equivalent for every misuse of a library they might want to catch?
Lints are just as much a part of a reliable interface as the type system.
Fear not, dear reader, for I have for you another triumph of the Rust ecosystem:
Trustfall
.
This is the library backing Cargo Semver-Checks.
You can imagine it as a cross between Salsa and GraphQL:
you tell it what data you want and it figures out the most efficient way to calculate it, like a Datalog engine.
We can use Trustfall to write custom lints!
Then our design problem is
vastly
reduced to “expose the data at all”, rather than “design an efficient and ergonomic interface”.
And indeed people are working on exposing that data; see the project goal for
first-class code analysis
.
Specification
More than that, we can even address the issue of LLM rewrites that don’t want to reuse existing libraries.
How? With an
executable specification
that allows testing compatibility with the main implementation.
Niko, Nadrieril, and Ralf Jung have already written about this at much greater length.
With an executable spec, we don’t have to worry about people forking the language by accident; any divergence would have to be intentional.
How can we move forward?
In summary:
Rust needs funding to solve ambitious problems, particularly for maintainer time and infrastructure costs.
Rust is stagnating, and has been for many years.
LLMs are changing the financial incentives around open source. Historically, rebuilding or forking was expensive, now it’s much less so. Conversely, forking is no longer as destructive as it used to be.
Open source’s competitive advantage is in design work, especially reliability and interface design. This lends itself particularly well to designing sound and extensible libraries.
Rust can avoid losing funding by embracing prototypes, libraries, and forks, rather than forcing everything to go through a slow and painful review process for merging to main.
This has been a long and sprawling series, because the problems the Rust project is facing are large and sprawling. But these problems are
important
, and they won’t go away just because they’re hard to face.
I won’t pretend any of this is easy to build. But it’s worth doing. Let’s make Rust a good enough language that people aren’t tempted to build a new one.
