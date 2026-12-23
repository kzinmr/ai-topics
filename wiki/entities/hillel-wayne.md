---
title: Hillel Wayne
type: entity
aliases: [buttondown-com-hillelwayne, computer-things-newsletter]
created: 2026-04-10
updated: 2026-12-23
tags:
  - person
  - blogger
  - formal-methods
  - software-engineering
  - testing
  - agentic-coding
sources:
  - raw/articles/buttondown.com--hillelwayne-archive-my-challenge-to-everyone-making-tla-mode--7a33a42a.md
---


# Hillel Wayne

| | |
|---|---|
| **Blog** | [hillelwayne.com](https://hillelwayne.com) |
| **Newsletter** | [Computer Things](https://buttondown.com/hillelwayne) |
| **TLA+ Guide** | [learntla.com](https://www.learntla.com/) |
| **Projects** | [hillelwayne.com/projects](https://hillelwayne.com/projects/) |
| **Role** | Formal methods consultant, researcher, and educator |
| **Known for** | Practical TLA+, Learn TLA+, The Crossover Project, formal methods advocacy |
| **Bio** | Software engineer and researcher specializing in formal methods for businesses. Based in Chicago. Author of *Practical TLA+*, *Logic for Programmers* (in progress), and *Computer Things* newsletter. Runs the free [Learn TLA+](https://www.learntla.com/) guide. |

## Core Ideas

Hillel is a **formal methods practitioner** who bridges the gap between academic formal verification and practical software engineering. Unlike most formal methods advocates who focus purely on theory, Hillel emphasizes **accessibility, empirical evidence, and real-world applicability**. His work consistently demonstrates that formal techniques can catch critical bugs before implementation, reduce software friction, and improve system design — without requiring a PhD in mathematics.

### Formal Methods as Practical Tooling

Hillel's core thesis is that formal methods should be **usable by working developers**, not just researchers. He approaches this through multiple vectors:

- **TLA+ (Temporal Logic of Actions)** — Developed by Leslie Lamport (Turing Award winner). Hillel uses TLA+ to model and verify concurrent and distributed systems before writing code. He has written extensively on applying TLA+ to real-world problems: database migrations, message queues, goroutine concurrency, adversarial systems, and state machine composition.
- **Alloy** — A structural modeling language for software design. Hillel advocates Alloy for specification refinement and has written about common pitfalls ("Don't let Alloy facts make your specs a fiction") and the evolution of Alloy 6's temporal logic.
- **Z3/SMT Solvers** — Uses Microsoft's Z3 theorem prover for constraint solving and verification. His recent work includes practical scripts for verifying system properties.
- **MiniZinc** — Constraint modeling language for optimization problems.
- **PRISM** — Probabilistic model checking for systems with uncertainty.

### The Learn TLA+ Initiative

Hillel maintains [learntla.com](https://www.learntla.com/), a **free, comprehensive online guide** to TLA+ designed to be accessible to developers without formal mathematics backgrounds. Key design principles:

- **Progressive disclosure**: Starts with basic operators and gradually advances to temporal logic, action properties, and module systems
- **Interactive exercises**: Each lesson includes problems to solve, with show/hide answers
- **Real-world examples**: Bank transfer systems, database migrations, message queues — not abstract mathematical puzzles
- **Community maintained**: Open to contributions and corrections from readers

The guide serves as the free companion to his book *Practical TLA+*, which he explicitly notes "costs $26" and that no matter how good he makes it, "it's never going to have the reach of a free resource."

### Books & Publications

- ***Logic for Programmers*** (2026, content-complete) — A book teaching the mathematics of boolean logic and its application to programming: refactoring code, property-based testing, contracts, subtyping, formal verification, database theory, decision tables, Alloy specification, TLA+ system design, SMT solving, and logic programming. Currently in copyediting, available as beta with 20% discount.
- ***Practical TLA+*** (2018) — Comprehensive resource on TLA+ programming with rich examples. Covers operators, logic, functions, PlusCal, models, concurrency, and real-world case studies. Spiritual successor to Learn TLA+.
- ***Computer Things, 2020*** — Compilation of newsletter essays (98,000 words, 330 pages) on the history and culture of software engineering. Topics include Donald Knuth's "Literate Programming," message passing, and how learning math helps with programming.
- ***Graveyard*** — Four abandoned essays, published as a test of self-publishing.

### The Crossover Project (2019–2021)

Hillel conducted an ambitious research project to answer: **Is software engineering really engineering?** He interviewed 17 "crossovers" — people who worked professionally as both traditional engineers and software developers. Key findings published in three essays:

1. **"Are We Really Engineers?"** — 15 of 17 crossovers said yes, software development is engineering. The gap between "software craft" and "software engineering" is smaller than between "electrician" and "electrical engineer" in other fields. We are separated from engineering by *circumstance, not by essence*.
2. **"We Are Not Special"** — Comparing constraints of software work to traditional engineering, finding they're actually not that different in the end.
3. **"What Engineering Can Teach (and Learn from) Us"** — Principles of engineering that software has yet to fully adopt, and innovations software has made that could revolutionize other fields.

This work was presented at multiple conferences including GOTO Chicago (2019), Deconstruct (2019), JAX (2022), DDD Europe (2024), and QCon (2026).

### Testing Philosophy: Beyond Examples

Hillel advocates moving beyond example-based testing to more rigorous approaches:

- **Property-based testing** — Testing general properties rather than specific inputs. His essay "Finding Property Tests" provides practical guidance on discovering useful properties.
- **Metamorphic testing** — Testing relationships between inputs and outputs rather than absolute correctness. His "Metamorphic Testing" essay explores this underused technique.
- **Contract programming** — Pre/post conditions and invariants as executable specifications.
- **Cross-branch testing** — Testing behavior across different code branches systematically.
- **"Software correctness is a lot like flossing"** — Nobody does it until something goes wrong, then everyone claims they've been doing it all along.

### Software Friction & Hierarchy of Controls

Recent work focuses on practical approaches to reducing software defects:

- **"Software Friction"** (May 2024) — On the cognitive and operational costs that slow down development.
- **"The Hierarchy of Controls"** (Mar 2025) — A framework for preventing production incidents, modeled after industrial safety hierarchies: elimination, substitution, engineering controls, administrative controls, and PPE. Argues for systematic, layered approaches to preventing developers from "dropping prod."
- **"Composing TLA+ Specifications with State Machines"** (Jun 2024) — Practical techniques for building complex specifications from simpler, composable state machines.
- **"Don't let Alloy facts make your specs a fiction"** (Apr 2024) — Warning about how over-constraining specs with facts can hide real bugs by eliminating the behaviors you're trying to test.

### Developer Tooling & Workflow Automation

Hillel is deeply invested in practical tooling that improves daily developer experience:

- **AutoHotKey** — Wrote extensive guides on learning AutoHotKey by stealing his scripts. Advocates for workflow automation as a force multiplier.
- **Neovim/Lua** — Published "A Neovim Task Runner in 30 lines of Lua," demonstrating that custom tooling doesn't require complex setup.
- **Vim tricks** — Regularly shares productivity techniques for Vim users.
- **Decision tables** — Advocates using decision tables to systematically enumerate and test complex conditional logic.

### Historical & Cultural Analysis

Hillel frequently explores the history of computing to inform modern practice:

- **"Alan Kay Did Not Invent Objects"** (May 2019) — Correcting the historical record on object-oriented programming.
- **"A Very Early History of Algebraic Data Types"** (Sep 2025) — Tracing the origins of ADTs through computing history.
- **"That Time Indiana Almost Made π 3.2"** (Mar 2023) — The famous (and apocryphal) π bill story.
- **"10 Most(ly Dead) Influential Programming Languages"** (Mar 2020) — Surveying languages that shaped modern computing.
- **"Software Mimicry"** (Jul 2022) — How software patterns evolve through imitation and adaptation.

### Open Invitation & Community Engagement

Hillel maintains an **open invite** for anyone to email him with questions about:
- Empirical data on software practices
- General software history
- TLA+ and Alloy questions
- How to start with formal methods
- Essay and conference proposal review

He explicitly states: *"Don't feel like you have to trade me something if you only have questions. I'm just happy to help!"*

### Formal Methods Theater (December 2026)

As AI labs prove C code and formalization becomes cheap, Wayne warns of **formal methods theater** — performative verification that makes software no safer, analogous to security theater. His diagnostic checklist for teams that adopted TLA+/Lean purely because agents can now do the "hard-boring" parts:

- Defaulting to TLA+/Lean without evaluating fit (specs that P or nuXmv would handle better = following hype, not tooling judgment)
- "Proving" a bug by reimplementing the system in Lean and asserting `my_add(2,3) != 5` — laundering a unit test through formal methods
- Cannot read your own spec (the AI wrote the whole thing without human guidance)
- Cannot answer "what if the spec doesn't match the code?" — never encountered the question at all
- Cannot describe what "correct" means after claiming to prove it
- Tons of weak *unit properties* (trivially refutable in one step) — a surefire sign everything was outsourced to AI, which is still bad at writing good properties
- Cannot state the environmental assumptions the proof relies on, violating the fundamental equation `(Spec && Assumptions) => Properties`
- Skipping tests on proven-correct code (assumptions fail in practice, wrong spec, broken interaction, unusable performance)
- Believing code is proven because the AI *said* it proved it — trading software formalization for the twin problems of AI correctness and AI alignment

His caveat: these are indicators, not proofs of malpractice — an expert can use each responsibly, but on sighting them he assumes the author is performing for the Twitter audience. See [[concepts/formal-methods]], [[concepts/formal-verification-llm-agents]].

Source: `raw/articles/buttondown.com--hillelwayne-archive-formal-methods-theater--b497bfba.md`

## The 22 Model Checkers of 2026 — a challenge to vibe-coded TLA+ checkers (Dec 2026)

> **Primary source**: ["My challenge to everyone making TLA+ model checkers"](https://buttondown.com/hillelwayne/archive/my-challenge-to-everyone-making-tla-model-checkers/) — raw: [[raw/articles/buttondown.com--hillelwayne-archive-my-challenge-to-everyone-making-tla-mode--7a33a42a.md]]

Wayne opens with a running gag — "*Sir, another vibe-coded TLA+ model checker has appeared — Andrew Helwer, every three days now*" — and then states the number that makes 2026 a genuine discontinuity: **at the start of 2026 there were two TLA+ model checkers, TLC (the official one shipped with the tools) and Apalache. One week before the end of 2026, there are 22.** Many claim to check specs **100× faster than TLC; one claims 4,500×.**

**Why the speedups are unsurprising, and why they are also a trap.** Wayne is not impressed by the numbers: TLC is "a Java program from 1997," heavily optimized already, and **"agents are *very* good at hill-climbing on performance."** The real constraint is that hill-climbing is only possible if you already know the new checker is *correct* — and the agents establish correctness by **differential testing against TLC on the same spec**. That single design choice, in his read, "makes all of the new checkers less interesting to me, because **they can only do what TLC does *faster***." Anything TLC cannot check stays uncheckable no matter how many cores the rewrite throws at it. He also flags the incentive structure: no existing spec uses the missing features, so "people (except me) aren't going to change their model checker just to get `-+->`."

**The challenge list — features TLC does not support:**

- **`\EE` (existential quantification over state functions) / refinement** — the feature he most wants and possibly the hardest. Standard TLA+ refinement requires the author to *write out the refinement mapping* by hand (`THEOREM Spec => Abstract!Spec` with explicit substitutions). With `\EE` one can instead write `THEOREM Spec => \EE foo : Abstract(foo)!Spec` — *there exists* a `foo` making the implementation refine the abstraction. Wayne's listed payoffs: refine only part of a large system (an abstract "interaction spec" plus several detailed "component" specs); add verification machinery such as auxiliary variables and monitors to abstract specs without reimplementing them in every refinement; and model **encapsulation and private variables**. He expects it to be "a computational nightmare to check, which is why TLC doesn't have it" — and answers in advance: "if you're advertising 100x speedups then you can afford a 50x slowdown on one really cool feature."
- **`-+->`** ("G is true at least one state longer than F is true") — an obscure operator that barely appears outside Lamport's *Specifying Systems*, useful for open temporal specifications and for **differentiating machines from environments**. Two traps he supplies for implementers: it is defined between *temporal* formulas (so `F -+-> []<>G` is legal), and it does not "reactivate" when F toggles, which is why it cannot be replaced by `[][F => G']_v`.
- **Reals and real time** — real numbers are in TLA+'s *semantics* (`1.2 / 3.5` passes the syntax checker) but TLC cannot evaluate them, which "is kind of a problem for automatically translating code to TLA+, since the only numbers you can use are integers." Adding floats means reimplementing IEEE 754 (he notes that at least can be done at the library level); TLA+ also ships a real-time standard module for constraints like "X within five seconds of Y," enabling bounded liveness. Expect both to explode the state space.
- **A wider range of ordinary equations** — cases that are formally equivalent to what TLC checks but crash it. `[]<><<A>>_v` works; `<><<A>>_v` ("every trace has *at least one* A action that changes v") does not. `[][counter' >= counter]_vars` works; the same formula guarded by an initial-state condition (`OnlyIncConf => ...`) does not. And `x' = x + 1 /\ x' > x` checks while the identical-in-meaning `x' > x /\ x' = x + 1` crashes TLC — "this puts an unfortunate ordering on the conjuncts." Wayne's verdict on these: "There's no reason, aside from developer opportunity cost, that it couldn't be checked!"

**Andrew Helwer's wishlist** (Wayne asked him directly, since they use TLA+ differently): checking `ENABLED Next^+ /\ P` for **reachability properties** (requiring action composition and recursive actions, `Next^+ == Next \/ Next · Next^+`); **linting that a fairness formula is machine-closed**; and **monotonic data types**, which would be a checker extension rather than TLA+ proper. Wayne adds his own asks — liveness checking on symmetry sets, and ordinal symmetry.

**Won't happen**: unbounded `CHOOSE` and quantification over infinite sets — "technically part of the TLA+ specification, but... they're infinite." His summary of why the hard list is hard: **"you can't just use 'matches TLC' as your correctness criteria."**

**Bonus — against the "proofs will replace model checking" argument.** Wayne's rebuttal is a concrete **Antithesis** experiment: they proved a **Raft model with 1.6 million states for ~$1,200 in API tokens and several hours of wall time**. Model-checking the same model in a tenth of a second would allow **500 check-debug-fix rounds for one minute of delay** to the eventual formal proof — and since "you can only prove correct things that *are* correct," it is worth confirming the spec isn't horribly broken before paying for proofs.

See [[concepts/formal-methods]] (The 2026 TLA+ checker explosion) for the placement of this incident in the AI × formal-methods argument.

## Key Quotes

> *"I deeply, deeply believe in the value of interdisciplinary dialogue. If software is like engineering, then we can learn from their mistakes — and they can learn from ours."* — on The Crossover Project

> *"Software correctness is a lot like flossing. Nobody does it until something goes wrong, then everyone claims they've been doing it all along."*

> *"Don't let Alloy facts make your specs a fiction"* — on the danger of over-constraining formal specifications

> *"We are separated from engineering by circumstance, not by essence, and we can choose to bridge that gap at will."* — Are We Really Engineers?

## Related

- [[concepts/formal-methods]] — Mathematical techniques for verifying software correctness
- [[entities/john-d-cook-applied-mathematics-consulting]] — Applied mathematician sharing interest in formal methods and AI reliability
## Sources

- [Hillel Wayne's Blog](https://hillelwayne.com) (2017–present)
- [Computer Things Newsletter](https://buttondown.com/hillelwayne)
- [Learn TLA+](https://www.learntla.com/)
- [Practical TLA+](https://www.hillelwayne.com/post/practical-tla/)
- [The Crossover Project](https://www.hillelwayne.com/tags/crossover-project/)
- [Projects Page](https://hillelwayne.com/projects/)
- [Talks](https://www.hillelwayne.com/talks/)
- [Logic for Programmers](https://leanpub.com/logic/)
