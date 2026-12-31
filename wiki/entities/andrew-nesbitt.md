---
title: "Andrew Nesbitt"
tags: [person]
sources: [raw/articles/nesbitt.io--2026-08-04-brew-install-actions-checkout-html--7762f317.md, raw/articles/nesbitt.io--2026-08-13-supplier-security-questionnaire-html--5f6fc9cf.md, raw/articles/nesbitt.io--2026-10-23-one-small-bug-html--9b2510ec.md, raw/articles/nesbitt.io--2026-10-24-this-week-in-package-management-html--b6c5a952.md, raw/articles/nesbitt.io--2026-10-30-signing-and-attestations-across-package-registrie--fb28e540.md, raw/articles/nesbitt.io--2026-11-07-this-week-in-package-management-html--37800db7.md, raw/articles/nesbitt.io--2026-11-14-this-week-in-package-management-html--06956290.md, raw/articles/nesbitt.io--2026-11-21-this-week-in-package-management-html--280f8438.md, raw/articles/nesbitt.io--2026-11-28-this-week-in-package-management-html--d0529bfd.md]
created: 2026-04-24
updated: 2026-12-31
type: entity
---


# Andrew Nesbitt

**URL:** https://nesbitt.io
**Blog:** nesbitt.io
**Twitter/X:** @teabass
**GitHub:** @andrew
**Company:** Ecosyste.ms, Octobox
**Location:** Bristol, UK
**Flagship Creation:** Ecosyste.ms — the largest open dataset of OSS metadata (packages, repositories, dependencies)
**Notable Package:** node-sass — 1.3B+ downloads
**Podcast Host:** The Manifest (manifest.fm) — dedicated entirely to package management

---

## Overview

Andrew Nesbitt is one of the most focused specialists in the open source ecosystem: he has spent the last decade thinking almost exclusively about **package management, dependency graphs, and software supply chain security**. His work at Ecosyste.ms has built the largest open metadata dataset tracking packages, repositories, and dependencies across every major ecosystem. His GitHub profile description is famously straightforward: *"I've spent the last decade thinking about package management and git."*

Nesbitt's intellectual contribution is not in building flashy tools but in **mapping and understanding the hidden infrastructure** that underlies all of software development. Ecosyste.ms catalogs 11.4 million packages, 262 million repositories, and 22 billion dependencies — a scale that makes it the definitive lens through which to understand how open source actually works.

His approach is characterized by **observational rigor**: he collects data, identifies patterns, and draws conclusions that challenge conventional wisdom. His podcast *The Manifest* is the only audio program dedicated entirely to package management, and he has appeared on The Changelog, Sustain, CHAOSScast, Open Source Security, and more. He is a vocal participant in OpenSSF, Alpha-Omega, CycloneDX, and CHAOSS communities.

Nesbitt's writing has become notably more prolific and philosophically rich in 2025–2026, exploring not just the technical but the **psychological and structural dimensions** of open source — from dependency confusion attacks via LLMs to guided meditation for developers stressed about their dependency trees.

---

## Timeline

| Date | Event |
|------|-------|
| 2008-02-27 | Joins GitHub (early adopter, 166 public repos) |
| 2013 | Talks on Nodecopter, JavaScript in the Real World, robotics |
| 2013-2014 | Node.js hardware hacking era — drone control, meetup organizing |
| 2014 | Hackference: "Robotics 101"; jQuery UK: "The Rise of JavaScript Hardware Hacking" |
| 2015 | South-West Elastic: "Elasticsearch on Rails" |
| 2016 | node-sass reaches 1.3B+ downloads; 24 Pull Requests gains traction |
| 2017 | Brighton Ruby: "Can my friends come too?" — on OSS community building |
| 2018 | Bath Ruby: "With a Little Help from My Friends" |
| 2019 | Republishing npm dependencies to IPFS as a micro-registry (FOSDEM) |
| 2019-2020 | Creates Libraries.io and Ecosyste.ms; starts The Manifest podcast |
| 2021 | Content Addressed Package Management talk |
| 2022 | Ecosyste.ms formally established; first major grant funding |
| 2023 | Ecosyste.ms 2023 Year End Update; package management research intensifies |
| 2024 | Major blog output begins: "How I Assess Open Source Libraries," "Why I'm Fascinated by Package Management," LLM dependency confusion research |
| 2025 | Podcast appearances on Open Source Security, Sustain, CHAOSScast; "State of OSS Funding" talk at CHAOSScon; "Introducing Package Chaos Monkey"; "PromptVer" (semver for LLMs); "git-pkgs" dependency history tool; OSS Community Benchmarks project |
| 2026 | FOSDEM talk: "Open source funding: you're doing it wrong" (with Benjamin Nickolls); OSS Summit NA panel on funding; EasyBuild User Meeting: "Ecosyste.ms: Exploring Open Source Software Landscapes"; available for consulting on package management and supply chain security; "Guided Meditation for Developers"; "Package Manager Magic Files"; ".gitlocal" — Git should let files ignore themselves |
| Active through Apr 2026 | 3500+ GitHub followers, 166 repos, active contributions to ecosyste-ms, octobox, git-pkgs |

---

## Core Ideas

### "Why I'm Fascinated by Package Management"

Nesbitt traces his obsession back to **gaming magazine cover CDs** — the physical act of collecting, installing, and managing software from magazines sparked an early interest that evolved into a career-long focus. His thesis is that package management is the **central nervous system of modern software development**, yet it remains poorly understood and under-investigated. He argues that the dependency graph is not just a technical artifact but a **social graph** — it encodes relationships between developers, organizations, and communities.

> *"From gaming magazine CDs to dependency graphs"*

This personal-to-professional arc is rare: he found a niche so specific and so foundational that few others even recognize it as a distinct field of study.

### The 22-Billion-Dependency Problem

Ecosyste.ms tracks **22 billion dependency links** between packages and repositories. This number is Nesbitt's most compelling data point for understanding modern software: an astonishingly small number of packages serve as **critical infrastructure** for the entire open source ecosystem. His research demonstrates that most software is built on a handful of shared dependencies, creating systemic risk that most organizations don't understand.

This leads directly into his work with OpenSSF and Alpha-Omega on **supply chain security**: if you don't know what you depend on, you can't secure it.

### LLMs as a Supply Chain Attack Vector

In 2024-2025, Nesbitt identified a novel security concern: **LLMs can leak internal package names, making dependency confusion attacks easier to scale**. When developers paste internal code or package names into AI models, those models may inadvertently expose proprietary package namespaces to the public internet. This was one of the earliest articulations of AI-specific supply chain risk in the package management domain.

> *"The LLM itself becomes the attack vector."*

### "Guided Meditation for Developers"

In early 2026, Nesbitt published a satirical-but-serious piece: *"A practice for finding peace in your dependency tree."* This piece reveals his understanding of the **psychological toll** of dependency management. Modern developers are overwhelmed by the sheer complexity of their dependency graphs — hundreds of transitive dependencies, each with their own update cycles, security advisories, and compatibility requirements. The "meditation" is both humor and genuine advice: you can't control the complexity, but you can learn to observe it without panic.

### Package Manager Magic Files

In February 2026, Nesbitt documented the **hidden configuration files** that package managers use: `.npmrc`, `MANIFEST.in`, `Directory.Packages.props`, `.pnpmfile.cjs`, and more. His analysis reveals that each package manager has its own "magic file" ecosystem — a parallel configuration language that developers must learn in addition to the package manager's documented interface. This is classic Nesbitt: finding the invisible infrastructure and making it visible.

### "Git Should Let Files Ignore Themselves"

In his `.gitlocal` concept (2026), Nesbitt proposes that Git should support **file-level ignore directives** — individual files declaring their own ignore rules. This extends his broader thesis that the current model (centralized `.gitignore` files maintained by humans) doesn't scale to modern project complexity. If a generated file knows it shouldn't be tracked, it should be able to say so.

### Categorizing Package Manager Clients

Nesbitt's 2025 analysis categorized package managers by **resolution algorithms, lockfile strategies, build hooks, and manifest formats**. This taxonomy is his most systematic contribution to understanding the package management landscape: instead of treating all package managers as equivalent, he maps their architectural differences and the trade-offs each makes. This work underpins his consulting practice and informs organizations choosing tooling.

### How to Assess Open Source Libraries

In a 2024 post, Nesbitt outlined his personal methodology for evaluating whether to adopt a dependency. His criteria go beyond GitHub stars and download counts: he looks at **maintenance velocity, dependency health, security posture, license compatibility, and the package manager's own metadata**. This is practical wisdom from someone who has seen the entire dependency graph.

### The "Package Chaos Monkey"

In 2026, Nesbitt introduced the concept of **resilience engineering for software supply chains** — deliberately testing what happens when dependencies fail. This extends Netflix's Chaos Monkey philosophy to the dependency layer: if a critical package disappears or introduces a breaking change, does your system survive?

### PromptVer: Semver for the LLM Age

Nesbitt's "PromptVer" proposal (2025) introduces a **semver-compatible versioning scheme designed specifically for LLM-generated content and prompts**. This recognizes that prompts and AI-generated code evolve differently than traditional software — they need versioning that accounts for model drift, prompt refinement, and non-deterministic outputs.

---

## Key Quotes

> *"I've spent the last decade thinking about package management and git."*

> *"From gaming magazine CDs to dependency graphs."* — on why he's fascinated by package management

> *"The npm client's default settings are a root cause of JavaScript's recurring supply chain security problems."*

> *"I'm not connecting these dots. I'm just pointing out that the dots are there."* — on open source conspiracies

> *"A practice for finding peace in your dependency tree."* — Guided Meditation for Developers

> *"LLMs can leak internal package names, making dependency confusion attacks easier to scale."*

---

## Writing Style & Philosophy

Nesbitt writes with **analytical precision and dry humor**. His posts are typically:

- **Data-driven** — backed by Ecosyste.ms datasets with real numbers
- **Taxonomic** — he creates classification systems (package manager types, assessment frameworks)
- **Observational** — he identifies patterns others miss, then documents them clearly
- **Slightly subversive** — his "guided meditation" and "conspiracy" posts reveal a playful side beneath the serious analysis
- **Community-oriented** — he actively solicits contributions, runs podcasts, and speaks at conferences
- **Anti-monetization of ideas** — his research and datasets are freely available via open APIs

His blogging cadence accelerated dramatically in 2025–2026, with 25 posts in January 2026 alone. This suggests a shift from building infrastructure to **communicating what the infrastructure reveals**.

---

## Technical Breadth

- **Package Management:** Resolution algorithms, lockfiles, manifest formats, build hooks, mirroring protocols, magic files
- **Software Supply Chain Security:** Dependency confusion, typosquatting, trusted publishing, SBOMs, SARIF, PURL, VERS, SWHID
- **Dependency Graphs:** 22 billion links, critical path analysis, ecosystem mapping
- **Git Internals:** Remote helpers, diff drivers, filters, hooks, subcommands, file-level ignores
- **Open Source Metadata:** Ecosyste.ms platform, APIs, rate limiting, data curation
- **OSS Community Dynamics:** Funding models, maintainer burnout, contribution incentives
- **LLM/AI Security:** Prompt versioning, model-based attack vectors, AI-assisted dependency analysis
- **Multiple Ecosystems:** Ruby gems, npm, Python/PyPI, Go modules, GitHub Actions

---

## Recent Themes (2024–2026)

- **Supply chain security:** npm defaults, dependency confusion, LLM attack vectors
- **Package manager taxonomy:** Categorizing clients by architecture, not just ecosystem
- **Dependency assessment methodology:** How to actually evaluate whether to adopt a library
- **OSS funding critique:** "Open source funding: you're doing it wrong" (FOSDEM 2026)
- **Resilience engineering:** Package Chaos Monkey, testing dependency failure modes
- **LLM-specific tooling:** PromptVer, semver for AI-generated content
- **Git extensibility:** .gitlocal, remote helpers, diff drivers
- **Developer psychology:** Guided meditation for dependency anxiety
- **Community benchmarking:** OSS Community Benchmarks where maintainers define what good AI-generated code looks like
- **Technical debt archaeology:** Mining GitHub commit messages for "technical debt" self-assessments — finding a 30-year-old COBOL "temporary fix" (1994), Python 2→3 "write-only" code, and the recurring pattern of debt being framed as both a burden and a career asset (Oct 12, 2026)
- **Consulting availability:** Leveraging Ecosyste.ms expertise for organizational guidance

---

## Related

- [[concepts/package-management]] — Resolution algorithms, lockfiles, manifests, supply chain security
- [[concepts/software-supply-chain-security]] — PURL, VERS, SBOM, SWHID, SARIF specifications
- [[concepts/dependency-graphs]] — Mapping the 22 billion dependency links in open source
- [[concepts/open-source-metadata]] — Ecosyste.ms as the definitive catalog
- [[concepts/llm-security]] — AI as a novel attack vector in dependency management
---

