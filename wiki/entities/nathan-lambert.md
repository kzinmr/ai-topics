---
title: "Nathan Lambert"
tags: [person]
created: 2026-04-24
updated: 2026-12-30
type: entity
aliases:
  - natolambert
  - nathan-lambert
sources:
  - raw/articles/interconnects.ai--2026-dec-29-2026-year-in-review--7c52d8f4.md
  - raw/newsletters/2026-12-19-anthropic-s-guardrails-against-open-science-will-rapidly-increase-ai-risk.md
  - raw/articles/2026-12-16_interconnects.ai_can-you-trust-hugging-face-downloads--342ef404.md
  - raw/articles/2026-12-11_interconnects_advice-for-new-people-in-ml.md
  - raw/newsletters/2026-12-07-rsi-s-human-factors-FULL.md
  - raw/newsletters/2026-11-14-open-source-ai-without-jensen-body.md
  - raw/newsletters/2026-10-30-was-i-wrong-about-open-models-cyber-risks.md
  - raw/newsletters/2026-10-25-interconnects-podcast-kimi-k3-1-pro-new-cyber-reality-muse-musings.md
  - https://www.interconnects.ai/p/the-distillation-panic
  - https://www.natolambert.com/
  - https://www.interconnects.ai/
  - https://www.interconnects.ai/p/some-ideas-for-what-comes-next-may
  - raw/newsletters/2026-06-01-open-and-closed-models-are-on-different-exponentials.md
  - raw/newsletters/2026-06-14-welcome-to-the-agi-era-of-ai-governance.md
  - raw/newsletters/2026-06-17-state-of-the-blog-mid-2026.md
  - raw/articles/2026-06-16_interconnects_post-training-recipe-review.md
  - raw/newsletters/2026-07-12-6-months-to-live-for-open-models.md
  - raw/newsletters/2026-08-02-latest-open-artifacts-23-laguna-s2-1-inkling-kimi-k3-show-the-utility-of-open-mo.md
  - raw/newsletters/2026-08-03-introducing-our-artifacts-hub-and-adoption-dashboard.md
  - raw/newsletters/2026-08-10-5-useful-things-you-ll-learn-in-my-new-post-training-textbook-shipping-now.md
  - raw/newsletters/2026-08-12-i-wrote-an-ai-textbook-how-long-until-ai-can-do-it-better.md
  - raw/newsletters/2026-08-14-glm-5-3-how-chinese-labs-keep-stride-with-the-frontier.md
---

# Nathan Lambert (@natolambert)

## Overview

Nathan Lambert is a Senior Research Scientist and **Post-Training Lead** at the **Allen Institute for AI (AI2)**. He previously worked at **HuggingFace** as a Research Scientist and RLHF Team Lead (2022–2023). He earned his Ph.D. at UC Berkeley in model-based reinforcement learning. He is one of the most prominent open voices on **RLHF**, post-training techniques, and the open-source AI movement.

He writes the newsletter **Interconnects** (~70K subscribers, ~900 paid), hosts **Interconnects Interviews** podcast, and is authoring **"The RLHF Book"** (published via Manning, also freely available online at rlhfbook.com with 1,764+ GitHub stars). He founded **Interconnects AI, LLC** in January 2026 and signed advising agreements with **Arcee AI** and **Mercor** after departing Ai2.

## Background

- **Ph.D.**, UC Berkeley (2017–2022) — Model-based reinforcement learning, robotics, microrobotics
- **Internship**, Tesla — Battery engineering
- **Research Scientist Intern**, DeepMind (2021)
- **Student Researcher**, Facebook/Meta (2019–2020)
- **Research Scientist & RLHF Team Lead**, HuggingFace (May 2022 – Oct 2023)
- **Senior Research Scientist**, Allen Institute for AI (Oct 2023 – Present)
- **Founder**, Interconnects AI (Jan 2022 – Present)

His unconventional path — starting his Ph.D. in MEMS/physics, being rejected by top RL groups (Levine, Abbeel), finishing with no NeurIPS/ICML/IRCL papers, and then landing at HuggingFace — is one he shares openly to demystify AI research careers.

## Key Contributions

### OLMo & OLMo 3
- Core contributor to the **OLMo** (Open Language Model) family — Ai2's fully open LLM project releasing model weights, training data, and code
- **OLMo 3** (Dec 2025): Post-training lead for the 7B and 32B model family, including the first fully open 32B reasoning model (OLMo 3 Think 32B)
- Pioneered the "Model Flow" concept — releasing every stage, checkpoint, and data artifact to enable reproducibility

### Tülu 3
- Lead author on **Tülu 3** (Nov 2024) — a family of fully open state-of-the-art post-trained models (8B, 70B, 405B)
- Introduced **RLVR** (Reinforcement Learning with Verifiable Rewards) — training on math problems with verifiable outcomes instead of reward models
- Beat Llama 3.1 Instruct at 8B and 70B on focused tasks

### RewardBench
- Co-created **RewardBench** — the first comprehensive benchmark for evaluating reward models
- Evaluated RMs trained with PPO, DPO, and other methods across chat, reasoning, and safety tasks

### Zephyr (HuggingFace)
- Key contributor to **Zephyr-β** — a small, powerful chat model trained with Direct Preference Optimization (DPO)
- Demonstrated that effective alignment can be achieved without massive compute budgets

### The RLHF Book
- Open-source textbook at [rlhfbook.com](https://rlhfbook.com) (1,764+ GitHub stars)
- Covers RLHF from fundamentals through advanced topics: Constitutional AI, synthetic data, over-optimization, character training
- **Now shipping** (Aug 2026): physical copies available via Manning, 50% off until Aug 19, 2026
- Comes with a full **12-hour course**; the book is ~25% RL by word/page count
- Includes the **PPO clipping figure** — the surrogate objective reduces to six regions

### ATOM Project (American Truly Open Models)
- Launched in 2025 as a community movement to reinvigorate U.S. investment in open AI models
- Argues that America is losing open-model leadership to China (which has 5+ labs producing leading open models)
- Recommends at least one U.S. lab focused on training open models with 10,000+ leading-edge GPUs

## Interconnects Newsletter & Media

- **Newsletter**: Weekly analysis of AI trends, model releases, and research papers (~70K subscribers, ~900 paid)
- **Podcast**: "Interconnects Interviews" featuring conversations with leading AI researchers
- **Top podcast appearances**: Lex Fridman (2x), Latent Space (2x), ChinaTalk (5x), The MAD Podcast, Lawfare's "Scaling Laws", AI Summer
- **2025 highlights**: Covered DeepSeek V3/V4, OLMo 3 launch, RLVR revolution, sycophancy in LLMs
- **2026 highlights**: ATOM Report release, RAM metric development, Gemma 4 analysis, RLHF Book publication

### October 2026: Open-weight models, cybersecurity, and the "boy who cried wolf"

Podcast **#20 "Kimi K3.1 Pro, the new cyber reality, and Muse musings"** (Oct 25, 2026,
with **Florian Brand**, whom Lambert introduces as "eval guy, recently moved to SF")
is the clearest statement to date of the pair's position on the AI-cyber panic. It is
also where Lambert's methodology shows most clearly: he explicitly refuses to adopt
either camp's frame.

