---
title: "Open Source Agent Harness and GitOps"
created: 2026-12-13
updated: 2026-12-13
type: concept
tags: [agent-harness, agent-as-code, agents-md, agent-skills, harness-migration, ci-cd, enterprise-agents, agent-governance]
sources:
  - raw/articles/sierra-ai-blog-unity--b824292d.md
  - raw/articles/2026-12-11_warp_introducing-the-open-factory-spec-an-open-specification-for-software-factories.md
related:
  - "[[entities/sierra]]"
  - "[[concepts/dark-factory-software-factory]]"
  - "[[concepts/agent-integration-platforms]]"
  - "[[concepts/context-engineering/context-lock-in]]"
confidence: medium
---

# Open Source Agent Harness and GitOps

**One-line**: In December 2026 two vendor posts converged on the same structural claim — an agent's definition should be a **folder of plain files** (`AGENTS.md`, skills, config) that any third-party harness can mount, and therefore a **commit** in the repo that already holds CI/CD, security scans and branch protection.

Sierra **Unity** (Sachi Shah, Dec 11, 2026) and Warp's **Open Factory Spec** (Dec 10, 2026) are separate products but share four commitments. Neither is a standard yet; both are MIT- or early-access vendor artifacts, so treat the convergence as a design trend, not an agreed spec.

## The shared thesis

| Claim | Sierra Unity | Warp Open Factory Spec |
|---|---|---|
| Unit of definition | One folder per agent, organized "by convention the way a Ruby on Rails or Next.js project is" | Directory tree with `factory.yaml` as entry point + supporting files |
| Contents | `AGENTS.md`, Journeys, Tools, Knowledge bases, Simulations | Agents (instructions/skills/model config), Workflows, Automations, Governance, Evaluation |
| Externally-authored skills | Sierra ships its own build/run/test skills for "any harness to follow" | Composable reusable agents, workflows, skills, evaluation criteria |
| Harness | Mount in **Codex, Claude Code, or your company's own harness** | Runtime of your choice interprets the spec; "Warp Factories is one implementation" |
| Release path | Every agent change is a commit → same CI/CD, security scans, compliance checks, branch protections; simulations run in CI so a broken conversation fails the build like a broken unit test | Version the factory, review changes through pull requests, roll back when necessary |

## Argument each side makes

**Sierra — "harness first", configuration as context.** Twenty years of software designed interfaces for two users: a UI for people, an API for software. Agents are a third user and neither gives them what they need. To change a returns policy an agent needs more than an API call: where the policy is defined and what else depends on it. Coding agents are effective on source code precisely because a harness gives them a folder to explore with `AGENTS.md` as the map and skills as the procedures. SaaS has not kept up: configuration lives in database rows plus the vendor's own code, so each vendor shipped its own **copilot — "really a harness, customized for one app and kept behind closed doors"** that you cannot manage centrally or drive from your own harness. Result: a dozen copilots, one team operating each. Unity's counter-move: the agent folder lives in *your* repo, so a harness working on the website can proactively find the agent tool that quotes the same promotion and update both in one PR. Sierra's framing goes past infrastructure-as-code: "It's not only configuration as code. It's **configuration as context**." Agent Studio and Git stay in sync — an edit in the UI becomes a commit on the same branch as an engineer's Codex change, so code and no-code are "two views of one artifact, not two copies that drift apart". Status: **early access with 15+ companies** (banking, healthcare, telecom, travel, retail) and how Sierra's own engineers build agents. Sequel to [[entities/sierra]]'s "ship the experience, not the org chart" post — one conversation-owning agent only works if every team can build it without adopting a new tool.

**Warp — factories as code.** "The systems that build software should be engineered with the same rigor as the software they produce." The explicit analogy is infrastructure as code: just as IaC changed provisioning, **factories as code** will change how we define, operate and improve the systems that build software. Four reasons to define a factory in code: version it (review via PRs, roll back), reproduce it (shareable configs across teams/environments), extend it (compose from reusable agents/workflows/skills/eval criteria), improve it (experiment with configurations and measure). Versioning gets the most emphasis: when factory performance moves, teams must be able to say *what changed*. Warp derives the spec from operating factories that merged tens of thousands of PRs, publishes it under **MIT**, and states a separation principle — the factory definition is decoupled from the infrastructure that runs it, so "engineering organizations should be able to invest in building and improving their software factories without locking themselves into any one infrastructure provider." Warp will maintain it initially and intends to open development to the community.

## Where the two differ

- **Unit of versioning**: Sierra versions *one agent* (a folder inside a larger app repo); Warp versions *the whole production system* — agents plus workflows, automations, approval gates and evaluation. Sierra's folder is a component of an application; Warp's `factory.yaml` is a replacement for the SDLC.
- **Who the third user is**: Sierra's agent is a *customer-facing application* somebody configures. Warp's factory is a *toolchain* somebody operates.
- **Headlessness**: Sierra draws the operational consequence — "because the agent is files, Sierra can run headless", maintained by your own automations without opening Agent Studio. Warp reaches the same place from the governance side (approval gates and permissions declared in files).

## Assessment

- **Genuine new content**: the harness-mountable agent folder (`AGENTS.md` + vendor skills shipped for foreign harnesses) and agent-simulation-in-CI are new operational mechanics; the factory-as-code framing extends the June/October 2026 Warp material (see [[concepts/dark-factory-software-factory]]) from memo and rollout tactics to a machine-readable spec.
- **Vendor motive to discount**: both posts argue for a platform the author sells. Sierra's "dozen copilots" line is the case against incumbent SaaS copilots, and its "run headless" line quietly concedes that the vendor UI is otherwise the default path. Warp's openness is time-limited — it retains initial control of the spec.
- **Open questions**: no independent implementations of OFS yet, and no evidence on how agent-file conventions interact across vendors. Whether `factory.yaml`-style layouts migrate between platforms is exactly the claim neither party can yet demonstrate.
- **Adjacent risk** raised but not answered: portability of the *definition* does not address portability of the *memory/state layer*, which other sources in this wiki demand the enterprise itself own (see [[concepts/context-engineering/context-lock-in]]).

## Related

- [[entities/sierra]] — Unity's publisher; the org-chart-not-agents argument it completes
- [[concepts/dark-factory-software-factory]] — Warp's factory-engineering lineage (June/Oct 2026 memos, Uber scale data)
- [[concepts/agent-integration-platforms]] — the copilot-fragmentation problem Sierra's harness-first pitch attacks
- [[concepts/context-engineering/context-lock-in]] — enterprise-owned memory vs vendor harness
- [[concepts/agent-skills]] — the portable instruction unit both posts rely on
- [[concepts/harness-engineering]] — the harness abstraction agents run inside

## Sources

- Sierra, "Unity: Bring your own harness" (Sachi Shah, 2026-12-11) — https://sierra.ai/blog/unity — raw: `raw/articles/sierra-ai-blog-unity--b824292d.md`
- Warp, "Introducing the Open Factory Spec" (2026-12-10) — https://www.warp.dev/blog/introducing-the-open-factory-spec-an-open-specification-for-software-factories — raw: `raw/articles/2026-12-11_warp_introducing-the-open-factory-spec-an-open-specification-for-software-factories.md`
