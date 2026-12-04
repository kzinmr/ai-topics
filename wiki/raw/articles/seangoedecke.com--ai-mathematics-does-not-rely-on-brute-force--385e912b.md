---
title: "AI mathematics does not rely on brute force"
url: "https://seangoedecke.com/ai-mathematics-does-not-rely-on-brute-force/"
fetched_at: 2026-12-04T10:00:17.638211+00:00
source: "seangoedecke.com"
tags: [blog, raw]
---

# AI mathematics does not rely on brute force

Source: https://seangoedecke.com/ai-mathematics-does-not-rely-on-brute-force/

There is
a
common
view
that AI “creativity” relies on brute force
1
: generating millions of candidate ideas that are then tested against some non-AI verifier. For instance, you might
explain
the recent flood of AI-driven results in mathematics by saying that AI models are guessing at millions of candidate proofs and then checking them through Lean
2
to try and luck into a correct one. If this is correct, the fact that Claude can prove the Riemann Hypothesis is no more proof of creativity than the fact that my GPU can (theoretically) produce a
valid hash
for a Bitcoin block. Is it correct? No. AI mathematics does not rely on brute force.
Our evidence on how AI proofs are generated is limited, because most of this happens behind closed doors in the labs, but I think what evidence we do have comes down decisively in the “AI models produce proofs in a human-like way and then verify with Lean later” camp:
In OpenAI’s August proofs
drop
, they describe the proofs being found, then “prepared into manuscripts” with human assistance, and only after that being formalized in Lean. If Lean was used as part of the proof-discovery process, the formalization would have happened first.
OpenAI’s October proofs
drop
explicitly claims that the ETH disproof was discovered in “natural language” on October 16 and then formalized on October 17, and that their proof of the local smoothing conjecture was likewise formalized the day after it was discovered.
Mathematician Kevin Buzzard
says
he was told by OpenAI that their May disproof of the Unit Distance conjecture was not formalized in Lean (and that the formalization was done by a separate group a week later).
In the same
post
, Kevin Buzzard relays the experience of his colleague Akhil Mathew who generated an important counterexample with Sol and had to then go to Fable to produce the Lean formalization.
Anthropic’s lower-bound work on the Riemann Hypothesis (before the actual proof) was supposedly
produced informally
, and then formalized in Lean after Claude wrote the result up in human language.
For that same result, Anthropic
released an actual subagent transcript
that you can read
here
: it does not contain “Lean” or “formalization” or any Lean code, but it does contain a ton of natural-language reasoning.
There are some people trying the brute force approach. DeepMind’s
AlphaProof
attempts a formalized approach with some success, and Harmonic’s
Aristotle
kind of does both formal search and natural-language work at the same time. This is definitely a natural idea to have. But it doesn’t appear to be the dominant idea in AI-driven mathematics, and definitely isn’t behind the results that are making headlines.
There’s also a sense in which AI natural-language proofs use a kind of brute force, simply by trying a lot of different kinds of human-like reasoning on the problem. So far it seems like AI proofs have not yet generated any brand new mathematical ideas, which lends support to this view. If LLMs are simply combining existing mathematical ideas into a proof, is it fair to describe it as a brute force approach? I suppose so
3
, but not a way that would helpfully explain away why LLMs can suddenly do mathematics. It’s pretty clear that LLMs combine existing mathematical ideas like human mathematicians do, not like brute-force solvers do.
Given all that, why do people like the brute force explanation so much? This is straying into
diagnosis
, but it seems to me that it helps people preserve their existing belief that it is impossible in principle for AI to have any kind of creative insight. If your notion of an LLM is that it memorizes and regurgitates fragments of human text
4
, the idea that Claude
5
can prove the Riemann Hypothesis is the kind of revelation that could shatter your entire worldview, unless you’re able to explain it away. Claude didn’t
really
have an idea for a proof — it stole the ideas of other mathematicians
6
, or the proof itself is nonsense
7
, or, as a last resort, it simply stamped out millions of candidate proofs and happened to get lucky by finding one that passed the Lean check.
Here's a preview of a related post that shares tags with this one.
Elegance and intelligence are anticorrelated
Elegance and intelligence can have a surprisingly negative correlation. Intelligent people sometimes produce inelegant solutions because they’re capable of rapidly brute-forcing problems. If I had to remember a hundred names, I would spend time coming up with clever mnemonics. John von Neumann would probably just remember them.
There’s a famous von Neumann story where he was asked how far a fly must travel if it kept flying between two cyclists who were approaching each other at some fixed speed. The trick to the puzzle was to notice that the cyclists would take an hour to meet, so the fly must be travelling for an hour: given the fly’s speed, it’s then easy to calculate the total distance. When von Neumann solved the puzzle instantly, the questioner assumed he’d heard the trick before, but in fact he had just summed the infinite series. If you can do that instantly in your head, why bother with the clever trick?
Continue reading...
