---
title: "Michał Zalewski (lcamtuf)"
tags: [person]
sources: [raw/articles/lcamtuf.substack.com--p-meta-7000--c0ce64cc.md]
created: 2026-04-24
updated: 2026-12-05
type: entity
---


# Michał Zalewski (lcamtuf)

**URL:** https://lcamtuf.coredump.cx
**Blog:** lcamtuf's thing (Substack), lcamtuf.blogspot.com (archive)
**Twitter/X:** @lcamtuf
**GitHub:** lcamtuf
**Current Role:** VP of Security Engineering, Snap Inc. (since 2018)
**Previous:** Google, Project Zero

## Overview

Michał Zalewski, known online as "lcamtuf," is a Polish-American security researcher whose career spans nearly three decades of vulnerability research, fuzzing innovation, and applied security thinking. He is the creator of **American Fuzzy Lop (AFL)**, the fuzzer that revolutionized the field of automated bug discovery, and has been a prolific researcher at Google's Project Zero team.

Zalewski's intellectual identity is defined by **rigorous, data-driven analysis applied to problems others treat emotionally or speculatively**. Whether examining browser security vulnerabilities, the mathematics of cellular automata, or the practicalities of emergency preparedness, his approach is consistent: strip away the noise, examine the actual probabilities, and build systems that work.

His writing ranges from deep technical research (fuzzing methodology, browser security) to accessible essays on electronics, mathematics, and threat modeling for everyday life. He is the author of three books: *Silence on the Wire* (2005) on passive reconnaissance, *The Tangled Web* (2011) on browser security, and *Practical Doomsday* (2022) on rational emergency preparedness.

## Timeline

| Date | Event |
|------|-------|
| mid-1990s | Began publishing vulnerability research on Bugtraq; created Argante (virtual open-source OS) |
| 2001 | Moved to the United States |
| 2003 | Discovered SSH CRC32 buffer overflow vulnerability (CA-2003-25) |
| 2004 | Discovered statistical weaknesses in TCP/IP initial sequence numbers (CA-2001-09) |
| 2005 | Published *Silence on the Wire: A Field Guide to Passive Reconnaissance and Indirect Attacks* (No Starch Press) |
| 2006–2012 | Multiple browser security vulnerabilities reported (Firefox wyciwyg cache, IE overflows, Opera XSS) |
| 2011 | Published *The Tangled Web: A Guide to Securing Modern Web Applications* (No Starch Press) |
| 2013 | Created **American Fuzzy Lop (AFL)** — coverage-guided fuzzing tool that transformed vulnerability discovery |
| 2010s | Named one of the 15 most influential people in security and among the 100 most influential in IT |
| 2018 | Left Google; became VP of Security Engineering at Snap Inc. |
| 2021 | Announced *Practical Doomsday* — applying security thinking to everyday risk |
| 2022 | Published *Practical Doomsday: A User's Guide to the End of the World* (No Starch Press) |
| 2024 | Google Project Zero published "Big Sleep" — using LLMs for vulnerability discovery, building on AFL foundations |
| 2025 | Published "A contrarian intro to photography" — technical deep-dive into image capture |
| 2025 | Released *Sir Box-a-Lot* and *Bob the Cat* — retro handheld game projects |
| 2026 | Published "On the Effectiveness of Mutational Grammar Fuzzing" — critique of grammar fuzzing limitations |
| 2026 | Active Substack publishing on electronics, mathematics, tech history, and geek culture |
| 2026-06 | Published \"The 100,000 whys of AI\" — analysis of AI-generated content slop on Amazon, arguing LLMs' quasi-deterministic nature makes AI text detectable through recurring mannerism patterns |

## Core Ideas

### Fuzzing as Systematic Discovery

Zalewski's most influential contribution to security is his work on **fuzzing** — the automated process of feeding malformed inputs to software to discover vulnerabilities. AFL revolutionized this field by introducing **coverage-guided fuzzing**:

> *"The fact that coverage is not a great measure for finding bugs is well known and affects coverage-guided fuzzing in general, not just grammar fuzzing."* — on the limits of coverage metrics (2026)

His 2026 paper on mutational grammar fuzzing demonstrates his characteristic willingness to critique even his own field's established practices. He argues that coverage-guided fuzzers reach a **natural saturation point** — they find easy bugs quickly but miss complex vulnerabilities that require understanding program semantics:

> *"By setting a relatively small frame_size_limit, the dav1d fuzzer missed the integer overflow. There is a good reason for this limit... This highlights a tradeoff for fuzzers."* — from the Project Zero dav1d case study (2024)

His proposed solution — alternating between generative fuzzing (creating inputs from scratch) and mutational fuzzing (modifying existing inputs) — reflects his broader philosophy: **no single technique is sufficient; systematic variation is necessary**.

### Security as Threat Modeling, Not Fear

Zalewski's approach to security is fundamentally about **threat modeling** — identifying actual risks, quantifying them, and allocating resources rationally:

> *"The goal of the book is not to convince you that the end is nigh. To the contrary: I want to reclaim the concept of prepping from the bunker-dwelling prophets of doom."* — on *Practical Doomsday* (2021)

This philosophy applies equally to cybersecurity and everyday life. His central insight is that **most people misallocate their security attention**: they worry about dramatic, unlikely threats while ignoring mundane, probable ones. In *Practical Doomsday*, he demonstrates this with statistics:

> *"Far more people are killed in the United States by lawnmowers than by animals of prey."*

This data-driven approach to security extends to his technical work. His browser security research (*The Tangled Web*) was notable not for discovering the most critical vulnerabilities but for providing a **comprehensive mental model of how browsers actually work** — understanding the attack surface before trying to secure it.

### The Engineer's Epistemology

Zalewski consistently applies an engineering epistemology to problems: **understand the system, build models, test them, iterate**. His Substack articles on Conway's Game of Life, Diophantine approximation, and number system construction reveal a mind that seeks foundational understanding rather than surface-level competence:

> *"The gaps between rational numbers is where we find irrationals... inexhaustible supply of unexpectedly accurate rational approximations."* — on mathematical approximation (2026)

This same approach underlies his security work. Rather than applying tools blindly, he builds understanding from first principles — whether that means constructing physical Game of Life boards with LED matrices, analyzing circuit design for multiplexing, or decomposing browser rendering pipelines.

### AI for Vulnerability Discovery: Promise and Limits

Zalewski's fuzzing work laid the foundation for Google Project Zero's "Big Sleep" project, which uses LLMs to find vulnerabilities that fuzzing misses:

> *"We think that this work has tremendous defensive potential. Finding vulnerabilities in software before it's even deployed would give defenders a significant advantage."* — Project Zero on Big Sleep (2024)

His response has been characteristically measured. While acknowledging AI's potential, he emphasizes the **complementary nature of approaches**: fuzzing finds what LLMs miss, and LLMs find what fuzzing misses. The key is not choosing one over the other but understanding the limitations of each and deploying them where they're most effective.

### AI Content Slop Detection: The Quasi-Determinism Argument

In June 2026, Zalewski published \"The 100,000 Whys of AI\" (lcamtuf.substack.com), shifting his AI commentary from code-level vulnerability detection to the cultural and commercial impact of AI-generated content. His central argument:

*LLMs are quasi-deterministic* — given similar prompts, they produce functionally identical output roughly 80% of the time. This manifests visibly on Amazon, where searching \"100000 whys\" returns 150+ nearly identical children's books with AI-generated covers sharing the same design elements (roaring dinosaur in top-left corner, identical rocket illustrations, same golden retriever poses).

Zalewski argues that this is precisely what makes LLM writing detectable: not that individual mannerisms are different from human writing, but that LLMs *resort to the same complex set of mannerisms in response to almost any normal prompt*. He frames this as a fuzzy signal — unreliable for individual judgments but unmistakable in aggregate.

Zalewski followed this with "AI Children's Books, Body Horror Edition" (June 2026), where he purchased an actual Amazon bestseller AI-generated children's encyclopedia to test the output quality directly. The illustrations — generated by a frontier model from a major US lab — were described as genuine body horror: anthropomorphic animals with fused limbs, reaching reflections, and unsettling landscapes. He identified three economic drivers for the AI children's book market: (1) high volume (most children receive an encyclopedia), (2) buyer-reader separation (purchased as gifts), and (3) ability to undercut traditional publishers without IP infringement risk. The deeper point extends his original argument: even if future technical models fix generation quality, the market structure rewards volume over accuracy, creating perverse incentives that quality improvements alone cannot address.

This analysis extends his engineering epistemology (understand the system → model → test → iterate) to LLM output characteristics. Rather than relying on statistical detectors (which he implicitly critiques as unreliable), he argues for human pattern recognition over large-volume outputs — a practical approach consistent with his earlier fuzzing methodology.