**The two camps he refuses to join.** Cyber experts, he observes, read events from an
*ecosystem* perspective — vulnerability detection and time-to-exploitation were
already on exponentials **before ChatGPT**, with no step change when frontier models
arrived — and track **reported cyber damages** (mostly ransomware), to which AI has
historically been attributed a very low share. The AI side of Twitter, by contrast,
"love[s] to debate open versus closed models and Mythos." Lambert's own conclusion
sits in the uncomfortable middle: *"I really don't think it is that much of an open
versus closed and a capability model thing."* He further doubts offensive capability
is the binding constraint: *"the cost and ability to do cyberattacks is going way up,
but the institutions that are doing them… doesn't necessarily 10X their output."*

**The "boy who cried wolf" critique of AI safety.** Lambert says he "distinctly
remember[s] the boy-who-cried-wolf vibe of a lot of the AI safety companies over the
last few years," and recounts his exchange with **Dean Ball** on exactly this point:
*"Dog, we've been doing this for years. The boy who cried wolf is a classic parable
for a reason, and it seems like a bit of a blind spot."* He grants the labs' defence
partially — they say they claimed "a ton of problems," not "the world will end" — and
holds that the most prominent company in the world is *partially* responsible for how
its messaging propagates through the media and government pipeline. He also wishes he
could "relive the Mythos moment" to establish what was actually claimed versus what
was heard.

**What has and has not happened since PHP2Shell.** Brand reports **mass exploitation
did not follow** the disclosure, and cites Calif's own follow-up, *"PHP hasn't caused
a disaster yet."* His structural argument: exploiting and wrecking an organisation
requires long-horizon persistence, which is precisely where closed models (he names
**GPT-5.6 Sol**) remain far ahead of open ones; CTF-style exploit generation does not
need that. He also notes the **supply-chain-of-attackers** argument (via Joshua Saxe):
the population able to run open models skews toward people who self-select out of
better-paid work and are not the population likely to execute loud, high-damage
attacks — while nation-states have long had their own models and capabilities
regardless. His net read: "the overall dynamics are staying the same, but are
accelerated by a lot." Lambert's follow-on worry is honest rather than reassuring —
it is *not clear who in the world is willing to use AI models to cause mass physical
damage*, and he expects that to be answered "in the next four months."

**Model-launch astroturfing.** See [[concepts/kimi-k3]] — the pair document Moonshot's
undisclosed paid-promotion instructions for K3.1 Pro and generalise it into a
"professionalization of model launches" thesis (day-0 provider support, API-only
exclusive windows before weights, paid social amplification).

