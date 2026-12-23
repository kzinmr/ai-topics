# vercel-labs/zerolang — "The toolchain for agent-written machine code"

- **Source URL**: https://github.com/vercel-labs/zerolang
- **Homepage**: https://zerolang.ai
- **Captured**: 2026-12-23 (x-accounts-scan cron, from @ctatedev tweets)
- **Captured via**: GitHub README scrape (curl + tag-strip) + parent tweet
- **Type**: vendor README (Vercel Labs) — all claims first-party / vendor-run

## One-line

> **"Write the intent in plain English, and let agents write the machine code. No compiler, no build step. Agents write the machine code directly, and zerolang checks it before it runs."**

The repo's GitHub description: *"The toolchain for agent-written machine code."*

## What changed vs. the May 2026 "Zero language" framing

The May 2026 launch (see `raw/articles/2026-05-18_vercel-labs_zero-language-for-agents.md`
and `entities/zero-language.md`) presented **Zero** as an *agent-oriented systems
programming language* — humans/agents wrote Zero source, a compiler produced code, with
agent-friendly JSON diagnostics.

By **December 2026** the project's own tagline has shifted to a stronger claim: there is
**no compiler and no build step at all**. Agents emit **machine code directly**, and
`zerolang` **checks it before it runs**. The repo is now published at
`github.com/vercel-labs/zerolang` (the homepage `zerolang.ai` and the `zero` binary name
are unchanged; the earlier wiki page references `github.com/vercel-labs/zero`).

## Verification toolchain (`zero verify` + `zero --experimental=prove`)

The new durable substance is a **fail-closed, two-tier checking/proving layer** over
agent-written machine code:

- **`zero verify`** — *fail-closed* checking. Exits 1 (rejects) on:
  - decoder disagreements (cross-checked against **Zydis**, via
    `pnpm run test:crosscheck` / `test:parity` "fails on any Node vs. dist/zero disagreement"),
  - **unbounded loops**,
  - **illegal memory accesses**,
  - **unapproved syscalls** (syscall allow-lists are enforced per program).
- **`zero --experimental=prove`** — *opt-in formal proofs*. Runs an **SMT solver** on
  critical **pure routines** and writes machine-checkable **`zerolang-proof-receipt-v2`**
  reports.

The framing is "proved agent-written machine code": the program is not trusted because an
agent wrote it, but because the toolchain mechanically verifies/proves it before execution.

## Flagship example: `examples/pingpong` (the 984-byte HTTP server)

From the @ctatedev root tweet (2026-12-22, ID 2135449167329714222):

> *"How 🤏 is an HTTP server on disk with no runtime, no libc, no compiler? I asked an agent
> for an HTTP server that answers 'pong' on localhost. These are default release builds, no
> size tuning. For zerolang: **984 bytes of proved agent-written machine code**, plus headers
> and padding."*

README detail on the same example:

- `examples/pingpong` is a **6,349-byte HTTP/1.1 server** with a fixed **3,000 ms
  slow-client deadline**, **26 syscall sites checked against 15 allowed Linux syscalls**,
  and **6 pure leaves (243 B, 40 verification conditions**, including the 14-byte
  `check_timeout` routine) **proved with experimental `zero --experimental=prove`**.
- (Note the two byte counts: 984 B is the on-disk proved machine-code figure quoted in the
  tweet; 6,349 B is the full HTTP/1.1 server figure in the README example description. The
  984 B figure is "proved agent-written machine code, plus headers and padding" for the
  localhost-pong case; treat both as first-party.)

## Other examples / toolchain surface

- `examples/ocean-wasm` — a **5,970-byte WebAssembly SIMD ocean simulation** paired with a
  WebGPU draw pass (**14 functions and 23 loops checked**).
- Ships a **single binary across 7 platforms** (Linux x64/arm64 incl. musl, macOS x64/arm64,
  Windows x64): the `zero` CLI, `zero mcp`, `zero lsp`, a **built-in AArch64 emulator**, and
  a **built-in WebAssembly interpreter**. Prebuilt binaries attach to every GitHub release
  with `CHECKSUMS.txt`.
- On Linux x86_64, a `guest-exec` helper enables native `run-leaf`, `trace-leaf`, `run-elf`,
  `fuzz`, and project test execution; aarch64 leaves and static ELF64 images run on the
  built-in emulator elsewhere; WASM runs on the built-in interpreter everywhere.
- Build from source requires Node.js, pnpm, clang, lld.

## Install

```bash
curl -fsSL https://zerolang.ai/install.sh | sh
```

## Notes / gaps

- **All figures are first-party / vendor-run** (Vercel Labs, lead contributor `ctate`).
  No independent third-party verification of the proofs or the byte counts was retrieved.
- The "no compiler" framing is the project's own positioning; it still ships native
  prebuilt binaries and can build from source with clang/lld — the claim is that *agents
  author machine code directly and the toolchain verifies it*, not that no compilation
  tooling exists at all.
- Repo rename (`vercel-labs/zero` → `vercel-labs/zerolang`) inferred from the URL resolved
  in the Dec 2026 scan vs. the May 2026 wiki source; homepage `zerolang.ai` is constant.
