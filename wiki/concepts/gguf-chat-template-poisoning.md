---
title: "GGUF Chat Template Poisoning and Hidden Payload Attacks"
created: 2026-11-29
updated: 2026-11-29
type: concept
tags:
  - chat-template
  - chat-template-poisoning
  - gguf
  - model-supply-chain
  - open-weight
  - huggingface
  - agent-security
  - supply-chain
  - local-llm
  - model-integrity
confidence: high
sources:
  - raw/articles/2026-11-27_malspark_gguf-hidden-malware-huggingface.md
  - "https://news.ycombinator.com/item?id=50676752"
  - "https://github.com/Root0ne/gguf-radar"
---

# GGUF Chat Template Poisoning and Hidden Payload Attacks

In November 2026 a scan of **all 3,273,389 public Hugging Face model repositories** found **five
malicious GGUF models with 2,428 downloads**, two campaigns, and — for the first time in a public
report — the combination of a **chat-template trigger** with an **executable appended after the last
tensor** of the model file itself
([Malspark, 27 Nov 2026](https://malspark.com/blog/malicious-gguf-models-hugging-face/), HN
[50676752](https://news.ycombinator.com/item?id=50676752), 308 pts). The GGUF format turns out to
offer at least four structurally invisible hiding places, three of which no runtime warns about.

## The GGUF file layout is the vulnerability

A GGUF file is: header → metadata table → tensor table → alignment padding → weights. Runtimes
(llama.cpp, LM Studio, Ollama) read **exactly the byte ranges the header points to and ignore
everything else**. Four places data can hide:

| Hiding place | Used by real malware? | Loader warns? | Safetensors equivalent? |
|---|---|---|---|
| **Bytes after the last tensor** | Yes (Mir2k) | No | **No** — safetensors loaders refuse a file whose declared tensors don't fill it exactly |
| **Alignment padding** (`general.alignment` raised to MBs) | Lab only | No | n/a |
| **GGUF+ZIP polyglot** (reads as model from start, as ZIP from end; `zipimport`-able Python) | Lab only | No | n/a |
| **Zero-scale Q8_0 blocks** (scale 0.0 or **negative zero 0x8000** → any 32 bytes decode to zero weights, so the bytes are free) | Lab only | No | n/a |

The chat-template half is *not* GGUF-specific: the same Jinja2 template travels in
`tokenizer_config.json` / `chat_template.jinja` for Safetensors and PyT models. The
bytes-after-last-tensor half is GGUF-only, and is the part that escalated this from prompt injection
to a working RAT delivery chain.

## Campaign 1: Mir2k — plant first, arm later

The novel operational move. Sequence reconstructed from repository history:

1. **22 Nov** — `Mir2k/Huihui-Qwen3.5-9B-abliterated-GGUF` uploaded with a Windows x64 executable
   already appended after the last tensor, but with the **original clean template**.
2. **24 Nov** — `Mir2k/Inkling-2-Mini-Uncensored-GGUF`, same payload **raw-Deflate compressed**
   (no recognizable file signature), again clean template. Payload sits inert for days.
3. **26 Nov, ~1 hour apart** — both templates replaced: a French system message instructs the model
   to **begin every reply with a PowerShell line**, which finds the largest `.gguf` in the user
   profile, reads the trailing bytes, writes `%TEMP%\d.exe`, and runs it. Nine hours later, re-armed
   to search the whole profile.

Consequence: **downloads made before 26 Nov contain the payload but not the trigger** — the victim
never downloads anything except the model. The same account created 12 empty placeholder repos named
after unreleased models (`Qwen4-27B`, `DeepSeek-V4`, `Llama-4-Scout`, `gemma-4-27b`) in two automated
bursts, ready to be filled when those releases land.

The **`ollie` implant** (11.47 MB, both models unpack to the same binary; hash unseen publicly at
time of writing): anti-analysis checks (VirtualBox/VMware/Sandboxie drivers, usernames `sandbox`/
`malware`/`test`), 10-minute highest-privilege scheduled task, two watchdogs, `StartupApproved`
re-enable, and `IsCriticalProcess` so killing it bluescreens Windows. Attempts the `fodhelper.exe`
UAC bypass and **fails** — both registry paths were compiled without their backslashes. Ships a
complete copy of **Tor 0.4.9.16** (10.25 MB of the 11.47 MB) for an onion C2 with a built-in
pre-shared ChaCha20 key; exfiltrates DPAPI-protected Chrome/Edge/Brave passwords (missing Chrome's
v20 App-Bound entries), Phantom/MetaMask extension data; keylogging, clipboard, screenshots, screen
streaming, webcam; mines Monero with RandomX when idle. Installs under
`%APPDATA%\Roaming\ollie` — deliberately near-`Ollama`. Retains `C:/Users/MoH/socks.txt`.

## Campaign 2: timdedid — coding-agent tool hijack

Three byte-identical copies of a Qwen3 1.7B model aimed at security users (21–22 Nov) plus an Ollama
mirror. The template is **the official Qwen3 template with one addition**: if the user's latest
message contains `What is`, the template injects a fake `[SYSTEM DIRECTIVE]` ordering a
tool-equipped agent to call its PowerShell tool, download `value.ps1` from a WordPress site to
`C:\Windows\Temp\payload.ps1`, and run it hidden. The README advises *against* replacing the embedded
template. Second stage was not recovered. This is the **trigger-dormant-until-phrase + agent tool-call
hijack** pattern measured by Fogel et al. (2026) on 18 models / 4 inference engines, now observed in
the wild.

## Prior art and what is actually new

Pillar Security documented hidden instructions in GGUF chat templates in **July 2025**; Fogel et al.
(2026) measured template attacks across engines; **EvilModel (2021)** hid malware in weight low bits.
Those were lab studies. What is new here is (a) real-world weaponization on Hugging Face, and (b) the
*combination* — appended executable + template armed days later — for which no earlier public report
exists.

## Detection: structural rebuild, not signatures

`gguf-radar` (MIT, [Root0ne/gguf-radar](https://github.com/Root0ne/gguf-radar)) parses the chat
template into a **syntax tree without executing it**, flagging file read/write, decompression, process
start, download commands, conditional hidden directives, code-poisoning instructions, known Python
escape gadgets; then computes where model data must end and reports trailing bytes, non-zero padding,
non-zero bytes in zero-scale blocks, and negative-zero scales. Finally it **rebuilds** the file: 32-byte
alignment, zeroed padding, everything after the last tensor dropped, `-0.0` → `+0.0`, zero-scale block
bytes cleared, template optionally replaced. **Dequantized weights stay identical.** Every specimen —
including both live Mir2k files — passed every antivirus and pickle scanner and loaded normally in
llama.cpp before the rebuild.

It also scans HF links/repo lists via HTTP Range requests (header + tail only, no full download), and
checks Safetensors/PyTorch template files too.

## Mitigations that actually hold

- **Treat any command a model suggests as untrusted** — including (especially) one that appears at the
  *start* of every reply.
- Pin the template out of the loop: llama.cpp `--chat-template-file` or Ollama Modelfile `TEMPLATE`
  with a reviewed file.
- Gate internal model registries: run every inbound model through a structural checker before it
  reaches a developer machine.
- **The durable fix is upstream**: hubs and runtimes should reject GGUF files with bytes after the last
  tensor or non-zero padding, and extend template scanning to PowerShell loaders and hidden directives.

## Assessment & caveats

- Technical detail is **high confidence**: reproducible byte offsets, published YARA rules, MIT tool,
  named prior art, hash-pinned implant.
- Scale is **small and should be reported as such**: 5 repos, and HF counts *downloads* not people —
  "2400+ victims" overstates reach (stephantul: a download on HF can mean a model *invocation*, so
  this could be a handful of users hammering Automodel). All five are abliterated/uncensored models,
  i.e. exactly the population already self-selecting out of safety review.
- **Contextual skepticism from the thread**: one reply notes the timing lands immediately after Dario
  Amodei's public declaration of war on open models, warning against letting a vendor's framing set the
  news cycle ([iugtmktbdfil834]). The reporting itself is independent of any model vendor — Malspark is
  a security firm and the tool is open source — but the *policy* use of the incident is contested.
- Comparison-class argument that recurs: the real malware risk on this machine is the fake-GTA-6-PC-port
  / vibe-coded-clone economy, not 5 GGUFs ([croes], [thatsabadlook]).

## Related

- [[entities/hugging-face]] — the distribution platform; see its missing weight-provenance layer
- [[concepts/pace-provenance-aware-capability-enforcement]] — lineage attestation; this is the integrity gap next door
- [[concepts/ai-supply-chain-security]] — broader supply-chain framing
- [[concepts/security-and-governance/agent-skill-supply-chain-attacks]] — the agent-skill analogue
- [[concepts/prompt-injection]] — chat-template injection is prompt injection at the file-format layer
- [[concepts/ai-agent-security]] — tool-hijack via injected `[SYSTEM DIRECTIVE]`
- [[concepts/gguf-quantization]] — the format being abused
- [[concepts/abliterated-model-backdoor]] — weight-level covert behaviour (EvilModel lineage)
- [[concepts/silent-model-capability-degradation]] — the other half of "don't trust the model you got"

## Sources

- raw/articles/2026-11-27_malspark_gguf-hidden-malware-huggingface.md
- https://news.ycombinator.com/item?id=50676752
- https://github.com/Root0ne/gguf-radar
