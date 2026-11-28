---
title: "AI on the brink of making online security useless (Times / mathematicians)"
source: "https://www.thetimes.com/uk/technology-uk/article/ai-making-online-security-useless-smr73d3n8"
hn: "https://news.ycombinator.com/item?id=50665488"
collected: 2026-11-28
type: hn-discussion
sha256: eb4c65beef67ca4be9887d62bad2d5b51516b6196bf2b4341e62c9f9e03a4418
---

# AI on the brink of making online security useless (Times / mathematicians)

Source (paywalled, not fetched): https://www.thetimes.com/uk/technology-uk/article/ai-making-online-security-useless-smr73d3n8
HN: https://news.ycombinator.com/item?id=50665488 (119 points, 162 comments, Nov 27 2026)

## What the piece argues (reconstructed from the HN comment tree; article body paywalled)

The Times reports mathematicians' fear that AI systems are close to making practical public-key
cryptography obsolete — not via a quantum computer, but via AI-driven progress on the underlying
number-theory problems. The single quotable line circulating from the piece:

> "In my estimation of raw mathematical difficulty, breaking public-key cryptography is not harder
> than solving Riemann," — Peter Scholze.

The claim is an *estimate of difficulty by an expert*, not a demonstrated attack, and the thread
turns almost entirely on whether such an estimate is meaningful at all.

## HN discussion highlights (item 50665488, 119pts)

[conradqh] "In my estimation of raw mathematical difficulty, breaking public-key-cryptography is not harder than solving Riemann," Scholze said.

[nobodybusiness] I don't know how to build a spaceship. I don't know how to build a chair. I suspect one is harder than the other. Happy?

[xelxebar] Because we always have more than zero understanding, even if it's incomplete. Which is harder? Traveling to Alpha Centauri or to Andromeda? Nobody knows exactly how to do either. Of course, the interesting cases are ones that are harder to estimate, and in practice, professional mathematicians end up developing an intuition about the machinery of math in the same way that a good mechanic develops a sense of whether a car problem will be easy or hard to fix.

[bigbadfeline] > How does one estimate the relative difficulty of two things nobody knows how to do? They don't estimate anything, they troll. It's the old FUD game to waste your time [...] New and secure encryption methods will always be available [...] talk is cheap, let those "estimators" break RSA 4096, then we'll find another algorithm.

[latexr] Technically we do know how to break encryption, it's just so insanely hard and computationally expensive that by the time you're finished it no longer matters.

[octoberfranklin] One of those involves proving something everybody believed to be true, something that was numerically validated out to the trillions. The other involves demonstrating something (for ECC, not RSA) widely believed to be false. I'm not worried. But I don't use RSA.

[steinwinde] From what I can tell, if RSA is broken, the likelihood ECC is broken soon is high, because both are based on number theoretic problems. If we want to hedge against such, should we not combine very different encryption strategies (e.g. ECC and ML-KEM) and accept that this slows down communication significantly?

[pseudohadamard] It's AI, everyone is free to speculate in whichever way they please. No claim too far-fetched, no hypothesis too outrageous.

## Related context

This story is the public-facing echo of the November 2026 AI-math wave already in the wiki
(`concepts/complexity-theory-ai-breakthrough-2026-11`): omega = 9/4, VP != VNP, and — directly
relevant here — the **unverifiable rumour that frontier labs are sitting on a cryptography break**,
which this Times piece is the first mainstream articulation of. Same week, an unrelated IACR preprint
("A Deterministic Subexponential-Time Algorithm for the Discrete Logarithm Problem",
eprint 2026/3020, HN 50665968, 212pts) fed the same anxiety; no AI involvement was claimed for it.
