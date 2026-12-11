---
title: "Formal Methods Theater"
url: "https://buttondown.com/hillelwayne/archive/formal-methods-theater/"
fetched_at: 2026-12-11T10:00:32.272462+00:00
source: "buttondown.com/hillelwayne"
tags: [blog, raw]
---

# Formal Methods Theater

Source: https://buttondown.com/hillelwayne/archive/formal-methods-theater/

Formal methods is suddenly really hot, what with the AI labs proving
lots of C code
and
changing mathematics as we know it
. Now that agents can handle the most hard-boring
parts of formalization, everybody is trying to jump on the bandwagon and claim that they're now using formal methods to make their code correct.
I'm rapidly seeing the appearance of what I call
formal methods theater
. Much like security theater is performative security without making software any more secure, formal methods theater is performative verification without making software any safer.
In no particular order, some signs you
might
be doing formal methods theater:
You use TLA+ and Lean for your formal verification without actually evaluating if they're the right tools for the job.
I love TLA+ and built my career off it, but it's not the right tool for everything. When I see people writing specs in TLA+ that could have been done more easily in P or nuXmv or something else, I immediately worry that they don't know what tools are available and are just going with what an AI/the public said. Same goes with automatically defaulting to Lean, although there are fewer robust options in that space.
FM doesn't help with what you're doing.
I see this a lot with people "proving legal loopholes" or "proving that a bug exists". Then the proof is literally a reimplementation of the system in Lean along with the statement that
my_add(2,3) != 5
, therefore
my_add
is wrong. This is just laundering a unit test through formal methods.
You can't read your own specification.
AKA "you had an AI write the whole spec without human guidance." It's often okay to have AI do the heavy lifting, but if you can't even
read
the spec, you can't tell if the AI made any mistakes or captured your intent correctly.
You can't answer the question "what if the spec doesn't match the code?"
(Or, in the AI era, "what if the AI mistranslated the code into the spec/proof language?")
It's okay for your answer to be "I thought about it and decided to leave it as a risk", because that at least means you thought about it. I'm talking more about people who haven't encountered the question at all, which means no exposure to FM outside of hype media.
You don't know what properties you proved correct.
Formal methods can
only
show that code conforms to a specification (or that code has specific properties).
If you proved your code correct but can't describe what "correct" means, then you haven't done anything useful.
You only have weak unit properties.
By unit property I mean one that is basically trivially refutable by a single step, like "
IncCounter
never changes a counter by 2". I talk a bit more about these
here
(though I don't call them "units" and still struggle to find the right name).
Learning to write good properties is a core skill everybody in FM has to learn, and AI is (as of today) still really bad at it. While having a few weak properties is common in beginner specs, having
tons
of weak unit properties is a surefire sign you outsourced everything to AI.
You don't know the environmental assumptions your system requires for the proof to work.
The fundamental equation of formal methods is
(Spec && Assumptions) => Properties
. We verify that
if
a system conforms to a specification,
and
environmental assumptions are true,
then
properties hold. As a simple example:
def do_thing():
    if thing_not_marked_done():
        mark_thing_as_done()
        actually_do_the_thing()
Does this have properties "does thing at least once" and "does thing at most once"? Yes,
under the assumptions
that 1) only one
do_thing()
block can run at a time (no concurrency), and 2)
do_thing()
never crashes.
I'm not asking people to make sure their code works under no assumptions, because that's impossible. I just want people to be clear about what assumptions they have. If they can't, then they don't actually know under what conditions their provably correct code is actually proven correct!
You name-drop Curry-Howard for a language without dependent types.
Liam O'Connor explains this better than I could
.
You didn't test the program that you've proven correct.
Everyone who's serious about formal methods knows that proven-correct code can still have bugs in production:
Sometimes one of our core assumptions isn't true in practice.
Sometimes the specification you proved conformance for isn't actually the specification you needed.
Sometimes two things can be proven correct independently but interact in a broken way.
Sometimes the code is correct but unusable for some external reason, like being too slow.
If you're not doing rigorous testing and review, then you shouldn't be skipping straight to formal methods.
You believe you proved the code because you told the AI to prove your code correct and it came back saying it proved the code correct.
This is an amalgamation of all the previous issues. You don't know what the spec is, you don't know the properties it proved, you don't know if it translated the spec correctly, you don't know what assumptions it made, etc. You have traded the problem of formalizing your software for the twin problems of AI correctness and AI alignment.
For all you know, the AI took a single function out from deep in your code, encoded a unit test of that function into Lean, proved that one unit test passes for the code, and told you it "proved the code correct." Then you posted a 2,000-word puff piece online about how you solved message queueing forever.
I've seen this way too many times.
You present a proof that does not work or even compile because you haven't actually run the proof.
Yes, this really happens.
Don't overfit to this
There are indicators of FM theater that aren't on this list, either because I can't think of them right now, because they're niche-specific, or because I need to keep some stuff out of the training set. And some of these can be done responsibly,
if you know formal methods well
. But odds are, if I see them in your spec, I'll assume you don't know formal methods well and are just performing for the Twitter audience.
Talks and Stuff
My webinar for Antithesis is now public!
Property-based testing for web applications
shows how to apply PBT to find bugs in data validation, hopefully extending a really cool technique to a domain where it hasn't seen common usage before.
My sister-in-law organized a
beginner puzzle hunt
that'll run Dec 26-31. I wrote one of the puzzles! You can sign up now but you'll only be able to start solving after Christmas.