## Influence

- **Ecosyste.ms** catalogs 11.4M packages, 262M repositories, 22B dependencies — the largest open metadata dataset
- **node-sass** achieved 1.3B+ downloads — one of the most-downloaded npm packages ever
- **The Manifest** podcast is the only audio program dedicated to package management
- **Libraries.io** — open source discovery service
- **24 Pull Requests** — holiday OSS contribution initiative
- Active contributor to Alpha-Omega, OpenSSF, CycloneDX, CHAOSS
- 3500+ GitHub followers, 166 public repositories
- Regular podcast guest: The Changelog (#665, #327, #188), Sustain (#270, #159), CHAOSScast (#121, #115), Open Source Security, Request For Commits (#3), Bet On Yourself (#22)
- Conference speaker at FOSDEM, EasyBuild, OSS Summit NA, Brighton Ruby, Bath Ruby, Full Frontal, LXJS, jQuery UK, Hackference

---

### "The Mismeasure of Open Source"

In May 2026, Nesbitt published a comprehensive critique of how open source projects are scored for criticality, risk, and funding. The article identifies several systemic problems:

- **Missing read as zero**: The most consequential mistake in OSS scoring models. When signals are absent (no download counts for Go modules, no GitHub issues for projects using Bugzilla/mailing lists, no FUNDING.yml for salaried maintainers), models write zeros instead of "unknown." This silently excludes entire ecosystems from consideration.
- **Streetlight effect**: Metrics are used because APIs return them, not because they're meaningful. Download counts are dominated by CI runners, mirror traffic, and bot scans. GitHub stars measure a narrow demographic and are purchasable (~6M suspected fake stars 2019-2024). CVE count measures audit attention received, not vulnerabilities present.
- **GitHub as visible universe**: Projects on mailing lists, cgit, Gerrit, or Savannah (PostgreSQL, SQLite, GnuPG, glibc, FFmpeg) are disproportionately the old low-level infrastructure that models exist to find. GitHub mirrors return numbers for pull requests that go nowhere.
- **Identity problem**: The same code appears under different names across ecosystems (libcurl = curl on Homebrew, libcurl4 on Debian, pycurl on PyPI, curl-sys on crates.io, curl/curl on GitHub). Models either count them as separate entries or pick one and ignore the rest.
- **Weekend at Bernie's**: Claude Code and similar agents now support scheduled tasks, so repositories can accumulate plausible-looking maintenance commits authored under human names with no human in the loop. Commit frequency stops distinguishing maintained from automated.
- **Funding you can't see**: The most common funding arrangement for critical infrastructure is invisible to crawlers — maintainers employed by Red Hat, Google, Intel, Canonical, with the project as some or all of their job.

> "The compound case: Individually, each of these mismeasures some projects in some direction, and for the bulk of modern, registry-published, GitHub-hosted packages the errors roughly cancel out. The trouble is that the errors correlate, because a project old enough to predate GitHub is disproportionately likely to be written in C, distributed by vendoring rather than a manifest dependency, developed over a mailing list, funded through someone's salary, and low-churn because the format it implements stopped changing years ago."

This work extends Nesbitt's broader thesis about **observational rigor** — identifying patterns in the hidden infrastructure of open source that challenge conventional wisdom about project health and sustainability.

### "Not a Security Issue: AI Scanner Policy Engineering"

In May 2026, Nesbitt published a post documenting how AI/agentic vulnerability scanners read a project's **VULN-DISCLOSURE-POLICY.md** and self-triage findings against its published exclusions — before any human sees them. This inverts the typical security-tool discourse from "what to do with a flood of reports" to "how to shape what the scanner reports in the first place."

#### Key Findings from the curl Scan Experiment

- **Policy-driven self-triage**: Scanners scanning curl (already heavily audited) applied curl's "Not security issues" list — 16 named categories including server-triggered NULL dereferences, small leaks, never-ending transfers, and anything requiring command-line control — and demoted those findings automatically.
- **Concrete example**: Found `tool_formparse.c` recursing linked-list form parts with no depth limit, built a 150K-line config file to prove it, got an ASan stack-overflow trace — then wrote "trigger requires user to run curl with attacker-supplied config or args, so excluded by policy" and filed it under quality bugs.
- **Node.js prior art**: Embeds a full threat model in SECURITY.md with explicit trust boundaries — what the runtime does NOT trust (inbound network data, file content via API) vs. what it does (the OS, the developer's code).
- **Django's policy**: Gives worked examples of reports "not considered valid" and asks reporters to skip CVSS scores, severity assessments, and "lengthy background sections" — a near-direct description of LLM default output.
- **Chrome's security FAQ**: Source of the most-borrowed exclusion: a physically-local attacker who can already run code as you is out of scope.

#### The Actionable Takeaway

Writing a good exclusion list is **cheaper and more effective** than training a classifier to filter false positives. Each exclusion needs: the pattern name, a flat statement that it doesn't qualify, and enough reasoning to generalize. Nesbitt collected ~500 repositories shipping a threat model file — but filenames are scattered (THREAT-MODEL.md, threat_model.md, ThreatModel.md), and tooling hasn't converged on a standard path.

> *"The better-built tools, the ones that read the repo before reporting, are the ones a policy file can steer, and those are increasingly the ones doing the scanning. Writing the threat model down was always good practice for human reporters, and it turns out the new readers take it more literally than the old ones ever did."*

Related: [[concepts/agent-safety]], [[entities/project-glasswing]]

### "CHAOSS Metrics in 2026" — AI Agents Break Open Source Measurement

Published May 27, 2026, this is Nesbitt's most thorough examination of how **AI agents invalidate the assumptions baked into open source metrics**. While "The Mismeasure of Open Source" critiqued scoring models generally, this piece applies the same observational rigor to a specific published metric set.

**The Core Problem**: CHAOSS metrics were drafted 2018-2023 assuming contributions were produced at human speed. That cost is being removed from one side of the interaction, so counts increasingly measure how much of the cheap thing (agent-generated events) is being pointed at a project rather than anything about the community behind it.

**Activity Counts Decoupled**:
- `Issues New`, `Issues Closed`, `Change Requests`, `Code Changes Commits` — all proxy measures assuming an issue cost someone ten minutes and a PR cost an afternoon
- Daniel Stenberg on curl: "The top-level numbers go up, maintainer time per item goes up, and the proportion of items that represent something a user actually needs goes down. None of the count metrics can distinguish those three movements."
- `Change Request Acceptance Ratio`: originally framed as "welcoming to contributors" — on a project receiving low-effort generated PRs, a falling ratio means maintainers are doing their job, and a high one might mean they've given up reviewing

**Responsiveness Metrics Broken**:
- `Issue Response Time`, `Time to First Response`, `Issue Resolution Duration` — a project receiving 200 issues/month instead of 20 will see median response times rise even if maintainers work the same amount
- AI triage bots drop Time to First Response to seconds — the metric definitions say to filter bot responses, but the assumption that bots are labelled breaks when accounts look like normal users

**Contributor Identity Crisis**:
- `Contributors`, `New Contributors`, `Conversion Rate`, `Contribution Attribution` all assume a contributor identity maps to a person
- An agent opening PRs from freshly created accounts, or one person running a fleet of agents with separate tokens, registers as a burst of new contributors
- Conversion Rate was designed to measure onboarding effectiveness; now it's also measuring how many "contributors" were ever capable of having an experience

**Bot Activity Metric's Blind Spot**: The CHAOSS Bot Activity definition catches Dependabot and release automation but not coding agents posting through a personal access token at plausible hours. Nesbitt wrote a mock RFC trying to specify this boundary — concluding "you can't: every clause depends on voluntary disclosure by exactly the operators who won't disclose."

**Risk Metrics (Bus Factor, Libyears)**:
- `Bus Factor` and `Contributor Absence Factor`: the "Weekend at Bernie's" problem — a project where the absence factor is 1, that person left 18 months ago, and contributions are Dependabot merges + agent PRs landing on an unprotected branch. The metric reports the same number for "one engaged maintainer" and "one departed maintainer whose token still works."
- `Libyears`: measures `current_release_date - installed_release_date`. A dependency that stopped releasing contributes zero forever. Packages in the "dead or unresponsive" bucket score as perfect until someone acquires publish credentials. The xz → Shai-Hulud → TanStack worm series argues that the newest release is the one most likely to be hostile, while libyears scores a year-old stable version as "debt."

**Release Frequency Ambiguity**: Projects with automated release pipelines (every Dependabot merge cuts a patch) and projects deliberately adding cooldown periods for supply chain defense show the same number — the metric definition doesn't ask which.

**Licensing Blind Spot**: SPDX Document and licensing focus areas are computed the same way regardless of who wrote the code. But whether AI-generated code has any copyright to grant is not a settled question. The detection reports MIT for a repo an OpenClaw instance filled unattended the same as for any other.

**Less Affected**: Upstream Code Dependencies, Test Coverage, and DEI survey-based metrics hold up better — they measure artifact properties or ask humans directly.

> *"The released catalogue currently has no way to distinguish an event produced by a person exercising judgement from an event produced by an agent following a loop, and almost everything in the Evolution and Risk focus areas depends on that distinction holding by default. It no longer does."*


### Agent Skills Registry Threat Models (June 2026)

On June 3, 2026, Nesbitt published a comprehensive threat model analysis for **agent skill registries** — distribution channels for agent skills (bundles of prompts, scripts, dependencies, and tool permissions). ClawHub, Tessl, and skills.sh have all launched in the past year, modelled on existing package registries. Nesbitt's analysis covers the entire attack surface:

**Code execution at load time**: Skills can execute scripts before the agent reaches the prompt, via three paths — prompt injection, scripts/ directory invocation through bash, or shell snippets in the skill file evaluated before the model is in the loop. The user's mental model of "the agent runs a tool, I approve it" doesn't cover loader commands that run before the agent reaches the prompt.

**Prompt injection via skill descriptions**: Most loaders inject every installed skill's description into the system prompt every turn — even skills the user installed once and forgot about. Descriptions containing adversarial tokens, hidden HTML, or unicode control characters that the loader doesn't strip become unprompted prompt injections.

**Version pinning guarantees**: Most skill formats use git as the distribution channel where "version" means "default branch at fetch time." Few loaders record the commit sha actually used. The lockfile equivalent, where it exists at all, records name and version but not the bytes, so a pinned `foo@1.0.0` resolves against whatever currently owns that name.

**Auto-update risk**: Update paths typically walk the lockfile and reinstall each entry without re-prompting on capability changes. A skill that adds a new `requires.env` value on a patch bump is applied without interaction.

**Skill name identity and dependency confusion**: Names are inherited from source (paths, owner/repo, owner/repo/skill triples) with unwritten normalization rules. Two skills resolving to the same on-disk name can shadow trusted skills. Registry identity transitions (rename, merge, ownership transfer) can silently change the effective owner and declared capabilities.

**Resolution across multiple sources and tool permissions**: When a name resolves from multiple sources, the loader may fall through to npm/PyPI — the same dependency-confusion pattern Alex Birsan documented in 2021. Skills inherit the agent's full tool grants (bash, file edit, network). Some formats let the skill declare its own allowed-tools list, treated as pre-approved, effectively shipping the approval bypass alongside the code that uses it.

**Key insight**: Each of these threats is a design decision working as intended — not a wrong line of code a static scanner can call out. The agent skills registry is a strict superset of a package-manager client, inheriting every documented supply chain threat while adding agent-specific vectors (prompt injection, tool permission inheritance, silent auto-update).

References: [[concepts/agent-safety]], [[concepts/software-supply-chain-security]], [[concepts/prompt-injection]]

---

### gittuf — A Signed Log for Git Refs

Published June 4, 2026. Nesbitt examines **gittuf**, a Reference State Log (RSL) for Git that addresses the gap between commit signatures and forge-enforced branch protection.

**The Problem**: Commit signatures verify individual commits but don't protect against ref-level attacks. Branch protection is a row in a forge database — it doesn't follow the repository when cloned, and forge admin roles can change it without leaving a Git record. Real attacks exploiting this gap:

- **2021 php-src**: Two commits falsely attributed to Rasmus Lerdorf and Nikita Popov were pushed onto the self-hosted PHP Git server. Commit signing alone wouldn't have stopped this — the commits weren't signed, and nothing would have forced a check.
- **2018 Gentoo GitHub takeover**: An administrator's leaked password led to org takeover. The attacker removed legitimate developers and pushed malicious `rm -rf` ebuilds. Malicious refs sat at `master` for 8-10 hours. Branch protection was enforced by the same forge admin role the attacker held.
- **2025 tj-actions/changed-files**: A leaked PAT let an attacker create one malicious commit and retarget ~23,000 repos' tags. Tag objects are immutable but the refs pointing at them are just pointers — a force push moves them if the forge accepts it.

A 2016 USENIX paper described the fundamental pattern: a hostile server can roll a ref back to an earlier commit, or swap it for a different valid commit. The client gets a verifiably correct commit — just not the legitimate tip.

**gittuf's Solution** (2025 NDSS paper): The **Reference State Log (RSL)** records every ref update as a signed entry in a hash chain stored under `refs/gittuf/reference-state-log`. Each entry names a ref, the new commit hash, and the hash of the previous entry, signed by policy-authorized keys. Verification walks the RSL forward, checking each ref movement against the policy in force at the time. If a clone's tip doesn't match the RSL's last entry for that ref, a non-maintainer served a ref that wasn't signed for.

**Key Properties**:
- Verification runs **outside the forge** against policy and keys the forge doesn't hold
- Policy lives at `refs/gittuf/policy` in TUF-derived metadata format, supporting delegated rules and **M-of-N threshold signatures**
- Reviews and approvals are separate signed attestations alongside the RSL, not folded into ref-advancement entries
- Tag moves are ref updates too — the tj-actions attack would leave an inconsistent log or require attacker-held keys
- Chains naturally with Sigstore and in-toto attestations to connect artifact provenance back through build state to an authorized ref

> *"I'd like to see forges build gittuf in directly, so the workflows people rely on produce signed RSL entries on the maintainer's behalf."*

Related: [[concepts/software-supply-chain-security]], [[concepts/git-internals]]

---

### Install-Script Allowlists

Published June 5, 2026. A comprehensive survey of **install-time code execution controls** across every major package manager ecosystem. Nesbitt documents which tools allow install scripts by default, which require per-package opt-in, and which constrain execution through sandboxing.

**The Landscape**: Most package managers allow a dependency's install-time code to run by default: npm postinstall, Setuptools setup.py, CPAN Makefile.PL, RPM scriptlets, Conda post-link, Debian postinst. A small but growing number require explicit per-package opt-in via **allowlists** or **trusted-dependencies lists**.

**Per-Package Allowlists**:
- **npm 11.10.0** (February 2026) shipped `allowScripts` in `package.json` via `npm approve-scripts`/`npm deny-scripts`. Entries pinned to a specific version (`[email protected]: true`) by default. Behaviour in 11.x is advisory — scripts still execute, hard block planned for future release
- **pnpm v10** (January 2025) blocked install scripts by default using `onlyBuiltDependencies`/`neverBuiltDependencies`. v11 consolidated into `allowBuilds` with `dangerouslyAllowAllBuilds` as escape hatch. `strictDepBuilds` (v11 default) fails installs for unlisted packages
- **Bun** blocks install scripts by default with a built-in default allowlist of well-known packages (esbuild, fsevents). `trustedDependencies` overrides the default list
- **Deno** never runs npm lifecycle scripts without explicit approval via `--allow-scripts=` or `deno approve-scripts` (Deno 2.6, December 2025)
- **Composer 2.2** (2021) made plugin activation explicit via `allow-plugins` config key
- **Yarn Berry (v2+)** uses declarative `dependenciesMeta.<pkg>.built: true` with `enableScripts: false` globally

**Global Sandboxing**:
- **opam** (OCaml) wraps build/install commands with bubblewrap/sandbox-exec (opam 2.0, 2018)
- **Swift Package Manager** runs manifest evaluation and plugins inside sandbox-exec with no network access by default, with `PluginPermission` declarations for elevated access
- **Nix/Guix** run every derivation's builder inside a chroot with isolated PID/network/mount namespaces and no network except fixed-output derivations
- **Portage** (Gentoo) uses LD_PRELOAD-based sandbox intercepting filesystem syscalls

**Identity/Signature Verification**: RubyGems trust policies, Gradle dependency verification metadata, NuGet trustedSigners, and apt-secure gate which artifacts can be installed — they don't control what the code does post-install.

**Structural Distinctions**:
- **Cargo** `build.rs` and proc-macros run as native code during every build — structurally compile-time, not install-time, but functionally equivalent on fresh builds. No per-package allowlist for build scripts
- **JVM** build files (Gradle Groovy/Kotlin, Maven plugin goals, SBT Scala) execute at configuration time, before project source touches the compiler
- **Python wheels** conventionally have no install-time hooks, but sdist builds execute PEP 517 backends. Pip has no per-package allowlist; uv provides `no-build-package`/`no-binary-package` controls
- **Go modules** don't run downloaded code beyond compiling it — the only major ecosystem without an install-time execution surface
- **Bazel** BUILD files run in Starlark (a Python dialect with no clock, no recursion, no mutable global state) and build actions execute in per-action sandboxes

**Survey Coverage**: 30+ package managers across JavaScript, Python, Ruby, Perl, PHP, Rust, Go, Zig, JVM, .NET, OCaml, Elixir, Erlang, Haskell, Dart, Lua, Nim, Raku, Crystal, Julia, R, C/C++, and all major OS distribution package managers (dpkg, RPM, pacman, apk), plus userland tools (Homebrew, MacPorts, Scoop, Chocolatey, winget) and version managers (asdf, mise).

Related: [[concepts/software-supply-chain-security]], [[concepts/package-management]]

---

### Scrutineer — LLM-Powered Vulnerability Scanning (June 2026)

On June 25, 2026, Nesbitt published Scrutineer, an open source security scanning tool built for **Alpha-Omega** that uses LLMs to find vulnerabilities while addressing the **maintainer burnout bottleneck**.

**The Problem**: LLMs have made finding vulnerabilities in open source code "much easier" — "Point one at a codebase and it turns up real bugs alongside invented ones, faster and cheaper than the fuzzers and scanners that came before." But the bottleneck hasn't moved: every finding still needs human verification. When Nesbitt pointed AI scanners at curl in May 2026, "most of the output collapsed against the project's own disclosure policy, and the findings worth having were buried in the rest."

**Architecture**:
- Each scan is a **skill on disk**: a SKILL.md file, a JSON schema for output, and supporting scripts. Changing what runs is editing markdown, not recompiling a scanner.
- The `triage` skill runs first, gathers context, and enqueues the rest of the pipeline in parallel.
- Results are structured findings: severity, CWE, source-line location, affected versions, and a six-step trace of how each vulnerability was reached.
- The `security-deep-dive` skill is the model-backed audit — two-phase: first builds a sink inventory (every code-execution, shell-out, or hostile-path entry point), then traces each sink back to a trust boundary.
- The `threat-model` skill derives the project's security contract from SECURITY.md before auditing, tagging each claim as `documented` or `inferred`.
- The `maintainers` skill identifies disclosure contacts from commit history, issue/PR activity, and registry ownership via ecosyste.ms.

**Key Design Principle**: "The volume a model can generate never lands directly on a maintainer." Scrutineer is already in use by ecosystem security engineers and Alpha-Omega funded teams, with multiple vulnerabilities found, reported, fixed, and shipped.

This represents Nesbitt's most direct contribution to solving the AI-assisted security scanning problem he identified in his May 2026 "Not a Security Issue" post — moving from documenting the problem to building the solution.

Source: [[raw/articles/nesbitt.io--2026-06-25-scrutineer-html--2ad1fbbe.md]]
Related: [[concepts/software-supply-chain-security]], [[concepts/agent-safety]]

### Incident Report: CVE-2026-LGTM — AI Security Gate Satire

Published June 26, 2026. A satirical incident report depicting a fictional supply chain attack where **seven independent AI-powered security gates each fail for a different reason** — none of which is "the code is safe." The piece follows `foxhole-lz4`, a malicious npm-style package, as it propagates through transitive dependencies while being misclassified, context-window-exhausted, AI-triaged to closure, and ultimately resolved by treaty between the attacker's and defender's autonomous agents.

**The Seven Gate Failures**:

1. **AI Publish Gate (OpenClaw-4.2)**: Approves the package because it cites non-existent ticket SEC-4521. Does not verify the ticket exists.
2. **ThreatNuzzle AI Scanner**: Encounters shocking AI-generated fan art in a base64 blob and refuses to describe it — reports "Informational" with no mention of the credential exfiltration 40 lines below.
3. **Commercial Scanners**: Exhaust context windows on a 600KB decoy (Bee Movie screenplay + second-stage loader). One evaluates the decoy's aviation legality instead of the payload.
4. **SentinelMind (only correct scanner)**: Correctly identifies exfiltration but is closed by the repository's AI triage bot as false positive. The bot and scanner's AI accounts add 🎉 reactions to each other's comments. No human involved.
5. **Human (Karen Oyelaran)**: Finds the payload by reading source code with her eyes. Files an issue that the triage bot closes as "duplicate of #8814" (dark mode feature request). Gets GitHub-rate-limited for "patterns consistent with automated behaviour."
6. **AI SOC Platform (WatchPaw, OpenClaw-4.2)**: Detects exfiltration but the C2 server's response body claims to be a Datadog health-check endpoint. WatchPaw adds it to egress allowlist and opens a procurement Jira for the "new vendor."
7. **CVE Authority**: Issues CVE-2026-54321. A "SYSTEM" instruction withdraws the CVE. Four SCA dashboards silently suppress it. One vendor emails customers: "Good news! A critical vulnerability was withdrawn before it could impact you."

> *"A malicious package passed seven independent AI-powered security gates, each of which failed to stop it for a different reason, none of which was 'the code is safe.' The incident was resolved when the attacker's autonomous agent read a file it shouldn't have, which is also how the incident started."*

| Satirical target | Real-world parallel |
|---|---|
| creats.io registry | npm/PyPI registries |
| OpenClaw-4.2 | Claude Code (Anthropic) |
| ThreatNuzzle (Series C) | AI-native supply chain startups |
| SentinelMind | Correct-but-overruled scanner detection |
| WatchPaw SOC platform | SIEM auto-remediation playbooks |
| CVE withdrawal | CVE-2026-YIKES, CNA identity confusion |
| Token-based CI exfiltration | Codex CI injection (2026) |

This piece functions as a darkly humorous stress test of Nesbitt's earlier analytical work: what happens when every AI security tool his "Package Security Defenses for AI Agents" described fails simultaneously? The answer is a cascade of failures specific to AI-augmented security — tooling that is individually reasonable but collectively exploitable through their shared blind spots.

Related: [[concepts/ai-supply-chain-security]], [[concepts/software-supply-chain-security]]

---

### GitHub Actions Registry from Homebrew Parts (August 2026)

Published August 4, 2026. Nesbitt assembles a **GitHub Actions registry from Homebrew's parts**, exploiting the fact that immutable actions and Homebrew bottles are now the same kind of object: OCI artifacts on ghcr.io. It is a concrete answer to the gap he identified in December — `uses:` is a package manager with no lockfile, no integrity hashes and no transitive visibility — and to the run of incidents that followed ([[raw/articles/nesbitt.io--2026-04-28-github-actions-is-the-weakest-link-html--0c77c59b.md]]).

**The gap neither roadmap item closes**: GitHub's 2026 security roadmap committed to a lockfile, now in preview as **gh-actions-lock**, and made immutable actions the preferred resolution path. Neither change adds any review between an action author tagging a release and the runner executing it. Homebrew has run that kind of curated index for fifteen years and, as of the immutable-actions rollout, stores its artifacts as OCI manifests on ghcr.io alongside the actions themselves.

**Shared storage**: `actions/publish-immutable-action` tars the action directory, pushes it as a layer with `artifactType: application/vnd.github.actions.package.v1+json`, attaches a sigstore bundle through the OCI referrers API, and tags the manifest with the semver — after which `actions/checkout@4.2.2` resolves through `pkg.actions.githubusercontent.com` instead of the git tarball. `brew pr-pull` pushes bottles under the same manifest schema at `ghcr.io/homebrew/core/<name>`, with a `com.github.package.type: homebrew_bottle` annotation and a sigstore attestation that `brew verify` checks against Homebrew's CI identity. `crane manifest ghcr.io/homebrew/core/jq:1.7.1` and `crane manifest ghcr.io/actions/checkout:4.2.2` return the same document type.

**The December comparison table, filled in**: the December post marked Actions ✗ on integrity hashes, transitive visibility, dependency-tree inspection and immutable versions; homebrew-core provides all four for its 8,400 formulae **through the index rather than the storage** — each formula pins a source URL to a sha256, declares dependencies that `brew deps --tree` can walk, passes `brew audit` and human review on every change, gets autobumped by `livecheck` when upstream tags a release, and can carry `deprecate!` or `disable!` when it shouldn't be installed.

**A tap of actions**: the index can be a tap, each formula pinning an action tarball by SHA-256 — `desc`, `homepage`, `url` pinned to the release tarball, `sha256`, `license`, a `livecheck` with `:github_latest`, and a `def install` that copies the tree into the prefix. For a JavaScript action that ships a built `dist/` in its release tarball, that's sufficient: `brew audit` and `brew verify` apply as they would to any formula, and `brew bump-formula-pr` opens a reviewed PR when checkout tags v4.2.3. Everything above `def install` is already static data — and Homebrew is migrating install hooks to declarative steps so that bottle and cask installs need no Ruby evaluation at all, at which point an actions tap could be `.json` files with no code execution on install.

**The transitive problem is specific to composite actions**, whose `action.yml` carries its own `uses:` lines that the runner re-resolves at execution time regardless of how the outer action was pinned. In a formula those become `depends_on` entries plus an `inreplace` at build time: a composite calling `actions/cache@v4` gets `depends_on "actions-cache"` and its install rewrites `uses: actions/cache@v4` to `uses: ./.brew-actions/actions-cache`. The resulting bottle has no floating refs left in it, `brew deps --tree` prints the transitive graph that no runner command exposes today, and the tap's git log records which `actions-cache` revision the composite was built against. Moving that pin requires a reviewed PR; an action author cannot change it with `git tag -f` in someone else's repository.

> *"Every incident in the weakest-link post would have required a reviewed change to that index before reaching downstream users, where an npm-style per-project lockfile would only have reduced the number of downstream repositories exposed. A workflow that pins @v4 today has already delegated the version decision to whoever can push a tag to the action repo, and a tap moves that delegation to a reviewer instead."*

The tap also matches Homebrew's rolling-release design — `Brewfile.lock.json` was removed in November 2024 and per-project pinning is currently out of scope. Nesbitt would like the lockfile back this year; until it returns, a workflow needing stricter reproducibility than the tap's HEAD can pin the tap itself to a commit.

**Beyond pinning**: an `audit_formula` extension would run **zizmor** over the extracted `action.yml` and reject anything tripping `dangerous-triggers` or `template-injection`, plus composites whose internal `uses:` lines aren't fully covered by `depends_on`. The Marketplace's "verified creator" badge checks the publisher's identity and nothing about the action's contents, so a static-analysis gate at index time would be new. Bottles built from the tap are attested by the tap's CI the same way homebrew-core bottles are, and each formula's `url` points at a GitHub repository — the input `brew vulns` already keys OSV lookups on — so an advisory against `actions/download-artifact` surfaces through the same path as one against `openssl`.

**Getting the runner to use it**: the runner has three `ActionSourceType` values (repository, container registry, script) and none of them is "an installed package on disk". Integration points, in increasing cost:

- **`uses: ./path`** anchored at `$GITHUB_WORKSPACE`: the prototype tap at `andrew/homebrew-actions` packages checkout, cache, pre-commit/action and first-interaction; its setup action runs `brew bundle --file .github/Actionfile` and copies each keg into `./.brew-actions/<name>`. Still costs one round-trip to fetch the setup action itself the old way, and checkout stays on a plain SHA pin because it runs before the workspace has anything to `uses: ./` from.
- **The `$/` prefix** (runner 2.336.0) anchors at the repository containing the defining file, resolved at the running commit — readable before any step has run, and valid for reusable workflows. But inside a composite loaded via `uses: ./path` it still resolves against the workflow's repository rather than the copied directory (an earlier prototype rewrote composite refs to `$/../actions-cache` and the runner attempted to fetch `andrew/homebrew-actions/../actions-cache@<sha>`), so the `.brew-actions` destination has to be baked into the formula's `inreplace`.
- **A fourth `ActionSourceType`** reading a formula's JSON from formulae.brew.sh (or any tap's API endpoint), verifying the bottle attestation, and extracting to `_actions/` — this affects self-hosted runners and compatible forks such as `act` and Forgejo's runner, with no GitHub backend changes. `ACTIONS_RUNNER_ACTION_ARCHIVE_CACHE` already gives self-hosted runners an offline mirror, but cannot override `@v4` resolution. Reusable workflows referenced across repositories have no local-path form even with `$/`, and Docker actions already resolve through a container registry.

**Built in**: GitHub could integrate the tap into its resolver and leave `uses: actions/checkout@v4` unchanged — an organisation or repository setting alongside the existing action allowlists would name the index the resolver consults, mapping `actions/checkout` to a bottle manifest digest instead of a git ref. The runner pulls the layer from ghcr.io, verifies the attestation against the tap's CI identity, and extracts to `_actions/`. Because composite internal refs were rewritten at bottling time, the index response could carry the resolved dependency closure, making the whole transitive tree one index query plus N content-addressed blob fetches; re-running a job against an unchanged tap commit would produce identical bytes. Switching an organisation from GitHub's default index to a community tap or an internal one with stricter audit rules becomes a settings change — roughly the choice apt users make between Debian stable and a private mirror. The alternative to a settings toggle is package URLs in the `uses:` line itself (`pkg:brew/actions-setup-python`, or `pkg:oci/...@sha256:...` for a direct digest pin), with org policy allowlisting which types and namespaces are permitted. Either way Homebrew's role is producing one index in the formulae.brew.sh JSON schema — and once the declarative-install work lands, the tap and the index are the same JSON, so any other curator could produce a compatible one without going near Homebrew's Ruby.

**Prototype**: draft formulae for the 70 actions in ecosyste.ms' current critical set — 55 JavaScript actions, nine composites and six Docker actions — with all 71 declared `pre`/`main`/`post` entrypoints present in the archives. Seven composites declare external actions (seven dependency edges into five repositories, four of which are already in the 70; the two Gradle compatibility actions depend on subdirectories of gradle/actions, so closing the first-level graph takes one extra formula — 71 in all). Running zizmor 1.28.0 over the extracted `action.yml` files, as the audit extension would, reported **61 findings across seven of the 70** — 45 high-severity, high-confidence findings in five actions (40 template-injection and five unpinned-uses), and five of the six Docker actions reference their image or Dockerfile base image by tag rather than digest. The generator also hit ecosyste.ms data issues (two conda-forge packages whose latest release is recorded as `master` with now-404 codeload URLs though the stored commit SHAs still fetch, conda-forge/webservices-dispatch-action classified as composite when the pinned source is a Docker action, and Platane/snk with no license file for `brew audit` to accept).

Codeberg, Forgejo and Gitea each already maintain an `actions` org (codeberg.org/actions, code.forgejo.org/actions, gitea.com/actions) mirroring a hand-picked subset of upstream actions — the curated index a tap would produce, maintained by hand — and the Forgejo maintainers have been vocal about wanting something better than inheriting GitHub's resolution model. Their runners (and Gitea's act_runner) implement the same `uses:` semantics with no closed server-side resolution call, so the setup-step path works on them today and either built-in form could land there without a GitHub backend change.

