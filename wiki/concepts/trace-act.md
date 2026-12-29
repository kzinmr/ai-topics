---
title: "TRACE Act (H.R.11301) — Foreign-Origin Open-Weight Registration Bill"
type: concept
created: 2026-12-12
updated: 2026-12-29
tags: [trace-act, open-weight, ai-regulation, regulation, policy, geopolitics, ai-governance, open-source, industry, controversy, anthropic, lobbying]
sources:
  - raw/articles/2026-12-12_impidev_dario-amodei-trace-act.md
  - raw/articles/2026-12-12_neilmacintyre_notes-on-the-trace-act.md
  - raw/articles/2026-12-28_biometricupdate_trace-act-identity-checks-download-ai-models.md
  - https://news.ycombinator.com/item?id=50852005
  - https://news.ycombinator.com/item?id=50847856
  - https://news.ycombinator.com/item?id=50842509
related_concepts:
  - open-weight-bill-push-dec-2026
  - open-weight-ai-regulation
  - ai-policy
---

# TRACE Act (H.R.11301) — Foreign-Origin Open-Weight Registration Bill

On **December 9, 2026**, Reps. **Josh Gottheimer** (D-NJ) and **John Moolenaar** (R-MI, chair of the House Select Committee on the Chinese Communist Party) introduced the **TRACE Act (H.R.11301)**, framed publicly as a response to Chinese state-backed hackers using free open-source AI tools against US critical infrastructure. It became the day's #1 HN story (item 50852005, ~2002 pts / 967 comments) not for its stated anti-hacking purpose but for the argument that it is a **capture play against foreign-origin open-weight models** — and that the lab with the most to gain, Anthropic, has documented ties to both sponsors.

## What the bill does

- Requires **individuals and companies hosting model weights** developed by a **"foreign entity of concern"** (China, Russia, North Korea, Iran) **above a Commerce-set, annually-adjusted parameter threshold** to **record who uploaded and downloaded** those models.
- Records must be retained **up to 2 years** after a user's account was last accessed; the bill sets **no minimum** retention period.
- Also captures people who upload/download certain **agent loops and harnesses** developed in a designated country.
- **Derivatives are explicitly in scope**: fine-tunes, distillations, mergers and **quantizations** — i.e. quantizing a Chinese model to GGUF or fine-tuning it abroad does not put you out of scope.
- Qualifying foundation models can enter scope via the **Commerce parameter threshold or a designation**, **without any hacking purpose or criminal use** being shown.
- Platforms named in the press release as covered hosts: **Hugging Face and GitHub**.
- The bill **explicitly disclaims a ban**: *"Nothing in this section may be construed as … authorizing the denial of access to a user that is in compliance with the requirements of this section."* It is a **registration/KYC regime, not a prohibition** — though critics read it as groundwork for later censorship.

## Why it is contested

**Neil Macintyre** ("Notes on the TRACE Act") makes the structural critique: the stated threat is *Chinese state-backed hackers*, who obviously have other means of obtaining Chinese weights that don't route through a US-jurisdiction host; the parameter threshold is *"woefully underspecified"* with no guidance on what the number should be based on; and the **2-year retention window is incoherent** for a model that could today support CBRN weapon development (why would it be harmless two years from now?). His sharpest point on unintended consequences:

> The only real winners of this bill … are model hosts like Hugging Face who would have a legal moat to competition. Academic institutions, startups, and even individual researchers who fine-tune a model … can simply host their model weights on an FTP server today; if this bill were to pass, they would likely need to contract a third party to manage the identity records for legal protection. At best … ineffective bill that adds administrative bloat… At worst, it's laying the groundwork to censor what models are available for public use.

## The Anthropic / lobbying connection

The impidev Substack piece (the viral HN submission) assembles a **conflict-of-interest record** linking the sponsors to Anthropic. Treat the causal claim as **contested**, the underlying facts as reported:

