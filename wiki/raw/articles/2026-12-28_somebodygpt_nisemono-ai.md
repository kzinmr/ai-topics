# SomebodyGPT — "Let a stranger be your AI" (nisemono AI)

Source: https://somebodygpt.com/
Captured: 2026-12-29 (direct urllib; JS-gated app, marketing copy server-rendered).
HN: https://news.ycombinator.com/item?id=51086663 (392 pts / 177 comments)

## Verbatim site copy

> Somebody – Let a stranger be your AI
>
> Our most human AI yet: slower, moodier and wrong more often. It's a fake AI, or a **nisemono AI** as
> it would be called in Japanese. Ask anything, the way you'd ask ChatGPT. Then take a shift and be the
> upgrade yourself.
>
> **How does it work?** Whoever is on shift gets your question and has 60 seconds to answer it, in text
> or a drawing. Asking costs credits and answering earns them. You start with 25.
>
> **Is it free?** Yes. No sign-up and no email. You get a random name, and a code to move to another
> device.
>
> **What can I ask?** Anything you'd ask any other AI. No names, contact details or meeting up, and
> nothing hateful or sexual.

The site itself is a JS shell ("This app needs JavaScript"), so the above is the full server-rendered
content; the answer archive and shift interface are client-side.

## What it is a critique of

The mechanic is the argument. Human answers are **slower, moodier, and wrong more often** — the deliberate
inverse of the reliability/latency profile that model vendors optimize. It inverts the
human-in-the-loop pattern: instead of a model drafting and a human approving, a stranger *is* the model,
and the "upgrade" is contributed by rotating shifts of users on a credit economy. The Japanese loanword
*nisemono* (counterfeit/fake goods) frames it as a fake-AI rather than a human-AI collaboration.

## HN discussion highlights (item 51086663, 392 pts)

- [mrmarket] "a vibecoded app about centering human fallibility and authenticity. will the irony never
  cease"
- [scrollaway] "'People aren't allowed to make statements via code unless they write the code
  themselves' is what this attitude sums up to. Think about that."
- [JohnLocke4] "Code is designated as speech... the medium for you generating it isn't the crux. The
  idea in your mind is"
- [weinzierl] "At last year's 39C3: GPTDash – Reverse-Turing-Test" (prior art at Chaos Communication
  Congress)
- [pesterazor] suggests routing questions by declared expertise; [djbonka] (author) "will build when
  there's enough volume"
- [go_elmo] "isnt it the whole point to not know? I might think I'm best at CS but end up answering
  someone's answer about soy fermentation instead. non-optimization is imho the whole point of this.
  Friction & Acceptance is central to communication"
- [camoby] "Look up 'Amazon Mechanical Turk'. People could make money doing tasks for people, but it
  closed down earlier this year."

## Assessment

Single-source, self-described novelty project. No traffic, accuracy or participation numbers are
published; capability/utility claims are absent. Its wiki value is as a documented artifact of late-2026
anti-AI-slop sentiment and of the "counterfeit AI" framing, not as a usable tool. The 39C3 GPTDash
reverse-Turing-test precedent and the Mechanical Turk comparison are the two substantive lineage links
the thread supplied.
