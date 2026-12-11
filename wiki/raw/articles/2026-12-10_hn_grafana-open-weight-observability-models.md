---
title: "Grafana introduces open-weight models for Observability (HN discussion)"
type: hn-discussion
source: https://news.ycombinator.com/item?id=50843120
original: https://grafana.com/press/2026-12-10/grafana-labs-introduces-specialized-open-weight-and-decision-models/
published: 2026-12-10
retrieved: 2026-12-11
sha256: 061c7bfaa87f764c8141d68966b8f19507785afd520afdb2b794c2a1713473d9
---

=== grafana-open-weight (id 50843120, 304p) ===
[gopalv] Really like that they based it on models we all have been playing around with for weeks. Qwen 27B and Perplexity Decider are well known targets and they have used Fireworks AI to do this, not some special internal hardware pool of GPUs. Other than the training data itself, the rest of everything in this post is achievable for less than a Porsche. There's probably a full harness which we're still not seeing from them, because what a single decision model does can be chained into a random decison 

[hadlock] Looking forward to seeing fine tunes of the more recently released Qwen 4 35b-a3b - only 3b active parameters means people can realistically run these in the background on spare compute without requesting expensive GPU etc - you can run it on cpu for smaller requests/tasks. Especially for the operations guys - good luck getting management to spring for a physical GPU, or cloud gpu spend for an operations-focused model.

[skrtskrt] Grafana Assistant already exists, though idk how much that counts as "full harness" really, it's in the web UI, not TUI and I am not familiar with full capabilities, though I use it to build dashboards or fix a LogQL query pretty often. They also already had set up the gcx CLI to work well with agents, but I think it only did deterministic queries + offers skills to the agent calling it. Which to be fair already works really well, using anthropic models plus some skills for querying with gcx has

[LunaSea] I wonder if GLiNER-based models wouldn't rank just as high while being 10x smaller in terms of parameter count. Would be interesting to test and compare but sadly the JudgeBench dataset isn't published.

[e12e] I wonder how specialized they will turn out to be - if I can point them at Victoria metrics and get something useful?

[mgrandl] Why would the model care where the metrics come from? Especially since victoriametrics supports the same APIs grafana uses.

[islewis] Curious to see how these models perform against the large general purpose models with gcx (the cli tool) and/or mcp server access. Claude has been doing vibe queries and dashboards for me for a while now, with a good amount of success.

[darkwater] This could be interesting to run ambient agents at scale acting on observability data, but in my case for interactive use, I'm more than happy with the Grafana MCP for a self-hosted stack of Prometheus/Loki/Tempo and Grafana with Claude Code. It really helps getting to the root cause of some alerts that are (were) not so immediate. Now, controlled and automated remediation guided fully by an LLM, that's still far away for us.

[kirtivr] Curious, how has your experience using integrated Claude Code with alerts been? How often does it correctly root cause prod alerts (without your guidance), and how often is it wrong?

[baalimago] Although it's an interesting take, I doubt that models like these are good enough on their own. Investigating an incident often requires access to codebases, as well as ticketing systems, to determine if it's a bug, if it's intended etc. The same for building dashboard: you need context on what is important to highlight, otherwise you're stuck micro-managing anyways (and you might as well write the query on your own).

[RomanKornev] An I missing something? The model they fine-tuned is not even on the pareto frontier on their own bench. Not for closed source nor for open source models. Is this the case of the frontier moving so fast that there's no point fine-tuning? https://o11ybench.ai/leaderboard/

[kirtivr] Something to keep in mind about o11ybench - this is not a good proxy for agents that triage and fix production alerts. The 60 tasks in the benchmark are basic data analysis type tasks that operate on the given MELT (metrics, events, logs and traces) and answer questions after going through them. Agents are not meant to fix the underlying bug, but to answer questions about them. Good fit for RAG-style agents.