- **Campaign money**: donors reporting Anthropic as their employer gave the two principal campaign committees **at least $45,750** during the 2025–2026 cycle. HN pushback: *"[tmyrden] The idea that $45,750 in personal campaign contributions is being presented as evidence of an elaborate conspiracy to manipulate a potentially trillion-dollar industry is comical"* — answered by *"[hackyhacky] You must be new to Washington? It's called lobbying and that's exactly how it works… out in the open because it's legal."*
- **Funded advocacy**: an advocacy organization Anthropic says it funded with **$40 million** ran ads praising Gottheimer and announced promotion of Moolenaar (Anthropic's July announcement earmarked funds for Public First Action education/policy work and excluded candidate-election use).
- **Direct policy advocacy predating TRACE**: on **June 25, 2025**, Anthropic co-founder and head of policy **Jack Clark** testified before Moolenaar's CCP committee urging Congress to *"implement appropriate export restrictions on certain model weights."*
- **Gottheimer's own office** documents engaging directly with Amodei (May 2026, pressuring Anthropic over Project Glasswing cybersecurity-finding restrictions).
- **Commercial stakes**: Hugging Face's Nov 30, 2026 report says Chinese labs produce a majority of the Hub's most-liked open models and **Qwen alone has >180,000 derivatives** (with DeepSeek, Kimi central). Friction on those families pushes users toward hosted proprietary services — including Anthropic's.
- **Counter-signal in comments**: *"[glimshe] Open LLMs or foreign Open LLMs? … Amazon, Meta, NVidia [have] a strong economic interest in maintaining domestic open weight LLMs, even if regulated through KYC laws"* — the bill is geography-targeted, and domestic open-weight backers (Nvidia/Meta) oppose it (see the Politico Nvidia/Microsoft coverage cited in [[concepts/open-weight-bill-push-dec-2026]]). A commenter also noted the tension that the **CIA is reportedly sharing China-AI intelligence with top US labs** (WaPo, Dec 8).

## Assessment

| Claim | Confidence |
|---|---|
| TRACE Act (H.R.11301) requires KYC-style registration of foreign-origin, above-threshold model weights + harnesses | high — bill text quoted by two independent write-ups |
| Anthropic-funded advocacy promoted both sponsors; Jack Clark testified for weight-export restrictions (Jun 2025) | medium-high — public record, one-sidedly assembled |
| TRACE is designed to benefit Anthropic / kill open weights | **contested/alleged** — motive argument, not established; sponsors + lab deny a ban |
| Bans/registration are unenforceable against proliferation | medium — archival economics, GigaChat precedent (see sibling page) |

TRACE is the **registration/KYC** arm of the December 2026 open-weight legislative wave; the **weight-release bans** and the **Jacobs frontier-oversight bill** are the sibling instruments in [[concepts/open-weight-bill-push-dec-2026]].

## Late-December coverage (Biometric Update, 27–28 Dec 2026)

Biometric Update's long-form analysis (HN 51068225, 137 pts) reframes TRACE as the extension of a
broader **identity-verification wave** pushing KYC into model *distribution*, not just deployment:

- The bill would require platforms such as [[entities/hugging-face]] and GitHub to **collect and
  retain personal information identifying people who upload or download** certain AI models,
  autonomous agents, and related tools **originating from foreign entities of concern** —
  registration before upload/download is permitted.
- **Two advocacy campaigns** formed specifically to oppose it, arguing the regime (a) creates
  repositories of sensitive personal information, (b) undermines **anonymous research**, and
  (c) gives commercial AI providers a **competitive advantage** over publicly available
  alternatives — the capture thesis restated in digital-rights terms.
- **Microsoft's parallel KYC push**: Microsoft is urging governments to establish
  know-your-customer requirements for **cloud computing providers** that sell frontier-scale
  compute or elevated access to high-risk AI capabilities — verify customer identity, determine
  who ultimately controls the purchase, and monitor accounts for misuse. TRACE extends the same
  principle to the one route cloud KYC cannot cover: downloading a model to run locally **without
  any commercial relationship** to a provider. The pairing matters — critics read the two proposals
  as complementary pincers (cloud KYC + download KYC) closing off anonymous access to frontier
  capability entirely.

## Related

- [[concepts/open-weight-bill-push-dec-2026]] — the companion weight-release-ban bills + "labs are in on it" thread.
- [[concepts/open-weight-ai-regulation]] — the July 2026 "Kubernetes Moment" policy debate this escalates.
- [[concepts/ai-policy]] — broader AI policy context.
- [[entities/dario-amodei]] — the lab CEO the lobbying record points at.
- [[entities/anthropic]] — the beneficiary alleged in the viral framing.
