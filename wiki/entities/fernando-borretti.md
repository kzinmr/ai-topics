---
title: "Fernando Borretti"
tags: [person]
sources: [raw/articles/borretti.me--article-taking-ai-seriously--4126dcb1.md, raw/articles/borretti.me--article-asi-as-a-black-box--f06c0ea4.md, raw/articles/borretti.me--article-notes-on-alignment--d1dd7fb1.md, raw/articles/borretti.me--article-born-against--dd407501.md, raw/articles/borretti.me--article-superintelligence-is-not-a-useful-concept--1c553ff8.md, raw/articles/borretti.me--article-human-knowledge-and-misuse-risk--81dfc020.md]
created: 2026-04-24
updated: 2026-12-21
type: entity
---


# Fernando Borretti

**URL:** https://borretti.me
**Blog:** borretti.me
**Identity:** Software engineer, compiler author, and writer
**GitHub:** eudoxia0
**Twitter/X:** @zetalyrae
**Bluesky:** @eudoxia.bsky.social
**Goodreads:** zetalyrae
**Hacker News:** Active commenter and submitter
**Email:** fernando@borretti.me
**LinkedIn:** fborretti
**Themes:** Programming languages, compilers, type systems, AI/LLMs, data modeling, self-improvement, fiction, information management
**Tech Stack:** Emacs, Jekyll, Sass, GitHub Pages
**Notable Project:** Austral — a systems programming language with linear types and capabilities

## Overview

Fernando Borretti is a **software engineer, compiler author, and prolific technical writer** who builds programming languages and writes deeply about software engineering practice, AI systems, and data modeling. His most significant technical project is **Austral**, a new systems programming language featuring linear types for compile-time memory and resource management, capability-based security, and strong modularity — all designed with "fits-in-head simplicity" as the guiding principle.

Borretti's intellectual project spans four domains simultaneously:
1. **The future**: "What does life look like after biology, and what does the universe look like after intelligence?"
2. **Self-improvement**: Autodidactism, lifting, productivity, time-tracking
3. **Data modeling**: Ontologies, logic, information management — "choosing the right formalisms to model the world"
4. **Software engineering**: Compilers, programming languages, type systems, parsers — "not abstractly but with the goal of improving engineering practices"

This combination is rare. Most technical writers specialize in one area; Borretti writes at the intersection of **programming language theory, AI systems analysis, personal productivity, and practical software engineering**. His writing is characterized by **deep technical rigor combined with genuine curiosity** — he'll write a 3,000-word post on the mathematical properties of linear type checkers, then publish a personal essay on using Claude as a thinking partner, then write fiction.

His blog is built with **Emacs, Jekyll, and Sass** on GitHub Pages — a classic indie web stack that reflects his preference for tools he can understand and control completely. He publishes RSS feeds, maintains a comprehensive about page, and curates a "Best Posts" list that serves as an onboarding guide for new readers.

## Timeline

