---
title: HN discussion: Anneal formal verification (item 50818064, 407 pts)
source: https://news.ycombinator.com/item?id=50818064
date: 2026-12-09
type: raw
sha256: 486cd45626c8507cb83bfadad5d44786ad846491b6991631708e7eeea897eb84
---

anneal-lean (id=50818064, 407pts) title='Anneal – Formal verification for Rust programs in Lean 4'
[Retro_Dev] If we have formal verification for Rust programs (in Lean 4), could we also formalize a less-safe language like C? Like, what is the purpose of Rust if by using Lean 4 formal verification, we could also verify code in C? Rust is great, but so much more software is written in C - and it compiles so much faster.
[JonChesterfield] ISO C is surprisingly friendly to formal modelling. All the legitimately difficult mutations (e.g. another thread changed a function during execution) are UB and non-describable. Can't talk even about byte 16 of the implementation of foobar. And most C is hosted too, so the program is exactly the syscall sequence. Does leave one slightly bemused by the rust enthusiasts but each to their own. Have you guys started looking seriously at the next layer down? The x86&#x2F;aarch64&#x2F;amdgpu interpreter is a big state m
[echelon] > Rust is great, but so much more software is written in C - and it compiles so much faster. All of the world's software is about to be rewritten (probably in Rust or successor languages). Writing Lean 4 for everything and evaluating it is probably more resource intensive than compiling Rust. We'll probably design new languages to replace Rust (and everything) that have even stronger guarantees. C, C++, and even Rust do not need to exist - we can do better.
[awesome_dude] > All of the world's software is about to be rewritten (probably in Rust or successor languages). I admire your moxy kid But nobody is replacing Fortran&#x2F;COBOL any time soon, and you can bet your bottom dollar there's a shed load of C&#x2F;C++&#x2F;Java that nobody is going to change before the heat death of the current implementation of our universe
[echelon] We are year one into agents being really good at their job. I can't fathom how good they'll be in 10 years. I suspect they'll be good enough to rip out and replace all the Fortran and COBOL.
[awesome_dude] You're missing the key part - who is going to let you take 50 years of knowledge and understanding and let loose an LLM I mean, it's not like rewrites of software written in those technologies hasn't been proposed a few... thousand... times before
[awesome_dude] I'm not sure how that would work - hey we've written a comprehensive test suite that captures all of the institutional knowledge held in your codebase, including edge cases only held in the heads of people that retired&#x2F;end of life'd some time ago. We took all of that, and completely rewrote your (working) application Any errors that occur, honestly, they were bugs that were already in the code, no, really, changing didn't break anything It's a perfect copy, just written in a new technology
[duskdozer] The execs smitten by them? It'll be a disaster of course, but if you ask me these things are probably going to happen. Well, at least one time.
[bigstrat2003] > We are year one into agents being really good at their job. We are zero years into that. They still are worse than a human.
[awesome_dude] Also - AI development and growth has never been linear. We've had more AI winters than I can count. Will AI continue improving - who knows. Will a plateau emerge that limits its abilities - again, who knows.
[uecker] You can just verify the memory safety in C, the Rust guarantees are completely pointless - there is simply no reason to use something complex as Rust which is designed to force safety onto human programmers.
[bmitc] > All of the world's software is about to be rewritten (probably in Rust or successor languages). Why, and why Rust?
