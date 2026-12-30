---
title: "Caching, Performance, Cost-Optimization (Redirect)"
type: redirect
created: 2026-04-25
updated: 2026-12-30
tags:
  - concept
  - redirect
  - prompt-caching
  - cost-optimization
  - token-economics
aliases:
  - caching-performance-cost-optimization
sources: []
---

# Caching, Performance, Cost-Optimization

> **Redirect** — this stub was a title artifact of the 2026-04-25 bulk import. The caching → performance → cost chain lives on the specialized pages below.

## Canonical pages

### Caching
- [[concepts/prompt-caching]] — **canonical caching mechanics**: Paged Attention + Automatic Prefix Caching, provider support matrix (Anthropic +25%/−90%, OpenAI 50% auto, DeepSeek disk, Gemini context caching), TTL asymmetry (Claude 5m vs OpenAI 30m, Requesty HN 411), why *output* caching doesn't work (Sean Goedecke's Amdahl argument)
- [[concepts/kv-cache]] / [[concepts/kv-cache-compression]] / [[concepts/kv-cache-compaction]] / [[concepts/kv-cache-memory-wall]] — inference-level KV caching
- [[concepts/cache-first-engineering]] — designing for cache stability

### Cost optimization
- [[concepts/token-economics]] — pricing models and token economics
- [[concepts/llm-cost-crisis]] — "Tokenpocalypse": enterprise spend reality
- [[concepts/enterprise-ai-cost-management]] — org-level controls (Uber caps, Devin efficiency controls, gateways)
- [[concepts/claude-code-token-cost-optimization]] — practical coding-agent caching/cost patterns (the 85% cache-write share)
- [[concepts/pxpipe-code-to-image-cost-reduction]] — case study in pipeline cost reduction

### Rule of thumb
Cache hits require byte-identical prefixes → structure prompts static-first; but the dominant cost lever is *token count*, which tracks model intelligence more than model price (see Goedecke's output-caching analysis on [[concepts/prompt-caching]]).