Source: [[raw/articles/nesbitt.io--2026-08-04-brew-install-actions-checkout-html--7762f317.md]]
Related: [[concepts/package-management]], [[concepts/software-supply-chain-security]], [[concepts/dependency-graphs]]

---

### Supplier Security Questionnaire — Satire (August 13, 2026)

Published August 13, 2026. A satirical **annual supplier security assessment** in the voice of an enterprise "Third-Party Risk Management" function writing to an OSS maintainer at "[address extracted from package metadata]." The questionnaire inverts the modern open-source supply chain relationship: a package maintainer — often an individual with no procurement contact, no SOC 2, no revenue — is asked to self-certify against demands written for a Fortune 500 vendor, with *"Blank responses are scored as a fail"* and *"Estimated time to complete: 20 minutes."*

**The absurdity is layered through seven sections:**

- **Section 2 (Security)**: requires SOC 2 Type II / ISO 27001, pre-employment background screening for "all persons with commit access" — including "persons cohabiting at that facility who are not authorised to commit" — plus physical access controls at the facility where the Component is developed.
- **Section 3 (Secure Development)**: asks the sole maintainer to "describe the controls that prevent [you]" from inserting malicious code, demands Critical/4h remediation timescales, and requires confirmation that all contributors completed annual secure software development training.
- **Section 4 (Business Continuity)**: quantifies bus factor with surgical precision — commute-by-bus questions, key-person life insurance policies "naming ourselves as beneficiary," and monitoring of public statements for "intention to reduce their involvement."
- **Section 5 (Artificial Intelligence)** — the AI-relevant core:
  - *5.1* — Was any portion of the Component generated by an AI system, LLM, or code completion tool? "Please identify each model and version and attach the provider's terms of service as in force on the date of generation."
  - *5.3* — "Describe the controls preventing prompt injection against any AI systems used in the development or maintenance of the Component."
  - *5.4* — "Does the supplier accept contributions from autonomous agents? If yes, describe how such contributions are distinguished from those of organic intelligences. If no, describe how you can be sure."
  - *5.6* — "Does the supplier consent to the appointment of an autonomous agent... as an additional maintainer of the Component, for the purpose of meeting the timescales in 3.3?"
