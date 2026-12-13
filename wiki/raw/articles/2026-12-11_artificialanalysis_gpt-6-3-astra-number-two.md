URL: https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence
HTMLLEN: 380724

OpenAI's GPT-6.3 Astra is 1 point behind Claude Fable 5.2 at ~4x lower Cost per Task | Artificial Analysis Artificial Analysis K All articles 

 December 11, 2026

 OpenAI's GPT-6.3 Astra is 1 point behind Claude Fable 5.2 at ~4x lower Cost per Task See model page 
 OpenAI's GPT-6.3 Astra is the #2 model in the Artificial Analysis Intelligence Index, 1 point behind Claude Fable 5.2 at ~4x lower Cost per Task 

 Below 272K input tokens, GPT-6.3 Astra is priced at $8/$40, same as GPT-6.2 Astra. GPT-6.3 Astra uses tiered pricing, with requests above 272K input tokens priced at $16/$60 (2× input, 1.5× output), applied to the full request

 Key takeaways: 

 ➤ Second in the Intelligence Index: With max effort, GPT-6.3 Astra gains 2 points over GPT-6.2 Astra to 64, behind only Claude Fable 5.2 (65) and still ahead of Gemini 4 Neon (62)

 ➤ Efficient on cost and tokens: Four of its effort levels sit on the Cost per Task Pareto frontier. At max it costs $6.13 per Intelligence Index task against $26.54 for Claude Fable 5.2, and uses ~6x fewer output tokens

 ➤ Leading in science and knowledge work: GPT-6.3 Astra leads Terminal-Bench-Science 0.1 at 83%, and its AA-Briefcase Elo rises 113 points to 1755, the highest of any non-Anthropic model

 ➤ Closing the gap in coding: It scores 48% in FrontierCode-AA 2.0, 1 point behind Claude Fable 5.2. Codex with GPT-6.3 Astra gains 2 points to 55 in the Artificial Analysis Coding Agent Index

 ➤ Warmer and more imaginative: In AA-PersonalityBench, GPT-6.3 Astra jumps to the 81st percentile in Warmth (from 63rd for GPT-6.2 Astra) and the 83rd in Imagination (from 59th), with slop still very low

 ➤ Weaker spots: Its AA-Omniscience hallucination rate rises 5 points to 64%, above GPT-6.2 Astra and Claude Fable 5.2 (59%), and it slips 1 point to 76% in AutomationBench-AA

 ➤ New persistent reasoning mode: Persistent reasoning replaces effort levels and lets the model work on a task for up to 24 hours. GPT-6.3 Astra scores 63 in this mode, between xhigh and max, at 3x the cost of max

 GPT-6.3 Astra's 2-point gain over GPT-6.2 Astra costs only ~4k extra output tokens per task. Claude Fable 5.2 spends ~230k more output tokens per task than GPT-6.3 Astra for its 1-point lead

 GPT-6.3 Astra costs $6.13 per Intelligence Index task at max effort, against $26.54 for Claude Fable 5.2 and $6.44 for Gemini 4 Neon. Most of its cost is input: cache reads and writes account for $4.28, against $1.79 for reasoning and answer tokens, because its agentic tasks carry long contexts across many turns

 Finishing ahead of every other lab’s models, OpenAI now holds the top two places in Terminal-Bench-Science: GPT-6.3 Astra (83%) and GPT-6.2 Astra (78%)

 Codex with GPT-6.3 Astra (max) jumps to 5th place on the Coding Agent Index, previously at the 7th spot. Antigravity CLI with Gemini 4 Neon (59) and Claude Code with Claude Fable 5.2 (58) still lead the Artificial Analysis Coding Agent Index

 AA-Omniscience rewards a model for abstaining when it doesn't know an answer, and penalizes it for guessing wrong. GPT-6.3 Astra knows slightly less than GPT-6.2 Astra but abstains less often, so more of its answers are confident guesses that turn out to be wrong

 In persistent reasoning, the model gets a deadline instead of an effort level. We set the deadline to each evaluation's time limit, which is often below the 24-hour maximum, so these results don't test the mode's longest runs

 Persistent reasoning sees its biggest gain in coding: in FrontierCode-AA 2.0 in the Artificial Analysis Coding Agent Index, Codex with GPT-6.3 Astra scores 48 in persistent reasoning, up 3 points from max (45) and 1 point behind Claude Code with Claude Fable 5.2 (49)

 It doesn't help everywhere: in Terminal-Bench-Science, GPT-6.3 Astra scores 79% in persistent reasoning, 4 points below max (83%), though still ahead of GPT-6.2 Astra (78%)

 AA-PersonalityBench ranks each personality trait as a percentile against the other models we test. GPT-6.3 Astra's gains go beyond Warmth and Imagination: it is also more transparent (33rd → 47th) and more informative (27th → 41st) than GPT-6.2 Astra. Expressiveness and Conviction are unchanged, and slop stays near the bottom (6th → 9th)

 Breakdown of the individual evaluations in the Artificial Analysis Intelligence Index v5. GPT-6.3 Astra leads Terminal-Bench-Science 0.1 (83%) and places second only to Claude Fable 5.2 in CritPt v2 (hard subset) (72% vs 77%) and HLE-Diamond (74% vs 80%). It trails Gemini 4 Neon in AutomationBench-AA (76% vs 79%)

 Read the latest Evaluating a Beam 2.0 Pre-RL Checkpoint We’ve evaluated a pre-RL checkpoint of Reflection’s upcoming Beam 2.0 model and are seeing substantial Intelligence gains over Beam 1.0, particularly on agentic knowledge work and coding tasks

 December 11, 2026

 Can a model run a calendar consistently: Announcing AA-CalendarBench v0.1 AA-CalendarBench gives a model one working day as an executive's assistant: clashing meetings, facts it has to find, a calendar to change and emails to write. We run each scenario five times and count it only when all five runs pass.

 December 10, 2026

 The Artificial Analysis Diarization Index: ranking Speech to Text APIs on who said each word The Artificial Analysis Diarization Index ranks Speech to Text APIs on Word Diarization Error Rate (WDER), the share of words given to the wrong speaker or to no speaker.

 December 10, 2026