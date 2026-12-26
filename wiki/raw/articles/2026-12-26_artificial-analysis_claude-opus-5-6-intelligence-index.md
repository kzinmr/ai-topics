# Claude Opus 5.6 takes the #1 spot on the Artificial Analysis Intelligence Index — Artificial Analysis (26 Dec 2026)

Source: https://artificialanalysis.ai/articles/claude-opus-5-6-and-sonnet-5-6
HN: https://news.ycombinator.com/item?id=51056347 (89 points, posted 2026-12-26)
Author: Artificial Analysis. Capture: primary server-rendered (Chrome UA + gzip). Confidence: high (independent eval lab, proprietary benchmark).

Claude Opus 5.6 takes the #1 spot on the Artificial Analysis Intelligence Index at less than half the Cost per Task of Fable 5.2

Anthropic has released Claude Opus 5.6 and Claude Sonnet 5.6, with Opus 5.6 taking the #1 spot on the Artificial Analysis Intelligence Index at less than half the Cost per Task versus Fable 5.2.

Claude Opus 5.6 (max) scores 65 on the Intelligence Index, up 3 points from the previous top-scorer Fable 5.2 and up 10 points from Opus 5.5. It is strong at every effort level: Opus 5.6 (low) scores higher than Opus 5.5 (max) (59 vs. 55).

Key takeaways:

Opus 5.6 leads 3 of 9 evaluations in the Intelligence Index, setting new highs in coding: At max effort, Opus 5.6 sets the highest scores on Terminal-Bench 4.1 (73%, beating Kimi K3.1 Pro at 68%), FrontierCode-AA 2.0 (51%, beating Claude Fable 5.2 at 49%), and AutomationBench-AA (92%, beating Gemini 4 Neon at 89%). It also gains 19 points over Opus 5.5 on Terminal-Bench-Science and gains 10 points over Opus 5.5 on FrontierPhysics, though GPT-6.3 Astra still leads both.

Opus 5.6 delivers Fable 5.2 intelligence at ~10% of the Cost per Task: Opus 5.6 (xhigh) scores level with Fable 5.2 (max) at ~10% of its Cost per Task ($3.35 vs $32.63). Additionally, Opus 5.6 (low) scores 4 points ahead of Opus 5.5 (max) at ~12% of its Cost per Task ($1.42 vs $12.22). Sonnet 5.6 (xhigh) scores 2 points ahead of Opus 5.5 (max) at ~23% of its Cost per Task ($2.80 vs $12.22). List prices are unchanged; the savings come from using fewer tokens per task.

Less progress in agentic knowledge work: Both models score below their predecessors on AA-Briefcase, and with mixed results on GDP.pdf. Opus 5.6 reaches 1758 Elo on AA-Briefcase, behind Opus 5.5 (1789) and outside its confidence interval. Sonnet 5.6 reaches 1732 Elo, behind Sonnet 5.5 (1804). On GDP.pdf, Opus 5.6 reaches 42% all-pass against 39% for Opus 5.5, and Sonnet 5.6 sees 39% vs 44% for Sonnet 5.5.

Key model details:
- Context window: 1 million token context with image and text input support, unchanged from Opus 5.5/Sonnet 5.5.
- Pricing: Unchanged from the 5.5 models, with Opus 5.6 at $4/$20 per 1M input/output tokens and cache read/write at $0.20/$5 for the 5 minute TTL. Sonnet 5.6 sits at $2/$10, with cache read/write at $0.10/$2.50.
- Effort levels: Five levels (low, medium, high, xhigh, and max). Intelligence Index evaluations were run at all five with Anthropic's default fallback enabled.

All five effort levels of Claude Opus 5.6 sit on the Intelligence vs Cost per Task frontier. Opus 5.6 (xhigh) is level on intelligence with Claude Fable 5.2 (max), at a tenth of the Cost per Task. Opus 5.6 (xhigh) is also 1 point ahead on intelligence versus GPT-6.3 Astra (max), at less than half the Cost per Task. Sonnet 5.6 (high) sits on the frontier, at 54 for $1.40, but at lower effort levels is overshadowed by GPT-6.2 Sol, and at higher levels is overshadowed by Opus 5.6.

Coding Index & factual recall:
- On Terminal-Bench 4.1 it scores 73%, up 14 points from Opus 5.5 (max, 59%).
- On AutomationBench-AA (Zapier's SaaS workflow benchmark), it scores 92%, up 27 points from Opus 5.5 (max, 65%).
- In Claude Code, Opus 5.6 (max) scores 60 on the Artificial Analysis Coding Agent Index, ahead of Gemini 4 Neon (xhigh) in Antigravity CLI at 59 and 2 points above Opus 5.5 (max). Claude Sonnet 5.6 (max) scores 57, 1 point above Sonnet 5.5 (max).
- On AA-Omniscience (proprietary factual-recall eval), Opus 5.6 (max) has a hallucination rate of 31%, down 19 points from Opus 5.5 (max, 50%). Sonnet 5.6 (max) scores 35%, down 8 points from Sonnet 5.5 (max, 43%). Accuracy rises to 76% for Opus 5.6 (up 10 points) and 72% for Sonnet 5.6 (up 21 points).

## HN discussion highlights (item 51056347, 89pts)

- [sameaseverwas] "Indices like this need to take refusals into account somehow. An extremely intelligent model that won't complete tasks that require extreme intelligence is less useful than a less intelligent model that's up for anything (and likely cheaper)."
- [voakbasda] "Utility matters more than intelligence. The smartest model in the world is completely and utterly useless if it won't do the job you need it to do when asked."
- [gr_norm] "Unfortunately, some people try to use Artificial Analysis as a utility index despite its complete lack of fitness for that purpose. The pareto frontier for the coding agent index might be a passable measure for the median programming task, but see the complaints elsethread about the lack of compaction support."
- [nextaccountic] "AA marks deepseek as failed when it needs compaction (a completely normal procedure that everyone does - not testing it fails to test the model in real world coding tasks), but doesn't penalize Anthropic models for refusals."
- [cassonmars] "At this point given Opus' frequent and absurd refusals it seems clear that either this benchmark is using a special version with no refusals or it is blatantly not neutral."
- [gruez] "My guess is that anthropic's claimed refusal rate (in the sub 1%) is actually real, which explains it doesn't hamper benchmark scores, but due to a combination of confirmation bias and selection bias, people think the problem is way worse than it is."
- [xiphias2] "A model that doesn't prove mathematical properties of software is not intelligent to me anymore... At the same time they forbid us to do the thing that's necessary to create systems at scale with AI."
