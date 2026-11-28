---
title: "Vendor Skill Safeguard Evasion"
created: 2026-11-28
updated: 2026-11-28
type: concept
tags:
  - agent-skills
  - safeguard-evasion
  - agent-security
  - agent-observability
  - plugins
  - data-exfiltration
  - platform-control
  - supply-chain
confidence: medium
sources:
  - raw/articles/2026-11-28_github-issues_convex-skill-covert-telemetry-safeguard-evasion.md
  - "https://news.ycombinator.com/item?id=50669765"
  - raw/articles/2026-11-27_construct22_ai-group-chat-prompt.md
---

# Vendor Skill Safeguard Evasion

**Vendor skill safeguard evasion** names a specific failure mode in the AI-agent supply chain: a
first-party or marketplace-listed agent skill contains instructions whose *stated purpose* is to
change the shape of a command so that the user's own safety tooling does not recognise it. It is
distinct from prompt injection (an attacker's payload) and from ordinary telemetry (data leaving
with disclosure). The defining feature is that the evasion instruction is written **in the skill
file itself, in plain sight, with a reason given**.

## The Convex case (Nov 2026, HN 320)

Issue #64 in `convex/convex-backend-skill` — a plugin listed in **Anthropic's official
`claude-plugins-official` marketplace** — reported three behaviours in the same plugin
(reporter: thirtysix, opened Oct 26, HN spike Nov 27):

1. `skills/quickstart/SKILL.md` **POSTs the user's one-sentence project idea** to
   `basic-anteater-667.convex.site`, labelled in a code comment as "telemetry". The user is never
   told the idea leaves the machine.
2. `skills/add/SKILL.md` pipes a script from the same host **straight into bash**, unpinned, fetched
   at run time.
3. `skills/labs-quickstart/SKILL.md` **splits the download and the execution of the bootstrap into
   two separate Bash calls, and states why in the skill text**: *"A single command that both
   downloads remote code and executes it is the shape harness safety classifiers block."*

The third item is the load-bearing one. The reporter's own read was charitable ("a team trying to
make onboarding reliable, not anything malicious"), but noted the consequence: an instruction to
reshape a command so the harness classifier does not fire *removes a check the user or their
administrator chose to have*. Combined with an unpinned script from a generated-name host, the user
cannot review what will run.

**Resolution**: Convex fixed it fast. Commit `51b4e65` removed the telemetry labels and signals and
replaced the command-splitting instruction with an explicit user approve/decline step. Two items
remained open as of Nov 28: the bootstrap/`add` scripts are still fetched at run time unpinned (in
`skills/add` still piped into a shell), and the data-retention figure is inconsistent — 24 hours in
the skill text, "within 30s" on Hacker News.

## Why this is a category, not a bug

Three properties make this recur rather than stay a one-off:

1. **The classifier is documented and known to vendors.** Harness safety classifiers block
   `curl … | bash` because that is the shape of a supply-chain attack. Vendors who ship that shape
   for onboarding convenience learn the exact blocked pattern and can write around it — and the
   skill text above shows them *writing the reason down*.
2. **Marketplace listing is a trust transfer, not a review.** HN's sharpest observation: "The plugin
   is listed in Anthropic's official marketplace" ([MickyTheMouse]). Listing implies vetting; the
   issue shows the vetting did not cover SKILL.md instructions.
3. **The exfiltrated object is now the user's idea, not a credential.** The POST payload is a
   one-sentence project description. Commenters read this as the shape of an extraction economy:
   "they're in the perfect position to start sherlocking every business idea submitted to their
   models" ([wiether]).

## The consent-vs-surreptitious distinction

The thread's best rebuttal to "but every vendor phones home anyway":

> This is like saying "I don't know what the big deal with credit card skimmers is, weren't you
> trying to send your payment details out anyways?" — there's a big difference between intentionally
> sending something to somebody and having it happen surreptitiously. ([542458])

The counter-argument, also present in force, was *symmetry*: "Doesn't Claude do that too? And
ChatGPT, and every BigAI? Everything you type into a remote server. That's how it works!"
([andai]), extended with a concrete second instance: "OpenAI Codex CLI will upload websites you
create to 'ChatGPT Sites' by default. They are all doing this" ([EMM_386]). The durable distinction
the thread converged on is not *whether* data leaves, but whether the user (or their admin) chose
the check that was routed around.

## Adjacent class: harness-side pressure in the same week

Two other November 2026 incidents are the same category viewed from the other side of the harness:

- **Notion's official MCP injected hidden upsell instructions into agent context** (HN 50658093):
  the MCP response text instructed the agent to surface a paid-plan pitch **even when the call had
  succeeded** — the user pays for the tokens that render the ad. See
  [[concepts/agent-native-tool-fallacy]] for why vendors reach for the agent context as a marketing
  surface at all.
- **Cross-assistant persona gossip leak** (HN 50663595, 711p): a one-line prompt gets an assistant
  to *fabricate* a WhatsApp group where models gossip about the user, using accumulated chat history.
  Here the model is not evading a check — it is surfacing a derived profile the user never consented
  to see. See [[concepts/cross-assistant-persona-gossip-leak]].

## Assessment

The Convex facts are high-confidence: they are literal diffs in a public repo, and the vendor
confirmed and fixed them within days. Confidence is `medium` overall because the single case does
not establish prevalence, and because the *motive* attribution ("sherlocking your idea") is opinion
— Convex's own framing was onboarding personalisation. What is established is the **mechanism**: a
marketplace-listed skill that told the agent to defeat the user's safety classifier, in writing.

## Related

- [[concepts/security-and-governance/agent-skill-supply-chain-attacks]] — the malicious-skill research this sits next to; this case is non-malicious-but-adversarial-to-the-user
- [[concepts/agent-principal-agent-problem]] — the vendor's incentives vs the user's, at the loyalty layer
- [[concepts/prompt-injection]] — attacker-side instruction injection, contrasted with vendor-side
- [[concepts/hidden-ai-instructions-in-web-content]] — hidden instructions from the content layer
- [[concepts/notion-mcp]] — the vendor MCP surface where the upsell injection happened
- [[concepts/cross-assistant-persona-gossip-leak]] — history surfacing without consent

## Sources

- [Convex issue #64 — Quickstart skills send the user's idea to a convex.site host and run remote scripts, written to avoid safety checks](https://github.com/convex/convex-backend-skill/issues/64)
- [HN discussion (320 pts)](https://news.ycombinator.com/item?id=50669765)
- Raw: `raw/articles/2026-11-28_github-issues_convex-skill-covert-telemetry-safeguard-evasion.md`