### Rejecting Algorithmic Content

Zalewski has positioned his Substack explicitly against algorithmic content distribution:

> *"I can't promise you a fixed set of topics, but I do my best to bring the readers well-researched, non-regurgitated, and clickbait-free content."*

> *"Substack isn't an algorithmic hellscape; it's just a way to stay in touch with the writers you like."*

> *"Articles, images, and code posted on this site are written by a human and not licensed for use in ML training or ML content generation."*

His August 2026 milestone post "Meta: 7,000" — written on crossing 7,000 email subscribers — doubles down on this stance, framing the moment as "a party at the end of the internet": organic web search is a lost cause because spammers can generate [[concepts/ai-slop|LLM content]] on any topic nearly for free, and Google itself now keeps users from visiting other websites by serving pre-digested answers. He observes that Hacker News has "shifted gears," dominated by AI press releases and op-eds, with fewer readers who cherish learning in other domains — making Substack more valuable as one of the few non-algorithmic yet low-friction ways to share long-form content. Still, he concedes the endeavor is probably archaic: "Long-term writing on the internet is like publishing poems in dactylic hexameter."

This reflects a broader philosophy about **authentic human creation** — the value of writing that comes from genuine curiosity and rigorous research rather than SEO optimization or AI generation.

### The Practical Mindset

His approach to everyday problems is consistently practical. He builds physical Game of Life implementations with LED matrices, troubleshoots Bluetooth lock integration with ESP32s, and analyzes circuit design for hobby electronics. This hands-on orientation prevents his thinking from becoming purely theoretical:

> *"The entire screen update code is decoupled from game logic; the manipulation of game state happens during an imperceptible 'blackout' window when all the LEDs are off."* — on hardware design (2026)

The Watchdog Timer safety mechanism in his Game of Life build — forcing a reboot if the main loop stalls to prevent LED thermal damage — is a microcosm of his broader security philosophy: **build in safeguards for when things go wrong, because they will**.

## Key Quotes

> *"The goal of the book is not to convince you that the end is nigh. To the contrary: I want to reclaim the concept of prepping from the bunker-dwelling prophets of doom."* — on *Practical Doomsday* (2021)

> *"Disasters happen, but they don't have to dominate your life."* — from *Practical Doomsday*

> *"The fact that coverage is not a great measure for finding bugs is well known."* — on fuzzing limitations (2026)

> *"I can't promise you a fixed set of topics, but I do my best to bring the readers well-researched, non-regurgitated, and clickbait-free content that appeals to their inner geek."* — on his Substack philosophy

> *"Far more people are killed in the United States by lawnmowers than by animals of prey."* — on risk perception

> *"The gaps between rational numbers is where we find irrationals."* — on mathematical structure (2026)

> *"Articles, images, and code posted on this site are written by a human and not licensed for use in ML training or ML content generation."* — on AI and human authorship

## Recent Themes (2024–2026)