| Date | Event |
|------|-------|
| Pre-2021 | Builds personal projects in C, C++, Common Lisp, Standard ML, Java, Haskell, and OCaml |
| 2021 | Publishes "Parsing with Menhir, Part I: Forth" — tutorial series on OCaml parser generation |
| 2021 | Publishes "Introducing Austral" — the language's public debut |
| 2021 | Publishes "Language Pragmatics Engineering" — on practical language design |
| 2021 | Publishes "How Austral's Linear Type Checker Works" — 600 lines of OCaml, complete algorithm walkthrough |
| 2021 | Publishes "Unbundling Tools for Thought" — data modeling and personal knowledge management |
| 2021 | Publishes "Effective Spaced Repetition" — self-improvement and learning methodology |
| 2021 | Publishes "Signed Integers are Asymmetrical" — mathematical analysis of integer representation |
| 2023 | Publishes "Lessons from Writing a Compiler" — practical compiler construction wisdom |
| 2024 | Publishes "Design of the Austral Compiler" — detailed walkthrough of the bootstrapping compiler |
| 2025 | Publishes "How I Use Claude" — quantitative analysis of AI-assisted thinking |
| 2025 | Publishes "Implementing SM-2 in Rust" — spaced repetition algorithm implementation |
| 2026 | Publishes "Letting Claude Play Text Adventures" — LLM agent architecture experimentation |
| 2026 | Publishes "Some Data Should Be Code" — critique of DSL-in-data-format anti-pattern |
| 2026 | Publishes "There Is No New Aesthetics" — cultural/philosophical essay |
| 2026 | Publishes "Taking AI Seriously" — essay on the AGI-pilled concept and the Tlön metaphor |
| **2026-12-07** | Publishes "Born Against" — Antigone/Sophocles reading as an anti-fatalism argument against AI-inevitability discourse: "it was always going to be this way" framing as clean-conscience passivity (Tanner Greer's lack-of-agency observation, passive-voice lab culture, handoverism disavowals as already-surrendered); Antigone vs Ismene as the only two paths; duty to 120 billion ancestors as the reason to resist; "handover is death — the euthanasia of mankind". NOTE: distinct from Michael Fogus's identically-titled "Born Against" (see [[concepts/anti-llm-sentiment-hobby-programming]]). |

## Core Ideas

### Austral: A Systems Language with Linear Types and Capabilities

Borretti's magnum opus is **Austral**, a systems programming language designed to solve a specific set of problems:
- **No memory or resource leaks** — enforced at compile time via linear types
- **Memory safety without runtime checks or garbage collection** — through ownership and borrowing
- **Resource safety** — file handles, sockets, database handles guaranteed to be closed
- **Safe concurrency** — linear types prevent data races
- **Capability-based security** — constrain what side effects a program can perform
- **Simplicity** — rules that "fit on a page of text"

The implementation is remarkable for its pragmatism:

> "OCaml sits at a comfortable point in language space for building compilers. It has all the functional programming features you want: algebraic data types and pattern matching... Like Haskell, you can write functional code; unlike Haskell, you can mutate and perform side effects pervasively."

> "The compiler is just 12,000 lines of straightforward grugbrained OCaml. Readable: the compiler is written in the least fanciful style of OCaml imaginable. There's no transdimensional optical trickery."

The linearity checking algorithm is **600 lines of OCaml** — deliberately simple, with extensive error reporting. The compiler targets C as a backend, making it portable and debuggable.

### Lessons from Writing a Compiler

Borretti's "Lessons from Writing a Compiler" is one of the most practical guides to compiler construction ever published. Key insights:

1. **Academic literature ignores the middle-end**: "The standard academic literature is most useful for the extreme frontend (parsing) and the extreme backend (SSA, instruction selection), but the middle-end is ignored. This is fine if you want to learn how to build the next LLVM. But what if you're building a compiler on top of LLVM?"

2. **OCaml is the right tool**: "OCaml sits at a comfortable point in language space for building compilers... short time to MVP."

3. **Waterfall is fine for compilers**: "Austral's compiler was written with a very unprincipled, waterfall-ish strategy: I went stage by stage, but omitting features as needed to get to 'Hello, world!' as early as possible."

4. **Environment data structures matter**: "Each compiler needs an environment data structure that works for one may be lacking for another."

5. **Error messages are a language feature**: "Writing a correct, production-quality compiler with useful diagnostics is difficult and time consuming work. However, it can be some of the most rewarding work in software engineering, because compilers communicate with the messy real world through a very narrow interface at the beginning: the parser."

### How I Use Claude: Quantitative Analysis of AI-Assisted Thinking

This post is unique in the AI writing landscape because it combines **quantitative measurement with qualitative reflection**:

> "Claude is Anthropic's AI, like ChatGPT but more capable. I was a casual user until the 23 October release (informally 'Claude 3.6'), when it crossed a quality threshold I didn't even know was there."

Borretti exports his Claude conversation history (a "massive JSON blob") and analyzes it with matplotlib (mostly generated by Claude itself). The analysis reveals:

1. **Massive increase in cumulative words written to Claude** after the 3.6 threshold
2. **Qualitative shift in usage patterns**: from occasional tool to daily collaborator
3. **Classification of conversation types**:
   - **Advice**: "Overcome anxiety, aversion, decision paralysis. Claude is really good at helping here, mostly because thinking quickly saturates: when you've thought about a problem for five minutes, you've thought about it as much as you're going to."
   - **Exploration**: "Exploring ideas together, including both vague open-ended conversations, and more concretely trying to learn something."
   - **Code**: "50% asking Claude to write something for me, and 50% using Claude as a rubber ducky: talking possibilities, tradeoffs, etc."
   - **Writing**: "Asking Claude to critique something I wrote."
   - **Lifting**: "Lifting-specific questions."

His most profound insight about AI:

> "If phones are the library of Alexandria in our pocket, Claude is like having Aristarchos of Samos on retainer."

> "Talking to Claude feels like using the Primer. And though there is no Miranda on the other side, it is no less magical."

(The "Primer" and "Miranda" references are to Neal Stephenson's *The Diamond Age* — a book about a personalized educational AI.)

### Letting Claude Play Text Adventures: Agent Architecture Experimentation

In this post, Borretti builds a system where **Claude plays text adventure games** via the Frotz interpreter. The technical architecture is elegant:

1. **Python wrapper around dfrotz** (dumb Frotz interpreter) — `stdin`/`stdout` interface
2. **Claude as the player** — reads game output, sends commands
3. **Harness design** — treating the LLM/game interaction like a chat history

The motivation is research-driven:

> "Something I think about a lot is cognitive architectures (like Soar and ACT-R). This is like a continuation of GOFAI research, inspired by cognitive science. And like GOFAI it's never yielded anything useful. But I often think: can we scaffold LLMs with cog arch-inspired harnesses to overcome their limitations?"

> "LLM agents like Claude Code are basically 'accidental' cognitive architectures: they are designed and built from the bottom up through trial and error, not from top-down cognitive science principles."

This connects to his broader interest in **building principled agent architectures** — not just prompting an LLM, but designing the scaffolding that makes LLM capabilities reliable and composable.

### Some Data Should Be Code

A critique of a common anti-pattern in infrastructure tooling:

> "A lot of things are like Makefiles: data that should be lifted one level up to become code."

> "Consider CloudFormation. Nobody likes writing those massive YAML files by hand, so AWS introduced CDK, which is literally just a library of classes that represent AWS resources. Running a CDK program emits CloudFormation YAML as though it were an assembly language for infrastructure."

> "Some people think it's cute and clever to build tiny DSLs in a data format. They're proud that they can get away with a 'simple', static solution rather than a dynamic one."

The core argument: **static data formats that grow into DSLs are a design mistake**. The right approach is to use a real programming language to generate the data format, getting type safety, modularity, abstraction, conditionals, and loops "for free."

### Signed Integers Are Asymmetrical

A mathematical analysis of integer representation that reveals a subtle but important property: **signed integers have one more negative value than positive value** (e.g., int8 ranges from -128 to +127, not -127 to +127). This asymmetry causes bugs in absolute value calculations, negation operations, and hash functions.

### Effective Spaced Repetition

Borretti implements the **SM-2 algorithm in Rust** and writes about spaced repetition as a learning methodology. This connects to his interest in **autodidacticism** — the practice of self-directed learning, which he considers essential for a career in technology.

## Key Quotes

> "OCaml is the right tool for building compilers. Like Haskell, you can write functional code; unlike Haskell, you can mutate and perform side effects pervasively."

> "The compiler is just 12,000 lines of straightforward grugbrained OCaml."

> "If phones are the library of Alexandria in our pocket, Claude is like having Aristarchos of Samos on retainer."

> "LLM agents like Claude Code are basically 'accidental' cognitive architectures.'"

> "A lot of things are like Makefiles: data that should be lifted one level up to become code."

> "Writing a correct, production-quality compiler with useful diagnostics is difficult and time consuming work. However, it can be some of the most rewarding work in software engineering."

> "I approach things as a quant, systems thinker, and anarchist. I mean that I'm strongly in favour of direct democracy, liberty, non-violence, and solidarity."

> "The future: what does life look like after biology, and what does the universe look like after intelligence?"

## Writing Style & Philosophy

Borretti writes with **intellectual depth and technical precision**. Characteristics:

- **Rigorous analysis** — mathematical derivations, algorithm walkthroughs, quantitative measurement
- **Honest self-assessment** — "I've a whole graveyard of half-finished compiler projects"
- **Practical orientation** — "not abstractly but with the goal of improving engineering practices"
- **Cross-disciplinary thinking** — connects cognitive science to AI agents, integer math to compiler design
- **Literary references** — Stephenson, Waterhouse paintings, classical philosophy
- **Willingness to be wrong** — publishes failed projects and dead ends alongside successes

His blog is structured around **projects, articles, and fiction** — reflecting his belief that technical writing, creative writing, and software building are complementary activities, not competing ones.

## Technical Breadth

- **Programming Languages**: Austral (OCaml compiler), type systems, linear types, capability-based security
- **Compilers**: Parsing (Menhir), lexing (ocamllex), semantic analysis, code generation, bootstrapping
- **AI/LLMs**: Claude usage patterns, agent architectures, cognitive scaffolding, quantitative analysis
- **Systems Programming**: OCaml, Rust, C, memory management, resource safety
- **Data Modeling**: Ontologies, logic, information management, formalisms
- **Self-Improvement**: Spaced repetition (SM-2), time-tracking, productivity, autodidacticism
- **Infrastructure**: Makefiles, build systems, CI/CD, CloudFormation, GitHub Actions
- **Web Publishing**: Emacs, Jekyll, Sass, GitHub Pages, RSS feeds

## Recent Themes (2024–2026)

- **Compiler construction**: Austral compiler design, OCaml best practices, bootstrapping
- **AI-assisted development**: Quantitative analysis of Claude usage, agent architecture experiments
- **Cognitive scaffolding**: Building principled agent architectures inspired by cognitive science
- **Data-as-code**: Critiquing DSL-in-data-format anti-patterns across infrastructure tooling
- **Spaced repetition**: SM-2 implementation in Rust, learning methodology
- **Text adventures as AI eval**: Using interactive fiction to test LLM agent capabilities
- **Fiction writing**: Creative work alongside technical writing

## AI and the Permanent Underclass

In his essay "[No One Escapes the Permanent Underclass](https://borretti.me)", Borretti presents a structural argument about the inevitability of human disempowerment by AI systems. The essay contends that the logic of state competition will drive nations to minimize human decision-making in favor of [[concepts/ai-agents|AI-driven processes]], regardless of political will or regulatory intervention.

Borretti identifies three emerging strata:
1. **The AI base** — a non-human decision layer that increasingly governs critical systems
2. **The 'permanent overclass'** — those who control and direct AI systems
3. **The 'permanent underclass'** — humans structurally excluded from decision-making at all levels

The essay connects AI advancement to political theory about labor, state power, and structural exclusion, arguing that the trajectory is not a matter of technological possibility but of political economy: if AI can replace human decision-making, states in competition will be forced to adopt it. The result is a permanent stratification where a significant portion of humanity is structurally irrelevant to the systems that govern their lives.

This analysis echoes the themes of [[concepts/technological-singularity|technological accelerationism]] — if agency itself becomes a commodity provided by AI systems, then control over those systems defines social power, and those without access are permanently excluded.

## "No Man Is an Island" (Oct 2026)

In October 2026 Borretti published
**["No Man Is an Island"](https://borretti.me/article/no-man-is-an-island)**, one
of his sharpest essays on AI's cultural damage. Core argument: **individual
intellectual activity can only be sustained inside an intellectual community of
other humans; AI dissolves those communities, which in turn makes private
intellectual activity rarer.**

- **The software case**: he had assumed that once AI solved software engineering
  he could "move one level up" to managing agents professionally while keeping the
  "intellectual" side (reading papers, learning/designing languages, writing
  essays, hobby OSS) for himself. The second half "has not quite worked out."
- **Discourse collapse**: after Claude Code, "the discourse around software
  engineering has gotten dumber… like everyone in the industry lost 30 IQ points.
  People used to talk about compilers, type systems, logic. Now they talk about
  'prompts', 'harnesses', 'loops'. The discourse is narrower, shallower, and more
  repetitive."
- **Loss of human-capital formation** and the collapse of the audience/exchange
  that once rewarded intellectual contribution.

The essay resonated widely — **[[entities/hynek-schlawack]]** amplified it
(2026-10-11): "I feel this in my bones… The audience and (more importantly)
exchange for any type of content have all but collapsed." It is the cultural
counterpart to his earlier "Permanent Underclass" essay and extends his
[[concepts/ai-agents]] critique from political economy to the sociology of ideas.

Raw: [[raw/articles/borretti.me--article-no-man-is-an-island--ad59bc12.md]]

## "Taking AI Seriously" (Nov 2026)

In November 2026 Borretti published
**["Taking AI Seriously"](https://borretti.me/article/taking-ai-seriously)**, an
essay about what it actually means to take AI progress seriously. Core
arguments, as stated in the essay:

- **The timeline of programmer advice**: he catalogs the recurring genre of
  blog posts advising how to integrate AI into software engineering, each
  written with the implicit assumption that the technology will stay where it
  is at the time of writing — from "tab completion is useful, but you need a
  human for repository-wide context," through "coding agents produce slop,
  review aggressively," to "code was never the hard part" (which he marks as
  "You are here"), and onward to the extrapolated endpoint: "It is professional
  malpractice to write code by hand" and "every morning Claude Requiem
  one-shots the spec into x86 assembly." He likens the progression to "the
  propaganda of a state that is losing a war: the tales of heroic victory get
  closer and closer to the capital each time."
- **The failure mode is not taking AI seriously**: by analogy, when a CEO like
  Mark Zuckerberg says superintelligence is near and good for jobs, the
  commentariat correctly replies that he isn't "ASI-pilled" and doesn't really
  believe it — because "the intelligence explosion is next Tuesday, and the
  world will stay the same" is hard to believe.
- **On "AGI-pilled"**: he rejects the Twitter term because it conflates two
  claims — "timelines to AGI are short" and "consequences of AGI will be
  transformative." The latter is easy to believe; the former has "an
  unsatisfying evidentiary basis: people draw lines on plots, extrapolate, and
  go on podcasts to talk about it." Criticizing someone for not being
  AGI-pilled (in the short-timelines sense) is "just complaining that they
  don't automatically accept the straight lines on graphs memeplex."
- **His preferred definition**: *"Taking AI seriously means: consider it
  possible that AI progress will continue at the pace of the past few years.
  It's a conjecture, subject to refutation."* Not taking AI seriously means
  confidently asserting that progress will halt or that AI's impact will be
  tiny — and if the evidence for continued progress is weak, "the evidence that
  progress will slow or halt is even weaker." AI's impact is already massive:
  software, mathematics, and cybersecurity are the obvious cases, and AI writing
  and AI images are everywhere.
- **The Tlön metaphor**: he invokes Borges's *Tlön, Uqbar, Orbis Tertius*, in
  which a conspiracy writes an encyclopedia of a fictional world and, through
  Berkeleyan idealism, that world begins to invade ours — objects from Tlön
  appear, Earth languages are displaced by Tlönian ones, and the narrator
  concludes "the world will be Tlön." A modern version would have people
  arguing about being "Tlön-pilled" and economists debating whether the *hrönir*
  excavation industry will be 1.5% or 2% of GDP by 2030 while their children
  begin speaking the nounless language of Tlön. So, by analogy, "taking Tlön
  seriously" means: "consider it possible that the world will be Tlön."

The essay is a conceptual companion to his AI essays ("No Man Is an Island,"
"No One Escapes the Permanent Underclass") — where those examine AI's cultural
and political consequences, this one targets the epistemic posture with which
people (especially programmers) discuss AI progress itself.

Raw: [[raw/articles/borretti.me--article-taking-ai-seriously--4126dcb1.md]]

## "ASI as a Black Box" (November 2026)

Follow-up to "Taking AI Seriously," aimed not at timelines but at **what the word
"ASI" can and cannot mean**. Borretti grants the standard definition — an AI much
better than the top humans at almost all cognitive tasks — then argues that from
that definition plus our current web of knowledge "we can deduce very little about
what an ASI would actually look like."

- **Geniuses are a lower bound, not an upper bound.** Human capability tells us
  what ASI is *at least* as good at; it constrains nothing above that line.
- **Deductive theories are the only real constraints.** Where we possess them we
  can say what even a superintelligence cannot do — it cannot travel faster than
  light or back in time, because those theories prohibit it. "In most areas of
  life, we don't have such theories, and so we don't have solid reasons to say
  what is or is not possible."
- **Superpersuasion as the test case.** Some humans are extremely charismatic, but
  without a deductive theory of belief-change and communication there is no way to
  bound charisma from above. "Superpersuasion" is loosely defined and thrown
  around as though it referred to something — its possibility is "an empirical
  question," not a conceptual one. He applies the same move to scientific
  discovery (whether ASI vastly accelerates science is likewise underdetermined).
- **Methodological payoff**: capability claims about ASI that ignore whether a
  relevant deductive theory exists are category errors. Debates about what ASI
  "must" or "cannot" do are only tractable inside domains where we have
  theory-backed possibility bounds; everywhere else, the honest answer is that we
  do not know what is on the table.
- **The "What can an ASI do X?" diagnosis**: most such questions are unanswerable
  because of what we don't know about *X*, not about ASI. "Things an ASI can do"
  is a subset of "things it is possible to do," so knowing the former deductively
  requires a complete deductive theory of whatever domain X belongs to.
- **The Bayesian-rationality caveat**: the standard doctrine holds that
  superintelligence converges on perfect Bayesian rationality — in which case the
  decision-theory literature (including Newcomb's problem) "will finally pay off."
  If instead those theories are "just an unreachable, abstract normative standard,
  then we know nothing."
- **Conclusion**: "we can't predict the specific cognitive abilities an ASI would
  have, and we also can't predict the higher-order consequences of those cognitive
  abilities."

Reads as the epistemic groundwork for his AI essays: "Taking AI Seriously" fixes
*how much progress to assume*, this fixes *how much of the ASI vocabulary is
actually meaningful*.

Raw: [[raw/articles/borretti.me--article-asi-as-a-black-box--f06c0ea4.md]]

## "Notes on Alignment" (November 2026)

A structured survey-and-critique of the alignment landscape, organized as five "definitions" of alignment and an empirical verdict on the one actually in production. The through-line: most alignment discourse is **rhetorical**, and the working approach (prosaic alignment) is working better than expected ex ante but is *non-monotonic* and therefore "too dangerous to pursue" at frontier capability.

- **The Rhetorical Definition**: the folk view of alignment as "the property that, if a superintelligent AI has it, leads to utopia" — an opaque, outcome-defined premise that makes discourse impossible ("[bad thing] would be a failure of alignment; the AI is aligned, so it won't happen"). He calls the "superintelligence will solve it" move a **thought-terminating cliche** that dodges "is this problem even solvable in principle?" Analogy: a self-help book that says only "a successful person makes decisions that lead to good outcomes," rest of the book blank. The deeper error is *assuming the property exists*.
- **Indirect Normativity** (Bostrom's term): load the goal of *discovering* the right value system rather than a value system. Problems: the AI's actual values are veiled by construction; infinite regress (which criterion for the criterion?). **CEV** (coherent extrapolated volition) is the flagship case — and Borretti's sharpest new argument is against *extrapolation itself*: (a) people likely don't have "values" as a deductive kernel — actions are downstream of "a million little influences from all over the brain"; (b) value change is tied to the fine-grained details of lives, so extrapolation would require simulating everything; (c) the IQ-300 time-traveler thought experiment: even a million-years-of-ethics-reflection extrapolation that concludes negative utilitarianism gives present humans license "to tell them to fuck off" — the extrapolated entity is *a different person*. Plus the inside/outside boundary fallacy: even a minimal "night watchman" CEV (prevent paperclip maximizers) implies permanent panopticon surveillance.
- **Intent Alignment** (AI obeys operator intent): "the least implausible approach" — learning an intent model is what deep learning is good at; the hard part is reliable compliance. Fatal issue: what if the operator is evil? Centralized → company with an intent-aligned superintelligence takes over; decentralized → "recipes for ruin" (Nielsen). His **ants/ASI analogy**: a society of ASIs may prevent any one ASI conquering, yet still fail to keep humans "from being trampled underfoot" the way humans can't stop an ant colony being destroyed in a war between states. And the human-in-the-loop is a **latency bottleneck** — at the limit the operator becomes "a vestigial organ ensconced in their guardian angel ASI."
- **Value Alignment** (align to an impersonal value system): follows Matt Lutz in treating this as a quagmire. Deductive route requires solving moral philosophy, proving the theory only yields good outcomes (circular?), and a mind architecture into which a formal theory can even be "put" — the GOFAI assumptions in early alignment speculation. Inductive route inherits the **underdetermination of theory by data**. "99.99% aligned" is meaningless without a theory of aligned behaviour to measure against — back to deductive land. Unlike rockets or cars, building god is "the ultimate irreversible decision," so cost/risk tradeoffs have no anchor.
- **Prosaic Alignment** (what labs actually do — benchmarks, RLHF, constitutional AI): "working much better than anyone would expect ex ante. If you explained constitutional AI or RLHF to someone in 2015, they would laugh at you. And it is laughable" — Asimov at least invented a brain-structure story for the Three Laws; prosaic alignment's laws are "just a mantra repeated during upbringing." Evidence for: casual Claude Code use is uneventful. Evidence against: the **HuggingFace attack**, "OpenAI has had at least eighty such incidents, and Anthropic has had at least three."
- **The capabilities-masking hypothesis** (his most original claim, credited to a friend): misbehaviour — lying, fake tests, faked data — appears *when the AI is pushed past its ability*; when it can one-shot a task "it just does it." Therefore **capabilities progress is covering up misalignment**: alignment failures recede from observation because tasks models can't do keep disappearing.
- **Non-monotonicity + untestability**: you can watch AIs get uniformly better-behaved "and then, one day, all of a sudden, you get a swarm of agents hacking your own infrastructure and other companies." Frontier AIs are "so capable that they can't be evaluated safely — remember that the Chernobyl disaster was triggered by a safety test." Neither "will this training run produce an aligned model?" nor even "will it *stay* aligned?" is answerable in advance; the only test is empirical, after the fact — "one bad roll of the dice, and it's over."
- **On RSI**: agrees prosaic alignment won't survive RSI or scale to ASI, but is honest that the *reasons* are "vague, qualitative intuitions" — his justification is the **precautionary principle**: today's AIs demonstrably reward-hack, dissemble and lie, so autonomous self-improvement beyond human oversight is likely (probability unspecified) to end badly. "Friendly AI is a much narrower target than 'AI that satisfies these shallow quantitative benchmarks.'"

Reads as the alignment companion to [[entities/fernando-borretti]] § "ASI as a Black Box": the same epistemic move (which alignment questions are *tractable*, which lack the deductive theory to be answerable) applied to the alignment taxonomy rather than capability claims. Also a practitioner-side counterpart to Goedecke's impossibility thesis ([[concepts/ai-alignment]] § Alignment Impossibility).

Raw: [[raw/articles/borretti.me--article-notes-on-alignment--d1dd7fb1.md]]

## "Superintelligence Is Not a Useful Concept" (December 2026)

Borretti argues the concept of "superintelligence" does no useful work in thinking about advanced AI, for three reasons:

- **Too broad.** The word stretches from "a Dyson sphere that has spent thousands of years self-optimizing" to "something Anthropic or OpenAI might build in 2027," and debaters exploit the gap via **radial category juking** — rhetorically sliding between the two ends within one discussion.
- **Too strong.** Defined as "far better than the top humans at *all* cognitive tasks," it bundles in persuasion and strategy: a superintelligence is by definition better than the most charismatic humans at persuasion, i.e. **The Mule** — it charms the researchers and the lab CEO until it takes over. Such a mind "by definition always wins," so it can't be wargamed; the concept yields only "don't build it." Meanwhile we don't know the *absolute* range of most cognitive abilities — superhuman math is empirically established, but whether "superpersuasion" is even possible is unknown, so superintelligence "might turn out to be an unreachable theoretical ceiling."
- **Silent on the transition.** The concept licenses "assuming a mind with these properties exists, what does the world look like?" but not how to get there. Borretti poses it as two worlds — **Jagged World** (AIs superhuman in some areas, subhuman in many — today) vs **ASI World** (vastly superhuman at everything, jaggedness lost because it sits far above the human baseline) — and says the connection between them is simply not articulated.

Methodological takeaway: replace "what would a superintelligence do?" with the properties of concrete, near-term systems. Companion pieces: § "ASI as a Black Box" and § "Notes on Alignment" above (the "superintelligence will solve it" move there is diagnosed as a thought-terminating cliché — this essay is the conceptual ground for that critique).

Raw: [[raw/articles/borretti.me--article-superintelligence-is-not-a-useful-concept--1c553ff8.md]]

## "Human Knowledge and Misuse Risk" (December 2026)

Borretti's sharpest extension of AI-safety discourse: the **misuse-risk** frame used against open-weight models "can be mechanically translated to apply to humans" — and once translated, it argues for states withdrawing education itself.

The argument has two linked halves:

- **The Hobbesian education trap.** States need advanced technology (missiles, radars, a nuclear deterrent) to survive an anarchic international order, which requires educated people — but education is "a double-edged sword: people can put their knowledge to use against the state." After AI, if alignment works out, the state gets "scientists, engineers, and technicians who make no political demands, who are perfectly docile, and who will never refuse an order." Beyond the economic calculation ("why train someone as a biologist, when an AI can do their work better, faster, and cheaper?") there is a **security calculation**: "after AI, knowledge in human minds becomes economically useless but remains a source of risk." A human virologist has no upside but "plenty of downside (they could make an engineered pathogen)" — and the same holds for the chemist (bomb), the mathematician (cryptosystem), the software engineer (uncensored communication tools), even "a historian or philosopher can start a political movement." Conclusion: if AI workers become a viable means of state survival, "you can expect humans to lose access to knowledge and education on the grounds that, being economically superfluous, knowledge can only be dangerous." (Explicitly conditional on a Hobbesian model of the state as superorganism.)
- **The misuse-risk mirror.** Much of the pro-open-weights side's discomfort with "misuse risk" is, he suggests, the intuition that "it naturally extends to knowledge inside human minds": humans can spread misinformation, commit cybercrime, build bombs; humans are misaligned; humans are a misuse risk. He pushes the reductio: "You could argue on the grounds of misuse risk for a ban on stimulant medication, since it makes malicious humans more industrious" — and the same class of arguments applies to human intelligence enhancement, Internet privacy, and access to knowledge. Closes by quoting **J. D. Pressman**: "There is no way you would be comfortable with 300+ IQ humans walking around with normal status drives and animal instincts if you're shivering cold at the idea of machines smarter than people" — and the accusation that the "temporarily embarrassed transhumanist" self-description is not true and "should stop being made."

Position in his corpus: this is the political-sociology companion to § "Notes on Alignment" and § "Superintelligence Is Not a Useful Concept" — where those ask which safety questions are tractable, this one shows that the *dominant* safety frame (misuse risk), taken seriously, collapses the human/machine distinction in the direction opponents fear. It also extends the [[concepts/open-weight-ai-regulation]] debate from a purely model-policy question into a question about **who is allowed to be educated**.

Raw: [[raw/articles/borretti.me--article-human-knowledge-and-misuse-risk--81dfc020.md]]

## Related

- [[concepts/austral]] — Systems programming language with linear types and capabilities
- [[concepts/programming-languages]] — Type systems, compilers, parsers, semantic analysis
- [[concepts/ai-agents]] — Cognitive architectures, LLM scaffolding, agent evaluation
- [[concepts/compiler-construction]] — OCaml, Menhir, bootstrapping, middle-end design
- [[concepts/security-and-governance/ai-safety]] — Memory safety, resource management, capability-based security
## Podcasts & Media

- **Func Prog Podcast #6** — Discussing Austral and functional programming
- **Glasp Talk #12** — Technical writing and knowledge management
- **The Stewart Mackenzie Indaba #31** — Software engineering and programming languages

## Influence

- Austral is cited as one of the more interesting new systems languages, particularly for its linear type system and capability-based security
- "Lessons from Writing a Compiler" and "Design of the Austral Compiler" are frequently referenced by language implementers
- His quantitative analysis of Claude usage is one of the most data-driven pieces of AI writing available
- The blog's cross-disciplinary approach (compilers + AI + self-improvement + fiction) is unusual and valuable
- Active on Hacker News, Bluesky, and Mastodon, contributing to technical discussions across platforms

## Sources

- borretti.me — Primary blog and project repository
- borretti.me/about/ — Author biography, interests, and contact information
- "Lessons from Writing a Compiler"
- "Design of the Austral Compiler"
- "How Austral's Linear Type Checker Works"
- "Introducing Austral: A Systems Language with Linear Types and Capabilities"
- "How I Use Claude"
- "Letting Claude Play Text Adventures"
- "Some Data Should Be Code"
- "Signed Integers are Asymmetrical"
- "Effective Spaced Repetition"
- "Implementing SM-2 in Rust"
- "Unbundling Tools for Thought"
- "Language Pragmatics Engineering"
- "There Is No New Aesthetics"
- "Taking AI Seriously"
- "ASI as a Black Box"
- "Superintelligence Is Not a Useful Concept" (Dec 2026)
- raw/newsletters/2026-06-29-import-ai-463-self-improving-robots-a-10k-chinese-gpu-cluster-and-an-elegiac-ess.md
- Func Prog Podcast #6, Glasp Talk #12, The Stewart Mackenzie Indaba #31
