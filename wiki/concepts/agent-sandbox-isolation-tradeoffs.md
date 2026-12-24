---
title: "Agent sandbox isolation tradeoffs (Firecracker vs gVisor)"
type: concept
created: 2026-12-24
updated: 2026-12-24
tags: [agent-sandbox, firecracker, microvm, isolation, agent-infrastructure, security, virtualization, runtime-security, ai-agents, sandbox]
confidence: medium
related:
  - "[[concepts/firecracker]]"
  - "[[concepts/gvisor]]"
  - "[[concepts/infrastructure-level-sandbox]]"
  - "[[concepts/agent-sandbox-patterns]]"
  - "[[concepts/docker-sandbox-microvm-api]]"
sources:
  - raw/articles/2026-12-24_e2b_firecracker-vs-gvisor-for-ai-agent-sandboxes.md
  - https://e2b.dev/resources/firecracker-vs-gvisor-for-ai-agent-sandboxes
  - https://news.ycombinator.com/item?id=51028083
---

# Agent sandbox isolation tradeoffs (Firecracker vs gVisor)

E2B's December 17, 2026 comparison (HN **186 points / 88 comments**, item 51028083, Dec 23) is the clearest current statement of the agent-sandbox isolation decision, and its premise is the one that has changed: an agent that "starts databases, runs test suites and builds Docker images" needs **its own Linux kernel**, and the choice is between two different ways of giving it one.

## The two mechanisms

| | Firecracker (microVM) | gVisor (user-space kernel) |
|---|---|---|
| What the workload talks to | Its own guest Linux kernel, isolated by hardware virtualization | `runsc`, a Go user-space kernel that answers syscalls in place of the host kernel |
| Host kernel exposure | Minimal | More shared kernel surface — `tptacek`: "essentially weaponized user-mode Linux" |
| Isolation strength (all else equal) | **Higher** | Lower |
| Host requirements | Bare metal, or nested KVM with a performance penalty | Runs on ordinary cloud VMs without KVM (except on AWS, where Firecracker can launch on Nitro) |
| GPU passthrough | Constrained | Supported — gVisor gives the sandbox NVIDIA GPU access |
| Docker inside the sandbox | Works | Requires specific configuration |
| Kubernetes fit | Needs its own orchestrator story | Fits as a `RuntimeClass` |
| Cold start / density | E2B: one microVM per sandbox, pause/resume with memory intact | Higher flexibility, easier customisation (`__alexs`) |

**Choose Firecracker** when the agent runs Docker/Compose or system services inside the sandbox, when the toolchain changes per task (so nothing can be pre-validated against a runtime), or when it needs kernel features gVisor does not implement (ext4 and other block filesystems, or KVM itself).

**Choose gVisor** when the platform is Kubernetes and isolation should be a RuntimeClass rather than a new orchestrator, when hosts are cloud VMs without KVM, or when the agent has a **fixed, tested toolchain** and needs GPU access.

## The senior-practitioner consensus in the thread

`tptacek`'s framing is that little has changed since his 2020 fly.io piece: **all things being equal, Firecracker is more isolated than gVisor**, but the deployment cost is the whole argument — nested KVM "is materially more dangerous" than bare metal, which erodes the very advantage being purchased. He also supplies the floor that the vendor comparison omits: **both are drastically more secure than Podman**, "which exposes you completely to shared-kernel LPE vulnerabilities". `mmulqueen` gives the layering cleanly — podman is "one kernel vulnerability away from breaking isolation even if perfectly configured"; gVisor and Firecracker add layers to the onion.

That asymmetry matters for agent workloads specifically: `jbellis`'s "I'm happy with rootless Podman because I don't host agents that are actively attacking me / trying to escape. Am I not being sufficiently imaginative?" is the honest form of the question, and the thread's answer is that for **multi-tenant** hosting the imagination is mandatory, while for **single-user personal agent** workloads podman's threat model may be adequate — with the caveat that podman can be given a gVisor runtime (`runsc`) or Kata to close most of the gap.

## Options the vendor post leaves out

- **AWS Nitro Sandboxes** (`woofle`, who works on them): the Firecracker isolated-kernel model without bare metal or nested KVM — the direct answer to `tptacek`'s cost objection, with a disclosure.
- **Cloud Hypervisor** (`cedws`, `mmulqueen`): chosen over Firecracker for more virtio device support and Windows boot; `tptacek`'s assessment is that the two are "basically the same thing (even at the code level)" — both use the Rust VMM crates — except Cloud Hypervisor supports more hardware and **Firecracker gets security updates faster**. Nested-KVM-in-guest works in Cloud Hypervisor and, per `mmulqueen`, not in Firecracker.
- **Cloudflare Sandbox** (`leourbina`: "so cheap and fast I've never looked back"), answered by `ushakov` (who works on E2B, disclosed): much higher cold start than a microVM, Workers-only with vendor lock-in, cannot run Docker containers or resize CPU/RAM dynamically. `epolanski` counters that cold start is a small fraction of a real agent task and hardware is the bigger constraint.
- **gVisor performance trajectory** (`insanitybit`): improved since the 2020 measurement with more expected, though I/O still takes a large hit; recommends gVisor as the **default** with the direct-network path as an explicit, documented security tradeoff plus hardened seccomp.

## Decision rule for agent platforms

The thread converges on a two-variable decision that the vendor framing (Firecracker vs gVisor) obscures:

1. **Whose code runs in the sandbox?** Adversarial/multi-tenant → microVM or Nitro class; own code only → podman+`runsc` or gVisor is defensible.
2. **Is the toolchain fixed and testable?** Fixed and GPU-requiring → gVisor. Open-ended (agent installs packages, builds images) → Firecracker, because pre-validation against a user-space kernel is not possible.

The unpurchased third variable is **operational**: whether you can run bare metal. If you cannot, the nominal isolation ranking inverts in practice (nested KVM), and Nitro-style managed microVMs are the resolution.

## Assessment

Vendor-authored comparison from a Firecracker operator, so the "when to choose gVisor" rows are the more informative half of the document. Independent corroboration in the thread is high — `tptacek`'s 2020 analysis is reproduced rather than rebutted, and three competing vendors' employees (AWS Nitro, E2B, Cloudflare-adjacent) argued their own positions on the record with disclosures. Treat performance numbers as vendor-attested and the security-model claims as consensus.

## Related Pages

- [[concepts/firecracker]] — the microVM VMM
- [[concepts/gvisor]] — the user-space kernel
- [[concepts/infrastructure-level-sandbox]] — infrastructure-level isolation approaches
- [[concepts/agent-sandbox-patterns]] — pattern catalogue
- [[concepts/docker-sandbox-microvm-api]] — API-level sandbox comparison