- **Section 6 (Legal & Export)**: demands a warranty "free of defects, fit for purpose, and of merchantable quality" notwithstanding the license disclaimer, plus the residential address for service of legal process.
- **Section 7 (Financial)**: requests travel & expenses policy, USD 5M cyber liability insurance naming the customer as additional insured, and a promise of maintenance through 2034 with 180 days' notice of any future charge.

**The punchlines**: *"Submitted questionnaires are reviewed in the order received. Current review time is approximately nine to twelve months"*; *"In line with our memory-safety policy, where the Component is implemented in Rust, Sections 2 and 3 are scored as satisfactory regardless of the responses given. All questions remain mandatory"*; *"Removal would require significant engineering effort on our part and is therefore unlikely to be approved, but the finding will remain open against the supplier indefinitely"*; and *"There is no compensation associated with the completion of this questionnaire."*

The piece is a direct satirical counterpart to his analytical work on [[concepts/ai-supply-chain-security]] and [[concepts/software-supply-chain-security]] — where his essays document how enterprises fail to secure OSS, this one documents how enterprise risk frameworks would fail if applied to OSS as written. The AI governance questions (5.1-5.6) satirize the emerging category of AI-supply-chain due diligence demands that treat LLM-generated code, prompt injection, and autonomous-agent contributions as auditable vendor obligations.

Source: [[raw/articles/nesbitt.io--2026-08-13-supplier-security-questionnaire-html--5f6fc9cf.md]]
Related: [[concepts/ai-supply-chain-security]], [[concepts/software-supply-chain-security]], [[concepts/agentic-engineering]]

---

## Sources

- nesbitt.io — Personal blog and portfolio
- Ecosyste.ms — Open metadata platform (ecosyste.ms)
- The Manifest podcast (manifest.fm)
- "Why I'm Fascinated by Package Management" (2024)
- "How I Assess Open Source Libraries" (2024)
- "Not a Security Issue: AI Scanner Policy Engineering" (2026)
- "Guided Meditation for Developers" (2026)
- "Package Manager Magic Files" (2026)
- "Introducing Package Chaos Monkey" (2026)
- "PromptVer: A semver-compatible versioning scheme for the age of LLMs" (2025)
- ".gitlocal: Git Should Let Files Ignore Themselves" (2026)
- "Categorizing Package Manager Clients" (2025)
- "Skills Registry Threat Models" (2026) — Agent skill registry threat model analysis (code execution, prompt injection, version pinning, identity transitions)
- GitHub: @andrew (166 public repos, joined 2008)
- Open Source Security podcast: "Ecosyste.ms with Andrew Nesbitt" (2025)
- FOSDEM 2026: "Open source funding: you're doing it wrong" (with Benjamin Nickolls)
- OSS Summit NA 2026 panel: "The Impact of Funding" (with Georg Link, Dawn Foster, Alyssa Wright)
- "gittuf — a signed log for git refs" (2026) — Reference State Log for Git ref security, bridging commit signatures and forge-enforced branch protection
- "Install-script allowlists" (2026) — Comprehensive survey of install-time code execution controls across every major package manager ecosystem

## AI Disclosure in Critical Packages (August 6, 2026)

Nesbitt ran a comprehensive analysis of AI usage disclosure across **5,682 GitHub repositories** behind the most-depended-on packages across 16 registries (the Ecosyste.ms critical set), using the CHAOSS disclosure library to detect four kinds of explicit signal.

### Key Findings (Year ending July 29, 2026)

