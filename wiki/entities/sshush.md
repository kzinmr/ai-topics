---
title: "SSHush — Policy-Aware SSH Agent"
created: 2026-12-20
updated: 2026-12-20
type: entity
tags: [agent-security, developer-tooling, agent-tooling, cybersecurity, ssh-backdoor, runtime-security, ai-agents]
sources: ["[[raw/articles/2026-12-20_sshush_policy-aware-ssh-agent]]"]
confidence: medium
---

# SSHush — Policy-Aware SSH Agent

**SSHush** (sshu.sh) is a **policy-aware SSH agent**: an `ssh-agent` replacement that mediates between SSH clients (including autonomous coding/AI agents holding a shell) and the user's private keys, applying per-request policy before it will sign. It hit Hacker News on 2026-12-19 (76 points, 22 comments, HN item 50970919).

## What it adds over a plain ssh-agent

A conventional `ssh-agent` will sign any authentication request the environment can reach — an AI agent that has been handed a shell can use the agent's keys for *anything* the keys allow. SSHush interposes a policy layer so a key only signs when the request matches an allowed context: which principal/process is asking, what host it targets, and so on. In other words it turns "the key is loaded, use it for everything" into "the key signs only for these declared purposes."

The problem it addresses is squarely in the [[concepts/agent-credential-leasing]] / [[concepts/sandbox]] space: agents that are given broad, ambient credentials they can use beyond their task.

## HN reception

The thread is a good sample of the security-skeptic + practitioner split:

- **Skepticism about AI-authored security tooling** (`pratyahava`: "you really think anyone sane would use an AI-generated app for managing their ssh keys"), and the view that the same is achievable with proven primitives — separate per-process agents, `ssh-add -t`/`-h` lifetimes (`riedel`).
- **Secretive as the reference point** (`9dev`, `rlt`) — macOS Secure Enclave-backed key storage with a Touch ID gate. SSHush's claimed edge is richer *request metadata* (what the request is for, who it's from) that Secretive does not surface. Commenters extrapolated the same pattern to **API tokens**: keep tokens hidden from agents and inject them by intercepting HTTP (`rlt`).
- **Cryptographic limits raised** (`francisling`, `rblaubaer`): the SSH agent protocol only cryptographically sees a *signature request*; binding a key use to a specific repo/exec must be **inferred out-of-band or enforced server-side** (OpenSSH 8.9+ `session-bind@openssh.com`, server-side exec checks). This is the real boundary of any client-side policy agent.
- **Escalation-profile idea** (`mmnfrdmcx`): the key lives outside the sandbox; the agent inside only gets a signature if it presents a valid escalation — the same "credential leasing" shape as [[concepts/agent-credential-leasing]] (`lend`).

## Why it matters

SSHush is an early, concrete example of **agent-era access control**: rather than trusting an agent with a key, you trust it with a *policy-gated signer*. It connects the classic Unix credential story to the emerging agent-sandbox problem. Related pages: [[concepts/agent-credential-leasing]] (temporary, scoped credential grant), [[concepts/sandbox]] (where the agent runs), and the contrast case [[concepts/claude-code/claude-code-vsx-backdoor]].

## Open questions

- What exactly can the SSH agent protocol *verify* vs. what SSHush must *assert* from its own side-channel context? (The thread flags this as the crux.)
- Does per-request policy survive agent-forwarding, where OpenSSH forwards all keys indiscriminately (`thayne`)?
- Adoption risk: is an AI-generated tool trustworthy enough to sit in the credential-signing path?

## Sources

- Raw: [[raw/articles/2026-12-20_sshush_policy-aware-ssh-agent]]
- Site: https://sshu.sh/
- HN: https://news.ycombinator.com/item?id=50970919
