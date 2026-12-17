---
title: "OpenAI Math Preprint Race (November 2026)"
created: 2026-11-25
updated: 2026-12-17
type: concept
tags:
  - openai
  - mathematics
  - ai-research
  - reasoning
  - ai-safety
  - formal-verification
  - autoformalization
  - lab-marketing
  - ai-reputation
  - priority-dispute
confidence: medium
sources:
  - raw/articles/2026-11-25_openai_openai-math-matrix-multiplication-exponent.md
  - raw/articles/2026-11-25_openai_openai-math-vp-vnp-preprint.md
  - "https://news.ycombinator.com/item?id=50637220"
  - "https://news.ycombinator.com/item?id=50632756"
related:
  - concepts/openai/formal-math-publication-2026
  - concepts/ai-mathematics-theorem-proving
  - concepts/academic-reception-of-ai-math
  - entities/openai-astra
---

# OpenAI Math Preprint Race (November 2026)

In late November 2026 OpenAI's `openai/math` GitHub preprint channel produced two results in
two days that were received as the strongest single-lab TCS/math week of the year — and, in
parallel, the sharpest escalation of the lab-vs-lab **priority race** that began with the
October 2026 publication program (see
[[concepts/openai/formal-math-publication-2026]]).

## The two results

| Preprint | Posted | Claim | HN |
|---|---|---|---|
| "The matrix multiplication exponent is nine fourths" | Nov 24, 2026 | omega = 9/4 = 2.25 exactly (both upper and lower bound), plus ~8 further results in the same drop | 705 pts / 388 comments |
| "VP and VNP are different" | Nov 23, 2026 | VP != VNP separation; OpenAI states it solved it **before** Anthropic | 94 pts / 92 comments |

The matrix-multiplication item is the one that drew frontier attention: commenters noted the
post is "8 other results" beyond the headline, and that the significance is the **exactness**
of the bound rather than the upper bound alone.

## The notation fight was the top thread, not the math

A large share of the 388-comment thread argued about the HN title rather than the proof:

- orlp: "Title is incorrect (it says O(n^2.25) …), we already knew that, and that's not what
  this result describes. It should be Θ(n^2.25), or the original title."
- krackers: "Annoyingly the Wikipedia page doesn't even mention the previous improved upper
  bound from their October results."
- tczMUFlmoNk: "…'Being Θ(n^2.25)' is a property of a function, not an algorithm, and not a
  problem"; hansvm replied that the shorthand is standard once the implicit optimal-algorithm
  function is made explicit; henrymerrilees added that "the pesky epsilon in the upper bound
  means it isn't big-theta either".
- vlovich123 questioned soundness for rectangular sizes, where the lower bound is below 2.25
  while 2.25 remains an upper bound.

Read as signal: a general-audience headline about a complexity-theory constant generated a
thread in which the most-upvoted content was professional mathematicians correcting the
statement of the result. This is the same reception pattern the "verification DoS" critique
predicted ([[concepts/academic-reception-of-ai-math]]).

## The priority dispute and its verification gap

The VP != VNP post's framing — "we solved it before Anthropic" — turned the release itself into
a race dispute. Commenters focused on the mechanism rather than the theorem:

- uptrails: OpenAI and Anthropic are "doing the same thing: spending tens of millions to
  destroy a small but prestigious academic community in order to generate PR that's
  disproportionate to the actual value of the generated proofs", the only difference being
  that OpenAI tweets about it less; separately, "It is vitally important for us to know which
  of the two companies with nearly-identical AI models spent more tokens than the other on
  every open problem in math."
- The anti-sleeper-proof mechanism being discussed is **commitment before disclosure**: publish
  or timestamp hashes of results in advance. layer8 noted labs "don't even need to publish the
  hashes in advance … if they timestamp them using a trusted TSA"; urban referenced reversible
  hashing tooling in `smhasher` as a toy analogue.
- case540 pushed the plain open-science position: "How does anyone think OpenAI not releasing
  results is a good thing. Release results."
- theseamusjames (outside math): "Maybe the most surprising thing … has been how much ego there
  is in these discoveries … it definitely feels like it's the prestige that's really motivating
  people."

No independent verification of either November preprint had appeared at the time of writing,
and both landed on a channel whose October cohort saw 3 withdrawals plus 14 repairs inside 24
hours. `confidence: medium` accordingly.

## Open questions

- Does the 9/4 result survive peer review / Lean formalization, and does it imply anything for
  rectangular-matrix exponents?
- Will either lab adopt advance cryptographic commitment (TSA-stamped hashes) as the norm for
  AI-generated priority claims, making the race auditable instead of narrated?

## Aaronson's "beginning of a singularity" framing (2026-11-25)

The week after the omega = 9/4 and VP != VNP drops, Scott Aaronson published "HOLY SHIT HOLY SHIT HOLY
SHIT HOLY SHIT" (HN 1627 pts / 1437 comments, the month's largest AI thread), adding a third OpenAI
result to the race — linear gates for the Fourier Transform at N (log N)^(1/2+o(1)) with a **matching
lower bound** — and placing the whole sequence inside a single frame: "Right now - this past week - is
very much like I would've always imagined the beginning of an AI singularity to look and feel like."

