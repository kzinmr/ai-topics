---
title: "lean-vs-cubical-type-theory - Chad Nauseam Home"
url: "https://chadnauseam.com/coding/pltd/lean-vs-cubical-type-theory"
fetched_at: 2026-12-21T10:04:10.131631+00:00
source: "chadnauseam.com"
tags: [blog, raw]
---

# lean-vs-cubical-type-theory - Chad Nauseam Home

Source: https://chadnauseam.com/coding/pltd/lean-vs-cubical-type-theory

# The difference between Lean's type theory and cubical type theory

Anthropic recently published a project on their GitHub called Rattle. It's a dependently typed language. Someone asked me what the difference was between Rattle and Lean's type theory, and it occurred to me I hadn't seen a very simple explanation of the difference between Lean's type theory and the more cubical approaches (such as the one used by Rattle). Here is my attempt.

Basically there's a "textbook" form of dependent type theory. It's called Martin-Löf type theory. Of course, everyone knows that dependent type theories are good for encoding mathematical proofs about programs. One important type of proof is "proofs of equality". For example, you might prove that the length of a list before you sort it is the same as the length of the list after you sort it. Point being, we want to prove that two things are equal sometimes. And in the textbook type theory, you do that with an operator called `refl`.

`refl` is nice because it's extremely simple. It's short for "reflexivity" and just proves that something is the same as itself. For example, it proves that 1=1 or 3=3 etc. But it turns out that it's all you need to do most of the math people are interested in. So it's great. You get a lot for a little. It also means there's no information in `refl`. It's like `()` in Rust. `refl` is the only way to prove an equality, so there's zero information there.

All proofs of equality in the textbook theory always come down to `refl`. So in that sense, nothing can ever depend on the details of the proof - if I give your function a proof of equality, all your function can see is that it's `refl`. However, the textbook dependent type theory gives you no way to prove that in general. It only gives you the tools to prove that a specific piece of code doesn't depend on the proof.

It turns out that that's really annoying. Literally nothing can ever depend on the specific proof of equality you provide, but you have to prove separately for every piece of code that accepts a proof of equality that the code doesn't actually use the proof. Since proofs of equality are always the same, lots of type theorists study the textbook theory with the addition of "K", which is just the name for the axiom they have that all proofs of the same equality are the same.

Lean basically says "yolo" and takes it a step farther. They just make the type checker automatically assume that any two proofs of the same thing are equal. That was true for proofs of equality anyway, but they make it true for all other proofs as well by restricting what you can do with a proof.

But there are a few equalities `refl` can never prove. For example, let's say two different libraries define the natural numbers separately. Call them `Nat1` and `Nat2`. `refl` will never be able to prove that `Nat1 = Nat2`. So of course there's another school of very greedy type theorists who want even more than `refl` can give them, and they decided to add a new way to prove equality. They say "two types can also be equal if they are isomorphic, aka if there is a one-to-one mapping between them." They added a second way to prove two things are equal: you can either use `refl` or isomorphism.

This is helpful, but it means you can no longer assume that two proofs of equality are always equal. There's only one `refl`, but there are lots of isomorphisms. The result is that all type theories can pick at most one path. Either they go the direction of Lean, and say "there's only one way to prove equality, so all proofs of equality are obviously equal", or they go the other way and say "there are plenty of ways to prove equality, so proofs of equality might not be equal". The two approaches are incompatible with each other. Lean's is basically a little less work in the common case (and it's much simpler), but it's also less able to talk about stuff that some people find interesting.
