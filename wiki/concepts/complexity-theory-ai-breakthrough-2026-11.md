---
title: "Complexity-Theory AI Breakthrough Wave (November 2026)"
created: 2026-11-26
updated: 2026-12-01
type: concept
tags:
  - mathematics
  - complexity-theory
  - openai
  - anthropic
  - cryptography
  - post-quantum-crypto
  - ai-research-automation
  - ai-safety
  - lab-rumors
  - integer-factorization
confidence: medium
sources:
  - raw/articles/2026-11-25_scottaaronson_holy-shit-magnitude-of-what-is-happening.md
  - raw/articles/2026-11-26_google_cogentic-research-papers.md
  - raw/newsletters/2026-11-30-cybersecurity-monday-the-covid-moment-is-here.md
  - "https://news.ycombinator.com/item?id=50646108"
  - "https://news.ycombinator.com/item?id=50643065"
  - "https://news.ycombinator.com/item?id=50648050"
  - "https://github.com/lsernau/grh-lean"
related:
  - concepts/openai/formal-math-publication-2026
  - concepts/openai-math-preprint-race
  - concepts/ai-mathematics-theorem-proving
  - concepts/google-cogentic-proof-discovery
  - concepts/academic-reception-of-ai-math
---

# Complexity-Theory AI Breakthrough Wave (November 2026)

In the last week of November 2026 a run of AI-generated results landed on problems that had been open
for fifty years, and Scott Aaronson's 2026-11-25 post "HOLY SHIT HOLY SHIT HOLY SHIT HOLY SHIT" (HN
1627 pts / 1437 comments — the largest AI thread of the month) is the document that frames the moment.
Unlike the October bulk-publication story ([[concepts/openai/formal-math-publication-2026]]), the
distinguishing feature here is **lower bounds**: results of a shape most complexity theorists did not
believe an AI would produce.

## The results, as claimed

| Result | Claimant | Why the shock is the *shape*, not the value |
|---|---|---|
| omega = 9/4 exactly (matrix multiplication exponent) | OpenAI | The value being a rational number is surprising; **a matching lower bound (omega > 2)** is the part Aaronson "never expected ... to be much easier than P != NP." Strassen's omega < 3 stood since the late 1960s. |
| VP != VNP | OpenAI and Anthropic (separately) | Algebraic circuit lower bound; OpenAI claims it solved the separation *before* Anthropic ([[concepts/openai-math-preprint-race]]) |
| Linear gates for the Fourier Transform = N (log N)^(1/2 + o(1)) | OpenAI | Beats O(N log N) standing since the 1960s **and** OpenAI's own October bound, again with a matching lower bound |
| Riemann Hypothesis (Lean) | Alpöge + Anthropic; shortened re-verification by lsernau | Shorter-version re-proof hit 472 pts (HN 50648050) |
| QIP(2) = PSPACE | Yupan Liu (arXiv preprint, AI-assisted) | Would have been a top-complexity-result-of-the-year in 2025; the AI use was treated as secondary |

Aaronson's own framing of the regime change: "All these questions from the ancient days are now just
getting ... straight-up answered, rather than slowly illuminated with a drip-drip-drip of clues." He
also notes being vindicated on a decade-old disagreement — colleagues "express extreme confidence that
omega = 2" while he "saw that there was no strong argument for omega = 2 either."

## The cryptography rumor, and how the thread handled it

The passage that drove coverage: "some of those algorithms will break currently deployed cryptosystems
... yes, I'm virtually certain, from multiple reliable sources, that the AI labs are now sitting on one
or more bombshells in that area." Aaronson immediately limited it — no details, refuses to specify the
nature, worries "exact statements of what was done may have been mangled in a game of Telephone," and
explicitly declines to feed the ECDSA-Bitcoin-wallet reading.

A Reddit-sourced rumor that a lab had "cracked Factoring in P" independently reached 492 pts
(HN 50643065). Aaronson's own blog comment, quoted as the rumor's primary source: "I've now heard many,
many rumors that one or both labs are sitting on Factoring in P. I don't know how much to credit this."

The thread's objections are the durable part of the record:

- **Classification argument** — stackghost: a cryptographically relevant breakthrough would be
  forcibly classified, "the same way the NSA had IBM keep differential cryptanalysis under wraps in the
  70s," which makes the leak-to-a-random-blogger version implausible.
- **Scope argument** — xoa: "Cryptography" cannot "break" in the flat sense; one-time pads are outside
  the question and symmetric ciphers are subject to little beyond Grover. "All present commonly used PKI
  breaking would be a tremendous PITA with a lot of dangerous, downstream consequences" — real, but a
  bounded engineering problem.
