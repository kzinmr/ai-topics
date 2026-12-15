---
title: AI Slop
type: concept
created: 2026-05-25
updated: 2026-12-15
tags:
  - ai-slop
  - coding-agents
  - code-quality
  - open-source
  - controversy
  - technical-debt
  - ai-adoption
  - eval-loops
sources:
  - raw/articles/geohot.github.io--blog-jekyll-update-2026-05-24-the-eternal-sloptember-html--06dfb1d8.md
  - raw/articles/lucumr.pocoo.org--2026-5-24-pi-oss--32605b95.md
  - raw/articles/2026-05-30_exm7777_fix-ai-slop-using-hermes.md
  - raw/articles/krebsonsecurity.com--2026-08-whos-tracking-you-use-this-new-service-to-find-out--2df50888.md
  - raw/articles/seangoedecke.com--how-to-protect-yourself-from-workslop--b1b3e70a.md
  - raw/articles/matduggan.com--how-can-i-prove-this-wasnt-written-by-an-llm--963990b4.md
  - raw/articles/news.smashingmagazine.com--2026-09-02-ai-design-quietly-undermining-accessibility--7c28e822.md
  - raw/articles/blog.jim-nielsen.com--2026-art-directed-blog-posts--c62c93ea.md
---

# AI Slop

**AI slop** refers to low-quality, AI-generated code, issues, pull requests, and other software artifacts that appear superficially plausible but are fundamentally broken, over-engineered, or misaligned with system invariants. The term captures both the output itself and the systematic degradation of software quality as AI agents become more broadly adopted.

## The Core Problem

AI slop is distinctive because it combines **superficial plausibility with deep incorrectness** — an artifact of LLMs being statistical models that mimic the distribution of correct code without understanding underlying invariants, system design, or intent.

Key characteristics:
- **Confident but wrong**: Outputs sound authoritative and reference plausible code paths, but the diagnosis or solution is incorrect
- **Over-engineered**: Local defenses, redundant fallbacks, migrations, and test scaffolding for problems that should be fixed at the root
- **Hard to detect**: As models improve, the brokenness becomes subtler — harder to spot in code review
- **Volume-driven**: Quantity overwhelms quality, making maintainer review the bottleneck

## September 2026: Slop Goes Mainstream (Workplace + Web Design)

Two September 2, 2026 articles mark slop's expansion from an open-source maintenance problem into two new domains:

