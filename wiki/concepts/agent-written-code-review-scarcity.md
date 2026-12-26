---
title: "Agent-written code and the scarcity of review judgment"
type: concept
created: 2026-12-26
updated: 2026-12-26
tags:
  - code-review
  - coding-agents
  - open-source
  - ai-generated-code
  - software-quality
  - technical-debt
  - community-project
  - ai-dependency
  - governance
sources:
  - raw/articles/maskray.me--blog-llvm-and-dune--4a2972ff.md
related:
  - "[[entities/fangrui-song-maskray]]"
  - "[[concepts/llvm]]"
  - "[[concepts/intellectual-debt]]"
---

# Agent-written code and the scarcity of review judgment

Fangrui Song (MaskRay)'s essay **"LLVM and Dune"** (26 Dec 2026, maskray.me) uses Frank Herbert's
Dune as an analytical frame for what coding agents do to large open-source projects'
**governance and maintainer pipeline**. It is the wiki's clearest statement of a thesis distinct
from the individual-skill literature ([[concepts/intellectual-debt]],
[[concepts/sre-deskilling]]): the risk is not that programmers get worse, but that **the pipeline
that produces reviewers-and-then-maintainers stops producing them**, and that the shared upstream
itself fragments.

## The setup: cheap code, no reference oracle

Coding agents have made writing code extremely cheap — Song's own evidence: he **rewrote the ELF
linker out-of-tree with agents and it runs much faster**, because `ld.lld` plus an output-comparison
test suite means the code never has to be read line by line. But **most of LLVM has no such
reference to check against. The only safeguard is people who understand the code.**

Historically, a rewrite's miscompiles converged: someone understood the code and each fix was one
bug fewer. **Code nobody has read is different** — the fix may be another patch nobody understands,
and the process may never converge; a miscompile might surface months later in someone else's
product.

> "Once code is cheap, what's expensive is judgment."

## The spice analogy: judgment as the scarce input

LLVM's spice is the judgment of the few people who really know the field: whether a patch causes
trouble months from now, whether it helps or hurts the project as a whole. Two sharpenings:

- **Patches don't lack *reviewers*, they lack *project-level* reviewers.** At many companies their
  own people write, approve, and merge their own patches. "What's lacking is people who review on
  behalf of the whole project. Being useful to your own product and making LLVM better are two
  different things."
- **Reviewers grow slowly, like sandworms.** You write patches, get reviewed, come to know a module
  inside out — years per module. Cheap code is the Fremen's water that poisons sandworms: **when a
  newcomer's patch comes from an agent, the review comments no longer teach a person.** The
  apprenticeship channel — being reviewed — silently closes.

## Synthetic spice: agent review depletes the maintainer pipeline

Tleilaxu mass-produced spice made Arrakis dispensable; **agent review may be LLVM's synthetic
spice.** It catches plenty of mistakes — the real consequence is that "there is even less reason
for anyone to raise sandworms. Maintainers grow out of reviewers: when this generation steps down,
no one will take over, **and no one will be qualified to say the agent is wrong.**" That last
clause is the core failure mode: a project whose only check on agents is agents has lost the
external oracle required to detect systematic agent error.

(Note the tension with Song's own practice: he publishes agent-written, agent-measured experiments
like the MLIR-free ClangIR branch — see [[entities/fangrui-song-maskray]]. His position is not
anti-agent; it is that agent *output* is safe where an oracle exists (lld + test suite) and unsafe
as a substitute for agent *judgment* where none does.)

## The Scattering: fragmentation as insurance — at a price

Later-Dune backdrop: humanity disperses with no center to depend on. LLVM may be heading the same
way — companies already write/approve/merge their own patches; next each maintains its own
implementation, sharing only file formats and tests, perhaps not even the IR. Song weighs both
directions honestly:

- **Pro-scattering**: today one unread, unchecked rewrite merged upstream hits everyone at once;
  after the Scattering it harms only one House. Fragmentation is insurance.
- **Anti-scattering**: today one miscompile fix benefits everyone; after, the same bug is fixed
  many times over.
- The Bene Gesserit lesson: they refused to rely on synthetic spice alone, carrying off the last
  sandworm — i.e., **keeping the source of real judgment, at whatever cost.**

## The "Golden Path" prescription: move shared things into contracts

If LLVM has a Golden Path, it is **not** preserving a unified upstream. It is using the remaining
time while LLVM is still the center to move what is shared **out of a single implementation and
into contracts**: IR semantics, file formats, implementation-independent tests, verification tools —
so that after fragmentation, implementations can still be checked against one another. (Echo of
"without a reference oracle, no rewrite converges": the oracle must become a *specification*, not a
binary.) Tests and verification tools one person can start; a specification needs everyone's
acceptance — "but someone has to write it first."

The constraint that makes it hard: Leto II could enforce the Golden Path because nobody could leave
for 3,500 years. **LLVM can't hold anyone back** — no one can tell the Great Houses "if you touch
the common parts, approval by your own people doesn't count"; they would simply walk. The essay
ends: "When that day comes, each House will be holding a body of code that nobody has read through,
with no way to check one against another."

## Position in the wiki's literature

| Page | Level of analysis | This page adds |
|---|---|---|
| [[concepts/intellectual-debt]] / [[concepts/sre-deskilling]] | Individual skill atrophy | **Pipeline** atrophy: who becomes a maintainer |
| [[concepts/agent-generated-software]] | Code quality/velocity | What *replaces* code as the scarce input: judgment |
| [[concepts/shadow-ai-governance]] | Per-org agent policy | **Cross-org OSS governance** and upstream fragmentation |
| [[concepts/ai-generated-code-open-source]] | Economics of AI code | Dependence on unowned shared infrastructure vs Houses |

## Assessment

- **Strongest claim**: the apprenticeship mechanism ("review comments no longer teach a person") —
  it identifies a *specific, observable* channel through which agent-written contributions remove
  the training ground for future reviewers, independent of any claim about AI capability.
- **Contested/untested**: the Scattering trajectory is a prediction, and Song himself grades it
  "Whether it's worth it, I can't say." No data yet on whether company-internal patch flows
  actually detach from upstream.
- **Actionable**: the contracts prescription (specs, implementation-independent tests, verifiers) is
  the one part individuals can start today, and it dovetails with the same-author's
  oracle-based methodology in the ClangIR experiments.

## Related Pages

- [[entities/fangrui-song-maskray]] — author entity page
- [[concepts/llvm]] — the subject project
- [[concepts/intellectual-debt]] — individual-level counterpart
- [[concepts/agent-generated-software]] — code-quality literature this extends to governance
