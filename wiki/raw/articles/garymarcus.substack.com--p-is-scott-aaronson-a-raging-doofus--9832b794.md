---
title: "Is Scott Aaronson a “raging doofus”?"
url: "https://garymarcus.substack.com/p/is-scott-aaronson-a-raging-doofus"
fetched_at: 2026-12-30T10:00:31.037646+00:00
source: "garymarcus.substack.com"
tags: [blog, raw]
---

# Is Scott Aaronson a “raging doofus”?

Source: https://garymarcus.substack.com/p/is-scott-aaronson-a-raging-doofus

For those who don’t know him, Scott Aaronson is a significant figure in quantum computation who is so in love with generative AI that he recently wrote an over the top piece called “
HOLY SHIT HOLY SHIT HOLY SHIT HOLY SHIT
” exclaiming the discovery of “a whole new continent of mathematical truth, one that we’d previously only glimpsed through fog.” He also may have contributed to the slide of Bitcoin, but more about that in a moment.
Certainly, what’s happened in math recently is impressive: an enormous bunch of conjectures have been confirmed. But to me “whole new continent” implies new ways of thinking (like Newton and calculus, or the invention of set theory), and we haven’t actually seen that, so far.
To the contrary, Terence Tao, initially enthusiastic about the use of AI in mathematics, has likened the dumping of new theorems at scale “without curation” as “
toxic waste
”. I believe that Tao is weighing in factors like elegance and explanatory value, and that some of the new proofs fall short on those dimensions.
§
I landed squarely in the middle of Aaronson’s intellectual fury a few weeks back, when I endorsed part— but explicitly not all—of Jennifer Nielsen’s questioning of the Claude-assisted proof of the Riemann Hypothesis in the immediate aftermath of its publication. (As I understand it Nielsen is a physics graduate student on leave.) While I didn’t particularly buy her claim that the proof was wrong, hordes went after her in what seemed like sexist and deeply personal ways. I spoke up in her partial defense. In particular, I felt that at least two of her claims were worth evaluating:
• A general claim that the proof contained some garbage; this seems to me now to have been confirmed.
• A specific claim that the proof contained a tautology that could have contaminated the verification. As far I understand it, this claim has now been refuted, and I posted an update noting that, on November 24.
The mere fact that I raised any of this seems to have flipped out Aaronson - who worked for OpenAI for a year or so and presumably owns stock therein and who clearly worships the new AI – to an extreme.
In his blog he attacked both me and Nielsen. (My title, used in jest, borrows from his second line.)
If you read that on its own, without reading what I wrote, it would sound like I implied that the Riemann proof was false. I never said that. In fact, I repeatedly tried to clarify that my intent was otherwise, that my primary focus was on the quality of the proof rather than whether it was true, with a series of tweets like these:
As for the charge of “signal-boosting”, I often signal boost lesser-known people on X, such
as Chomba Bupé
, and am proud to do so. In my view, that’s the whole point of the “town square” mentality that X is supposed to have. If somebody says something smart (as Bupé often does) or interesting or funny I may retweet it. Hell, I
have even boosted Elon
on the rare occasion that I agreed with him.
I thought it was legitimate for Nielsen to wonder whether things like tautologies were messing up the validity of Lean code that Claude, guided by Levent Alpöge had generated, and I won’t apologize for it, And although I think she was wrong about that, it was worth checking, And the larger point I took from her was that the proof wasn’t elegant. In hindsight, she certainly seems to be right about that.
On the tautology part, I went so far as to suggest a specific experimental path to refuting it.
If people genuinely want to defeat , there is simple solution: address the question below. 

so, c’mon, download the Lean, comment out the item(s) she objects to as potentially tautological, and reverify the proof.

call me AFTER you have done that.

otherwise…
Jenny Lorraine Nielsen ⭐🐯
@QualiaQuanta
@GaryMarcus @davidmanheim https://t.co/JVLYfbYGu7 Yes but under the junk that invalidates his argument to begin with, the "proof side" is populated by the "we are trying to prove  this side" which creates a tautology
11:07 PM · Nov 24, 2026
·
140K Views
5 Replies
·
9 Reposts
·
164 Likes
That very path was in fact taken (independently, by others who had the same thought), and I
shared
their results, refuting Nielsen’s argument that the tautology short-circuited the verification of the proof, just few hours later.
update: at last a good argument against ’s main claim (which I did not endorse but specifically asked people to test).

however, it actually to a modest degree supports her secondary claim that there is unnecessary crud in the Lean (which was also corroborated by
https://t.co/7uDscZl5CL

I was quite tired of all of the tweets in my timeline about the "anyGeometry" line in the RH proof. So I excised it and tested it every which way. It cannot have any bearing on the validity of the proof.
1:40 AM · Nov 25, 2026
·
31.7K Views
2 Replies
·
4 Reposts
·
42 Likes
That seems to me to be what a responsible scientist does: consider objections, and update based on the data. (To his credit, Aaronson sorta kinda added an update to his raging doofus remarks after some back and forth over email.)
§
None of this, would, however, make for a funny story, except for one thing.
And that’s the video below, in which a well known authority slags the recent AI-assisted proofs, saying during a podcast recorded in mid-December, “When you look at the proofs the AI models are producing, like right now, they are terribly written. Okay. They are needlessly convoluted.”
Damned right! That’s what I was trying to say? Who said that?
It’s none other than … Scott Aaronson.
Ryan Peterman
@ryanlpeterman
Great news: your AI-written proof is garbage

Scott Aaronson (Top Quantum Researcher): "When you look at the proofs that AI models are producing, like right now, they are terribly written. Okay. They are needlessly convoluted.

They spend pages and pages on trivialities, and then…
Ryan Peterman
@ryanlpeterman
The singularity has already begun for math:

Scott Aaronson is one of the world's leading quantum computing researchers and spent two years at OpenAI working on AI safety. 

We talked about why he thinks the singularity has already begun for math, who gets credit when AI writes
6:01 PM · Dec 24, 2026
·
67.4K Views
43 Replies
·
32 Reposts
·
242 Likes
§
I wish I could say this is the only time that Aaronson embarrassed himself with premature statements in the last few weeks, but it’s not. He also contributed to the fall of Bitcoin by panicking everyone, implying that the most common form of encryption had been broken. (As of today, I don’t think it has been.)
As YouTuber/software engineer Mo Bitar reports
For four days over Thanksgiving, the smartest people in tech were convinced the world was ending. An AI had broken the math that protects your bank account. The cryptographers went silent. The betting apps went to war. One professor could barely type.
In the video, which you can see
here
, Bitar absolutely shreds Aaronson, ridiculing him as “the “Holy shit!” Professor” at the center of a false panic.
(There has been lots of AI-associated cyberhacking of course, but RSA-2048 encryption hasn’t yet been broken, and isn’t yet the issue; Aaronson’s panic over the math behind encryption was premature.)
§
The moral of this story is that even if you are smart—and Aaronson is, despite occasionally acting like a goofball—you can still fall in love with an idea or a technology and lose all objectivity.
Share