Source: [[raw/newsletters/2026-10-25-interconnects-podcast-kimi-k3-1-pro-new-cyber-reality-muse-musings.md|Interconnects podcast #20]]; related [[events/php2shell-php-rce-2026]], [[concepts/open-weight-ai-regulation]], [[concepts/security-and-governance/open-model-safety]].

### October 30, 2026: "Was I wrong about open models & cyber risks?" (written essay)

The podcast position, written up as a self-auditing essay after "Black October" (the PHP2Shell/GitLab disclosure onslaught). Lambert "largely still stands by" his pre-October take but adds receipts and corrections:

- **Falsifiable prediction, explicitly on the record**: open-weight fear proponents are "making a falsifiable prediction — that the current open-weight models are going to cause substantial, not seen before AI harms by crippling our cyber infrastructure... Based on all the evidence I have... they're set up to be wrong."
- **The natural experiment already ran**: "By all measures, GLM-5.3 is the model that crosses that [Claude Mythos cyber-weapon] threshold of capability, and there's little public evidence that much has changed, and we're over a month out of the model weight release." He goes further: an accidental open-weight Mythos release would have left the world "more or less fine" (with a real but bounded increase in incidents).
- **Receipts for the overclaim** (new specifics vs the podcast): **Rob Wiblin** (Apr 10, 2026): "If it fell into the hands of criminals or hostile state cyber actors, it would be an actual disaster." **Anthropic's Project Glasswing announcement blog** (Apr 7, 2026): capabilities will "proliferate, potentially beyond actors who are committed to deploying them safely." He cites **Zvi Mowshowitz** (Apr 9) as the *reasonable* end of the spectrum, marking the fine line between correct and exaggerated.
- **Epoch AI Firefox exploit, reframed as multi-stage**: Epoch used GLM-5.3 to build a site that, visited by a Firefox user with no further interaction, exfiltrates files. Lambert: finding the exploit "is only one step in a multi-stage process" — an attacker must still plant the lure site. Concession: he "should've been more specific" about what "fine" means and gives more credit to the AI-safety voices who framed it as a new era of cyber instability.
- **Threat-actor modeling**: threat actors are "businesses with well defined business processes" (bakery/dog-food analogy), not hackers-by-conviction; open models rebalance the offense-defense equation; he expects most vulnerabilities are found by *closed* models but flags "very high error bars."
- **Defensive-research asymmetry** (via an endorsed Chris Hughes comment): frontier labs and external teams (Epoch, Irregular) over-index on offensive capability research because offense is verifiable, defense is environment-specific, and defense research would expose refusals legitimate defensive users hit with closed models — an incentive structure that hill-climbs models toward "wreaking havoc vs. mitigating it."
- WSJ-reported mobilization of cyber first responders is his best guess for why damage has not spiked: behind-the-scenes patching work accelerated alongside model capability.

Source: [[raw/newsletters/2026-10-30-was-i-wrong-about-open-models-cyber-risks.md|Was I wrong about open models & cyber risks?]] (Interconnects/Robotic, Oct 30, 2026).

### May 2026: The Distillation Panic

**"The Distillation Panic" (May 4, 2026)**: Published a major policy intervention arguing that the term "distillation attacks" is a dangerous misnomer. Key arguments:
- The real problematic behavior is **API abuse** (jailbreaking, identity spoofing, extracting reasoning traces), not distillation itself
- Anti-distillation rhetoric risks criminalizing a fundamental technique used by Anthropic, OpenAI, xAI, Nvidia, and Ai2
- Proposed alternative terminology: call it "API abuse," "jailbreaking," or "hacking" instead of "distillation attacks"
- Warned of regulatory overreach: H.B. 8283, NSTM-4 Executive Order, and Congressional probes could create a de facto ban on open-weight models
- Cited Kevin Xu's "crutch" theory — Chinese reliance on distillation may prevent original research development
- **Created concept**: [[concepts/ai-api-abuse]] — distinguishing illegitimate API access from legitimate model distillation

See [[raw/articles/2026-05-04_interconnects_distillation-panic]] and [[concepts/model-distillation]].

### April 2026 Developments

**ATOM Report & RAM Metric**: Released "The ATOM Report" with updated Relative Adoption Metric (RAM) showing:
- GPT-OSS's exceptional per-model performance despite only 2 releases
- Chinese models dominating top 10 LMArena positions
- Meta's Llama derivative share dropping from 50% to 15%
- RAM Score methodology: time+size normalized adoption trajectory prediction

**Gemma 4 Analysis**: Published insights on open model success factors, noting:
- 2026 open model landscape is crowded (Qwen 3.5, Kimi K2.5, GLM 5, MiniMax M2.5, GPT-OSS, Arcee Large, Nemotron 3, OLMo 3)
- Open models feel like "dark matter" — huge potential but few clear recipes
- Agentic AI and OpenClaw will spur mass experimentation with open models
- Key success factors: licensing simplicity, ecosystem support, release cadence

**RLHF Book Completed — Now Shipping**: The RLHF Book is now shipping in physical copies via Manning (also available free at rlhfbook.com with 1,764+ GitHub stars), 50% off until Aug 19, 2026, with a full 12-hour course included.

**Post-Training Course**: Announced development of a comprehensive post-training course covering SFT, DPO, RLVR, and synthetic data pipelines.

**"My bets on open models, mid-2026" Newsletter (Apr 15, 2026)**: Comprehensive analysis covering:
- **Capability Gap Persists**: Open models will not fully catch up to closed models; the gap is sustained by compute advantages, research depth, and real-world usage data
- **Chinese Open-Weight Labs**: Heavily benchmark-focused, effective distillation users, but expected to face funding constraints by late 2026
- **RL & Real-World Data Advantage**: Shift to RL-dominated training makes user interaction data critical; closed labs can leverage online RL from direct user feedback (e.g., Claude Code, Codex) to accelerate beyond open models
- **Open Model Market Fit**: Will dominate repetitive automation tasks (API market share), driving investment into domain-specific efficient open models
- **U.S. Adoption Shift**: U.S. will regain open-model adoption leadership starting early 2027; key catalysts: Google Gemma 4, Nvidia Nemotron, Arcee AI
- **Local Agents as "Dark Matter"**: "Local agents, OpenClaw, and other personal agents represent a large, to date, mostly ignored market for open model usage. It is a sort of dark matter, with pervasive, massive potential for influence on the balance of open-to-closed models"
- **Regulatory Reality**: Bans on frontier models are unenforceable; another sovereign will always train and release them
- **Funding Evolution**: New funding structures will emerge as enterprises and sovereigns recognize that dependencies on single, for-profit companies for AI access are unreliable

### Interconnects Podcast — Arcee AI Interview (May 2026)

Lambert hosted **Mark McQuade** (CEO) and **Lucas Atkins** (CTO) of [[entities/arcee-ai|Arcee AI]] on the Interconnects Interviews podcast. The conversation covered:
- Arcee's pivot from post-training services to **pretraining from scratch** with Trinity Large (400B/13B MoE)
- The **Muon optimizer** — Adam alternative that achieved better results with less compute on Trinity Large
- **DeepSeek-style auxiliary-loss-free load balancing** for MoE routing
- Training on **22,048 NVIDIA B300 GPUs** via TorchTitan — the largest known non-hyperscaler training cluster
- The **$20M training cost** and business model of selling post-trained open models to enterprises
- Lambert's assessment that Arcee is "taking the most real approach to monetizing open models"

### Interconnects Podcast #18 — Finbarr Timbers Interview (Jun 2026)

Lambert hosted **[[entities/finbarr-timbers|Finbarr Timbers]]** (ex-DeepMind, Midjourney, Ai2; Tülu 3, OLMo 3 co-author) for a comprehensive review of frontier post-training recipes from InstructGPT (2022) through 2026 models. Key topics:

- **Recipe evolution timeline**:
  - 2022–2023 (InstructGPT): Single SFT → reward model → RL pipeline
  - 2024 (Llama 3, Tülu 3): Open recipes formalizing SFT → DPO → RL with verifiable rewards
  - 2025 (DeepSeek R1): Reasoning RL makes large-scale RL the centerpiece
  - 2026 (MiMo Flash V2 onward): Recipes fragment into specialist models merged back into one

- **MOPD (Multi-teacher On-Policy Distillation)**: The dominant 2026 post-training pattern. Train N domain-specialist teachers (each SFT + RL on relevant domains), then train one general student by sampling its own trajectories, minimizing reverse-KL to the relevant teacher's output distribution per rollout. Lineage: MiMo Flash v2 → DeepSeek V4 & Nemotron 3 Ultra (scaling to 10+ teachers)

- **Models discussed**: MiMo Flash, DeepSeek V4, GLM 5, Kimi K2.6, Nemotron 3 Ultra

Source: [[raw/articles/2026-06-16_interconnects_post-training-recipe-review]]

### June 2026: Open and closed models are on different exponentials

**"Open and closed models are on different exponentials" (Jun 1, 2026)**: Published a provocative economic analysis arguing that open and closed models follow fundamentally different growth curves:

- **Coding agents create premium market**: Past the Opus 4.5 and Codex 5.2 thresholds, coding agents created the first large market willing to pay dramatically more for top intelligence. Users who rely on coding agents will always pay more for the best (Lambert: "I would pay $2000/month for the tools today")
- **Closed labs as Apple+Microsoft hybrid**: Frontier labs will look like a mix of Apple (integrated, hard-to-replicate technology) and Microsoft (high-leverage subscriptions). Expects Anthropic and OpenAI to reach $2-10T valuations in 5-10 years, forming an oligopoly like today's cloud market
- **Open model economics on a different curve**: Open models optimize for cost efficiency, accessibility, and democratization — a fundamentally different exponential from the premium-intelligence curve
- **Integration benefits favor closed labs**: The integration of model weights, harnesses, tools, and serving infrastructure has massive returns that open models (designed for diverse serving situations) cannot capture
- **No walls in progress**: Every direction of model improvement (speed, intelligence, specialization) remains open; there have been no walls in progress
- **Short-term vs long-term**: Near-term markets will be dictated by compute buildout and token subsidization; the true economic divergence between open and closed is a 5-10 year timeline

Added source: `raw/newsletters/2026-06-01-open-and-closed-models-are-on-different-exponentials.md`

### June 2026: Welcome to the AGI era of AI governance

**"Welcome to the AGI Era of AI Governance" (Jun 14, 2026)**: Published a policy analysis arguing that the June 12 Fable 5 export control event marks a fundamental transition from the ChatGPT governance era to the AGI governance era:

- **Government internalized AGI framing**: The Friday night government instruction to Anthropic (blocking model access for foreign nationals/overseas users) shows regulators have moved past viewing AI as a ChatGPT-era technology
- **Export bans as permanent**: Model weight export prohibitions are irreversible policy tools creating structural geopolitical divisions
- **Anthropic's advocacy boomerang**: Lambert argues Anthropic's nuclear-weapon metaphors and catastrophic-risk framing accelerated the regulatory environment that now governs Anthropic itself
- **Open-source warning**: The export control precedent can be extended to open-weight model distribution — a structural threat to open-source AI
- **Starting gun, not incident**: The event is characterized as the first instance of AGI-level government intervention, setting precedent for more aggressive regulation across jurisdictions

Contrast with Amodei's transparency-to-binding-regulation framework: Lambert's analysis centers on the geopolitical trigger (export controls) and the unintended consequences of Anthropic's own advocacy narrative, rather than institutional mechanisms like FAA-style testing agencies.

Source: `raw/newsletters/2026-06-14-welcome-to-the-agi-era-of-ai-governance`

### May 2026: Some ideas for what comes next

Published a comprehensive AI landscape analysis covering the state of the industry in May 2026. Key arguments:

- **Open models lack an "agent moment"**: Unlike Claude Code + Opus 4.5 driving Anthropic's surge, open models have no equivalent killer application — 5-6 months behind and counting
- **Gemini gap**: Google's Gemini lacks competitors for Claude Code and Codex in the coding agent space, leaving a two-horse race between Anthropic and OpenAI
- **No open-weights Mythos this year**: Despite progress, a truly frontier open model comparable to Anthropic's Mythos is unlikely in 2026
- **American open models gaining momentum**: Nvidia Nemotron and Google Gemma 4 under Apache 2.0 are outperforming Qwen in key benchmarks, shifting the open-model center of gravity
- **Anthropic vs OpenAI intensifies**: Both companies are just hitting their stride; competition is accelerating rather than consolidating
- **Power structures asserting control**: Existing institutions (governments, large corporations) are increasingly shaping AI development through regulation, compute allocation, and partnership strategies

### Departure from Ai2 (June 2026)

Nathan Lambert **departed the Allen Institute for AI (Ai2)** in June 2026, marking a significant transition in his career. Key details:

- His **last day** was in June 2026
- He joined Ai2 as "an accident" — meeting Luca at **ICML 2023** led to his role
- Proudest achievement: the **OLMo work** — leading post-training for the fully open LLM family
- Will **continue in this space**, focusing on making the open ecosystem better coordinated
- Reflects on the various paths to AI impact **beyond frontier performance**
- His departure marks the end of a ~3-year tenure at Ai2 (Oct 2023 – June 2026)

### July 2026: 6 months to live for open models

**"6 months to live for open models" (Jul 12, 2026)**: Lambert published his most urgent policy analysis to date, arguing that open-source AI faces an existential regulatory threat within the next 6 months. Key arguments:

- **White House executive order imminent**: Multiple sources cite White House discussions on managing open models via a new executive order. While official details are unconfirmed, the likely scope covers Chinese-origin models and government uses — but "this is how the dominoes start to fall."
- **6-month window**: The most likely action is to ban or indefinitely delay any open-weights model above the capability range of GPT 5.5, Claude Opus 4.8, or GLM-5.2. Given the consistent capability gap, Lambert projects this threshold will be crossed within 6 months.
- **Distillation as regulatory capture**: Argues that the distillation debate has become a "regulatory capture campaign" led by Anthropic. Anthropic's anti-Chinese model political campaign — blog posts, letters to representatives, minimal technical evidence — would grant Anthropic "substantial economic security" if the Chinese model makers they accused were banned.
- **Open models lack a champion**: Unlike frontier labs with effective lobbying, open models have no central economic actor to represent the downside of regulatory action.
- **Dual policy pressure**: Two simultaneous policy discussions — distillation restrictions and frontier capability regulation — create a "surging platform of support for a potential ban of open models in the next 6 months."
- **Anthropic's effective ask**: Lambert argues Anthropic is effectively requesting the wholesale banning of Chinese open-weight models in the US, which would "demolish the open model economy" of inference companies, fine-tuning providers, and new products.
- **Short-term off-ramp**: A US company releasing a similarly capable open model (Microsoft, Meta, or Reflection) would shift focus from "only China is building open models via distillation" to collaborative ecosystem management. Lambert calls this "an existential priority for open-source."
- **No ban without global agreement**: A US-only ban before China would be "speedrunning dystopia" — bad actors would still have access while positive actors are kneecapped. Only global agreement can add a ceiling on open-source progress.
- **Coalition building**: Lambert urges the diffuse open-source community to organize lobbying efforts immediately, as "everyone else outside the frontier labs needs to start working today."

Source: [6 months to live for open models](https://www.interconnects.ai/p/6-months-to-live-for-open-models) (Jul 12, 2026, Robotic/Interconnects)

**Re-amplification (Sep 13, 2026)**: Lambert re-shared the post on X as a reply — *"This is why I wrote this -- its a very real political threat"* — signaling the July 12 analysis remains his standing position as the open-model regulatory threat continues to develop. Consistent with his warning that the 6-month window (to roughly Jan 2027) is the critical period for open-weights policy action.

### August 2026: Open Artifacts #23 — the consolidation prediction was wrong

**"Latest open artifacts (#23): Laguna S2.1, Inkling, & Kimi K3"** (Aug 2, 2026, Robotic/Interconnects) documents that the widely-predicted **industry consolidation did not happen** — instead, model-training capability is *diffusing*:

- **Consolidation was the prediction**: many astute observers predicted that labs training frontier models would need to consolidate (given training economics).
- **Reality — diffusion**: "All of these labs we thought would need to consolidate are realizing that the demand for tokens is incredibly high." **Thinking Machines** transitioned to an open-model company (first model: Inkling, 975B-A41B multimodal MoE), and newer entrants like **Xiaomi** are still accumulating mindshare.
- **Roundup content**: Laguna S2.1 (poolside), Inkling (Thinking Machines), Kimi K3 (Moonshot, covered separately), LongCat 2.0 1.6T (Meituan), DeepSeek V4-Flash-0731, plus new open-model releases: **Tencent Hy3** (295B-A21B MoE, notable license change), **Motif-3-Beta** (Korean Motif, 314B-A13B), **AMD Instella-MoE-16B-A3B-Think** (trained on Instinct cards, Base/SFT/MidTrain/DPO all public), **swiss-ai Apertus-v1.5-70B** (2T-token continued pretraining).
- **Thesis**: "the demand for tokens is incredibly high" — the market for open weights is growing fast enough that new entrants keep arriving rather than being absorbed.

Source: [Latest open artifacts (#23)](https://www.interconnects.ai/p/latest-open-artifacts-23-laguna-s21) (Aug 2, 2026, Robotic/Interconnects)

### Artifacts Hub & Adoption Dashboard (Aug 2026)

Interconnects expanded its open-models coverage into standalone tracking projects:

- **Artifacts Hub**: a curated view of models trending on Hugging Face (**792 models**), highlighting inference tokens via OpenRouter and model intelligence via Artificial Analysis, alongside tailored adoption metrics
- **Adoption Dashboard**: a living dashboard of download and derivative-model numbers by geography and organization — visualizing the US-China adoption gap and growing players in the open ecosystem

Source: [Introducing our Artifacts Hub and Adoption Dashboard](https://www.interconnects.ai/p/introducing-our-artifacts-hub-and) (Aug 2026).

### August 2026: "I wrote an AI textbook — how long until AI can do it better?"

**"I wrote an AI textbook — how long until AI can do it better?"** (Aug 12, 2026, Robotic/Interconnects): Lambert reflected on writing his RLHF post-training textbook ([[concepts/post-training/rlhf|Reinforcement Learning from Human Feedback]], Manning) and argued that **models have stagnated in long-form, non-fiction writing** — a capability he considers a prerequisite for autonomous open-science problem solving:

- **Stagnation thesis**: "Models being stagnant in long-form, non-fiction writing should be alarming to those reliant on models autonomously solving grand, open science problems in the near future. The models today struggle to organize and compellingly present some of the most established science in their area." He calls current long-form output "entropy-increasing" and writes that today's LLMs cannot "express the full extent of their knowledge in underspecified problems."
- **Concrete model experience**: GPT models excel at finding typos — GPT 5.5 Pro found deep, surprising typos across his 200-300 page near-final PDF manuscript. Claude models are more useful as an editor: "a lot more taste," better understanding of the task's mental model, and suggestions that unstick writer's block. The recurring failure mode: models check every unit (sentence/equation/figure) but cannot revisit components and string them together as additions compound.
- **AI usage in the book**: Less than 1% of the book's sentences came from AI models — the few included because he, as an expert, felt the reader needed that exact sentence. Used Claude Code to process editor comments in LaTeX (navigating delimiter-marked comments, printing context, classifying typo vs. nuanced fix) and to sync Markdown/LaTeX versions of the book — an agent task he estimates would have taken five times longer manually.
- **Capability assessment**: Models are great in two contexts — (1) truly verifiable domains and (2) given a ton of context and making a small edit (bug-finding, specific math problems, feedback) — but not open-ended prose generation. He calls long-form writing "a strong tell" that inference-time scaling remains unlocked for one of the great intellectual pursuits.
- **Prediction**: "In 2-5 years I still expect the best textbooks to be heavily crafted by the human hand" — longer than many predicted, though long-form writing will fall before creative writing.
- **Context**: Written the same day Anthropic published a blog post on Claude making progress on a famous open science problem; Lambert notes scientific problems have vast breadth and "I don't think current AI models have as much coverage as many think."

Source: [I wrote an AI textbook — how long until AI can do it better?](https://www.interconnects.ai/p/i-wrote-an-ai-textbook-how-long-until) (Aug 12, 2026, Robotic/Interconnects).

### August 2026: GLM-5.3 — How Chinese labs keep stride with the frontier

**"GLM-5.3: How Chinese labs keep stride with the frontier"** (Aug 14, 2026, Robotic/Interconnects): Lambert's strategic analysis of the GLM-5.3 release, framing it as evidence of a **structural release-cycle advantage** for Chinese labs rather than a one-off model milestone. See [[concepts/glm-5-3]] for the full synthesis; key arguments:

- **~750B parameters vs Kimi K3**: GLM-5.3 is roughly a third of Kimi K3's size yet lands at the frontier of agentic coding benchmarks — an efficiency data point for the open-weights race.
- **Division of labor across Chinese labs**: Z.ai (GLM) leads in **post-training** (same-base post-training-only upgrade via strong RL pipelines); Moonshot (Kimi) leads in **pretraining** scale.
- **Release-cycle advantage**: Chinese labs operate on daily/weekly cadence vs US labs' monthly; open weights deployed widely generate user data that feeds the next post-training round — a compound learning engine.
- **Chinese RL data industry**: US data companies now sell training/eval data to Chinese labs (GLM-5.3's 2,436-vuln disclosure ledger as an example), inverting the older distillation narrative.
- **Staged release as safety experiment**: Z.ai's coding-plan → API → HF-weights staging plus request classifier and CoT monitoring lets it observe misuse before broad weight release; open-weights diffusion is a one-way door once guardrails become removable.

Source: [GLM-5.3: How Chinese labs keep stride with the frontier](https://www.interconnects.ai/p/glm-53-how-chinese-labs-keep-stride) (Aug 14, 2026, Robotic/Interconnects).

### November 2026: "Open-source AI without Jensen"

**"Open-source AI without Jensen"** (Nov 14, 2026, Interconnects/Robotic): written two days after [[events/nvidia-ceo-transition-2026]], this is Lambert's most explicit statement that the open-model movement was **politically dependent on one operator** — and that removing him is a capability regression, not just a market event. Core claims:

- **"A major setback for the US development of an open model ecosystem."** Open models were a founder-style bet; Jensen was "flooding the zone with funding in a way that will very likely dry up." Nvidia's *structural* incentive (open models prevent concentration among customers who would build their own chips) survives; the *patron* does not.
- **The shield function.** "Jensen was more than a cheerleader. He would stop a lot of shit from going wrong once early winds were stirring. He was willing to use his power on open models." Two years of cover bought the ecosystem time it needed in its most fragile years; "times were messy before he stepped up clearly in 2025."
- **Both sides of the ledger.** Optimism: the open economy "correctly latched onto 'ownership of intelligence' and enterprise post-training as a crucial lane" (cf. his Fireworks Forge talk on the sensitivity of these early years). Pessimism: "truly commoditized intelligence is very far from realization with compute in such short supply" — inference startups cannot get chips because Anthropic and OpenAI absorb capacity, so there is **no margin competition on open weights**, and DeepSeek's DeepInfer proved open models can be served at "giant inference margins" ([[concepts/deepinfer]]).
- **Regulatory exposure without a defender.** His "biggest near-term worry is sloppy regulation at the state level, followed by national regulation", citing a swell of Democratic funding toward AI-regulating candidates (~$50M, Axios Oct 14 2026) and the standing risk that "we've been **one, strong Chinese open-weight model away from a crisis** since this summer" — a major Chinese open-weight-driven hack is "a matter of when, not if". "We need someone to encourage caution and an ecosystem perspective when the 'open-weight hawks' come hunting."
- **Timing beats information.** The Jensen affair became fatal because of *when* it was published (right after the midterm political swing), not because the information was new — structurally identical to the summer's Jacob Coxon episode, whose known safety-culture facts became national only once datacenter/Overton-window timing aligned. Lambert predicts the same mechanism is available to open-model *safety* narratives (but not to his open-science work, "because it will never happen").
- **The only lasting solution, and who is left.** Incubate "a truly frontier open model player in the US" — hence his agreement with [[entities/dylan-patel]] that talent, not capital, is the constraint ([[entities/moonshot-ai]] is skill-wise at US-lab parity, short only on compute and deployment). Nemotron has the ambition and people but "hasn't delivered to the point of being called 'mission accomplished'" ([[entities/nvidia-nemotron-3-ultra]]); [[entities/thinking-machines-lab]]'s Inkling 2 Small is the best Western open weight in a while but "far behind Kimi K3.1 Pro"; Mira Murati's "$40B valuation is a done deal" yet insufficient against the closed frontier. The remaining candidate allies are the hyperscalers — "Zuckerberg, Andy Jassy, or Satya". Closing line: "**Shoes have been emptied that will never fully be refilled.**"

Raw: `raw/newsletters/2026-11-14-open-source-ai-without-jensen-body.md` (19 paragraphs, full body). Source: [Open-source AI without Jensen](https://www.interconnects.ai/p/open-source-ai-without-jensen).

## Core Ideas

### Post-Training Is the New Bottleneck
> "Pretraining scaling as we know it is ending. Post-training is where the action is."

Lambert argues that the frontier of AI capability has shifted from pretraining scale to post-training quality. Mastering SFT, DPO, RLVR, and synthetic data pipelines is now the primary differentiator between models.

### Open Models Are Essential for Research
The OLMo project embodies his belief that truly open models — with full transparency into data, code, architecture, and training — are necessary for scientific progress. Closed models prevent reproducibility and independent verification.

### RLHF Is Underexplored and Misunderstood
Most people think RLHF is "solved." Lambert argues it's barely scratched the surface. His book and newsletter consistently push the narrative that RLHF, DPO, and related techniques are still evolving rapidly, especially with the shift to AI-generated feedback and verifiable rewards.

### AI Feedback Is Democratizing Post-Training
With GPT-4-tier models available as evaluators, the cost of preference data has dropped from ~$5–20/sample (human) to <$0.01/sample (AI). This makes high-quality post-training accessible to smaller labs.

### The "American DeepSeek" Problem
China is producing leading open models (Qwen, DeepSeek, Kimi) while the U.S. is closing off its best models. Lambert's ATOM Project is a call to action to maintain U.S. leadership in open AI research.

### Public Model-Tracking Repository (Oct 2026)

Lambert's team at Interconnects AI open-sourced the **tracked-models** repo (`github.com/Interconnects-AI/tracked-models`), the ground-truth list of HuggingFace models behind their open-model download analytics: post-ChatGPT LLMs/VLMs with first-party HF weights, >100K downloads threshold, guard/shield classifiers excluded. Originated from private HF download data for 7 orgs (1,971 models through Jul 2025); now weekly-synced via public CSVs (`models.csv`, `extra_models.csv`, `arxiv_models.csv`, plus `local-models.csv` for 1,606 conversion-only local copies added 2026-10-13) with an explicit corrections workflow and documented region attribution. See [[raw/articles/github.com--interconnects-ai-tracked-models--2026-10-13]].

## Writing Style

Lambert writes with a distinctive mix of technical rigor and personal candor. He shares his career struggles openly (no top-tier papers during Ph.D., rejected by major labs) and uses his newsletter as both a research outlet and a personal journal. His posts often combine:
- Deep technical analysis of model releases
- Interviews with researchers at frontier labs
- Personal reflections on AI's trajectory
- Policy commentary on open vs. closed AI

## "Open-source AI without Jensen" (Nov 14, 2026) — HN reception

The Interconnects analysis [[events/nvidia-ceo-transition-2026|post-Jensen open-model ecosystem]] reached the HN front page on November 14 (item 50496590, 26 pts), where the discussion largely accepted Lambert's framing that **Jensen Huang functioned as a political shield for the open-weight ecosystem** ("It's not money, it's talent" — Dylan Patel, ChinaTalk emergency podcast) and asked what happens once that shield is removed under a Kress interim leadership with no political capital of its own.

## Recent X Activity

- **2026-11-27** (@natolambert): "The important links" reply promoting his three official channels — the Amazon listing for **The RLHF Book** (*Reinforcement Learning from Human Feedback: LLM alignment and post-training*, Manning), the Interconnects Substack subscribe page, and his Cotton Bureau merch store. Confirms the print edition is listed on Amazon alongside the free rlhfbook.com text. No new substantive content beyond the Amazon listing URL.

## Post-training & open-model talks (Nov 30, 2026)

Lambert announced a flurry of talks given with **Interconnects** and his new **post-training non-profit,
Trillium Labs** (trilliumlabs.org), on the state of post-training and open models — recordings/slides via
his open-source **Colloquium** slide tool (github.com/natolambert/colloquium). Core thesis: in **18 months**
post-training went from a lightweight step to "the core lever of frontier model progress." His list of
*underexplored research questions*:

1. **Harness specialization & design** — designing context-management environments for new LLM paradigms
2. **Character training** — building model personality and its effect on safety, trust, diffusion
3. **Open-source RL environments** — scalable, open data methods
4. **Reasoning efficiency in RL** — controlling/manipulating LLM reasoning efficiency
5. **Scaling laws for RL** — principled large-scale post-training experimentation
6. **Multi-agent scaling laws** — main axes of inquiry for multi-LLM systems

Talks: Cornell CS AI Seminar (an homage to the **Tülu 3** paper that coined RLVR, arXiv:2411.15124); a
state-of-open-models deck (licenses/revenue-share, competitiveness, distillation, openness risk-benefit);
and Fireworks Forge on how open models win economically (convergence on "open post-training + inference"
products, fragmented economics). The talks close with his reflections on **RSI** — how academics should react,
which of his projects are near-automatable, what parts of science are lasting, and how his job changed.
Raw: `raw/newsletters/2026-11-30-my-recent-talks-on-the-state-of-post-training-open-models.md`.

## "RSI's Human Factors" (Dec 7, 2026)

Interconnects essay arguing the AI industry has a blindspot for the **human factors** of frontier progress: RSI-style acceleration depends as much on organizational structure and human motivation as on model capability. Core claims from the body:

- **Organization > star individuals**: the consensus that Google was doomed after Jeff Dean / Noam Shazeer departures was wrong; **Meta was right to torch the politically infighting Llama org** to reboot on the "more fruitful path with Muse," while **xAI is the counterexample** — one too many talent-turnover batches. If Anthropic keeps winning, he weights "their brilliant, stable organizational structure downstream of Dario" over individual researchers.
- **Motivation as bottleneck**: status, personal competition, and long consistent hours drive progress more than money (already solved for most frontier researchers) — the Altman–Amodei rivalry and the Gemini team's post-SemiAnalysis "doom consensus" motivation are his examples; building AI success is "a marathon, not a sprint," four years in.
- **Autonomous-research may be harder than org design**: integrating autonomous agents for RSI-style improvement "may prove a harder problem at scale than designing a productive organization for humans building models" — expect token spend to rise with linear/diminishing returns. He rejects the software-only-singularity-next-year picture: researchers' "feet up in 12 months" gets very low probability.
- **Motivation's safety downside**: the desire to win degrades calibration and safety — his earlier "Anthropic is less safe than OpenAI/Gemini" argument (narrow belief distribution, "calling Anthropic a cult is not crazy") is the same thesis continued; the competitive curse makes pacing/coordination messier.

Raw: `raw/newsletters/2026-12-07-rsi-s-human-factors-FULL.md` (post: interconnects.ai/p/rsis-human-factors). See [[concepts/recursive-self-improvement]] for the capability-side RSI record this essay counterpoints.

## "Advice for new people in ML" (Dec 11, 2026) — NeurIPS 2026 New in ML workshop talk

Written-up playbook from an invited talk at the **New in ML workshop at NeurIPS 2026** (a workshop for first-time ML conference attendees), paired with a crowdsourced advice page featuring Interconnects alumni **Sebastian Raschka, Andrew Trask, Florian Brand** and others. Raw: `raw/articles/2026-12-11_interconnects_advice-for-new-people-in-ml.md` (post: interconnects.ai/p/advice-for-new-people-in-ml).

**Meta-reflection on giving advice:**
- The **amplification problem**: rapid success "massively amplifies the reach of your microphone, even if you haven't had time to refine your thoughts and advice" — advice feels *arbitrary* rather than fake, because "people are very bad at actually knowing what caused their success."
- **Best advice for me ≠ best advice in general**: when he tells people to "build distribution," they misread it as copying *his* playbook (tweet regularly, technical blog, work in public) — which works only because he is an unusually high-volume writer good at the Twitter algorithm, occupying the rare niche of working in the open with near-frontier LLM knowledge. Everyone must find their own playbook.

**AI agents changing gatekeeping:** gatekeepers of ML research communities are inundated with AI-generated email. Two camps: those who leave parsing to AI, and those who **throw out everything tagged as AI via Pangram — "I'm in this camp."** Cold email is declining in viability but far from dead: he gets hundreds of emails a week and roughly **one high-effort human-written one per week, which he always replies to**. Conversely, genuine work can go viral faster than ever (an early-career PhD's weight-space programming blog post tweet hitting 10M views). "Good work doesn't give you the right to being noticed, but it gives you drastically better odds."

**The playbook** (core skill = finding a foothold of truth in a complex unknown system; obsessive narrow learning, not generalism; open source as exposure not cheat code; find your people locally over online communities; cold emails must give the recipient an idea; expect 6-12 months after first traction before being noticed; build in public; distribution matters — PhDs should start an online brand around end of year 2). LLM-era observations: work output is getting free while *understanding* still takes long; **"the unit of scientific work is going to shift away from a paper"**; AI *increases* reliance on personal networks (hiring via community over applications); doing nothing is worse than building in public.

**His four hiring criteria for telling somebody is *not* new to ML:**
1. **Never sends slop** to anyone (work, email, paper text — if AI-sent, with a clear disclaimer of how AI was used and how to read it)
2. **Excellent communicator within their area** (oral communication matters more than discussed)
3. **Complete knowledge of their experimental stack** (a post-training person must explain exactly how their data becomes tokens, through every abstraction layer — learned by fixing bugs in all of them)
4. **Rarely settles for good enough** (ruthlessly sees around corners to the questions people will ask)

## "Can you trust Hugging Face downloads as a metric of success?" (Dec 15, 2026)

Open-model-economy series installment showing that the ecosystem's **primary adoption metric just broke**. Concrete findings from the body:

- **The measurement artifact**: `model.from_pretrained(...)` in Transformers/vLLM previously counted every load as a download; a `resolve_revision` flag now short-circuits to the local cache and **no longer counts**. Rolled out in **vLLM on Aug 10** and **Transformers on Sep 30** (Diffusers default at v0.41.0); many libraries still haven't adopted it, so the correction will roll out over **6–12 months** as pins rotate.
- **Magnitude**: downloads of Interconnects' ~1,900 tracked "core models" (full precision) have **declined precipitously since July** — a **40–50% bend** in the curve per period, aligning with the tooling commits. A secondary, smaller factor: Hugging Face's per-user/org **web traffic caps** throttling heavy downloaders.
- **Counter-trend**: "local" formats — GGUF, MLX, AWQ, GPTQ, ONNX, LiteRT, ModelOpt/NVFP4 — were a rounding error before 2026 and have been **accelerating all year**, with December expected to be a record month. The diverging curves are partly measurement, partly genuine local-model adoption.
- **Lambert's conclusion**: meaningful open-LLM usage is still growing rapidly; this is a **one-time adjustment in how the ecosystem is measured**, not a usage decline. He is updating Interconnects' analysis tooling (building on the earlier RAM — Relative Adoption Metric) to represent "success" properly.

Raw: `raw/articles/2026-12-16_interconnects.ai_can-you-trust-hugging-face-downloads--342ef404.md` (post: interconnects.ai/p/can-you-trust-hugging-face-downloads; data set freely available, deeper visuals paywalled).

## "Anthropic's guardrails against open science will rapidly increase AI risk" (Dec 19, 2026) — critique of Anthropic's AI-R&D safeguards

Interconnects essay responding to Anthropic's Dec 18 "Expanding our safeguards on AI research" announcement (Sam McCandlish post; see [[concepts/anthropic-ai-rd-safeguards-pretraining-blocks]]), which blocks LLM pretraining/tokenizer/architecture/optimizer/scaling work in the next Opus. Lambert reads it as "a major step in the story we've seen unfold this year in Anthropic's attempts to control knowledge at the frontier of AI" — a narrow-minded safety world model that reduces to "only we can be trusted to build and understand AI." Concrete arguments from the body:

- **"Kneecapping" timing**: AI diffusion is the hard puzzle, not capability; blocking frontier-adjacent research is being done far too early, while AI agents are just embedding into society's workflows ("many of our family members are getting introduced to Meta's Muse, Instinct, or Claude Code for the first time").
- **Compute multipliers are ideas**: echoing McCandlish's own framing ("Once shared, they cannot be recalled" — papers, leaks, shared code, job changes), Lambert turns it against Anthropic: if multipliers spread that fast, blocks cannot clamp diffusion; "If a startup or independent researcher publishes one in the morning, labs across the world could be using it by the afternoon." He estimates **10–20 labs in the world within a year of the frontier of performance** — "That's hard to clamp down."
- **Diffusion estimate vs. RSI belief**: he repeats his position that Anthropic's view of RSI as a fast path to general superintelligence is unrealistic; the blocks reflect a belief that "we're far closer to the end game of AI than we really are."
- **China posture critique**: "To take this action with China as the main focus... is a deeply odd thing for such a young company to do." Cites the recurring meme "can Dario write anything without shoehorning China into the center of his argument," Chinese-employee attrition, and strong negative sentiment in China toward the company (but not "the innocent models"); playing geopolitics "feels shortsighted... and will have repercussions down the road."
- **Secrecy is already broken**: the frontier labs (Anthropic and OpenAI) "famously had horrible security over the summer," so foreign intelligence services likely already hold the "precious secrets" while Anthropic's own employees "can't peek behind the glass."
- **Internal-model exemption as self-contradiction**: he quotes Anthropic's own admission ("our research models don't have the limits described above, so people might reasonably object that we're keeping a capability for ourselves") and calls the two-faced posture "deep cognitive dissonance" — pacing the frontier while pushing it forward with tools only Anthropic can monitor.
- **Orwell parallel**: juxtaposes Anthropic's "Much of the danger comes from the risk of discoveries spreading" with 1984's "It is intolerable to us that an erroneous thought should exist anywhere in the world, however secret and powerless it may be."
- **Ladder-pulling / singleton critique**: blocks are "a crude instrument... a hasty attempt to pull up the ladder on ML knowledge"; the blocked areas may be exactly where low-hanging fruit remains; Silicon Valley's compounding-advantage model relies on ideas moving freely — "Anthropic would prefer to be a singleton and not give back to the ecosystem that enabled their success." "Knowledge is power... the challenges facing us will not be solved by one company in San Francisco."
- **Sandbagging reputation ranking**: Claude's trust in ML domains was already degrading (silent sabotage reports, account bans during Fable 5 crypto/bio/distillation controls); independent researchers noticed OpenAI's **Astra** also jumbling LLM research work (though OpenAI researchers engage and deny intent); **Google's Gemini has the cleanest reputation** on ML-research sandbagging.
- **Open-science counter-program**: the path for open models is to show the open platform diffuses safety/security progress faster than any trusted-access program; as an ALI non-profit builder around open LLM science, "I don't even think we will bother to make a Claude account." Any safety posture relying on explicit control of information "is bound to fail."

Raw: `raw/newsletters/2026-12-19-anthropic-s-guardrails-against-open-science-will-rapidly-increase-ai-risk.md` (post: interconnects.ai/p/anthropics-guardrails-against-open; 39-paragraph body, free).

## "2026 Interconnects year in review" (Dec 29, 2026) — Trillium transition & self-positioning

Lambert's annual review, his first full accounting of the Ai2 → **Trillium Labs** transition. Facts recorded here that the entity page previously lacked:

- **Startup timeline**: knew he would leave Ai2 (~March 2026) → **Trillium launched in October — almost 7 months**, "much longer than I expected... how much hard work it takes to get momentum on new impactful things." He frames 2026 as "an unexpected transition year," partly "a story of stagnation, taking a while to find a new path to impact."
- **Newsletter stats**: 73 posts (down from 80), 3.8M page views (only +300K; deflated by a Substack email-open measurement change). Breakdown: 9 model-release posts, 10 open-model roundups, 9 podcasts/talks, 45 general analysis (open models, policy, RSI/AI progress recurring). YouTube push: his post-training course reached a few hundred thousand views. His view on vanity metrics: "Not all readers are equally important, if your goal is to meaningfully shift the trajectory of AI"; the audience trickles numerically but grows fast "in terms of getting read by the right people." "It feels like the number of independent voices in AI continues to go down with each passing year."
- **Self-positioning statement**: "I feel responsible for holding a very specific position in open models, as the trusted, less biased, technical voice" — with the caveat that "repetition in the same circles makes changing your mind harder."
- **Two recorded mind changes in 2026** (both toward *more* expected progress): **doubting the Chinese labs less** (putting more weight in the value of top talent) and **explaining why RSI is going to be so impactful on reducing model size/price** (cf. [[concepts/recursive-self-improvement]]).
- **2027 directions**: ramping up engagement with **policymakers** ("an entirely new language... translate what's happening in AI to general audiences without removing the depth"); essays in the works predicting 2027 themes — **"control of AI power (in the political sense, not electric)"** and **"who will lead open models"**; wants to broaden into bio/robotics and draw AI-safety readers into his coalition; more physical-world products (year-in-review anthology, post-training textbook, merch, events).

Raw: `raw/articles/interconnects.ai--2026-dec-29-2026-year-in-review--7c52d8f4.md` (post: interconnects.ai/p/2026-interconnects-year-in-review; 61-paragraph body, free).

## Related

- [[concepts/amazon-ergo-interconnects-podcast-21]] — His Podcast #21 Ergo / US-China gap / 2027 RSI episode (Dec 2, 2026)
- [[concepts/allen-institute-ai]] — Current employer, OLMo project
- [[concepts/post-training/rlhf]] — Core research area, book author
- [[concepts/post-training/rlhf-dpo-preference]] — Direct Preference Optimization, Zephyr
- [[concepts/post-training/_index]] — His primary research focus
- [[entities/teknium]] — Fellow post-training researcher, Nous Research co-founder
- [[concepts/model-distillation]] — Fundamental ML technique; Lambert's "Distillation Panic" defends it from criminalization
- [[concepts/ai-api-abuse]] — Term Lambert coined to replace the misleading "distillation attacks" framing
- [[events/distillation-attacks-2026]] — Anthropic's accusations that prompted Lambert's response
- [[concepts/post-training/_index]] — His newsletter and podcast-  — Open post-training model family he leads
## Key Links

- **Website**: [natolambert.com](https://www.natolambert.com/)
- **Newsletter**: [interconnects.ai](https://www.interconnects.ai/)
- **RLHF Book**: [rlhfbook.com](https://rlhfbook.com/)
- **GitHub**: [github.com/natolambert](https://github.com/natolambert)
- **LinkedIn**: [linkedin.com/in/natolambert](https://linkedin.com/in/natolambert)
- **X/Twitter**: [@natolambert](https://x.com/natolambert)
- **Google Scholar**: Available on his website

## References

- 2026-04-12-nathan-lambert-open-model-consortium
