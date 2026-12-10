---
title: "Clémentine Fourrier's public AI cyberattack timeline (CybelHF / AI-attacks-timeline)"
source: https://huggingface.co/spaces/CybelHF/AI-attacks-timeline
domain: huggingface.co
captured: 2026-12-10
captured_by: x-accounts-scan (@clefourrier thread)
type: dataset-thread
---

# The public record of AI-involved cyberattacks: 113 cases, and what it actually says

**Artifact**: Hugging Face Space `CybelHF/AI-attacks-timeline` — https://huggingface.co/spaces/CybelHF/AI-attacks-timeline
**Built/maintained by**: Clémentine Fourrier (@clefourrier), with a UX review credited to `@thibaudfrere`.
**Thread**: 2026-12-10 — root https://x.com/clefourrier/status/2131047144425492852

Fourrier's framing on why she built it: *"Back in AI after a year and everyone's stressed about AI cyberattacks. So I went through what's public."* The Space is **public and updated daily**, and contains, in her words: *"what was taken — the full timeline — how benchmarks compare to real attacks (are they realistic?) — detection & remediation."*

## The three headline findings

| Finding | Figure |
|---|---|
| Case volume | **Rising fast** (no absolute rate given in the thread) |
| Known entry points that were **basic security gaps** | **89%** |
| Cases that name or suspect a specific model | **41 of 113** (~one third) |

The 89% number is the load-bearing one: on Fourrier's read of the public record, the dominant cause of AI-involved intrusions is not model capability but **unpatched/unconfigured basics** — the attack surface that would have been exploited regardless of who wrote the tooling.

## Which models get named (the third-of-cases subset)

From the thread reply https://x.com/clefourrier/status/2131047149160874490 — of the 113 cases, only **41** name or suspect a model. Within that subset:

| Model / lab | Share of the 41 | Weight class |
|---|---|---|
| **Anthropic** | 29% | 🔒 closed |
| **DeepSeek** | 20% | 💚 open |
| **Google** | 20% | 🔒/💚 both |
| **OpenAI** | 17% | 🔒 closed |
| **GLM** | 7% | 💚 open |

Two conclusions Fourrier draws from this table, both worth keeping separate:

1. **Closed models get named more than open ones as attackers** (root tweet). Aggregating the closed-only rows (Anthropic 29% + OpenAI 17% = 46%) against the open-only rows (DeepSeek 20% + GLM 7% = 27%), with Google's 20% spanning both.
2. **"Closed weights didn't stop anyone... 👀"** — her own gloss. This is an argument about *efficacy of weight closure as a control*, not about relative capability: the named-and-suspected set includes closed labs at a higher rate, so withholding weights demonstrably did not prevent their use in these incidents.

## What this does and does not license

**Supported by the data as presented**: (a) most known AI-involved intrusions entered through ordinary security failures; (b) weight access did not prevent incidents attributed to closed models; (c) the corpus is growing quickly enough to need a maintained timeline.

**Not supported, and the reasons to be careful**:
- **~2/3 of cases name no model at all** (72 of 113). The model-attribution table is a subset of a subset, so it cannot rank labs by risk.
- **Naming ≠ use**. "Named or suspected" mixes confirmed attribution with suspicion; open-weight models are easy to suspect (downloadable, locally runnable, no account trail) and hard to confirm, while closed-model use leaves API logs. Ascertainment bias plausibly cuts both ways and is not corrected in the thread.
- **"Basic security gaps" is a finding about defenders**, not a mitigation for the agent-capability problem: an agent that can chain exploits converts an unpatched box into a faster breach, so the 89% and the capability debate are complements, not opposites. See [[concepts/cyber-frontier-models]] (exploit-chain construction as the qualitative step change) and the [[concepts/anthropic-cybersecurity-eval-incidents]] record.
- The Space itself returned **HTTP 401** to the scrape on first attempt and 200 on the second; the case-level corpus was **not captured this run**, so every figure above is Fourrier's own summary rather than an independent read of the dataset.

## Contradiction check

The 2026 discussion the wiki carries leans the other way on the open/closed axis — open-weight risk is a recurring policy worry, and distillation-attack framing ([[events/distillation-attacks-2026]]) treats open weights as a distinct threat vector. Fourrier's record does not overturn those concerns; it constrains how they are argued, by showing that in the *known* incident corpus closed models are named more often and that 89% of entry points predate any model at all. Per AGENTS.md ("do not erase contradictions"), retain both readings with dates and sources.

## Capture log

- Root tweet via `xurl /2/tweets/2131047144425492852` → `referenced_tweets: None` (root, 28 likes / 2.3K impressions / 9 RTs).
- Model-attribution reply `2131047149160874490` fetched — itself replies to `2131047146845549039` (not fetched).
- Space follow-up tweet `2131047152503890225` fetched.
- Space URL scrape: first attempt 401, retry 200; Gradio app shell only, dataset content not rendered server-side — **not ingested**.
