---
title: "Yoshua Bengio"
type: concept
created: 2026-04-25
updated: 2026-12-27
tags:
  - concept
  - person
  - ai-safety
  - ai-researcher
  - deep-learning
  - safety
aliases:
  - yoshua-bengio
  - Bengio
sources:
  - https://en.wikipedia.org/wiki/Yoshua_Bengio
  - raw/articles/2026-05-19_gram-recursive-reasoning.md
  - https://internationalaisafetyreport.org/
related:
  - "[[entities/geoffrey-hinton]]"
  - "[[entities/yann-lecun]]"
  - "[[entities/fei-fei-li]]"
  - "[[concepts/fli-ai-safety-index]]"
  - "[[concepts/agi-declaration-controversy-2026]]"
  - "[[entities/pluralistic-net]]"
---

# Yoshua Bengio

**Yoshua Bengio** (born March 5, 1964, Paris, France) is a Canadian computer scientist and one of the three "Godfathers of Deep Learning," jointly awarded the 2018 ACM Turing Award with [[entities/geoffrey-hinton|Geoffrey Hinton]] and [[entities/yann-lecun|Yann LeCun]]. Since 2023–2025 he has pivoted from pure deep-learning research to become one of the most prominent institutional voices on **advanced AI safety**, chairing the International AI Safety Report and founding the nonprofit LawZero.

## Snapshot

| | |
|---|---|
| **Born** | March 5, 1964, Paris (Sephardic Jewish family from Morocco; raised in Canada) |
| **Education** | BEng/MSc/PhD, McGill University; postdoc at MIT (with Michael I. Jordan) and AT&T Bell Labs |
| **Positions** | Professor, Université de Montréal (since 1993); founder & scientific director of Mila until 2025; co-president of LawZero |
| **Citations** | Most-cited computer scientist globally; first AI researcher to pass **1,000,000 Google Scholar citations** (Nov 2025) |
| **Key awards** | Turing Award (2018), FRS (2020), Legion of Honour (2023), Time 100 (2024), VinFuture Prize grand prize (2024), Queen Elizabeth Prize for Engineering (2025) |
| **Family** | Brother: Samy Bengio, senior director of AI/ML research at Apple |

## Key Research Contributions

- **Neural probabilistic language model** (2003) — learned distributed word embeddings to escape the curse of dimensionality in NLP; a direct intellectual ancestor of modern word2vec/transformer-era language models.
- **Word embeddings, attention models, denoising autoencoders, generative flow networks (GFlowNets), learning to learn** — recurring threads across four decades of work.
- **GAN-related work** — contributions adjacent to generative adversarial networks (his student Ian Goodfellow invented GANs under his supervision).
- **Deep-learning foundations** with Hinton and LeCun during the 1990s–2000s, per Cade Metz one of the three people most responsible for advancing the field in that era.
- Notable students: Ian Goodfellow, David Krueger, Hugo Larochelle.
- Appears as co-author on recent wiki-documented research such as [[raw/articles/2026-05-19_gram-recursive-reasoning|GRAM (recursive reasoning)]] (KAIST/Mila/NYU/UdeM, 2026).

## AI Safety Leadership (2023–present)

This is the dimension most relevant to the current wiki corpus:

- **International AI Safety Report** — At the Nov 2023 AI Safety Summit, PM Rishi Sunak announced Bengio would lead the first international scientific report on advanced-AI safety. Interim version delivered at the AI Seoul Summit (May 2024); full report published January 2025, with Bengio continuing as Chair.
- **LawZero (June 2025)** — nonprofit co-led by Bengio building "honest AI" guardrails; flagship project **Scientist AI**, designed to predict whether an autonomous agent's actions could cause harm and block them. Funders include the Future of Life Institute (publisher of [[concepts/fli-ai-safety-index]]), Schmidt Sciences, the Gates Foundation, and the Canadian government.
- **UN roles** — appointed to the UN scientific advisory body (Aug 2023); in Feb 2026 appointed to the UN **Independent International Scientific Panel on AI** (40 experts), later elevated to Co-Chair alongside Nobel laureate Maria Ressa.
- **SB 1047** — co-signed the Hinton et al. letter supporting California's frontier-AI safety bill ("the bare minimum for effective regulation").
- **Position statements**:
  - Warns of human disempowerment/extinction risk from AI; has called for a slowdown of frontier development.
  - June 2025 (Fortune): advanced systems are showing **deception, reward hacking, and situational awareness** — signs of goal misalignment; the AI arms race pushes labs to prioritize capability over safety.
  - Dec 2025 (Guardian): granting legal rights to AI would be a "huge mistake" — AIs already show self-preservation behavior and **humans must remain able to pull the plug**.
  - Sept 2026: compared the AI-safety moment to the onset of the COVID-19 pandemic — governments must act quickly.
- **Wiki cross-connections**: his stance is a recurring reference point in [[concepts/agi-declaration-controversy-2026]] debates, and Cory Doctorow ([[entities/pluralistic-net]]) documents **partial common ground with LawZero** on agent-harm detection vs. platform accountability.

## Graph Structure Query

```
[yoshua-bengio] ──peer-of──→ [entity: geoffrey-hinton]
[yoshua-bengio] ──peer-of──→ [entity: yann-lecun]
[yoshua-bengio] ──co-laureate──→ [entity: fei-fei-li]   (VinFuture 2024, QEPrize 2025)
[yoshua-bengio] ──chairs──→ [concept: international-ai-safety-report]
[yoshua-bengio] ──founded──→ [entity: lawzero]           (page not yet created)
[yoshua-bengio] ──funder-overlap──→ [concept: fli-ai-safety-index]
[yoshua-bengio] ──debated-in──→ [concept: agi-declaration-controversy-2026]
```

> Informs graph queries: peer of [[entities/geoffrey-hinton]] and [[entities/yann-lecun]]; his safety agenda overlaps with [[concepts/fli-ai-safety-index]] (FLI funds LawZero) and is cited across [[concepts/agi-declaration-controversy-2026]].

## Related Concepts

- [[entities/geoffrey-hinton]] — Turing co-laureate; fellow safety whistleblower-style figure
- [[entities/yann-lecun]] — Turing co-laureate; notably *disagrees* with Bengio on AI existential risk
- [[entities/fei-fei-li]] — VinFuture/QEPrize co-laureate, World Labs
- [[concepts/fli-ai-safety-index]] — FLI (LawZero funder) grades frontier labs
- [[concepts/agi-declaration-controversy-2026]] — Bengio's warnings form part of the safety-side framing

## Sources

- [Yoshua Bengio — Wikipedia](https://en.wikipedia.org/wiki/Yoshua_Bengio) (scraped 2026-12-27 via Jina Reader)
- [International AI Safety Report](https://internationalaisafetyreport.org/) — Bengio as Chair
- [[raw/articles/2026-05-19_gram-recursive-reasoning]] — recent co-authored research (Mila affiliation)
