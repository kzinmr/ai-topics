---
title: "FastAPI"
type: concept
created: 2026-04-25
updated: 2026-12-29
tags:
  - concept
  - api
  - python
  - developer-tooling
  - open-source
sources:
  - https://github.com/fastapi/fastapi
aliases:
  - fastapi
  - FastAPI
---

# FastAPI

**FastAPI** (Sebastián Ramírez, ~80k stars, MIT) is the de-facto standard Python web framework for building **API-first services**, built on Starlette (async) + Pydantic (validation) with automatic OpenAPI docs. It became the default way to expose ML/LLM functionality: inference microservices, RAG endpoints, agent tool servers, and OpenAI-compatible proxies are overwhelmingly FastAPI apps.

## Why it dominates AI serving code

- **Pydantic-native** — request/response models double as documentation and validation; the same Pydantic skill transfers to structured-output work ([[concepts/structured-outputs]]-adjacent) and to [[concepts/pydantic-ai]].
- **Async-first** — Starlette/uvicorn under the hood; SSE/WebSocket streaming for token streams is idiomatic.
- **Type hints everywhere** — a generation of ML engineers learned "real Python typing" through FastAPI tutorials.
- **OpenAPI/Swagger free** — auto-generated docs make internal model APIs self-documenting.

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Prompt(BaseModel):
    text: str
    max_tokens: int = 256

@app.post("/generate")
async def generate(p: Prompt):
    return await model.generate(p.text, p.max_tokens)
```

## Role in the LLM stack

| Layer | FastAPI's role |
|---|---|
| Model serving | Custom inference APIs around vLLM/TGI; the OpenAI-compatible server pattern |
| Agent tool servers | MCP-era "tools as HTTP endpoints"; auth/quotas around agent tool calls |
| RAG backends | Embedding/retrieval endpoints in front of Vespa/Redis/pgvector |
| Eval harnesses | FastAPI-fronted judges and human-eval UIs |

FastAPI is also a frequent subject in "LLM writes boilerplate well" discussions — its tutorial-driven, convention-heavy surface is exactly what code-generation models handle reliably, which accelerated its adoption among ML teams without web backgrounds.

## FastAPI as an MCP host (Dec 2026)

FastAPI now supports **Model Context Protocol** servers natively, powered by **FastMCP**
([tutorial](https://fastapi.tiangolo.com/tutorial/mcp/), [HN 51094636](https://news.ycombinator.com/item?id=51094636)).
This collapses the last reason to run a separate MCP shim in front of an existing Python API: ordinary
path operations and Pydantic models become agent-visible tools, sharing the app's dependency injection, auth,
validation, and OpenAPI surface.

Why it matters for agents specifically:
- **One contract, two consumers.** The same Pydantic schema that validates a web request becomes the tool
  input schema an agent must satisfy, so structured-output validation and tool-schema generation stop
  drifting apart ([[concepts/structured-outputs]], [[concepts/pydantic]]).
- **The boring path wins.** MCP adoption has largely been decided by whichever layer agents already find
  themselves in; embedding into the default Python serving layer ([[concepts/vllm]] wrappers, RAG backends,
  eval judges) is a bigger distribution win than any standalone MCP server framework.
- **Agent-visible auth/quotas.** Rate limiting, API-key auth, and tenant scoping are already solved at the
  ASGI layer, which is exactly where agent tool-call governance needs to sit
  ([[concepts/agent-security-patterns]], [[concepts/security-and-governance/agent-security-landscape-2026]]).

Treat this as the production default for Python agent tool servers; the FastMCP standalone pattern remains
for cases with no existing FastAPI app.

## Related

- [[concepts/pydantic-ai]] — agent framework on the same Pydantic foundation
- [[concepts/pydantic]] — the validation layer FastAPI is built on
- [[concepts/structured-outputs]] — Pydantic schemas as LLM output contracts
- [[concepts/vllm]] — the serving engines FastAPI wrappers commonly front
- [[concepts/vector-databases]] — RAG backends exposed via FastAPI
- [[concepts/mlops]] — model deployment layer