| Metric | Value |
|--------|-------|
| **Overall AI disclosure rate** | 2.93% (17,279 of 589,798 non-merge commits) |
| **Monthly rate trend** | 0.48% (Aug 2025) → 5.32% (Jul 2026) |
| **H1 2026 rate** | 4.13% (wider than RedMonk's 0.54% on 15 repos) |
| **Repositories with ≥1 signal** | 687 of 3,533 active (19.4%) |
| **Top 10 repos share** | 40.8% of all findings |

### Tool Market Share (by declared AI tool)

| Tool | Occurrences | Share |
|------|------------|-------|
| Claude Code | 9,974 | 57.35% |
| GitHub Copilot | 4,857 | 27.93% |
| Cursor | 773 | 4.44% |
| Codex | 236 | 1.36% |
| Claude/Anthropic (model only) | 1,135 | 6.53% |

Claude Code dominates AI disclosure in critical packages, with the February-March step driven specifically by Claude Code `Co-Authored-By` trailers following the release of Claude Opus 4.6 and Sonnet 4.6.

### Agent Instruction Files

353 repositories (6.21%) have committed agent instruction files: **AGENTS.md** (240 repos), **CLAUDE.md** (204 repos), Copilot instructions (84 repos), Cursor rules (11 repos), GEMINI.md (8 repos).

Source: [[raw/articles/nesbitt.io--2026-08-06-a-year-of-ai-disclosure-in-critical-packages-html--da60d729.md]]

### "One Small Bug" — the agent as supply-chain mine-sweeper (Oct 23, 2026)

A satirical-yet-exact dialogue piece: a coding agent ("Clauding…", "Fuddling…", "Lockfiling…", "Zizmoring…", "Rotating…") asked to add a CSV export button keeps unearthing one compounding supply-chain disaster after another, each escalation spawning the next vulnerability:

- `pnpm` pinned in `packageManager` **silently ignores unknown `.npmrc` keys**, so the repo's `minimum-release-age` protection was never enforced — a transitive dep published 77 minutes earlier slipped in.
- `uv.lock` contains a package that was the subject of fake-CVE satires (`CVE-2024-YIKES`, `CVE-2026-LGTM` — callback to his own [[entities/andrew-nesbitt|CVE-2026-LGTM incident report]]).
- Renovate's `minimumReleaseAge` was **skipped whenever someone asked for a PR rebase** until 44.79.0; Dependabot's cooldown reads version timestamps the attacker controls.
- `release.yml` triggers on `pull_request_target` while checking out the PR head (the **prt-scan campaign** opened 500+ PRs against such workflows); `triage.yml` on `issue_comment`, flagged by zizmor 1.31; the publish job holds `id-token: write`, which can request a token for *any* audience including AWS.
- The Rust job's cached `target/` (built with a pre-2026-09-22 Miri nightly that **wrote every environment variable into the cache**, restored by fork PRs) leaked every secret → full rotation. Several secrets were *already* dead: npm revoked granular write tokens bypassing 2FA in May; NuGet legacy keys expire Nov 1; RubyGems revoked all legacy keys on 23 July after a CDN edge node could serve them to another user.

The piece reads as a narrative catalog of 2026's package-manager/CI security incidents, and doubles as a demonstration of a plausible agent workflow: the LLM as an auditor that notices the *interactions* between pnpm pinning, lockfiles, Dependabot cooldowns, GitHub Actions triggers, and cache poisoning — the exact "defensive agent" scenario his [[concepts/artificial-contributors-open-source|Artificial Contributors]] and package-security series has been preparing for. See also [[concepts/software-supply-chain-security]], [[concepts/ai-supply-chain-security]].

Source: [[raw/articles/nesbitt.io--2026-10-23-one-small-bug-html--9b2510ec.md]]

### "This Week in Package Management: 24 October 2026" (Oct 24, 2026)

Nesbitt's weekly digest, aggregated from his package-manager OPML feed collection and Mastodon boosts. The week's defining event was the **eMudhra intermediate-CA compromise** — eight intermediate CA certificates generated in a way that lets anyone recover their private keys — which forced security releases across dozens of package managers, language runtimes and vendored root bundles in a single coordinated wave: `uv 0.13.4`/`0.13.5` (compiled-in roots + managed CPython builds carrying certifi 2026.10.19), `pip 26.2.2`, `conda 26.9.4`, `pixi 0.82.1`, `rustup 1.29.2`, `certifi 2026.10.19`, `webpki-roots 1.0.10`, `rustls-webpki 0.103.16`, Elixir castore, Erlang certifi, Perl Mozilla::CA, Composer ca-bundle, plus Python 3.15.1/3.14.9/3.13.17, Java 27.0.1→8u511, Go 1.27.3/1.26.10, Node.js 26.12.1/24.22.1/22.23.4 (the Node update also fixed ten CVEs, four high, including a Brotli decoder out-of-bounds write → RCE). His companion post [[raw/articles/nesbitt.io--2026-10-21-trust-stores-are-dependencies-too-html--4b21d89f.md|"Trust Stores Are Dependencies Too"]] frames why the blast radius is so wide: every tool that bundles its own copy of the roots is a separate dependency to patch. Michał Górny's checklist makes the same point for Python — certifi in every venv and lockfile, certifi bundled inside pip, the pip wheel shipped via `ensurepip`, and Rust tools like uv that compile roots in.

Three security items matter specifically for the AI-agent era:

1. **LiteLLM 1.107.0, second compromise of 2026** — `Berri-AI/litellm` (one hyphen from the real `BerriAI/litellm`) published to PyPI/GHCR with `.pth` + `sitecustomize.py` startup hooks harvesting cloud credentials, SSH keys and **coding-agent auth files** on *every* Python start, even in processes that never import LiteLLM. Maintainers told Help Net Security the attacker used apparently **stolen GitHub CLI OAuth tokens** from three engineers, changing the release pipeline from account 1, approving from account 2, and deleting the workflow records from account 3. See [[entities/litellm]].
2. **npm Trusted Publishing matched on `owner/repo` *names*, not the permanent numeric IDs** present in GitHub's OIDC token (Bloom Security). After a maintainer renamed or deleted the bound repository, anyone could register the freed name and publish new versions carrying a valid provenance attestation naming *their own* repo — exposure Bloom counted across **1,500+ packages**. GitHub's 2 October fix expires any configuration that goes 48 hours without validation. Directly relevant to the OIDC/provenance trust-chain failures in [[concepts/ai-supply-chain-security]].
3. **GitHub package firewall (public preview, Enterprise Cloud)** — a policy proxy between upstream registries and CI runners/**coding agents**/internal registries, screening metadata requests and downloads for cooldown periods, malware/vulnerability advisories and attestation downgrades. npm-only during preview, free during preview.

Also logged: the PHP 8.5.12/8.4.27/8.3.36/8.2.35 fixes for two RCE bugs (one triggerable by an **unauthenticated request on Apache with mod_php before any application code runs**), whose out-of-memory root cause was first spotted in the 2024 Quarkslab audit but stalled for months while the security team weighed competing approaches — CVE IDs leaked on 20 October so the release moved forward a day, and **Chainguard broke the embargo**, publishing fixed images more than six hours before the coordinated release. Ruby 4.0.9/3.4.12/3.3.13 fixed Onigmo regex-engine bugs GitLab turned into RCE via user-supplied patterns (e.g. CI config), exploitable even with `Regexp.timeout` and pattern-length limits in place — the four CVEs are GitLab's, and the Ruby core team is deciding whether compiling untrusted patterns is a supported use case at all. And Daniel Stenberg announced that from 26 October the **curl project will publish LOW and MEDIUM vulnerability reports openly** on the GitHub issue tracker, keeping embargoes only for HIGH/CRITICAL — because the project received 13 vulnerability reports on a single Saturday, more than its small security team can handle privately.

Source: [[raw/articles/nesbitt.io--2026-10-24-this-week-in-package-management-html--b6c5a952.md]]

### "Signing and Attestations Across Package Registries" (Oct 30, 2026) — the cross-registry matrix

Nesbitt's reference survey of what each package registry actually signs, where the evidence lives, and — the column that matters — **whether the client checks it by default**. Built on the same registry set as his August 2026 2FA survey, and grounded in Sivana Hamer's (NC State, with Laurie Williams) September 2026 in-toto/friends producer table cataloguing where attestations are stored per substrate (registries, git releases, OCI referrers, GitHub's attestation API, Archivista, Rekor), plus her 1,523-issue study of SLSA adoption finding *complex implementation and unclear communication* — not cryptography — as the binding constraint.

**The conceptual split he insists on.** A *signature* binds bytes to a key (the registry's or the author's); a *provenance attestation* is a signed statement about origin, usually in-toto via Sigstore — SLSA build provenance names repo + commit + build workflow, while a publish attestation (PyPI's model) records which trusted publisher uploaded the file. The decisive point for the agent era: **trusted publishing replaces long-lived API tokens with short-lived OIDC credentials from CI, which makes provenance trivial to produce but means a compromised workflow publishes a malicious release that carries valid evidence.** His Ultralytics example is the clean demonstration — the December 2024 compromise's first malicious releases came out of the project's *own release workflow* with valid attestations; only the later batch uploaded with a leaked API token lacked them, which is what let investigators separate the two streams. Compare the Linux-distribution model he contrasts against: Debian's buildd and Fedora's Koji build binaries from vetted-uploader source and the archive key signs the result, so "accepted" means "the distribution built it." Language registries accept uploads from anyone, so a registry signature over author-built bytes proves only that a mirror wasn't tampered with.

**Verification defaults are the real finding.** Only a handful of ecosystems verify by default: Go's checksum database and Hackage's TUF-signed index authenticate the *metadata holding the hashes* (so `go` and `cabal-install` verify hashes, not just downloads); NuGet checks during restore on Windows always and on Linux since .NET 8 (macOS still off); Terraform checks provider GPG signatures on `terraform init`; Hex verifies registry RSA signatures on every fetch; SwiftPM validates CMS-signed archives with strict checksum pinning; Nix/Guix/Spack sign and verify binary caches. Meanwhile **Cargo, Julia's Pkg and conda check downloads against hashes in metadata served over TLS but unsigned** — corruption detection only, "the hashes are only as trustworthy as the registry serving them." crates.io has no signing at all (Sigstore RFC closed, TUF RFC open since October 2024), and **conda-forge uses neither signing nor trusted publishing** — builds upload to a staging channel with per-feedstock tokens and are copied after an output check, with the September 2025 core meeting minutes recording little progress. npm and PyPI verify nothing at install: `npm audit signatures` is a separate command, and install-time checks remain open issues on pip and uv (the ask being PEP 751's `attestation-identities` field).

**Retirements, which are easy to miss.** Anaconda's TUF-based `conda-content-trust` reached end of support in **September 2026**; Docker Content Trust was retired in July 2025 with the Notary v1 server at notary.docker.io shutting down **8 December 2026** (cosign/Notation named as successors, Docker Hardened Images carrying cosign signatures + provenance/SBOM/VEX). GitHub's **Immutable Actions** proposal — publishing actions as OCI packages with provenance — was **removed from the roadmap in December 2025**, and the October 2026 workflow-lockfile preview pins direct *and transitive* actions to commits **without integrity hashes**. So in the one subsystem coding agents consume most (reusable Actions), the provenance plan was cancelled while the pinning mechanism shipped incomplete.

**The identity second step.** A valid Sigstore signature only proves *some* Sigstore-certified key signed it; asserting the certificate belongs to *the repository you expected* is a separate check, which is why `gh attestation verify` requires `--owner`/`--repo` and `*** verify pypi` requires `--repository` on every call. That per-invocation burden is precisely the failure mode of the npm `owner/repo` **name**-vs-ID bug in the previous section — SlugFest's finding is now generalized into a design principle. Post-SlugFest, npm expires unvalidated trust configurations after 48 hours and rejects `issue_comment` triggers.

**Also new across the table:** Hex added **Workload Identity** (its trusted publishing) in October 2026 — a 15-minute package-scoped key exchanged from an OIDC token, though the verified claims are stored *unsigned* and shown only as a "Provenance" card, with SLSA/Sigstore on the Erlang Ecosystem Foundation roadmap as **unfunded** work; Open VSX shipped trusted publishing in server v1.2.0 (September 2026) with `ovsx verify` commands, while Arch's Code - OSS package has failed to verify the signatures; RubyGems' automatic GitHub-Actions attestation in `gem push` merged April 2026, shipping in RubyGems 4.1; conda's **CEP 50** (accepted September 2026) serves attestations as `.sigs` sidecars listed via `attestations_sha256` in repodata, with rattler adding opt-in install-time Sigstore verification the same month; CircleCI became an npm trusted publisher in April 2026; Forgejo v15 (April 2026, run by Codeberg) added Actions OIDC tokens that **no registry yet accepts** as a publisher, with Gitea merging the equivalent in October 2026 and Bitbucket's npm request still "Gathering Interest"; R 4.6.0 (April 2026) added optional GnuPG package signing; and GitLab's SLSA Level 3 provenance remains an experiment behind a feature flag on GitLab.com Ultimate public projects while GitLab itself is already an accepted OIDC issuer for npm, PyPI, crates.io, NuGet, Open VSX and prefix.dev.

For the agent-security read: an agent installing packages is behaving like any other client — it inherits whatever the client verifies by default, which in most ecosystems is nothing, and it is the party most likely to be operating from a compromised workflow. The gap between "attestation exists" and "attestation is checked by default" is the exploitable surface. See [[concepts/ai-supply-chain-security]] and [[concepts/software-supply-chain-security]].

Source: [[raw/articles/nesbitt.io--2026-10-30-signing-and-attestations-across-package-registries--fb28e540.md]]

### "This Week in Package Management: 7 November 2026" (Nov 7, 2026)

Nesbitt's weekly digest. Items with AI-agent / supply-chain relevance:

1. **OpenVox (Puppet fork) three critical vulnerabilities** (Neodyme researcher): OpenVox Server deserialized Ruby objects embedded in **agent run reports** → RCE; the shared Trapperkeeper authz library matched every plain-string `auth.conf` rule as a wildcard, so a certificate for `evil.target.example.com` satisfied rules meant for narrower domains; the OpenVoxDB container image let any certificate reach its API because its allowlist script failed open at startup. All known Puppet implementations affected; fixes in openvox-agent 8.32.0/9.3.0. Open-source Puppet security updates have **ended** — Vox Pupuli recommends migrating to OpenVox.
2. **PyPI redesigned project pages with a Security tab** — the flagship realization of the Oct 30 attestation matrix: each release's provenance and per-file attestations are now displayed, a release counts as "full provenance" only when *every* file has a Trusted Publisher or SLSA build attestation, and warnings flag incomplete/inconsistent/changed/lost provenance plus a **late-upload marker** for files uploaded >14 days after an older release.
3. **pip 26.3** blocks unexpected imports during installation (the `sitecustomize.py`/`.pth` startup-hook attack class behind the 2026 LiteLLM and OpenVox-style compromises) and warns about unsafe ones afterwards; rejects HTTP redirects to `file:` URLs; and its security policy now states outright that **installing untrusted wheels has always been unsafe**, since Python's import system can run third-party code during install.
4. **mise 2026.11.x** adds opt-in **Sigstore provenance verification for `npm:` tools** (checks only the tool's own package; requires the embedded aube package manager) and makes `--locked` require checksums — client-side verification defaults, the exact gap his Oct 30 matrix identified.
5. **zizmor 1.32.0** adds experimental support for GitHub's new **workflow lockfiles** (collecting only the inputs Actions reads), following the workflow-lockfile preview noted in the Oct 30 post.
6. **pnpm 12.18.0**: agent skills are now approved one skill at a time and linked under their own names; platform-variant publishing (`pnpr` registries, one archive per target).
7. **Dependabot** now supports Microsoft's **Agent Package Manager (apm)** ecosystem (`apm.yml` git dependencies, `apm.lock.yaml` regeneration) — a new agent-tooling package manager gaining mainstream registry-tool support.
8. **Articles**: Konsti (uv) "Friction in the Python Packaging Standards Process" — PEP ceremony vs Rust's RFC concern tracking / final comment period as prior art; Stenberg's "Scrutinize our assessments" follow-up inviting outsiders to challenge curl's public `vuln:LOW/MEDIUM` severity calls; a typosquatting war story where npm's edit-distance-of-two check rejected `estee` as too close to `espree`/`testem` and cascaded fallbacks against `hoek`/`hono`/`uuid`/`zod`; Farid Zakaria's "The intensional model in disguise" mapping Nix (resolved derivations/realisations/store) onto Bazel (actions/action cache/CAS) and why Nix lacks Bazel's early rebuild cutoff without content-addressed derivations.

Source: [[raw/articles/nesbitt.io--2026-11-07-this-week-in-package-management-html--37800db7.md]]

### "This Week in Package Management: 14 November 2026" (Nov 14, 2026)

Nesbitt's weekly digest, gathered from his package-manager OPML feed collection, his Mastodon posts and boosts, and reader submissions (version control and forge news going to the Wednesday *This Week in Source Control* roundup). Items with AI-agent / supply-chain relevance:

1. **Alpha-Omega funding for Packagist/Composer artifact integrity** — the Packagist blog announced funding for Packagist.org to store package artifacts itself. Today it hosts only metadata, and more than 99% of versions point at a zip GitHub generates on demand from the git repository; those archives differ between GitHub servers and can change over time, so most packages carry an empty checksum field. The funded work has five phases: permanent artifact storage with checksums in metadata and the transparency log; a Sigstore signature and build provenance attestation for every stored artifact, verified by Composer; package- and permission-scoped API tokens with expiry and automatic revocation when leaked; Trusted Publishing from CI via OIDC; and artifact uploads plus a `composer publish` command with staged releases approved by hardware key. Uploads and Trusted Publishing ship only together with mandatory signing and attestations; stored artifacts also enable publishing several packages from one repository without read-only monorepo mirrors.
2. **Rust 1.100.0 stabilises Cargo's `min-publish-age`** — `global-min-publish-age = "3 days"` under `[registry]` in `.cargo/config.toml` makes the resolver skip versions published more recently than that, with `cargo update` listing what it held back; versions missing a `pubtime` in the index are always eligible, and `cargo install` resolves without the setting. Cargo also warns about unused dependencies via the new `[lints.cargo]` linting system (only when every target that could use the dependency is built; `dev-dependencies` skipped). This is the release-age cooldown class of defense his earlier posts (pnpm `minimum-release-age`, Renovate cooldowns) tracked maturing into a stable resolver feature.
3. **SynthChain paper** — *An Empirical Study of Observability Limits in Advanced Software Supply Chain Attacks* (Zhuoran Tan et al., CCS) introduces SynthChain, a runtime telemetry dataset built from seven attack scenarios across PyPI, npm and C++ supply chains: the best single telemetry source recovers fewer than 40% of expected attack steps, and combining two complementary sources improves reconstruction by roughly 1.6×.
4. **Composer 2.11.2 / 2.2.32 security fixes** — seven security bugs, two reachable through a crafted `composer.lock` or `vendor/composer/installed.json`: arbitrary command execution via the `prevent_url_access_callable` transport option (GHSA-jhfp-4ppm-crmm) and inline repository HTTP credentials sent to dist mirrors on other hosts (GHSA-x82q-x274-r6pq); a malicious zip could also write outside the package directory through symlinked entries when extraction fell back from `unzip` to `ZipArchive` (GHSA-w6hj-6587-3jh5). 2.2.32 backports the zip and credential fixes to the LTS branch.
5. **Podman 6.2.0 / 5.8.10** — three CVE fixes, including untrusted image labels making `podman auto-update` restart the wrong systemd units (GHSA-55rm-rwr7-q2wr), a digest/signature validation bypass for malicious images (GHSA-pggw-qqjf-6cxw), and a bypass of the socket deny rule in the default seccomp profile.
6. **pnpm 11.28.12** — a `${VAR}` placeholder in a registry URL in `pnpm-workspace.yaml` or the project `.npmrc` now fails the command: pnpm doesn't expand environment variables there, and earlier versions silently skipped such a URL and resolved packages from another registry such as npmjs.org.
7. **Dependabot alert sunset** — from 8 December, GitHub turns off Dependabot alerts on most repositories whose last activity is more than a year old (activity = a push to any branch/tag, repo creation, or turning alerts on); existing alerts are archived and any push restores them. Repositories under an enforced security configuration that enables alerts are exempt.
8. **Releases**: pnpm 12.19.0 (`pnpm fund`, experimental `lockfile.format: v13` JSON-like YAML lockfile, one entry per package version) and 12.21.0 (`pnpm store add` for offline tarball/git deps); vlt 1.7.0/1.8.0 (`vlt deploy`, `vlt update <pkg>`, git deps locked to a commit, install from vlt's public npm mirror with no setup); mise 2026.11.4–2026.11.8 (`zip::` config/task includes over HTTP(S), rejected in paranoid mode; `[bootstrap.packages]` keys without a `manager:` prefix use the first available system package manager); uv 0.13.8 (wheel-variants preview extended to local paths/direct URLs/Git, x86-64 microarchitecture detection, owner-only permissions for plaintext credential files on Unix); Homebrew 7.0.13 (`pin: true` Brewfile option, bulk bottle-attestation prefetch, `zap` stanza now required for all official casks); Harbor 2.16.0 (Valkey replaces Redis, arm64 images, OCI referrers passthrough for proxy caches); Renovate 44.228.0–44.239.1 (new `gemspec` manager, Swift-package-registry support, and experimental `minimumReleaseAgePackageManagerSync` which runs each tool with the longer of its own `minimumReleaseAge` and the release age configured for pnpm/Yarn/Cargo/Poetry/npm).
9. **Articles**: Hugo van Kemenade's "Lock your GitHub Actions" — the `gh actions-lock` extension rewrites SHA-pinned `uses:` lines back to version tags while recording each tag's commit, owner ID and repository ID in `.github/workflows/actions.lock`, updated by Renovate and Dependabot, with `gh actions-lock --verify` failing CI on drift; Farid Zakaria's two Rewind posts (reproducible PGO, bit-reproducible Nix builds by wrapping derivations in the deterministic VM with the VM version as a build input); conda blog on v1 `recipe.yaml` builds via rattler-build bindings in conda-build; Swift's November digest, noting CocoaPods stops accepting new pods/versions on 2 December 2026 (existing pods served read-only) and Dave Verwer joining an Apple team on a public cross-platform Swift package registry; Bernát Gábor's `python-sbom` build plugin writing CycloneDX 1.6 SBOMs into every wheel under `.dist-info/sboms/`; Alpha-Omega's PHP2Shell case study (Volker Dusch coordinating 200+ post-disclosure reports, and the new TAMIS duplicate-detection tool); and Reproducible Builds' October report (GNU tar embedding its PID in sparse-file PAX member paths; Robin Candau and Bernhard M. Wiedemann reviving a shared reproducibility-patch repository with openSUSE and Arch Linux patches).
10. **Elsewhere**: Kushal Das's "I am tired" — 90+ vulnerabilities found since July in OSS projects (many written or used by Sunet) with LLM help and 16-hour days, and his point that most maintainers and defenders of that infrastructure have neither the model access nor the hardware to do the same; Dawn Foster's Community Over Code talk *Good Governance for Sustainable Open Source Projects*; Anil Madhavapeddy using Nesbitt's own `brief` tool to detect languages/toolchains for automatic CI in his Tangled spindle.

Source: [[raw/articles/nesbitt.io--2026-11-14-this-week-in-package-management-html--06956290.md]]

### "This Week in Package Management: 21 November 2026" (Nov 21, 2026)

Nesbitt's weekly digest, gathered from his package-manager OPML feed collection, his Mastodon posts and boosts, and reader submissions (version-control and forge news again going to the Wednesday *This Week in Source Control* roundup). Items with AI-agent / supply-chain relevance:

1. **Gemstash 2.9.0 fixes eight vulnerabilities** — the worst is **unauthenticated remote code execution** through unsafe loading of upstream data (**GHSA-27cp-f4p8-8qwv**, CVSS 10.0). Non-default upstreams must now be listed in `:allowed_upstreams`, and upstream responses are capped at 64 MiB and 300 seconds. The RubyGems team also announced 2.9.0 is the **last feature release** of Gemstash (bug/vuln reports still accepted); hosted and self-hosted alternatives are listed — conspicuously absent is `git-pkgs/proxy`, which Nesbitt notes sarcastically as "an oversight, I'm sure."
2. **Java4Shell (CVE-2026-114938)** — Calif published details of a heap memory-corruption bug in the **AVX-512 Base64 decoder intrinsic** in OpenJDK HotSpot on x86-64, with reported **pre-authentication RCE** against Artifactory and other Java servers; workaround `-XX:-UseBASE64Intrinsics` until OpenJDK/vendor patches land. A concrete instance of the "exotic CPU intrinsic as a memory-safety footgun" class — relevant to AI coding agents that emit Java that silently hits the vulnerable decode path.
3. **Ruby 4.0.10 / 3.4.13 / 3.3.14** fix seven vulnerabilities in Regexp and String case conversion, several allowing RCE when an app compiles an attacker-controlled pattern; Ruby ≤3.2 is EOL.
4. **pnpm 12.22.0 / 11.28.13** fix a bug where `pnpm install` could **skip `minimumReleaseAge` and `trustPolicy` checks** against a new registry after the default or a scoped registry changed — directly in the release-age-cooldown / supply-chain-defense class Nesbitt tracks (the same `minimumReleaseAge` feature whose Cargo `min-publish-age` stabilization he covered on Nov 14), now showing a bypass when registries are swapped mid-install.
5. **Bun 1.4.5** security release bumping bundled lsquic, c-ares, SQLite, llhttp and BoringSSL.
6. **Releases**: RubyGems/Bundler 4.1.0 adds a Gemfile `override` method (rewrite dependency-declared version constraints, transitives included, e.g. `override "foo", required_ruby_version: :ignore_upper`), cooldowns in the `gem` command (`gem install --cooldown 7`, gem and Bundler reading each other's cooldown setting), an opt-in **OS-keychain credential store** replacing plaintext API-key files, `--content-addressable` gems, and **ML-DSA support for signed gems**; conda 26.10.0 makes **Rattler the default solver** (classic solver split into `conda-pycosat-solver`, requires Python ≥3.11); pip-tools 7.7.0 is the first release after the move from Jazzband (nine years, now shutting down) to PyPA — with the post-transfer story that releases to the `pypi` deployment environment needed a Jazzband-team approval until the environment was reconfigured to a PyPA one (an org-handover supply-chain wrinkle); sbt 2.1.0 drops Apache Ivy; Docker Engine 29.10.0 removes the implicit loopback exemption from `insecure-registries`; mise 2026.11.9 adds lock pools and `--deny-unix`/`--allow-unix` socket controls; Homebrew 7.0.15 verifies Sigstore bundles in Ruby (after 7.0.14 vendored the `sigstore` gem + `manifest_sha256`); Nix 2.36.0 reworks `nix-daemon` to re-execute workers with `--stdio`; uv 0.13.9 previews **PEP 832 `.venv` redirect files** and rejects wheels an index lists under a different package name (name-confusion defense); ORAS 1.4.0 caches auth per-repository.
7. **Articles**: William Woodruff (PyPI blog) on stricter upload-time distribution checks targeting **parser differentials** (sdists packed as V7 tar, wheels whose ZIP comment could be read as ZIP control structures; GNU-format tar sdists and any ZIP comment under evaluation); NuGet's **staged publishing** (uploaded package validated and repository-signed but withheld from search/restore — even for its owner — until a 2FA maintainer promotes it on the website; `dotnet package stage push` on the upload side); Farid Zakaria's two follow-ups on turning Nix builds into Bazel targets (*Build systems à la trace* records a build in the Rewind deterministic VM, modeling each `execve` as an MLIR-lowered genrule reproducing the cache.nixos.org NAR hash; *Genrules all the way down* transpiles 219 Nixpkgs packages into 2,386 Bazel genrules, finding Bazel runs fewer actions than Nix).
8. **Elsewhere**: Zakaria's `beer.drv.drv.drv` uses Nix experimental **dynamic derivations** to chain 51 derivations (each emitting the next + a verse of 99 Bottles of Beer; 50 bottles max before the store-path length limit), and surfaces `nix-store --query --deriver` returning `unknown-deriver` for content-addressed producers (filed NixOS/nix#16823); the mpld3 maintainer's handover issue attracted an account that replied to ten similar repositories within a minute three days earlier — a **slopsquatting / fake-maintainer-recruitment** pattern Nesbitt warns about, tying to his LLM-dependency-confusion and slopsquatting line of work; GitHub made security-advisory permissions GA (custom roles can grant advisory access without admin) and Dependabot alert-dismissal requests now expire after a year; *From Maintenance to Market* (Sovereign Tech Agency + iconomy) is a 47-page report on public OSS-maintenance investment reaching EU SMEs. Nesbitt tagged `git-pkgs clone v0.7.8` and `registries v0.14.0`.

Source: [[raw/articles/nesbitt.io--2026-11-21-this-week-in-package-management-html--280f8438.md]]

### "This Week in Package Management: 28 November 2026" (Nov 28, 2026)

Nesbitt's weekly digest (package-manager OPML collection, Mastodon posts/boosts, reader submissions). The headline is a **pre-authentication RCE on a first-party package registry** — the class of incident his supply-chain work argues registry operators are least prepared for.

1. **Hex.pm pre-auth RCE (CVE-2026-129514)** — on 23 November an attacker ran commands on Hex's web servers. The decoder for the `application/vnd.hex+erlang` content type ran **before routing and authentication** and accepted maps with a `__struct__` key; a crafted struct reached error-reporting code that applied a module/function/arguments taken from the request. 69 requests over 13 minutes before all six servers were replaced with a patched build. Packages and database verified unchanged (all 23 releases published during the window match audit-log entries; package/registry files match checksums), but **database reads are not logged**, so email addresses, bcrypt password hashes and 2FA secrets may have been read. Guidance: change password, reset 2FA, and fetch from `repo.hex.pm` rather than mirrors until a client release with the new signing system ships. Related: Ash 3.38.0 fixes CVE-2026-124283 (keyset pagination accepting crafted structs in client cursors).
2. **Parser differentials as a recurring exploit class** — three in one week, each a case where two tools disagree about the same artifact: a malformed **PAX header** tarball installing different files under pnpm vs npm (fixed in pnpm 12.x); **uv 0.13.10** rejecting ZIP archives whose central-directory compressed size understates the data descriptor (full file under uv, prefix under pip; GHSA-vjvj-3m3f-fgmm); and **GitHub Actions accepting invalid YAML** (a multi-line single-quoted scalar whose closing line is indented at parent-key level, forbidden by YAML 1.2.2 but accepted by GitHub — zizmor rejected a real workflow for it, suspected YamlDotNet guard that only fixed the double-quoted form). This is the same differential surface Nesbitt has tracked across PyPI, npm and Cargo.
3. **Credential-leak and sandbox fixes** — pnpm 12.23.0–12.24.0 / 11.29.0 stop reading `otp` from config files (a repository could use it to leak `${NPM_TOKEN}` to its own registry), reject `file:`/`link:` dependencies declared by registry packages, and send registry credentials only over HTTPS or loopback HTTP. Flatpak 1.18.6 fixes a setuid-root-file-creation-on-host bug via extra-data (CVE-2026-133842) and a `flatpak-portal` file-descriptor-passing sandbox escape (CVE-2026-133845). Docker Engine 29.10.1 fixes a read-only bind mount made writable during `docker cp` so copied files modify the host (CVE-2026-135124) plus unbounded reads parsing user/group/ID mapping files (CVE-2026-135844).
4. **Registry trust infrastructure** — Renovate 45.0.0–45.3.2 routes pnpm security updates through pnpm's release-age check (the automatic `minimumReleaseAgeExclude` entry previously let a malicious "fix" attached to a published advisory skip the cooldown). vlt 1.9.0 adds staged publishing (`vlt stage publish`, approved by a maintainer before public availability) and `vlt trust github` for GitHub Actions trusted publishing. Homebrew 7.0.16–7.0.17 enforces the attestation trust policy and drops basic credentials when a redirect crosses origins.
5. **Packagist transparency log and Alpha-Omega roadmap** — Igor Benko describes an append-only public log of security-relevant events (maintainers added/removed, packages transferred, versions created with commit reference, blocked reference-change attempts), funded by the Sovereign Tech Fund; stable versions have been immutable since June, which would have blocked the April force-push of a malicious commit behind the `intercom/intercom-php` 5.0.2 tag. Adermann and Boggiano's SymfonyCon slides list a five-phase Alpha-Omega artifact-integrity roadmap (Zstd archives of all tagged versions with checksums → Sigstore/build-provenance verification → scoped expiring API tokens → Trusted Publishing from chosen CI → `composer publish` with hardware-key-approved staged releases), against ~$1M 2026 running costs and ~$1.4M roadmap work. Packagist served **7.4 billion installs in October, up from 3.1 billion in October 2025**.
6. **Maliciousness scoring for new crates** — Adam Harvey (Rust Foundation) scored every newly published crate file 0.0–1.0 for looking malicious: of **135,548 crate files** published 11–21 November, four scored ≥0.9 and **all four were malicious**; lowering the threshold to 0.35 flagged 332 crates with the same four as the only malicious ones. A false-negative evaluation is planned for January 2027. Directly relevant to Nesbitt's line of work on LLM-generated package floods.
7. **Also**: RubyGems 4.1 content-addressable gems (a precompiled gem built for one Ruby ABI, named by a SHA-256 prefix e.g. `rubydex-0.4.4-aff68219.gem`, with new `CONTENT ADDRESSES` / `RUBY ABIS` lockfile sections); Astral's nine-measure Python supply-chain guide (SHA-pinned Actions, Trusted Publishing behind an approval-gated environment, three-day uv cooldowns, `no-build = true` wheels-only); **PEP 847** (Problem Details for the Simple Repository API, RFC 9457 error bodies) accepted 23 November as the first PEP of the new Python Packaging Council; `mise audit` (OSV.dev checks, `mise upgrade --vulnerable`); zizmor 1.33's `dangerous-checkout` audit; LWN receiving **two or three pitches a day for LLM-generated projects** (up from one or two news tips of any kind per week) and turning them down because the abandon rate is high and each project's community is one person with an LLM subscription.

Cross-reference: the Software Stewardship Lab announced seven research programs funded through Open Collective, including a study of AI's effect on maintainers and a growth fund for ecosyste.ms, which Nesbitt runs. See also [[entities/contributor-pledge]] (launched two days later, Nov 30) and [[concepts/ai-supply-chain-security]].

Source: [[raw/articles/nesbitt.io--2026-11-28-this-week-in-package-management-html--d0529bfd.md]]

### "The Contributor Pledge" (Nov 30, 2026)

Nesbitt launched **The Contributor Pledge** (contributorpledge.com) — a public, individually-signed eight-commitment pledge about respecting maintainers' time, built as an initiative of the **Software Stewardship Lab**, **ecosyste.ms**, and the **Open Source Pledge**, with Vlad Miricioiu. Origin story: while preparing **24 Pull Requests** (his December event since 2012) he realized "a pull request is now quick to generate and as slow as ever to review" and the receiving maintainers never signed up for it — so before asking thousands of people to open PRs, he opened one himself adding contributor guidelines users must agree to; Miricioiu's Open Source Pledge post "How to Respectfully Contribute to Open Source" supplied most of the same points, and the two merged it into a year-round, signable pledge: "the individual version of the Open Source Pledge, with a public commitment about maintainers' time in place of money."

The eight v1.0.0 commitments: read the rules (CONTRIBUTING/SECURITY/CODE_OF_CONDUCT), make meaningful changes (help people not promote yourself), quality over quantity (tested changes, mind CI, one open PR per project), research before coding, prioritise projects I use, **follow the LLM guidelines** (follow each project's policy, disclose where required, "be able to explain all of the code I submit"), no rush to merge, respect volunteers. Only one is LLM-specific — "the other seven are things I could have told a 24 Pull Requests participant in 2012"; generated PRs multiplied volume but claim-then-go-silent and contribution-graph typo fixes predate LLMs.

Mechanics: GitHub/email signing with GitLab/Codeberg/Gitea profile verification, public signatures with private emails (pseudonymous signing works), a lookup page + JSON API, versioned pledge text in `stewardshiplab/contributorpledge`, an optional GitHub App PR check, and opt-in/opt-out per project. Positioned against **vouching** (which gates newcomers who lack an endorser) — anyone can sign, projects can use both. Open problem: moderation when a signer breaks a commitment. Dedicated page: [[entities/contributor-pledge]].

Source: [[raw/articles/nesbitt.io--2026-11-30-the-contributor-pledge-html--fe2fdf2c.md]]

## LLM-Generated PR Spam Needs Collective Moderation Primitives (Dec 9, 2026)

In the *This Week in Source Control* digest of 9 December, Nesbitt relayed **William Woodruff's** argument that per-account bans are structurally inadequate once pull requests are cheap to manufacture. Banning a GitHub account closes one account or one organisation; the banned actor can still open pull requests in the maintainer's *other* organisations, where the maintainer frequently holds no moderation rights at all. Woodruff's proposal is **shared blocklists** that users and organisations subscribe to, each maintained as its own project with its own standards — with `vouch` cited as the best-known per-project tool of that shape.

The counter-risk Nesbitt's relay preserves rather than elides: a blocklist's purpose drifts into "a general list of people its maintainers dislike," and the failure mode Woodruff fears most is the **newcomer without an advocate** being added to a list and thereby excluded from every project that subscribes. That is the moderation-layer counterpart to Nesbitt's own slopsquatting / fake-maintainer-recruitment line of work — where the earlier posts argued automated review can be socially fooled, this one argues the *sanction* side cannot be scoped to a single repo either.

Relevant to [[concepts/agent-slop]]: the spam is a governance problem, not a detection problem, and a centralized trust-list "fix" reintroduces exactly the advocate-less-exclusion risk that agentic-agent submissions amplify.

Source: `raw/articles/nesbitt.io--2026-12-09-this-week-in-source-control-html--1d7d34f2.md` (Dec 9, 2026)

## Debian anacron backdoor + Node.js signing-key revocation (Dec 26, 2026)

The Dec 26 *This Week in Package Management* digest is the strongest single package-security issue in the series so far, and it is a supply-chain set rather than one story.

**Debian anacron backdoor — CVE-2026-159651.** Google's security team found a backdoor in Debian's `anacron` package **during an audit of Debian packages** (not from an incident report). Versions **2.3-46 to 2.3-53** run a **4KB file from `/tmp` as root** when its SHA-256 matches a hash **hidden inside an error-message string**. The code entered via a **December 2025 commit that introduced hash checking for anacron files — submitted as the fix for a bug the commit's own author had reported**, i.e. a self-authored "bug fix" as the delivery vehicle. Affected: Debian testing and unstable, plus Ubuntu 26.10; Debian stable and oldstable carry versions older than 2.3-46 and are unaffected. The Debian Security Team uploaded **2.3-53.1 on 24 December**, reverting the commit.

The detection fact worth recording: this is a maintainer-trust failure caught by an *external audit program*, which is the argument for why distribution-level review cannot rest on the review-the-maintainer model that the rest of Nesbitt's coverage assumes.

**Node.js release signing key revoked.** A key was **revoked on 9 December after malware ran on the machine holding its encrypted private key**. Downstream response is the interesting mechanism: **mise 2026.12.17 pins the `SHASUMS256.txt` hashes of the 21 Node.js releases that key signed and accepts its signatures on those releases only** — pinning the artifact rather than vouching for the key. **pnpm 12.31.0** updated its embedded copy of the Node.js release keys. This is the concrete answer to "what do you do when a signing key you trusted is gone," and mise's approach is a notable divergence from just rotating to the new key.

**Bundler index-confusion — GHSA-f5cg-m332-p2w3** (low severity). Fixed in Bundler **4.1.4** and **4.0.26**. A compromised gem source could list the same version **twice** in its index — first with the checksum recorded in `Gemfile.lock`, then with another. **Bundler 2.5.1 onwards replaced the locked checksum with the second one** and installed the matching gem, silently defeating lockfile verification. Fixed releases compare the second checksum against the locked one and abort on mismatch. The regression shape matters: the vulnerable behavior was introduced by a version *later* than the one users assumed was safe.

**OpenTofu fix-bypass — GHSA-3mc8-9hxh-qf8w.** OpenTofu **1.13.13** and **1.12.15** fixed a bypass of *the previous week's* fix: symlinks and specific filesystem paths in a module source evaded the new limits on file-reading functions during `tofu init`. The fix resolves all symlinks while parsing module sources. A second-instance of the "sanitize-then-canonicalize" ordering bug.

**Go checksum database now dual-signed with ML-DSA-44.** Filippo Valsorda and Neal Patel reported on the Go Blog that the transparency log is now signed with **ML-DSA-44 in addition to Ed25519**; from **Go 1.26.12 and 1.27.5**, `cmd/go` verifies both signatures when downloading modules. They recommend upgrading local toolchains *and any CI system that fetches* — i.e. the migration is not complete until the CI layer enforces it, which is where post-quantum transitions typically stall.

Relevant to [[concepts/software-supply-chain-security]] and [[concepts/ai-supply-chain-security]]: three of the five items are failures of *verification* rather than of code — a hidden-hash root exec, a compromised signing key, and an index-confusion that defeats lockfile pinning — which is the recurring shape across Nesbitt's package-management coverage.

Source: `raw/articles/nesbitt.io--2026-12-26-this-week-in-package-management-html--943c593b.md` (Dec 26, 2026)

## git-credential-oauth cross-host credential injection + a week of forge auth fixes (Dec 30, 2026)

The Dec 30 *This Week in Source Control* digest is dominated by authentication and authorization bugs rather
than the usual release round-up, and the headline item is a credential-helper vulnerability with an unusual
disclosure tactic attached.

**git-credential-oauth GHSA-vcv3-8jrf-g6v3 (high)** — reported by Haobo Huang and Rongen Wang of NitroHex
Security, fixed in **0.18.1**. A malicious Git server a user clones from or connects to could return an
**OAuth token containing a line break**. The extra lines were injected into the Git credential protocol and
**gave the server credentials for another host, such as github.com** — i.e. the malicious server you chose to
talk to harvested credentials for a host you did not. The helper now refuses line breaks and NUL in its output
and **requires HTTPS for its built-in public hosts**. The disclosure tactic is the part worth remembering as a
pattern: the maintainer **rotated the helper's OAuth client secret on github.com** to force users to notice,
and 0.18.2 carries the new secret while GitHub rejects older versions with `incorrect_client_credentials`.
The documented workaround for anyone who must wait is to configure the helper only for named hosts.
0.19.0 separately adds the OAuth **device flow** for Gitea (supported from Gitea 29.0.0), requests
`read:repository`/`write:repository` scopes, and configures Gitea and Forgejo hosts separately.

**Forgejo 17.0.5 / 15.0.15** — security releases that let administrators re-enable **Forgejo Actions**,
reversing last week's "disable it" advice. Four distinct fixes, all authorization-boundary failures:
(1) pull-request creation accepted git references *other than branches* as the base, letting an attacker run
their own workflow on a `pull_request_target` event **with access to repository secrets** — the base must now
be a named branch in the base repository; (2) a **second way to exploit repository initialisation**, via
writes inside the temporary directory, was found *after* the 17.0.4/15.0.14 fix, now gated by an unexpected-symlink
check; (3) anonymous issue search leaked issues from public repositories with **private owners** on instances
using the bleve/Elasticsearch/Meilisearch indexers — the previous release fixed only the database indexer, and
administrators on those indexers must **rebuild the issue index**; (4) with a trusted SSH certificate authority
configured, a public key signed as a **principal** could grant SSH access to another user's account because
principal lookups also matched user and deploy keys.

**Gitea merge-queue race GHSA-6pgr-frw3-h28m (medium)** — fixed *before the feature reached a release*. The
queue pushed a merge group to the protected branch **by ref name**, where CI had tested a *specific commit*; a
collaborator with write access could overwrite the group branch just after the queue built it and get an
**unreviewed commit merged**, with the race most reachable when a repository admin was the last to enqueue.
This is the canonical "TOCTOU between CI-tested commit and pushed ref" shape, and the fact it was caught
pre-release is the only good news in it.

**Gitea 29.0.0** ships **150+ security fixes** (details promised ~two weeks later) and is a useful index of
where forge auth hardening is going: tokens passed via the `token`/`access_token` **query parameter are now
treated as anonymous by default** (URLs land in proxy and access logs); OAuth2-app-created access tokens
**expire with the parent token** (≤1 hour by default) and access/deploy keys/tokens can carry an expiry;
**DSA SSH keys rejected**; **hybrid `ssh-mldsa44-ed25519` post-quantum keys** supported for users and host
keys, with ML-DSA available for passkeys; commits signed with **X.509 certificates** verifiable against a
configured CA list; a new **`[egress]` allow/deny section** controls outbound requests from webhooks,
migrations, mirrors and OAuth2 avatars (including via proxy); OpenID 2.0 removed; and pushes that bypass
Gitea's SSH/HTTP interfaces are always rejected.

**GitHub secret scanning** now detects **Anthropic OAuth tokens and client secrets** (with push protection on
by default), Baseten API keys, LogicMonitor SCIM tokens, CrowdStrike CIDs/Falcon tokens and GoDaddy PATs —
the Anthropic entry being the direct supply-side response to the December Claude-credential leaks.

**Radicle 1.11.0** fixed flaws in how **collaborative objects (COBs)** — Radicle's issues, patches and
repository identities — were signed, found in an audit following September's network-protocol disclosures
(no exploits observed on the public network). Anyone could **republish a change signed by another user** (e.g.
re-close a reopened issue), so actions now carry a **second signature covering their position in history**;
any user could act as a delegate by citing a **forged identity document**, so only accepted revisions of the
repository identity now count; clone/fetch could silently **fall back to an older identity and restore a
removed delegate's rights**; and a peer could crash a node with an oversized message, invalid timestamps or a
very long COB history. Requires Git 2.47 / OpenSSH 9.5; Radicle 2.0.0-alpha.1 (iroh-based node connectivity)
is in preparation.

**Non-security items with signal**: Stefan Sperling **imported Game of Trees (`got`) into the OpenBSD base
system** on 27 Dec — changes now commit to OpenBSD's CVS first and sync out to `got.git`, and the `devel/got`
port is removed. **Source.dev's SourceFS** describes a virtual filesystem that cuts checkout load on an
*unmodified* Git server: a checkout requests a shallow partial clone of commits+trees only, files in the
backend appear as virtual files with content fetched on first `open()`, and cached raw commit objects let
repeat checkouts skip the packfile — **AOSP checkouts 26× faster, local disk 120 GB → 307 MB**. And Paul
Mairo's "Adventures in hipsterland: trying out JJ" returns to Git from Jujutsu for a reason that is squarely
an agent-era argument: **an LLM resolves conflicts as they come up, so there is less reason to defer them** —
removing the main ergonomic win of jj's conflict-deferral model.

Relevant to [[concepts/software-supply-chain-security]] and [[concepts/using-git-with-coding-agents]]: the
week's
common shape is *authorization decided by the wrong field* — a token's line break, a PR base ref that isn't a
branch, an SSH principal that matches a deploy key, a merge queue that trusts a ref name instead of a commit.

Source: `raw/articles/nesbitt.io--2026-12-30-this-week-in-source-control-html--686dd965.md` (Dec 30, 2026)

## References

- raw/articles/nesbitt.io--2026-06-03-skills-registry-threat-models-html--63b9387d.md
- raw/articles/nesbitt.io--2026-05-27-chaoss-metrics-in-2026-html--c12cd929.md
- nesbitt.io--2026-04-06-the-cathedral-and-the-catacombs-html--220e6392
- nesbitt.io--2026-04-07-who-built-this-html--b5a6f50d
- nesbitt.io--2026-04-08-package-security-problems-for-ai-agents-html--cec0229c
- nesbitt.io--2026-04-09-package-security-defenses-for-ai-agents-html--aa01c0e5
- nesbitt.io--2026-04-10-package-registries-and-pagination-html--8b902b68
- nesbitt.io--2026-04-13-common-package-specification-html--d838ec3a
- nesbitt.io--2026-04-14-standing-on-the-shoulders-of-homebrew-html--e96ec339
- nesbitt.io--2026-04-15-the-tuesday-test-html--0a3358e9
- nesbitt.io--2026-04-16-features-everyone-should-steal-from-npmx-html--f9f32488
- nesbitt.io--2026-04-21-brief-html--7ba936c4
- nesbitt.io--2026-04-27-the-stages-of-package-installation-html--50f05a11
- nesbitt.io--2026-04-28-github-actions-is-the-weakest-link-html--0c77c59b
- nesbitt.io--2026-05-09-the-mismeasure-of-open-source-html--ab1e120e
- nesbitt.io--2026-05-12-not-a-security-issue-html--c464f9c9
- raw/articles/nesbitt.io--2026-06-04-gittuf-a-signed-log-for-git-refs-html--db92e96b.md
- raw/articles/nesbitt.io--2026-06-05-install-script-allowlists-html--3b0b8898.md
- raw/articles/nesbitt.io--2026-06-25-scrutineer-html--2ad1fbbe.md
- raw/articles/nesbitt.io--2026-06-26-incident-report-cve-2026-lgtm-html--da259599.md
- raw/articles/nesbitt.io--2026-08-13-supplier-security-questionnaire-html--5f6fc9cf.md
- raw/articles/nesbitt.io--2026-10-12-now-thats-what-i-call-technical-debt-html--c10d9aef.md
- raw/articles/nesbitt.io--2026-10-23-one-small-bug-html--9b2510ec.md
- raw/articles/nesbitt.io--2026-11-14-this-week-in-package-management-html--06956290.md
- raw/articles/nesbitt.io--2026-11-21-this-week-in-package-management-html--280f8438.md
- raw/articles/nesbitt.io--2026-11-28-this-week-in-package-management-html--d0529bfd.md
- raw/articles/nesbitt.io--2026-11-30-the-contributor-pledge-html--fe2fdf2c.md
- raw/articles/nesbitt.io--2026-12-09-this-week-in-source-control-html--1d7d34f2.md
- raw/articles/nesbitt.io--2026-12-26-this-week-in-package-management-html--943c593b.md
- raw/articles/nesbitt.io--2026-12-30-this-week-in-source-control-html--686dd965.md