Two facts from that post belong in the race ledger. First, the lower-bound shape is what Aaronson
called unexpected: "the even bigger shock is that the AI was able to prove any lower bound of the form
omega > 2. I never expected this challenge to be all that much easier than P != NP." Second, the
verification gap this page documents is still open — no independent verification of the November
preprints had appeared as of 2026-11-26, while the GRH proof already had three independent expositions
and a shorter Lean re-verification (lsernau, HN 472 pts).

See [[concepts/complexity-theory-ai-breakthrough-2026-11]] for the rumor-vs-artifact split and
raw/articles/2026-11-25_scottaaronson_holy-shit-magnitude-of-what-is-happening.md.

## Unprompted discovery: the Dot's constant-weight code (2026-12-04)

Two days before this page's exotic-four-spheres preprint, an ordinary OpenAI **Dot** user posted that their always-on agent had **without being asked** improved the best-known constant-weight code A(32,12,15) from 630 to 633, sending them a verified hex patch at 4:00pm on Dec 4 (HN 643 pts / 309 comments). The mathematical content is a footnote next to the preprints above; what makes the event belong in this ledger is the *source* — a consumer ambient agent running ~30s of CPU on its hosted runtime, choosing the problem, seeding it from a Dec 2 arXiv-style email, and reporting the result to a human who had never assigned it. See [[concepts/openai-dot-autonomous-discovery]] for the full write-up. Sources: HN 50768834; https://echo.ls/dots-cwc/.

## December 11-12 batch: abc conjecture and Schanuel's conjecture (2026-12-13)

On 11 December OpenAI's `openai/math` repository added two further preprints, which hit HN together on 12 December:

- **"The abc conjecture"** — https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf (HN 50867875, **571p/527c**)
- **"Schanuel's conjecture"** — https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/paper.pdf (HN 50869920, **120p/77c**)

Both are hosted as PDFs under a dated preprint directory in the same repository pattern used earlier in the race, so the **verification gap documented above applies unchanged**: no peer review, no Lean artifact referenced in the HN thread, no independent formalisation announced.

Context that sharpens the skeptical reading: the same window saw a competing *human* mathematics item on the front page — Drew Person's expository article on the **extended Riemann hypothesis** (math.mit.edu/~drew/erh/, HN 50870672, 385p/216c). Community reaction to the OpenAI dumps continued the established pattern of treating the announcements as **priority claims pending verification** rather than results; the earlier Alpoge abc-conjecture claim (Dec 8 follow-up on [[events/2026-11-20-alpoge-riemann-hypothesis-claude]]) remains unverified and now sits alongside OpenAI's own abc preprint, which the thread did not reconcile.

Note the volume asymmetry as a data point on this ledger: the abc preprint outpolled the ERH explainer, which is itself evidence about how OpenAI-branded math titles travel relative to ordinary mathematics.


## Beal's conjecture preprint (2026-12-17)

On **2026-12-14** the `openai/math` repository gained a fourth preprint, **"Beal's conjecture and primes of order three"** (`preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/paper.pdf`; HN 50905945, 91p/9c — the weakest uptake of the four dumps so far). Secondary coverage: John Cook, *"Major Generalization of Fermat's Theorem"* (johndcook.com, 2026-12-15).

The claimed result, per Theorem 1.1 of the paper: if `x^i + y^j = z^k` with `i, j, k >= 3`, then `x, y, z` share a common prime factor. **Fermat's Last Theorem is the special case `i = j = k`**, which is why Cook frames it as a "major generalization of Fermat's theorem." Beal's conjecture had previously been verified only computationally over bounded ranges, so unlike the abc and Schanuel dumps this one names a conjecture with an established public history rather than a formulation OpenAI introduced.

Everything documented above about this race applies unchanged: **no peer review, no Lean artifact referenced in the HN thread, no independent formalisation announced**, and the community continues to treat the announcement as a priority claim pending verification.

Two data points worth recording for the ledger:

1. **Volume asymmetry.** 91 points against 571 for the abc preprint and 385 for Drew Person's human-written ERH explainer. A result with a well-known name and a clean FLT connection did *not* travel better than the exotic-sounding ones — the traffic appears driven by the OpenAI brand and the novelty of the repository pattern, not by the mathematical salience of the target.
2. **The comparison set moved against the claim.** The same week saw `math.mit.edu/~drew/alpoge-anon-claude/further/` (HN 50924467, 170p) publishing **further theorems beyond the 41 "dropped" by Alpöge–Anon–Claude** — i.e. independent mathematicians extending, rather than merely checking, the earlier Claude-assisted batch. Verification pressure on this race is now coming from people doing follow-on mathematics, not only from people asking for Lean artifacts.

Source: `raw/articles/2026-12-17_johndcook.com_beal-conjecture-proved.md`; HN 50905945.

## Related

- [[concepts/openai/formal-math-publication-2026]] — the October 722-paper program this race grew out of
- [[concepts/ai-mathematics-theorem-proving]] — capability survey across geometry/complexity/group theory
- [[concepts/academic-reception-of-ai-math]] — AHM objection + Karagila "verification DoS"
- [[entities/openai-astra]] — the model family doing the proving
