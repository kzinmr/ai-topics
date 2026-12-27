---
title: "Hamel Husain"
tags:
  - person
  - ai-agents
  - agent-safety
  - evaluation
  - harness-engineering
  - developer-tooling
  - coding-agents
sources:
  - raw/newsletters/2026-12-22-the-industrial-benchmark-complex-and-data-science-for-ai.md
created: 2026-04-24
updated: 2026-12-27
type: entity
---


# Hamel Husain — AI Engineering & Evaluation Expert

| | |
|---|---|
| **Role** | Independent Consultant (Parlance Labs), R&D at AnswerAI, Scout at Bain Capital |
| **Previous** | Staff ML Engineer at GitHub (Copilot), Senior DS at Airbnb, EIR at fast.ai |
| **Known For** | "Critique Shadowing" methodology, AI Evals course (w/ Shreya Shankar), nbdev, CodeSearchNet |
| **Education** | Georgia Tech — MS Computer Science (Machine Learning) |
| **Newsletter** | [hamel.dev/blog](https://hamel.dev) (Substack/O'Reilly Radar) |
| **X/Twitter** | [@HamelHusain](https://x.com/HamelHusain) |
| **GitHub** | [hamelsmu](https://github.com/hamelsmu) |
| **Years Active** | 2004 – Present |

## Overview

Hamel Husain is a veteran **AI Engineer and Consultant** with over 20 years of experience, currently operating as an independent consultant through **Parlance Labs**, an R&D member at **AnswerAI** (Jeremy Howard's venture), and a Scout for **Bain Capital**.

He is a leading voice in the **AI Evaluation** and **Harness Engineering** movements. Husain co-created the world's most popular AI evals course (with Shreya Shankar), training 2,000+ engineers and PMs at companies like OpenAI and Anthropic.

His career spans **GitHub** (where he contributed to the precursors of Copilot and led CodeSearchNet), **Airbnb**, **Accenture**, and **fast.ai**. He is the creator of **nbdev** (literate programming for notebooks) and **evals-skills**, a plugin set for AI coding agents.

> *"The real value is looking at your data. Creating an LLM judge is a nice 'hack' to trick people into carefully examining their data."*

## Timeline

| Date | Event |
|------|-------|
| 2004–2008 | Consultant at **Accenture** (CRM data analysis for Fortune 500 telecom) |
| 2008–2016 | Data Scientist roles in credit modeling and optimization |
| 2016–2017 | Senior Data Scientist at **Airbnb** (Growth marketing) |
| 2017–2022 | Staff Machine Learning Engineer at **GitHub** |
| 2019 | O'Reilly AI Conference Speaker: "Build, train, and deploy ML with Kubeflow" |
| 2020 | Launched **CodeSearchNet** (representation learning of code, precursor to Copilot) |
| 2020 | Created **nbdev** (notebook-enabled software development) with Jeremy Howard |
| Jan 2022–Aug 2022 | Head of ML Data Science at **Outerbounds** (Metaflow) |
| Aug 2022–May 2023 | Entrepreneur in Residence at **fast.ai** |
| May 2023–Present | Independent Consultant at **Parlance Labs** |
| Oct 2024–Present | R&D at **AnswerAI** (Jeremy Howard's new AI venture) |
| Jan 2024 | Hosted **"Why Fine-Tuning is Dead"** talk by [[entities/emmanuel-ameisen|Emmanuel Ameisen]] (Anthropic) — arguing RAG + prompting delivers most value; fine-tuning declining in relevance |
| Jan 2024 | Hosted **"Creating, Curating, and Cleaning Data for LLMs"** — [[raw/articles/2024-01-24_hamel-husain_creating-curating-cleaning-data-for-llms|talk]] by [[entities/daniel-van-strien|Daniel van Strien]] (Hugging Face) and David Berenstein (Argilla). DPO/KTO/ORPO data formats, synthetic data pitfalls, annotation tooling. [[transcripts/2024-01-24_hamel-husain_creating-curating-cleaning-data-for-llms|Transcript]] |
| 2024 | Published "Your AI Product Needs Evals" (Hamel.dev) |
| Oct 2024 | Published "Using LLM-as-a-Judge For Evaluation: A Complete Guide" |
| Mar 2024 | Published **"The Revenge of the Data Scientist"** — foundational essay arguing the LLM harness is fundamentally a data science problem; introduced the 5 major eval pitfalls |
| 2025 | Published "Selecting The Right AI Evals Tool" |
| 2025 | Published **"A Field Guide to Rapidly Improving AI Products"** |
| 2025 | Released **evals-skills** (OSS plugins for coding agents) |
| Sep 2025 | **Lenny's Podcast** (w/ Shreya Shankar): "Why AI evals are the hottest new skill" (100K+ views) |
|| 2025 | Launched **"RAG Is Not Dead"** open 7-part series with [[entities/benjamin-clavie|Ben Clavié]] — arguing the future of RAG lies in better retrieval, not bigger context windows |
|| 2025 | Hosted **Part 1: "I don't use RAG, I just retrieve documents"** — featuring [[entities/benjamin-clavie|Ben Clavié]] on the modern retrieval toolkit |
|| 2026 | Published **"P7: You Don't Need a Graph DB (Probably)"** — with Jo Kristian Bergum on avoiding over-engineering in RAG systems |
|| 2026 | Published **"P6: Context Rot"** — featuring Kelly Hong (Chroma) on LLM performance degradation with long contexts |

## Core Philosophy

### Process First, Tools Second
Husain argues that the industry's obsession with evaluation *tools* (LangSmith, Braintrust, etc.) misses the point. The value lies in the **process of error analysis**.

> *"When everything is important, nothing is."* — On the danger of generic metrics vs. specific failure modes.

### Critique Shadowing
A signature methodology for building aligned LLM-as-Judge evaluators, described in detail in his 2024 blog series:
1.  **Find the Principal Domain Expert**: The person with the "taste" to judge quality.
2.  **Create a Dataset**: Features × Scenarios × Personas.
3.  **Domain Expert Reviews Data**: Pass/fail judgments with detailed critiques.
4.  **Fix Errors**: Iterate on the prompt or data.
5.  **Build LLM Judge**: Use expert examples as few-shot prompts.
6.  **Perform Error Analysis**: Classify errors by root cause.
7.  **Create Specialized Judges**: If needed, break down into multiple judges.

> *"Documentation tells the agent what to do. Telemetry tells it whether it worked. Evals tell it whether the output is good."*

### Harness Engineering
Husain is a proponent of **Harness Engineering** — the practice of building systems that constrain and guide LLMs to ensure reliability.
-   **60-80% of dev time** should be spent on error analysis and evaluation.
-   **Binary over Likert**: Pass/fail judgments are more actionable than 1-5 scales.
-   **Synthetic Data Strategy**: Generate inputs, not outputs, to prevent inheriting model biases.

#### The Harness is Data Science (2024)
In his essay "The Revenge of the Data Scientist" (Mar 2024), Husain argued that the LLM harness maps directly to classic data science practices:

| Modern LLM Task | Data Science Fundamental |
| :--- | :--- |
| Reading traces, categorizing failures | **Exploratory Data Analysis (EDA)** |
| Validating an LLM judge | **Model Evaluation** |
| Building test sets from logs | **Experimental Design** |
| Expert labeling | **Data Collection** |
| Monitoring production performance | **Production ML** |

#### The Five Eval Pitfalls
The same essay identified five common mistakes in LLM evaluation, each rooted in a failure to apply DS fundamentals:

1. **Generic Metrics** — Using off-the-shelf scores (helpfulness, coherence) that can't diagnose app-specific failures.
2. **Unverified Judges** — Deploying LLM-as-judge without measuring precision/recall against human labels.
3. **Bad Experimental Design** — Generating synthetic tests by asking an LLM for "50 queries" instead of using production logs.
4. **Bad Data and Labels** — Outsourcing labeling instead of using domain experts; ignoring criteria drift.
5. **Automating Too Much** — Trying to automate the data inspection step, which requires human judgment.

### The "LLM Judge" Skepticism
While he teaches how to build LLM judges, he is skeptical of their standalone value without human-in-the-loop grounding.
> *"LLM judges are themselves models with biases and limitations. The real differentiator is the process of building, testing, and iterating."*

## Key Publications & Works

### "What We've Learned From A Year of Building with LLMs" (O'Reilly, 2024)
Co-authored with **Eugene Yan, Shreya Shankar, Jason Liu, Bryan Bischof, Charles Frye**.
-   **Part I (Tactical):** Prompting, RAG, Evals.
-   **Part II (Operational):** Team building, Iteration processes.
-   **Part III (Strategic):** Business alignment, Product-market fit.
-   **Impact:** The definitive industry reference for production LLM engineering.

### "A Field Guide to Rapidly Improving AI Products" (2025)
-   Practical advice on moving from prototype to production.
-   Emphasizes that "scale makes everything harder" and "execution is everything".

### evals-skills (Open Source)
-   A set of plugins for AI coding agents to perform evaluations: `eval-audit`, `error-analysis`, `generate-synthetic-data`, `write-judge-prompt`.
-   Connects to the Harness Engineering philosophy by automating the "check" step in the agent loop.

### Lenny's Podcast (Sep 2025)
-   Appeared with Shreya Shankar to discuss the "Evals" course.
-   Key takeaway: "Evals are the most important thing to get an agent working, yet no one is doing it."

## Open Source Contributions
-   **nbdev**: Literate programming environment for Python notebooks (co-creator).
-   **fastcore**: Extensions to Python for fast.ai.
-   **ghapi**: Python client for GitHub API.
-   **CodeSearchNet**: Dataset and models for searching code (GitHub).
-   **Inspect AI**: Notes and contributions to the evaluation library.

## Career & Background
-   **Industrial Engineering**: Started in optimization and credit modeling before moving to data science.
-   **GitHub**: Worked on the internal tools that became **Copilot**. Led the **CodeSearchNet** project, which was one of the first large-scale attempts to train models on code repositories.
-   **fast.ai**: Worked closely with **Jeremy Howard** on democratizing deep learning and building developer tools.
-   **AnswerAI**: Joined the R&D team for Howard's new venture, focusing on next-gen AI product development.
-   **Bain Capital**: Serves as a Scout, evaluating early-stage AI companies.

## Show Us Your (Agent) Skills Episode 4 (2026-05-29)

Hamel appeared as a guest on the Season 1 finale of [[entities/hugo-bowne-anderson|Hugo Bowne-Anderson]] and [[entities/thomas-wiecki|Thomas Wiecki]]'s live series, alongside Chris Fonnesbeck and Doug Turnbull. Key insights from the episode:

- **Codex Desktop over Claude Code**: Switched from Claude Code to Codex Desktop. The vendor harness (Codex) won over open/hackable harnesses (OpenClaw) because it "just works" and gets the integration details right.
- **Skills are decompressed prompts**: "Always read the prompt" — skills don't add magic, they're structured context. The skill file is a compressed representation that the agent decompresses at runtime.
- **"Fuck Your Skills"**: Radical skepticism toward skills. A third of the top 300 skills on GitHub have exactly one commit — most are abandonware. Be skeptical even of Hamel's own published skills.
- **Killed his eval skill for an MCP**: MCP (Model Context Protocol) provides a more structured, testable interface than skill files for evaluation tasks.
- **Skills security nightmare**: Hidden HTML in `.md` skill files can inject instructions. The skill supply chain is a massive unexamined attack surface.
- **Reverse-engineering sites without APIs**: Hamel's favorite skill. The agent inspects network traffic, reverse-engineers internal APIs, and builds clients for sites that have no public API.
- **AI writing is slop**: Unless you're fully in the loop — reading, editing, verifying — AI-generated writing is inevitably mediocre. The human has to be an active editor, not a passive approver.
- **Devin's UX comeback**: Devin's proof-of-work model (showing what it did, not just the result) is a UX pattern that matters for eval.

## Key Quotes

> *"The real value is looking at your data. Creating an LLM judge is a nice 'hack' to trick people into carefully examining their data."*

> *"Documentation tells the agent what to do. Telemetry tells it whether it worked. Evals tell it whether the output is good."*

> *"When everything is important, nothing is."*

> *"Evals are the most important thing to get an agent working, yet no one is doing it."*

> *"60-80% of dev time should be spent on error analysis and evaluation."*

## December 2026 — Applied evals at OpenAI & Vanishing Gradients benchmark episode

- **Affiliation change**: now reported as working on **applied evals at OpenAI** (per the Dec 22, 2026 Vanishing Gradients episode intro; previously Independent Consultant / Parlance Labs and R&D at AnswerAI).
- **Trace triage for long-running agents**: uses **tool-call counts, number of turns, and latency** to find which multi-hour traces are worth reading — a starting index when a run is too long to inspect end-to-end.
- **Failed-run autopsies**: opening failed runs surfaces bugs in the answer key, the grading logic, and even *how the benchmark hands the agent its tools* ("the agent got it right and the grader marked it wrong").
- **Decision models are classifiers**: use the confusion matrix to set thresholds, since a missed failure and a false alarm cost different amounts (methodology also in his post with Antaripa Saha, "How to Use Decision Models for Evals").
- **Public trace repository proposal — "Hell no, I'm not sharing my traces"**: the runs other builders could learn most from are proprietary product traffic, which is why shared trace corpora are so scarce.
- **Two agents at 70% are not equal**: a reliably-partial agent beats an agent that can fail on any task, because the latter forces checking every output.

Consolidated into [[concepts/agentic-eval-engineering]]; episode also featured [[entities/chris-albon]] and [[entities/shreya-shankar]].

### Vanishing Gradients "State of AI in 2026" (Dec 27, 2026)

The year-in-review named Hamel's eval work among the top 11 episodes of 2026 under two titles: **"It's Hard to Eval" Is a Product Smell** (the thesis now on [[concepts/its-hard-to-eval-is-a-product-smell]]) and **The Industrial Benchmark Complex** (the Shreya Shankar / Chris Albon episode above). The review also records his **full reversal on his own agent skills** — having "ended up hating his own agent skills" — documented as the flagship practitioner turn in [[concepts/agent-skills]] §The skills-fatigue reversal. Raw: `raw/newsletters/2026-12-27-the-state-of-ai-in-2026-what-mattered-most-and-what-it-means-for-2027.md`

## Related Entities

-   [[concepts/ai-scientist-role]] — His proposed job title for data-science-skilled AI builders; "Forget evals. Inspect ten traces."
-   [[concepts/its-hard-to-eval-is-a-product-smell]] — His essay/maxim: eval difficulty as a product-design smell.
-   [[entities/shreya-shankar]] — Co-creator of AI evals course, collaborator on Applied LLMs guide.
-   [[entities/eugene-yan]] — Co-author on Applied LLMs guide, shared evals philosophy.
-   [[concepts/evaluation/ai-evals]] — The evaluation framework he teaches.
-   [[entities/drmaciver]] — Property-based testing applied to LLM evaluation (`foundational-llm-evals`); PBT methodology for eval design.
-   [[entities/shreya-shankar]] — Co-creator of AI evals course, collaborator on Applied LLMs guide.
-   [[concepts/harness-engineering]] — His core engineering philosophy.
-   [[entities/wes-mckinney]] — Fellow agentic engineering commentator; shared harness-engineering and agent-skills interests.
-   [[entities/eleanor-berger]] — Fellow agent-safety commentator; shared ai-safety and coding-agents interests.
-   [[concepts/evaluation/critique-shadowing]] — His signature methodology.
-   [[concepts/evaluation/llm-as-judge]] — Core evaluation technique he critiques and teaches.
-   [[entities/benjamin-clavie]] — Co-author of the "RAG Is Not Dead" series; featured expert in Part 1 on the modern retrieval toolkit.
-   [[concepts/rag-not-dead-series]] — Open 7-part series with Ben Clavié arguing RAG is not dead.
-   [[concepts/modern-retrieval-toolkit]] — Part 1: the modern retrieval toolkit replacing naive single-vector search.
-   [[concepts/graph-db-overengineering-rag]] — Co-authored with Jo Kristian Bergum on avoiding unnecessary graph DB complexity for RAG.

## Sources

-   [Hamel.dev](https://hamel.dev) — Personal blog and portfolio.
-   [LinkedIn](https://www.linkedin.com/in/hamelhusain) — Career history.
-   [O'Reilly Radar](https://www.oreilly.com/people/hamel-husain/) — Author profile.
-   [Lenny's Podcast](https://www.lennysnewsletter.com/p/why-ai-evals-are-the-hottest-new-skill) — Episode summary.
-   [GitHub](https://github.com/hamelsmu) — Open source projects.
- [Parlance Labs](https://parlance-labs.com) — Consulting firm.
-   [AnswerAI](https://www.answer.ai/) — R&D role.
- ["The Revenge of the Data Scientist"](https://hamel.dev/blog/posts/revenge/) — Foundational essay arguing the LLM harness is data science, introducing the 5 eval pitfalls (Mar 2024).
- [P7: You Don't Need a Graph DB (Probably)](https://hamel.dev/notes/llm/rag/p7-graph-db.html) — Co-authored with Jo Kristian Bergum on RAG architecture decisions (2026).
- [P6: Context Rot](https://hamel.dev/notes/llm/rag/p6-context_rot.html) — Featuring Kelly Hong (Chroma) on LLM context degradation (2026).
- [Stop Saying RAG Is Dead](https://hamel.dev/notes/llm/rag/not_dead.html) — Open 7-part series with Ben Clavié arguing RAG is not dead (2025).
-   [P1: I don't use RAG, I just retrieve documents](https://hamel.dev/notes/llm/rag/p1-intro.html) — Hosted Ben Clavié on the modern retrieval toolkit (2025).