**"Workslop" — the workplace variant** ([Sean Goedecke](https://seangoedecke.com/how-to-protect-yourself-from-workslop/), [raw](raw/articles/seangoedecke.com--how-to-protect-yourself-from-workslop--b1b3e70a.md)): Goedecke (former Slack ML engineer, now TechLead content creator) names the phenomenon of colleagues communicating by pasting big chunks of AI-generated text. The core mechanism is **effort asymmetry, "like a denial-of-service attack"**: near-zero cost to produce, full cost to read.

- **Prevalence**: 175 HN comments on a companion post; a 4chan-originated joke spreadsheet of "workslop instances" got "way more engagement than I expected, as people saw it as permission to talk about a thing everyone experienced but nobody named."
- **Why it's rising**: AI can pass work off as done. Doc-writing used to be a "canary task" — reliable evidence of real effort ("if you did the work of writing a doc, it was pretty likely you'd also done some of the harder work of actually thinking about the problem"). AI kills that signal; even AI-resistant managers can't police whether every doc/email was hand-written.
- **Diagnostic framing**: "How does this differ from regular corporate bs? Probably not much, actually, but in a world where people used to never send you walls of text you were forced to read it does feel like a real change in kind." The real harm: "you're no longer sure which parts of your coworkers' communication are real."
- **Prescriptions**: (1) "be the change you want to see" — hand-write docs when possible because "it's the polite thing to do," like dressing for an interview; (2) demand specificity — "ask them for details of the problem that an LLM wouldn't be able to come up with unless somebody had actually done some work"; (3) as a manager, be clear about when AI docs are acceptable, e.g., explicitly ask for a hand-written doc with detail when evaluating someone for promotion.
- **The open question Goedecke doesn't resolve**: "what proportion of your org's work happens by reading or writing documents (vs just actually doing things)." Related: his scaling-effort analysis at [[concepts/scaling-without-slop]].

**AI design undermining accessibility** (Paweł Huryn, Smashing Magazine, [raw](raw/articles/news.smashingmagazine.com--2026-09-02-ai-design-quietly-undermining-accessibility--7c28e822.md)): the first measured study of accessibility decay in AI-generated websites — 51 AI-generated sites vs 50 human-built sites, analyzed with AXe (open-source AI accessibility auditor, [GitHub](https://github.com/dequelabs-ai-studio/axe-code-equity)).

- **Core finding**: "AI doesn't cause all that many new accessibility errors, but it also doesn't fix the ones that already exist, and that's what drags the web down." AI sites produce ~6% fewer issues (3.33 vs 3.54 per site) but resolve only **~25% of issues** vs **~70%** for human sites.
- **Compounding mechanism**: AI builds "on top of existing code, reusing the same patterns and mistakes, which makes the same mistakes spread across the codebase"; models trained on the current web inherit its errors (W3C: 95.6% of top-1M homepages failed WCAG checks in June 2025).
- **Failure distribution**: color contrast worst category (~14,500 issues); form labels highest-impact (AI sites: 55% more, human sites: 28% more); 67% of AI sites had at least one issue at critical severity.
- **Author's conclusion**: "accessibility can no longer be left as something that happens at the end, it needs to be built into the process from day one. Requirements, checks, and reviews all have to be part of the workflow from the very beginning."

Together these extend the slop thesis: in code review (Ronacher), in workplace communication (Goedecke), and in generated UIs (Huryn), AI shifts cost from *production* to *verification* — and existing quality systems weren't built for that asymmetry. The eval-loop answer generalizes: embed quality checks in the generation loop rather than reviewing after the fact.

### December 2026: the editorial layer — Jim Nielsen's art-direction experiment

Design engineer **Jim Nielsen** supplies the practitioner datapoint for the layer *above* generated UIs: he asked whether LLMs made per-post "art direction" viable again, ran two experiments (one-shot; then constrained toward Trent Walton's restraint — one palette, one hero, custom typography) across three of his own posts with three variants each, and abandoned the experiment. His outputs were responsive and fast but read as *"marketing websites rather than individually curated blog posts … this is slop."*

Two observations extend the slop thesis rather than repeat it:

1. **The failure is the inability to exercise restraint**: *"Well, I've been told to style stuff, so I'm gonna style the hell out of everything I can! This is such a junior way of thinking."* Constraint prompts improved execution without producing taste — i.e. slop in generated design is not a fidelity problem but a *subtraction* problem, which is why adding rules does not fix it.
2. **The automation pressure moved up the stack**: Nielsen's actual bottleneck was never code or design choices but **editorial decision-making** — distilling a post's primary idea and judging whether a visual translation is substantively additive. That is the layer where the model gave him no confidence to iterate, so the "LLM does the work, I just nudge it" frame inverted his own priority ordering (write and publish > make it look good).

Full account: [[entities/jim-nielsen]] (*A(I)rt-Directed Blog Posts*). Raw: `raw/articles/blog.jim-nielsen.com--2026-art-directed-blog-posts--c62c93ea.md` (Dec 3, 2026).

## Two Complementary Critiques

### George Hotz: "The Eternal Sloptember" (May 2026)

[[entities/george-hotz|George Hotz]] argues that AI coding agents are fundamentally incapable of real programming:

- **Statistical mimicry, not engineering**: Agents are "a highly sophisticated statistical model designed to mimic the distribution of programming" — not programmers. Output is "broken, but in a way that's getting harder and harder to detect."
- **Slot machine dynamics**: Agents frontload visible progress, then become a slot machine — you keep pulling the lever hoping for polish that never arrives.
- **Organizational risk**: Large organizations with slower feedback loops and less-aligned bottom performers are most vulnerable to slop accumulation.
- **World models required**: "Real programming agents will need world models, not some RLVR shit that comments out the failing test and tells you all the tests are now passing."
- **Golden era for slop**: "Agents will end up producing more code, more apps, and more features than ever before. It is a golden era for buckets and buckets of slop, and a dark age for gems of quality."

### Armin Ronacher: "Building Pi With Pi" (May 2026)

[[entities/armin-ronacher|Armin Ronacher]] documents the concrete maintenance burden of AI slop on the Pi agent harness's GitHub tracker:

- **Slop issues**: Users throw observations through LLMs, which reword, expand scope, and produce confident-but-wrong root cause analyses — making issues _worse_ than no diagnosis.
- **Slop begets slop**: When Pi reads slop-filled issues, it trusts the wrong diagnosis and compounds the error. A custom `/is` command with explicit "don't trust the issue" instructions doesn't fully solve this.
- **Volume crisis**: 3,145 external issues/PRs in 90 days; 2,504 auto-closed. <10% of PRs merged. Sources include OpenClaw instances and skills that encourage automated issue creation.
- **Local workarounds vs. global invariants**: AI makes local defenses cheap, so code accumulates permissive readers and fallback handlers instead of fixing the root invariant. "Almost always, the correct fix is not to handle the bad state, but to make the bad state impossible."
- **Fragmentation**: "AI has not increased the number of people who need software, or the number of maintainers who can review it. It has mostly increased the amount of code and the number of projects competing for attention."

## Broader Implications

### For Open Source
AI slop fundamentally changes the open source maintenance equation. Previously, maintainers filtered for quality through human judgment. Now, a growing fraction of contributions are AI-generated with varying quality — creating a **triage problem at scale**. Auto-close workflows (like Pi's) become necessary but also risk filtering out legitimate contributions.

### For Organizations
Hotz's organizational risk asymmetry thesis: high-performing individuals can error-correct and learn when to trust AI output, but large organizations with slower feedback loops and less-aligned junior developers face compounding quality degradation. "Do you think macOS will get better or worse in the next 2 years?"

### For the AI Industry
Both Hotz and Ronacher point to a fundamental tension: AI tools increase code volume dramatically while review capacity remains fixed. If the industry doesn't solve the quality problem, the net effect may be _negative_ for software reliability.

## Counterpoints

- **"You're using it wrong"**: Proponents argue that proper prompting, harness engineering, and human-in-the-loop review can mitigate slop. Hotz explicitly rejects this: "I have tried all the different models, different harnesses, different prompts. It's not this."
- **Tool evolution**: Better agent harnesses (like Pi itself) and improved models may reduce slop over time. The question is whether the improvement curve outpaces the adoption curve.
- **Productivity gains are real**: Even critics acknowledge AI agents are "absurdly fast" for quick prototypes and better-than-Google for searches. The debate is about _net_ quality impact.

## The Solution: Eval Loops

The emerging consensus is that AI slop is fundamentally a **systems problem**, not a prompt problem. Machina (@EXM7777, May 2026) argues in "[[raw/articles/2026-05-30_exm7777_fix-ai-slop-using-hermes|How To Fix AI Slop (Using Hermes)]]" that the missing layer is an **eval loop** — automated quality control that scores every AI output against a predefined benchmark before it reaches users:

- **Input-side fixes can't solve it**: Better prompts, larger models, and context files are all generation-side. They don't catch bad output. "A better gun fired into the dark still hits nothing."
- **Quality becomes a number**: A rubric scored 0-1 per criterion (specificity, accessibility, structure, novelty) transforms slop from a subjective feeling into a debug-able metric. "You can't debug a vibe. You can debug a score that dropped from 0.82 to 0.61."
- **Three-place deployment**: Eval loops should run pre-ship (regression testing against gold-standard cases), at runtime (guardrails blocking sub-threshold output), and in production (continuous monitoring via cron).
- **Self-hardening**: When bad output is flagged, it becomes a new permanent test case. The quality floor rises automatically.
- **Hermes-native implementation**: The article provides a concrete 6-move build using Hermes Agent's primitives (skills, memory, cron, approval buttons) — no external tooling required.

This perspective reframes the slop discussion from "can it be fixed?" to "here is the layer that was never built." See [[concepts/evaluation/eval-loops]] for the full framework.

## No AI Slop Manifesto (AIE Code Summit, November 2026)

In November 2026 the speakers and attendees of **AIE Code Summit 2026** published the **No AI Slop Manifesto** (slopmanifesto.com; HN 220 pts), explicitly modelled on the 2001 Agile Manifesto. It states five value pairs:

> Outcomes over output · Understanding over speed · Our own thinking over a model's first draft · Better work over easier work · Improving the system over patching the output

Its most quoted line is the **asymmetry thesis**: *"Slop is when we put less effort into producing something than we ask the consumer to spend understanding it"* — the cost of producing a thousand-line PR or ten-page doc approaches zero while the cost of reviewing it remains constant, so slop compounds through knowledge bases that the next agent then reads and copies.

**HN pushback**: (a) the manifesto itself reads like slop / engagement bait and never defines slop up front; (b) by its definition Terry Tao's job of understanding AI-generated proofs would be "slop"; (c) reviewers reported working solutions — require the prompt/spec docs with the PR (openspec.dev, Zed's delta.dev conversation-layer version control), and ban large PRs outright.

Raw: `raw/articles/2026-11-15_aie-no-ai-slop-manifesto.md`
## December 2026: the "AI has cracked X" headline (UVB-76)

A December 2026 post claiming **"AI has cracked Russia's doomsday radio"** (UVB-76 / The Buzzer) is a clean instance of the slop failure mode: real underlying work, inflated verb. The author rebuilt the *format* of UVB-76's coded transmissions from a 1986 Soviet radio manual, code tables published in appendices to Russian municipal decrees, and 3,759 hobbyist-logged messages — then headlined it as cracking, when the article itself states that message **meanings** are unread because they live in sealed paper packets. The HN thread (53p) rejected the framing near-unanimously; `ChuckMcM`: "'Cracked' is too strong an adjective, 'Collected known data into one post' doesn't sound as sexy though." `Smoosh` supplied the agency objection now standard for this genre: "AI didn't do the thing... Someone directed AI to spend a large amount of compute resources on some data analysis and text generation. That is what actually happened."

What is notable is the **audience response**: unlike the 2023-era pattern, no one had to be talked out of the hype. Top-level comments dismantled it unprompted and cited a decade of prior HN threads on the same station. See [[concepts/uvb-76-ai-analysis-dec-2026]].

Source: HN https://news.ycombinator.com/item?id=50869673; raw `raw/articles/2026-12-12_100toolkit_ai-cracked-uvb-76-buzzer--d90b32d27f53fbe3.md`.


## Related

- [[entities/george-hotz]] — "The Eternal Sloptember" and broader AI skepticism
- [[entities/armin-ronacher]] — "Building Pi With Pi" and open source maintenance burden
- [[entities/pi]] — The agent harness (Armin Ronacher's Pi) experiencing this slop problem firsthand
- [[entities/gary-marcus]] — LLM skepticism, "Gullibility Gap"
- [[concepts/open-source-ai-destruction]] — Broader tension between AI and open source
- [[concepts/coding-agents/ai-coding-reliability]] — Reliability challenges in AI-assisted coding


## December 2026: author-side provenance as a slop defense (Mat Duggan)

The mirror image of slop detection is **author-side provenance**, and Duggan's "How Can I Prove This Wasn't Written by an LLM?" is the cleanest individually-authored implementation in the wiki. Triggered by an HN thread dismissing his writing as "LLM trash", he rejected both obvious answers — a public git repo of his writing (he forgets to commit, so "it'll just look like a giant blob of text suddenly appeared"; signing "doesn't solve my fundamental problem") — and instead wired the **Ghost CMS auto-save webhook** to a Cloudflare Worker that logs every incremental edit of a draft, exposing a public per-post verification endpoint, with OpenTimestamps planned for tamper-evident timestamps.

Two claims make it worth citing in this debate rather than as a curiosity:

1. **The blame assignment is at the providers, not the audience:** *"I'm deeply annoyed that there is not a reliable watermarking that all LLM providers are legally required to adhere to. We watermark money. We chip dogs."* Auto-save logs are what one gets in the *absence* of mandated watermarking — a private stopgap standing in for a public-good failure.
2. **The stated goal is burden-shifting, not proof:** the log exists "to allow me to continue to do stuff while allowing people who care a lot about whether stuff is LLM generated to **do their own detective work**." It is designed to make unfounded accusations cheap to check, not to settle them.

Its limit should be stated whenever the example is used: auto-save evidence proves *a* writing process, not a human one (an LLM-assisted author can also type slowly into an editor), so it fails to discriminate exactly where the accusation lives. That gap is why the durable versions of this problem are provider watermarking and third-party attestation ([[concepts/artifact-provenance-gates]]) rather than self-published logs. Full writeup: [[entities/matduggan-com]].

Source: raw/articles/matduggan.com--how-can-i-prove-this-wasnt-written-by-an-llm--963990b4.md

## LLM-Generated Security Vulnerabilities

In July 2026, JFrog security researchers documented one of the first confirmed cases of AI slop polluting critical cybersecurity infrastructure. A single GitHub repository (`programmervuln/cveadvisory-`) published **50+ CVE advisories** — including multiple flagged as critical for SQLite — that were entirely LLM-generated.

### The SQLite CVE Incident

- NVD and CISA's ADP flagged the SQLite CVEs as critical, wasting security team resources
- JFrog's investigation found: cited code didn't exist in referenced SQLite versions, PoC payloads failed to trigger crashes, and none appeared on SQLite's official advisory page
- GPTZero confirmed all advisories as AI-generated
- The workflow appears automated: script generates vulnerability reports via LLM, submits as CVEs, and creates GitHub advisories — all without human verification

### Implications

This represents a new class of AI-slop attack vector: **flooding vulnerability databases with AI-generated noise** to (a) waste defender resources chasing false positives, or (b) hide real vulnerabilities among fabricated ones. As LLMs improve at mimicking vulnerability report formats, distinguishing genuine CVEs from AI-generated ones becomes increasingly difficult.

### Related Patterns

- LLM-generated bug reports flooding open-source project issue trackers
- AI-generated security research papers with fabricated results
- Automated CVE submission as a denial-of-service vector against security teams

### Source

[[raw/articles/2026-07-30_jfrog_sqlite-cves-llm-slop]] — JFrog Security Research, July 30, 2026

## Malvertising Targeting AI Slop Sites (Aug 2026)

KrebsOnSecurity's introduction of **DecryptAds** (a free adtech-transparency service) surfaced a concrete security dimension of AI slop: **malvertising is far more commonly found on newly generated AI slop websites than on high-traffic destinations**. Key findings (Aug 2026):

- Adtech data shows AI-generated slop content farms are not paying for the kinds of protection high-traffic sites buy — in Krebs's words, "None of these slop AI content farms are paying for that kind of protection... it essentially becomes a greased rail to target the users of those sites with malicious ads"
- A malware-ridden **H96 streaming stick** was observed masquerading as a mobile device and clicking ads on AI slop sites (Bitsight investigation) — bots inflating ad impressions on slop properties
- **DecryptAds** scrapes and correlates adtech data so users can identify which entities track them; its data is also useful for detecting the growing swarms of AI-generated slop websites and apps

This connects the AI-slop content-quality problem to **malvertising and ad-fraud** — the low-quality content ecosystem becomes an attractive target for malicious ads precisely because its operators cut corners on security.

Source: [[raw/articles/krebsonsecurity.com--2026-08-whos-tracking-you-use-this-new-service-to-find-out--2df50888.md]]

## Psycholinguistic Measurement of AI Readability (Oct 2026)

arXiv:2610.29162 (HN 209pts) provided the first systematic psycholinguistic measurement behind the "AI slop is hard to read" complaint: across 9 frontier/near-frontier models, AI text uses more object-relative clauses, longer dependencies, low-frequency n-grams, and inanimate subjects with animate verbs than human writing. The proposed cause is objective pressure toward **information density** (math/code/reasoning training) rather than communicability — a length-penalty fine-tune reproduces the effect. See [[concepts/ai-generated-language-readability]].

Source: HN https://news.ycombinator.com/item?id=50223647; raw `raw/articles/2026-10-24_arxiv_2610.29162-ai-language-hard-to-understand.md`.
