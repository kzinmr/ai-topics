---
title: "Marlin-4B (parameter-free recurrent KV memory)"
created: 2026-12-30
updated: 2026-12-31
type: concept
tags: [model, local-llm, llm-architecture, recurrent, looped-models, kv-cache, open-weight, hn-popular]
confidence: medium
sources:
  - raw/articles/2026-12-30_github_marlin-4b-kv-memory.md
  - https://news.ycombinator.com/item?id=51105330
related:
  - "[[concepts/energy-based-reasoners]]"
  - "[[concepts/loop-engineering]]"
  - "[[concepts/local-llm/llama-cpp]]"
  - "[[concepts/model-distillation]]"
---

# Marlin-4B (parameter-free recurrent KV memory)

**Marlin** (arXiv:2612.39723, simeronAI, open-sourced Dec 29, 2026) is a 4B-parameter model family whose core idea is **parameter-free recurrent KV memory for looped language models**: instead of emitting long chain-of-thought, the model loops internally with a persistent KV memory that adds **zero extra parameters**, keeping "reasoning" short and internal. Hit **545 HN points / 135 comments** ([HN](https://news.ycombinator.com/item?id=51105330)).

## Claims (author-reported benchmarks)

- **Marlin-4B: 2.6 GB, 115 tokens/s on Apple M4 Max**; authors claim it beats 11 open models up to 24B across six benchmarks, specifically comparing favorably to **Mistral-Small-3.2-24B-Instruct** and **Gemma 12B**.
- vs stock Qwen3.5-9B: 2x smaller (2.6 GB vs 5.3 GB), 3.6x faster overall (5x on live Mac coding prompts); lifts base Qwen3.5-4B on MATH-500 from 58.8% → **71.8%**; HumanEval **86.6%**; MMLU-Redux 82.5%, MMLU-Pro 65.7%, IFEval prompt-strict 78.4%. LiveCodeBench v6 27.4% (weak on brutal competitive programming, as expected for a 4B capped at 512 internal tokens).
- Three models released (PyTorch code + weights on GitHub).

## Assessment

- **confidence: medium** — benchmarks are author-published with raw logs in the repo, but third-party reproduction was still absent at HN time; several commenters pressed on the authors' narrow commercial domain (their day job) and benchmark cherry-picking; the "beats Mistral 24B" framing is against a specific dated instruct checkpoint.
- Architecturally it sits in the fast-emerging **looped/compressed-reasoning small-model** cluster alongside [[concepts/energy-based-reasoners]] (self-scored energy-function reasoning) — both attack the "reasoning = thousands of slow tokens" cost model from different angles: Marlin via internal looping with recurrent KV, EBR via energy-based candidate scoring.
- If reproductions hold, the 2.6 GB / 115 T/s / MATH-500 71.8% combination is notable for on-device agents where latency dominates quality perception.

## Dec 29 HN launch thread (author responses)

Authors (Konstantinos & Gregory, SimeronAI) engaged directly on HN 51105330 (599 pts): Marlin-4B is
**not** a narrow fine-tune but a general-purpose 2.6 GB model; outside math/code it reports MMLU-Redux 82.5%,
MMLU-Pro 65.7%, IFEval prompt-strict 78.4% on held-out suites with raw logs in the repo; the beaten "Mistral
24B" baseline is specifically Mistral-Small-3.2-24B-Instruct-2506 and they invited newer checkpoints. Skeptics
noted the compared models are dated (vegnus) and that small task-specific wins are nothing new but under-used
locally (go_elmo). `ollama run hf.co/SimeronAI/Marlin-4B --hidethinking` initially failed (no Location header).


## Related

- [[concepts/energy-based-reasoners]] — parallel 2026 approach to cheap internal reasoning
- [[concepts/loop-engineering]] — looped architectures lineage (looped-models cluster)
- [[concepts/local-llm/llama-cpp]] — the local-serving context for 2.6 GB models

## Sources

- Repo: <https://github.com/simeronAI/marlin> (raw: `2026-12-30_github_marlin-4b-kv-memory.md`)
- arXiv: 2612.39723
- HN: <https://news.ycombinator.com/item?id=51105330>