- **Proof-vs-attack argument** — maxrecursion: "Solving proofs is completely different from having
  actually broken crypto in real life," plus a direct prior-art warning that past quantum-crypto
  scares were "complete over-hyped BS."
- **Constructivity argument** — sedictious: even a constructive P=NP could be computationally
  infeasible to use; lowered lower bounds "guide the future of cryptography without necessarily meaning
  that we will be able to factor primes efficiently."
- **Credibility discount** — negura: Aaronson "has been spreading FUD about cryptography breaking for a
  long time," and it has already redirected taxpayer research money.
- **Tone** — SoftTalker reduced the whole post to one line: "'I do not wish to be responsible for
  spreading unverified rumors.' Titles blog post 'HOLY SHIT HOLY SHIT HOLY SHIT HOLY SHIT'."

Against the skeptics there is one concrete data point: Anthropic factored RSA-896 in September using
**existing** methods and publicly stressed it found no faster algorithm
(https://saweis.net/posts/rsa-896.html). That establishes interest and compute commitment, not a
breakthrough. See [[concepts/google-cogentic-proof-discovery]] for the vlovich123 cost accounting that
shows why a subexponential guarantee is nowhere near a practical factoring attack, and
[[concepts/cryptographic-capability-concealment]] for the symmetric case where labs can *hide* a
capability rather than publish it.

## Verification status as of 2026-11-26

- No independent verification of the November OpenAI preprints (same gap flagged for the
  omega = 9/4 and VP != VNP drops in [[concepts/openai-math-preprint-race]], on a channel whose
  October cohort lost 3 papers and required 14 repairs within 24 hours).
- The GRH proof is the best-supported: within a week of Alpöge's announcement there were three
  expositions of the proof's structure, two posted to GitHub, and a substantially shorter Lean
  re-verification (Ernest Davis: "The proofs don't seem to be beyond human ken, validated by Lean but
  utterly mysterious, as some of the early reactions breathlessly claimed").
- The Google Cogentic batch is reported human-reviewed but has no Lean formalization.

## Why this page exists separately from the benchmark story

Two claims that look identical in headlines carry different epistemic weight, and the last six weeks
make the distinction operational rather than philosophical:

1. **Machine-checkable claims** (Lean-verified GRH) accumulate independent reconstruction quickly.
2. **Narrative claims** (a lab "sitting on" a crypto break) accumulate nothing, cannot be checked, and
   propagate through screenshot-mediated channels (Reddit -> X -> blog comment -> blog post).

Aaronson's own post is a hybrid: (1) for the published results, (2) for the rumor. Reporting that
treats them as one story overstates the second. The honest position on 2026-11-26: the complexity
results are a genuine, verifiable inflection in automated mathematics; the cryptographic emergency is
an unfalsifiable rumor with a credentialed amplifier.

## Open questions

- Does the "Euclidean geometry in the asymptotic spectrum of tensors" framework unify omega = 9/4,
  superpolynomial permanent circuit lower bounds, and the Erdos-Rado sunflower conjecture — i.e. is
  there one new tool rather than many results (Philip, on the Aaronson thread)?
- Is the readability improvement ("becoming actually readable, as opposed to the messy AI slop of the
  previous waves") real, or selection on introductions? Aaronson has read intros only; Aaron Rotenberg
  still calls the OpenAI papers "proofslop."
- Would a deployed cryptosystem-breaking algorithm be released, classified, or quietly held? The
  classification argument says classified; the Hugging Face / public-repo publication culture of these
  labs says otherwise.
- Aaronson's closing hope — that this is "merely" a singularity "for our little corner of the world
  that involves hard math problems" — is the load-bearing assumption, and nothing in the thread tests
  it.

## The crypto-break rumour gets a mainstream vehicle (Nov 27, 2026)

The Times published mathematicians' fear that AI is close to making public-key cryptography useless —
not via quantum computing but via AI-driven progress on the underlying number-theory problems. The
quotable line (article paywalled; recovered from HN item 50665488, 119 pts / 162 comments):

> "In my estimation of raw mathematical difficulty, breaking public-key-cryptography is not harder than
> solving Riemann," — Peter Scholze.

The thread is almost entirely about **whether such an estimate is meaningful**, which is the same
epistemic problem this page documents for the labs' unverified crypto-break rumour: "How does one
estimate the relative difficulty of two things nobody knows how to do? [...] They don't estimate
anything, they troll. It's the old FUD game" (bigbadfeline) versus "professional mathematicians end up
developing an intuition about the machinery of math in the same way a good mechanic develops a sense of
whether a car problem is easy or hard to fix" (xelxebar). Two substantive replies: the asymmetry between
the two problems is itself informative — one involves proving something numerically validated out to the
trillions, the other demonstrating something widely believed false **for ECC, not RSA** (octoberfranklin);
and since RSA and ECC both rest on number-theoretic hardness, hedging means **combining structurally
different schemes (e.g. ECC + ML-KEM)** and accepting the latency cost (steinwinde).

Same-day, unrelated feed to the anxiety: an IACR preprint, "A Deterministic Subexponential-Time Algorithm
for the Discrete Logarithm Problem" (eprint 2026/3020, HN 50665968, 212 pts) — no AI involvement claimed.

Assessment: an expert opinion quoted by a mainstream outlet, with no attack, no preprint, and no method.
Record it as the public-facing half of the rumour, and treat the **ECC + ML-KEM defence recommendation**
as the durable, actionable content. Raw:
`raw/articles/2026-11-28_thetimes_ai-breaks-public-key-crypto-fear.md`.

## The "COVID Moment" disclosure scenario (SemiAnalysis, Nov 30, 2026)

SemiAnalysis ("Cybersecurity Monday: The COVID Moment Is Here") reframes the rumor from *rumor* to a
*dated-disclosure scenario*, and this is the article's distinct contribution over the verification-focused
sections above. Its thesis: the labs are sleepwalking into a frantic, AI-driven cryptographic migration,
and Anthropic — now a public company — is preparing its first material disclosure.

**The disclosure clock.** Anthropic is public; under **Nasdaq Rule 5250(b)(1)** it must promptly disclose
material information, and California's **Transparency in Frontier AI Act** requires reporting any "critical
safety incident" to the Office of Emergency Services. SemiAnalysis argues the first enterprise budget cycle
since Anthropic's **Mythos** and **Glasswing** announcements is now due, and that Anthropic is preparing
exactly such a disclosure about breaking **2048-bit RSA, ML-KEM, and ML-DSA**. (Note the asymmetry the
crypto page already flagged: OpenAI's recent math results contain *nothing* on cryptography.)

**CIRG — "the WHO of cryptography."** On **Nov 17, 2026** the **Lattice Frontier Workshop** at MIT held a
session titled "Understanding the Anthropic results"; on **Nov 29** organizers renamed it on the site to
plainly "Discussion," and attendees announced the **Cryptography Incident Review Group (CIRG)** (cirg.org),
which states it is preparing a forthcoming statement. Every CIRG member attended the Nov 17 workshop. NIST's
two lattice-based PQC standards (ML-KEM key-encapsulation, ML-DSA signatures) rest on the same hardness the
workshop targeted.

**What RSA actually secures (the blast radius).** TLS certificates (Microsoft/Amazon/Apple/Chase/IRS, ~40%
of new Cloudflare-tracked certs), code signing, OpenID Connect "Sign in with Google" tokens, DNSSEC, Gmail
DKIM, payment-card and passport chips. Anthropic already has a concrete prior: in July it reported Claude
helped find a weakness in the **HAWK** candidate signature scheme.

**The market.** "The labs are creating the disease, and selling the vaccine" — AI labs monetizing cyber
defense to **$50B+ in 2027**, with multiple 8- and 9-figure deals with the Fortune 500 / Global 2000
(SemiAnalysis Tokenomics Model; OpenAI **Daybreak**, Anthropic **Glasswing**). SemiAnalysis expects cyber to
power the next, purely incremental, leg of frontier-lab ARR growth.

**Recent outages as the canary.** FAA ground stop (router upgrade), NSA outage during an upgrade, breaches
of 1Password / PingCAP / Lightning AI, and a **Fireworks breach that cascaded into Cursor, Notion and Uber**;
eMudhra bogus intermediate TLS keys; Dragos finding providers not honoring ZDR (OpenRouter delisted 125 ZDR
endpoints); new CVEs (PHP2Shell, Ruby2Shell, PwnEscape). Meanwhile Steve Weis factored **RSA-896** with
Claude on a low-priority ~2k-H100 job. The thesis: if RSA falls, the AI-driven patching rush will produce
*more* FAA/NSA-style outages, because models write changes faster than humans can review them.

Status: still a *scenario*, not a confirmed disclosure — no preprint or method yet. Recorded here because
the CIRG formation and the public-company disclosure clock are verifiable, dated facts independent of the
unverified break itself. Raw:
`raw/newsletters/2026-11-30-cybersecurity-monday-the-covid-moment-is-here.md`.

## Related

- [[concepts/openai/formal-math-publication-2026]] — the October industrial-scale Lean program
- [[concepts/openai-math-preprint-race]] — the lab-vs-lab priority dispute and its verification gap
- [[concepts/ai-mathematics-theorem-proving]] — the Lean / autoformalization arc, incl. Alpöge GRH
- [[concepts/google-cogentic-proof-discovery]] — the multi-agent harness and the factoring reality check
- [[concepts/academic-reception-of-ai-math]] — mathematician backlash and the AHM statement