- **Fuzzing methodology critique**: Re-examining the limitations of coverage-guided fuzzing and proposing hybrid approaches
- **AI vulnerability research**: Big Sleep project — using LLMs to find bugs that fuzzing misses
- **Rational risk management**: *Practical Doomsday* philosophy applied to everyday life
- **Hands-on engineering**: Physical computing projects, circuit design, electronics education
- **Mathematical exploration**: Diophantine approximation, number systems, Conway's Game of Life
- **Anti-algorithmic publishing**: Direct reader relationships via Substack, rejecting ML training of content
- **Photography as technical craft**: Contrarian approach emphasizing understanding over gear
- **Human authorship**: Explicit stance against AI content generation and training on creative work
- **AI children's book quality analysis**: Analysis of body-horror-quality AI-generated children's book illustrations and market structure incentives
- **"Dead German guys" — techno-rationalism as philosophy-lite (Oct 2026)**: In an essay on geek-adjacent philosophy education, Canali argues that when geeks debate the ethics of their profession "they don't turn to the classics; they usually invent philosophy-lite, often gravitating toward **techno-rationalism** — an internet-centric mixture of self-serving utilitarianism, sketchy statistics, and quasi-religious beliefs about AI (allegedly with a bit of a sex cult on the side)." Contrasts philosophy's "waste of time" reputation with math's "filter, not a ladder" problem (quoting Thomas Dullien), and notes teens *do* engage with philosophy via memes and cult films (The Matrix, Ex Machina) without seeing the link to Heidegger or Kant. The AI critique — quasi-religious faith embedded in techno-rationalist ethics — fits his recurring skepticism of AI hype ([[concepts/ai-slop]]). [Original](https://blog.coredump.cx/p/dead-german-guys) ^[raw/articles/blog.coredump.cx--p-dead-german-guys--5bef5a38.md]

- **"Stop! Ontology time!" — metaphysics vs techno-rationalism (Oct 24, 2026)**: The follow-up to the "Dead German guys" essay, and the one where Canali finally explains *why* he is writing about philosophy at all (after the "single most dramatic drop in subscribers" the previous posts caused). He now explicitly repents of having "bought into the techno-rationalist dogma of the SF Bay Area" in his younger years, arguing that ideology "has fueled many toxic behaviors in our industry," and wants the word out that philosophy "goes beyond what's peddled on LessWrong and Hacker News." Core argument: a central tenet of tech rationalism is the **rejection of metaphysics** — explaining subjective selfhood and free will as delusions of biological automatons — which is **self-defeating**, because those notions originate from perceptual experience just as the laws of physics do; rejecting some "big-ticket perceptions" while taking others as axioms is "an aesthetic choice, but not a privileged theory of reality." He also finds it "funny" that techno-rationalists are infatuated with unfalsifiable "Bayesian" prophecies and **neo-religious beliefs about AI**. The sharper charge: **"it's a straight line from tech rationalism to radical utilitarianism"** — normative morality is bogus, there is no good or evil beyond the wishes of men, so breaking "a couple million eggs" is fair on the way to utopia; he mocks the sci-fi endpoint of a **galactic-scale computer keeping trillions of simulated minds — LLMs? — in perpetual bliss**. In practice few in the Bay Area want the galactic brain; "far more use this thinking to embrace nihilism: since the universe is a joke, might as well just make money with friends." He then backfills the epistemology framing: formal logic (underpinning CS and math) is downstream of epistemology, and where it gives no definite answer it at least gives "reasonable choices" — e.g. three coherent options on free will and subjective self, the first being that these perceptions are correct and consequences of something outside our physical theory of reality (not necessarily god — a limit on scientific theory, akin to the **halting problem or Gödel's incompleteness**). Direct continuation of his critique of AI quasi-religion in [[concepts/ai-slop]] and the techno-rationalism essay. [Original](https://blog.coredump.cx/p/stop-ontology-time) ^[raw/articles/blog.coredump.cx--p-stop-ontology-time--3bdebe0c.md]

- **"Tranquility" — a eugenics-thriller fable as rhetorical thought experiment (Nov 2026)**: A script-form short fiction set in the Oval Office (President James Cullen, Secretaries of Agriculture/District), not an AI piece. The premise is a satire of utilitarian social engineering: in 1986 a presidential science panel found a genetic variant present in 78% of violent criminals but only ~0.1% of the population, and "Project Tranquility" proposed dispersing it across the population to halve violent crime — an obvious eugenics allegory told through a cabinet briefing. Read alongside his "Dead German guys" / "Stop! Ontology time!" essays, it is another **rhetorical strike at the techno-rationalist / radical-utilitarian mindset** he keeps indicting: a dramatization of "breaking a couple million eggs on the way to utopia." No LLM/AI content; retained as evidence of his range beyond security and AI-hype criticism. [Original](https://blog.coredump.cx/p/tranquility) ^[raw/articles/blog.coredump.cx--p-tranquility--9664e5f9.md]

- **"Not all frontiers are worth pacing" — the labs are pursuing "total economic and cultural replacement" (Nov 30, 2026)**: A rare entry into AI punditry, explicitly prompted by recent essays from **Sam Altman and Dario Amodei**. Zalewski declines to debate their safety framing ("I'm less concerned than they are about the risk of runaway superhuman AI") and instead indicts what the labs do *even if they succeed*: "through their actions, the firms are pursuing a program of total economic and cultural replacement... for its own sake: there's no human craft, no matter how economically insignificant, that the labs see as worth preserving in its current shape." Evidence he marshals: models trained to encroach on every creative activity (slop-watercolors, slop-jazz, "slop-encyclopedias for children", slop-films); no exec lamenting Amazon's nonfiction categories overrun by generative AI; and most recently **pure mathematics "essentially coopted as a competitive, high-cost benchmark"** with no regard for students facing a "solved" field — machine-generated proofs being human-comprehensible treated as optional ("simply call dibs on a conjecture and move on"). Core claim: replacing human intellectual endeavor is treated as an **axiom** rather than a conclusion, waved away with vague new-jobs promises or UBI; "an output token is an output token... the labs are not interested in endorsing" any extra value for tokens from "thinking meat." He is explicit he is not anti-technology ("I think AI can help mankind") — the target is the cultural message, and "although I know and respect many folks working for these firms, I hope that this program fails." Direct continuation of his slop-culture line ("How much of HN is AI?", the slop-children's-books piece) and his refusal-based skepticism. [Original](https://blog.coredump.cx/p/not-all-frontiers-are-worth-pacing) ^[raw/articles/blog.coredump.cx--p-not-all-frontiers-are-worth-pacing--f29e4ed5.md]

## Related Concepts

- [[concepts/american-fuzzy-lop]] — His revolutionary coverage-guided fuzzing tool
- [[concepts/fuzzing]] — The broader field he transformed through AFL and ongoing research
- [[concepts/project-zero]] — Google's elite vulnerability research team where he worked
- [[concepts/threat-modeling]] — His approach to security as rational risk assessment
- [[concepts/browser-security]] — Subject of *The Tangled Web* and years of research
- [[concepts/passive-reconnaissance]] — Subject of *Silence on the Wire*
- [[concepts/ai-vulnerability-discovery]] — Big Sleep project and LLM-based bug finding
- [[concepts/ai-slop]] — His analysis of AI-generated content slop on Amazon aligns with the broader AI slop concept

## Influence Metrics

- AFL: Became the standard fuzzer used by Google, Mozilla, and thousands of other organizations
- *Silence on the Wire* (2005): Influential text on passive reconnaissance methodology
- *The Tangled Web* (2011): Canonical reference on browser security architecture
- *Practical Doomsday* (2022): Praised for rational approach to emergency preparedness
- Named among the 15 most influential people in security and 100 most influential in IT
- His fuzzing research directly influenced Google's OSS-Fuzz program
- His work on grammar fuzzing (2026) continues to shape automated vulnerability discovery
- Big Sleep project (2024): Demonstrated LLMs can find vulnerabilities in well-fuzzed codebases

## References

- lcamtuf.substack.com--p-a-breakthrough-in-cc-dependency-management--fd4785e0
- lcamtuf.substack.com--p-approximation-game--7ebc79d1
- lcamtuf.substack.com--p-conways-game-of-life-in-real-life--78466b4b
- lcamtuf.substack.com--p-cursed-circuits-2-switched-capacitor--261fd8dd
- lcamtuf.substack.com--p-cursed-circuits-3-true-mathematics--667ffa1c
- lcamtuf.substack.com--p-cursed-circuits-4-pll-frequency-multiplier--54d0a322
- lcamtuf.substack.com--p-cursed-circuits-7-incandescent-gain--7373eaa3
- lcamtuf.substack.com--p-cursed-circuits-charge-pump-voltage--d06dbc06
- lcamtuf.substack.com--p-how-much-of-hn-is-ai--09963a39
- lcamtuf.substack.com--p-its-all-a-blur--953baff0
- lcamtuf.substack.com--p-its-hard-to-build-an-oscillator--0b6e538d
- lcamtuf.substack.com--p-see-it-with-your-lying-ears--988f0100
- lcamtuf.substack.com--p-the-secret-life-of-circuits--ae12d73c
- lcamtuf.substack.com--p-the-toil-of-blog-art--4c707873
- lcamtuf.substack.com--p-things-you-can-do-with-diodes--87e1a5e3
- lcamtuf.substack.com--p-unreal-numbers--7a68cc94
- lcamtuf.substack.com--p-weekend-projects-chicken-squisher--16adfe20
- lcamtuf.substack.com--p-whats-the-deal-with-eulers-identity--b26444d1
- lcamtuf.substack.com--p-when-it-comes-to-writing-llms-have--571fce31
- lcamtuf.substack.com--p-why-i-refrain-from-infosec-punditry--cf4dd58f
- lcamtuf.substack.com--p-you-gotta-think-outside-the-hypercube--1973c5f0
- lcamtuf.substack.com--p-zombies--4ef51f3b
- lcamtuf.substack.com--p-the-100000-whys-of-ai--08b64185
- lcamtuf.substack.com--p-ai-childrens-books-body-horror-edition--82885d9e
