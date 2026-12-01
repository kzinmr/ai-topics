---
title: "Contributor Pledge"
type: entity
aliases:
  - contributorpledge
created: 2026-12-01
updated: 2026-12-01
tags:
  - open-source
  - community
  - ai-generated-code
  - supply-chain
  - developer-tooling
  - agent-safety
sources:
  - raw/articles/nesbitt.io--2026-11-30-the-contributor-pledge-html--fe2fdf2c.md
---

# Contributor Pledge

A public, individually-signed commitment (launched **November 30, 2026**) to eight norms around contributing to open source, created as a maintainer-side countermeasure to low-effort and AI-generated pull-request flooding. Initiative of the **Software Stewardship Lab**, **ecosyste.ms**, and the **Open Source Pledge**; created by [[entities/andrew-nesbitt]] with Vlad Miricioiu. Site: [contributorpledge.com](https://contributorpledge.com) (open source, `stewardshiplab/contributorpledge` on GitHub).

## Origin

Nesbitt was preparing **24 Pull Requests** (his December event since 2012, encouraging PRs to open source ahead of Christmas) when he realized "a pull request is now quick to generate and as slow as ever to review" — and the maintainers on the receiving end never signed up for any of it. Instead of just encouraging thousands of PRs, he opened a PR on the 24 Pull Requests site itself adding contributor guidelines (read the contributing rules, send only tested changes) that every signed-in user must agree to. He and Vlad Miricioiu (Software Stewardship Lab, author of Open Source Pledge's "How to Respectfully Contribute to Open Source") generalized it into a standalone, year-round pledge: **the individual version of the Open Source Pledge** — a public commitment about maintainers' *time* in place of money (member companies there commit to paying maintainers ≥$2,000/year per developer employed).

## The eight commitments (v1.0.0)

1. **Read the rules** — respect `CONTRIBUTING.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`.
2. **Make meaningful changes** — contribute to help people, not to promote yourself.
3. **Quality over quantity** — tested changes, attend to CI and review feedback, one open PR per project.
4. **Research before coding** — check the change fits the project's direction and hasn't been discussed already.
5. **Prioritise projects I use** — projects you use and know come first.
6. **Follow the LLM guidelines** — follow each project's AI policy, disclose where required, and **be able to explain all code you submit**.
7. **No rush to merge** — be patient, respect the maintainer's decision.
8. **Respect volunteers** — be mindful of maintainer workload, avoid adding to burnout.

Notably only one of eight commitments is LLM-specific, and it mandates only following the project's own policy — the other seven, Nesbitt notes, "are things I could have told a 24 Pull Requests participant in 2012." Generated PRs multiplied volume, but claim-then-go-silent issue squatting and contribution-graph typo fixes predate LLMs.

## Mechanics

- **Signing**: GitHub OAuth or email link; GitLab/Codeberg/Gitea.com profiles verified via a one-time code in the public profile. Signatures public, emails private — pseudonymous contributors can sign under a forge handle alone.
- **Verification**: public lookup page and a **JSON API** (paste a profile URL → signed or not). Pledge text is versioned in the repo; wording changes via pull request.
- **Adoption**: maintainers link it from their contributing guide (encouraged or required); an optional **GitHub App** adds a per-PR check showing whether the author signed. 24 Pull Requests requires all participants to agree this year.
- **vs. vouching**: some maintainers use vouching (an insider must endorse newcomers). Works for established communities but gates newcomers who lack an endorser; the pledge is open to first-time contributors, and a project can use both. On violation, the maintainer replies with a link to what the signer agreed to.
- **Open problem**: moderation — what happens when a signer breaks a commitment is undefined; maintainers are invited to file issues with ideas.

## Assessment

The pledge is a **social-norm layer** on top of the technical defenses catalogued elsewhere in this wiki (install-script allowlists, provenance/attestation, AI-disclosure policies): it prices contributor intent rather than code legitimacy, and its "be able to explain all of the code you submit" clause is one of the clearest community-level formulations of the human-accountability standard for AI-generated contributions. Watch: whether it becomes a de-facto gate on GitHub PRs the way DCO sign-offs did, and whether moderation ever gets a mechanism.

## Related Pages

- [[entities/andrew-nesbitt]] — co-creator; package-management/security writer
- [[entities/anthropic]] — companion case in maintainer-side defenses: Claude Ship policy-scoped review approval
- [[concepts/ai-slop]] — the low-effort-content background
- [[concepts/ai-generated-code-policies]] — governance rules for AI-authored contributions (Godot ban case)
- [[concepts/ai-code-provenance-in-open-source]] — technical complement
