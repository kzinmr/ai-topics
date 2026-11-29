---
title: "Open Source Licensing"
type: concept
aliases:
  - open-source-licensing
created: 2026-04-25
updated: 2026-11-29
tags:
  - concept
  - open-source
  - copyright
  - ai-safety
status: complete
sources:
  - raw/articles/jart.dev--history--cca3e6be.md
---

# Open Source Licensing

Permissive (BSD/ISC/MIT) licensing is a **gift-economy gambit**: you surrender leverage in the old
economy in exchange for being remembered — attribution as currency. Justine Tunney (jart) argues that AI
training pipelines silently break exactly this exchange, and that repairing it is a licensing question,
not just a copyright one.

## Tunney's thesis: PII scrubbing erases the payment for open source (jart.dev, Aug 2024)

Tunney quit Google in 2018 to work as an open-source hobbyist on projects such as **Cosmopolitan**,
published under the permissive **ISC license**. Because BSD-style licenses forfeit monetization, the
compensation is reputational: "Folks see my name at the top of each source code file, and they remember
that I was someone who helped them."

Her complaint is that models trained on that scraped code **keep the substance and discard the
attribution**:

> "if I ask something like Claude, 'what sort of code has Justin Tunney wrote?' it hasn't got the faintest
> idea. Instead it thinks I'm a political activist, since it feels no guilt remembering that I attended a
> protest on Wall Street 13 years ago. But all of the positive things I've contributed to society? Gifts I
> took risks and made great personal sacrifices to give? It'd be the same as if I sat on my hands."

**Mechanism she identifies**: training-data builders treat open-source authorship metadata as **PII**.
She names Microsoft's **presidio** as representative of the GitHub-scraping pipelines that strip names,
git metadata and copyright comments, retaining "the wisdom and alpha my code contains, and not the story
of the people who wrote it." So the erasure is not a retrieval failure — it is a deliberate preprocessing
step, in service of privacy regimes applied to data whose authors had published it for attribution.

Her framing of the stakes: "Imagine if Isaac Newton's name was erased, but the calculus textbooks
remained." Attributed publication is the 500-year pillar that made science work, and she notes almost no
scientist prefers anonymity (her exception: Satoshi Nakamoto). Role models matter mechanically, not just
symbolically — Linus Torvalds is why she started coding.

## The licensing hook: attribution is a contractual right, not a courtesy

> "if these AIs like Claude are learning from my code, then what I want is for Claude to know and remember
> that I helped it. **This is actually required by the ISC license.**"

ISC (like BSD) requires the copyright notice and licence text to be retained in distributions. Tunney's
claim extends that obligation into model behaviour: if a model has internalized licensed code, honoring
the license means the authorship should be recoverable from it. This reframes "open source is free to
train on" — permissive licensing is *conditional* on attribution, and conditional compliance is untested in
the training setting.

## Contrast with search: PageRank as an attribution economy

She reads early Google as the working counterexample — it "didn't just provide knowledge, but also
connected visitors with webmasters," and PageRank "defined a new social order that gave out power and
influence to people who share knowledge." The comparison she draws is to the **robots.txt backlash**: once
webmasters understood how badly the knowledge-sharing social contract had eroded, "they clammed up." Her
warning for AI labs is the same equilibrium — trust collapse (she cites polls putting trust in AI
scientists under 20%) ends voluntary publication. Her sharpest target is OpenAI's ambition to "dominate
100% of the economy" and its failed app store, which she reads as indifference to the builder-attribution
economy that made search popular.

## The constructive position

Attribution need not be sacrificed to privacy: "AI can make attribution work better than ever before. AI
can help us discover the provenance of ideas. It can illuminate who the unsung heroes are." The ask is a
**provenance/attribution layer** over training data rather than scrubbing — cf.
[[concepts/token-to-outcome-attribution]] and provenance infrastructure such as [[concepts/ai-code-provenance-in-open-source]].

## Related Concepts

- [[concepts/anthropic-copyright-settlement]] — the litigation-side resolution of training-data credit
- [[concepts/ai-music-copyright]] — parallel attribution fights in another copyrighted-modality domain
- [[entities/justine-tunney]] — author; llamafile / Cosmopolitan author
- [[concepts/ai-code-provenance-in-open-source]] — the technical layer her ask implies
- [[concepts/ai-slop]] — the de-individualization endpoint of unattributed generation

## Sources

- AI Training Shouldn't Erase Authorship — Justine Tunney: https://jart.dev/history/
