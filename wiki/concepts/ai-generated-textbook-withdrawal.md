---
title: "AI-Generated Textbook Withdrawal (Nielsen)"
created: 2026-11-28
updated: 2026-11-28
type: concept
tags:
  - education
  - ml-education
  - ai-hype
  - ai-skepticism
  - web-scraping
  - copyright
  - author
  - domain-expertise
  - controversy
confidence: medium
sources:
  - raw/articles/2026-11-28_hn_neuralnets-and-deep-learning-takedown.md
  - "https://news.ycombinator.com/item?id=50670757"
---

# AI-Generated Textbook Withdrawal (Nielsen)

On 27 November 2026 **Michael Nielsen took down *Neural Networks and Deep Learning***, the free online
textbook that was the default on-ramp into the field from 2015 onward (HN 568 points, 350 comments).
Archived copies survive. Nobody in the thread believes the goal was to suppress the text — which is
exactly why the act carried information.

## The act and its reading

The thread's best formulation of what the removal means:

> So now it's in the model weights, but I can't use it to grow my understanding, so I'm more dependent
> on the model? ([jadar])

> I think the very writing and distribution of a textbook is in itself a protest to at least the more
> destructive AI use that doesn't believe in expertise altogether. You are spreading knowledge that
> already certainly existed in its raw form, accessible only to the experts who can parse it — and,
> well, the models that scraped it — and bring it to the common people. AI, at least in its latest
> form, can read the actual papers for the most obscure areas of math, formalize them in LEAN, and
> instantly ingest them. **A textbook is the only way a human can learn a complex subject themselves.**
> ([pona-a])

The argument being made, reconstructed: the textbook was never merely a data set. It was a *human-facing
compression* of a field, authored at cost, whose value proposition — a person arriving at real
understanding — is precisely what a weights-ingesting model bypasses. Removing the free copy while the
scraped version persists in model weights isolates that asymmetry: **the model kept the content, the
human lost the door.**

The obvious sceptical reading was also present: "The author knows that the book is archived. They
likely are making a point by taking the original copy down, not genuinely trying to restrict access to
information" ([NewJazz]) — i.e. it is protest, not access control, and should be evaluated as
rhetoric.

## Where the thread fought

The scraping-ethics subthread split along the now-familiar line, with HN moderation intervening twice
(dang removing ad-hominem openers rather than the arguments):

> By your logic no AI could ever exist because any reading it did would constitute theft from the
> writer. How is it theft when an AI reads and learns from something but not when a human does?
> ([logicchains])

> I think there's probably a gradient somewhere in there. Citations and, where applicable, royalties
> being the big ones. It's fine to cite somebody else's work, but it's expulsion material if you
> consistently paraphrase without attribution. It's criminal if you deliberately pirate things to sell
> them later. **I personally struggle to draw the line between HiAnime and OpenAI.** If we're going to
> have the DMCA, the worst thing we can do is enforce it unfairly or asymmetrically. ([trashcan_man])

A useful piece of context that deflated the mourning: the book was not universally loved even then —
"In 2016 we found the book uneven and hard to read. It became known in the group as *Deep learning for
people who already know deep learning*" ([microtonal]), and several pointed to the still-online
Goodfellow et al. *Deep Learning* as the better reference ([logicchains]). Nielsen's standing as a
technology critic preceded this ("I also think he's right about the folly of racing ahead with these
technologies", [abecedarius]).

## Why it earns a page

This is the first case of a **major AI-era author voluntarily withdrawing a canonical free educational
text as a statement about model ingestion**, from a person (Nielsen) whose prior public position was
pro-technology-optimist (*Reinventing Discovery*, the open-science argument). It is a data point for the
open-science and author-compensation questions, and the human-side counterpart to the
"content-withdrawal-from-training-corpora" debate: an author acting on the individual copy, since the
corpus copy is already gone.

Compare:
- [[concepts/open-science]] — Nielsen's own earlier position (make science maximally open), now under
  strain from this exact failure mode
- [[concepts/llms-as-cognitive-crutch]] — the dependency worry expressed in jadar's top comment
- [[concepts/ai-skepticism-movement]] — the interpretive frame ("protest" vs "gating") the thread argues over

## Assessment

`confidence: medium`. The takedown is directly verifiable (the domain no longer serves the text);
the *meaning* is inference from the thread plus Nielsen's record — no long-form statement from the
author is captured here. The thread's substantive content is the argument, not the news.

## Sources

- [neuralnetworksanddeeplearning.com (takedown state)](https://neuralnetworksanddeeplearning.com/)
- [HN discussion (568 pts, 350 comments)](https://news.ycombinator.com/item?id=50670757)
- Raw: `raw/articles/2026-11-28_hn_neuralnets-and-deep-learning-takedown.md`
