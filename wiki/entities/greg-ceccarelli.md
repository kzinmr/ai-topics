---
title: "Greg Ceccarelli"
type: entity
created: 2026-11-25
updated: 2026-12-15
tags:
  - person
  - developer
  - coding-agents
  - code-review
  - workflow
  - developer-tools
aliases: [gceccarelli]
sources:
  - raw/articles/hugobowne.substack.com--p-what-the-amish-can-teach-us-about--5afbb1b68f99df90.md
  - raw/articles/leehanchung.github.io--talks-2026-07-16-show-us-your-agent-skills--bcc1d2fb.md
  - https://www.specstory.com/
  - https://www.specstory.com/about
  - https://github.com/gceccarelli
---

# Greg Ceccarelli

**Greg Ceccarelli** (GitHub: `gceccarelli`) is a product-and-data leader in the developer-tools space. He has been **chief product officer at Pluralsight**, later led **data science at GitHub**, and is currently on the team at **SpecStory** — the open-source coding-agent session recorder and its companion AI-QA product **RunStory**. He is one of the three people pictured on SpecStory's about page (alongside Jake and Sean), and speaks frequently about how small, tightly-aligned human+agent teams restructure their engineering workflow.

## Overview

Ceccarelli's career sits at the intersection of developer education, developer-platform data, and agentic developer tooling:

- **Pluralsight** — Chief Product Officer of the online tech-skills learning platform, where he owned product direction for a developer-training audience.
- **GitHub** — Led data science, working on the data/analytics side of the world's largest code-hosting and developer platform.
- **SpecStory** — Product lead on a team that preserves *human intent* behind AI-generated code. SpecStory's open-source extensions/CLI save your coding-agent conversations (`.specstory/history/*.md`); **RunStory**, the company's newer AI-QA agent, "boots your app in a sandbox, uses it like a customer, and hands confirmed bugs back to your coding agent" — closing the loop from *what you meant* to *evidence of what the software actually does*.

His public framing of agentic development is practitioner-first: he describes concrete, shipped workflow decisions at SpecStory rather than abstract agent theory, which is why he was invited onto Hugo Bowne-Anderson's agentic-organizations coverage (see below).

## Agentic-development practice at SpecStory (Nov 2026)

Quoted by [[entities/hugo-bowne-anderson]] in *What Happens to the Org Chart When Agents Do the Work?* (Vanishing Gradients, 2026-11-25). Source: raw/articles/hugobowne.substack.com--p-what-the-amish-can-teach-us-about--5afbb1b68f99df90.md.

- **Agents outrun PR review → push straight to main.** At SpecStory, "their agents write code faster than the team can review pull requests, so they push changes straight to main and keep branches for experiments." This is the tight-aligned small human+agent team pattern where the pull request stops being the coordination surface. See [[concepts/code-review-bottleneck]], [[concepts/coding-agents/code-review-agents]].
- **Background PR security-review agent.** "A background agent that reviews pull requests already knows what to watch for and what to do" — a PR itself is the trigger for an agent to run a security review unprompted, no human having to ask each time. Cf. the PR-triggered background-agent org-chart pattern in [[concepts/ai-organization/ai-org-from-hierarchy-to-intelligence]].

## Appearances

- Featured guest on Hugo Bowne-Anderson's **Show Us Your Agent Skills** (Ep. 7) — SpecStory team's tight-aligned human+agent workflow (no PRs for aligned work). See [[entities/hugo-bowne-anderson]]. Lee Hanchung also joined the same episode (raw/articles/leehanchung.github.io--talks-2026-07-16-show-us-your-agent-skills--bcc1d2fb.md).

## Views & Theses

- **The PR is the bottleneck, not the agent.** Ceccarelli's most-quoted claim: at SpecStory the agents generate code faster than the team can review it, so for tightly-aligned work they bypass the pull request as the coordination surface and push straight to main. This treats the PR review queue — not authoring throughput — as the real constraint (see [[concepts/code-review-bottleneck]]).
- **Verification over specification.** Aligning with the SpecStory/RunStory thesis, he positions an autonomous background reviewer (e.g. a PR-triggered security agent) as the mechanism that lets a small team keep quality high without becoming the human bottleneck on every change.

## Related

- [[entities/hugo-bowne-anderson]] — quoted him; hosted *Show Us Your Agent Skills* Ep. 7
- **SpecStory** — the company he works on (SpecStory / RunStory); no entity page yet
- [[concepts/code-review-bottleneck]] — the PR-review constraint his practice responds to
- [[concepts/coding-agents/code-review-agents]] — background/review agents
- [[concepts/ai-organization/ai-org-from-hierarchy-to-intelligence]] — org-chart-under-agents framing

## Sources

- [SpecStory — Software should do what you meant](https://www.specstory.com/) — product & RunStory description (scraped 2026-12-15)
- [SpecStory — About](https://www.specstory.com/about) — team roster (Jake, Sean, Greg) & intent-preservation mission (scraped 2026-12-15)
- [github.com/gceccarelli](https://github.com/gceccarelli) — GitHub handle
- [What Happens to the Org Chart When Agents Do the Work?](https://hugobowne.substack.com/p/what-the-amish-can-teach-us-about) — Hugo Bowne-Anderson, Vanishing Gradients, 2026-11-25
- raw/articles/hugobowne.substack.com--p-what-the-amish-can-teach-us-about--5afbb1b68f99df90.md
- raw/articles/leehanchung.github.io--talks-2026-07-16-show-us-your-agent-skills--bcc1d2fb.md

> **Confidence note:** Role titles (Pluralsight CPO, GitHub data-science lead) and the SpecStory team membership are corroborated by the wiki's prior ingestion and SpecStory's public about page. LinkedIn and Grokipedia were auth-walled/unwritten at enrichment time (2026-12-15), so exact start dates and full bio remain thin — expand on the next public bio/source.
