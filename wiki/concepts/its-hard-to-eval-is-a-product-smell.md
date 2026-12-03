---
title: "It's Hard to Eval Is a Product Smell"
type: concept
created: 2026-12-03
updated: 2026-12-03
tags: [evaluation, ai-product, verification, product-management]
sources: ["raw/newsletters/2026-12-02-data-science-in-ai-the-rise-of-the-ai-scientist.md"]
related: ["[[concepts/ai-scientist-role]]", "[[concepts/agent-trace-integrity]]", "[[entities/hamel-husain]]"]
---

# "It's Hard to Eval" Is a Product Smell

Hamel Husain's maxim ([[entities/hamel-husain]], from his essay of the same name, restated in the Dec 2026 Vanishing Gradients episode with [[entities/hugo-bowne-anderson]]): persistent difficulty evaluating an AI product is often not an eval-methodology problem — it is a signal that the product itself is badly designed, i.e. a **product smell**.

## Thesis

If neither the builder nor the user can tell whether the output is right, fix the product before building evals:

- **Start from the expert.** What would a domain expert need to see to trust the output, and how would they arrive at the answer themselves? Watch what people actually do with the product (the [[concepts/ai-product]] lesson of The Mom Test — users silently verify elsewhere for hours).
- **The proof is the product.** Producing a deliverable doesn't finish the job; users need the evidence and working behind it. Example: a data agent answering "net revenue = $4.21M" should expose the agreed definition, date range, source tables, SQL, and intermediate calculations (Husain pointed to Hex as an existing product with a similar approach).
- **Verification-friendly design makes evals easier as a side effect** — users can pinpoint what went wrong, and you record which definitions/calculations/sources they check instead of collecting feedback on an unexplained number.

## Case studies (from the episode)

- **Workers' comp report generator**: ingestion of patient records → medical report needing doctor sign-off; redesign surfaced key facts, contradictions between records, and open questions with inspectable sources, targeting doctor recall before signature.
- **PE lesson planner**: generation from class parameters; unblocked by surfacing exemplar lessons from trusted similar teachers (e.g. a wrestling plan forked 14 times) and how they were adapted.
- **The $4.21M data agent**: an internal data agent answers "last quarter's net revenue" with a single number, `$4.21 million`. It looks useful, but verifying it means a data scientist re-doing the whole analysis — establishing what "net revenue" means, which dates count, which tables, the calculation. "The product that was supposed to save them time has given them more work." Husain: "It's just the proof of how you got the deliverable. That's the important part." Even exposing SQL + tool calls may not suffice (checkers compare against existing reports, or want gross→net derivation); he showed a mockup with evidence links + a notebook of the working, citing Hex.

## Why not just trust benchmarks

The leaderboard shortcut is tempting precisely because building verification into the product is work — but Husain's month-long teardown of popular benchmarks (the [[concepts/benchmark-industrial-complex]]) found graders marking correct answers wrong, models that memorised the test, and rankings that reshuffle under re-weighting. External benchmarks cannot substitute for the product-level proof design above.

## See Also

- [[concepts/ai-scientist-role]]
- [[concepts/benchmark-industrial-complex]] — why leaderboard shortcuts fail
- [[concepts/agent-trace-integrity]]
- [[concepts/evaluation/evals-vs-monitoring-debate]]
