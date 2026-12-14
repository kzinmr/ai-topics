---
title: "NeurIPS 2026 JUDGe Keynote - Evals: The Rest of the Iceberg and Horizons to Explore"
type: source
source_url: "https://eugeneyan.com/speaking/neurips-2026"
author: "Eugene Yan (Ziyou Yan)"
published: 2026-12-14
captured: 2026-12-14
captured_by: x-accounts-scan
domain: eugeneyan.com
tags: [evaluation, llm-as-judge, ai-agents, anthropic]
confidence: high
---

# NeurIPS 2026 Keynote — Evals: The Rest of the Iceberg and Horizons to Explore

Speaker: Eugene Yan (Member of Technical Staff, Anthropic). Delivered as the keynote at the
NeurIPS 2026 workshop on evals (**JUDGe**). Slides + transcript published on eugeneyan.com on
2026-12-14. Citation block on page: *Yan, Ziyou. (Dec 2026). "NeurIPS 2026 Keynote - Evals: The
Rest of the Iceberg and Horizons to Explore." eugeneyan.com.*

## Framing

Today most people fixate on the single aggregated score of an eval — "just the tip of the
iceberg." The talk covers (1) the rest of the iceberg: the current state of evals, five
challenges, and tactical suggestions; and (2) horizons: five open questions for where evals
should go next.

Context on how far models have come: the work models do is **broader** (MMLU multiple-choice →
code/math/finance → this year: knowledge work, computer use, agentic workflows) and **longer**
(METR TimeHorizon1.1 >16h; TimeHorizon2 verifiable tasks ~30h; MirrorCode ~130h / >5 days,
doubling ~every 3.5 months). Longer, broader, more autonomous work is harder to evaluate, yet is
still summed into one number. "Effort curves" (performance vs token cost, up-and-to-the-left is
better) are a fine quick comparison but hide eval nuance.

## Section 1 — Current state: five broad challenges

Top row asks whether the score is *valid* (construct / internal / external validity); bottom row
asks whether it is *steady and sensible* (reliability; sensible model + effort curves).

### 1. Construct validity — does the score measure what we mean?
Graders undermine it: they fail good work (false negatives) and pass bad work (false positives).
- **False negatives:** Terminal-Bench 4 pass rate was 63% on original tasks; a rebuild with
  requirements spelled out lifted the *same model* to 89%. Yan has read dozens of model traces
  where reasonable choices (nesting a schema, building/extending a class) were marked against the
  model. Some tasks are simply unpassable (starter file can't load, wrong answer key).
- **False positives:** AutomationBench checks that only look for an expected point pass bad work —
  e.g. a check where "ready" expects 3 and "not-ready" expects 4 would also pass if the two are
  swapped, or if any date/number/ID happens to contain those digits.
- **As models improve, grader errors become a growing share of remaining failures** — when scores
  reach 70–80%, "maybe even the majority" of residual failures are grader/eval errors.
- Tips: for false negatives, read the failures yourself (have a model walk you through them) and
  judge whether they are true failures. For false positives, be adversarial — try to reward-hack
  the eval, test known-bad outputs (agent that does nothing, agent prompted to cheat), sample
  transcripts for reward hacking.
- **LLM judges are hard to align** because they grade subjective tasks where even expert humans
  disagree. Web-agent eval over 300 tasks / 136 real websites: human graders scored one agent
  61.3%; a GPT-4o judge (Aug 2024) gave 71.8%; an o4-mini judge (Apr 2025) dropped it 13.5 points
  to 58.3%. GPT-4o is lenient (passes bad work); o4-mini is stricter (fails good work). Because
  judges get deprecated, each judge-model swap forces re-alignment — expensive to maintain.
  Tips: provide gold references where possible; pin the judge when reporting scores; retest and
  realign on judge deprecation.

### 2. Internal validity — did the model cause the score, or something else?
Infra affects scores: same model/harness/tasks, but strict CPU+memory limits scored 6 points lower
on Terminal-Bench 2 (tight limits block heavier approaches; one container OOM'd installing
pandas/scikit-learn before any solution code). Open question: should timeouts / non-model failures
count? Yan's lean: measure only model capability and drop infra-blocked tasks, though he sees the
"model should learn frugality" counter-view.

### 3. External validity — does the benchmark carry over to real use?
- **Scope penalty:** coding evals penalize models for changing more than asked even when changes
  are high-quality/helpful. Anthropic and Cognition both hit this for Opus 5 on FrontierCode 1.1
  (at higher effort the model refactored surrounding code and was penalized); Cognition loosened
  scope checks in v2.0 after seeing "surprisingly reasonable solutions" fail.
- **Verification tax:** a minimal-checks model passes 80% of tasks at 1× cost; a careful model
  passes 90% at 2× cost (plans/verifies more, then passes half the hard tail). An enterprise admin
  may call the cheap model "good ROI" and block the expensive one — Yan argues this is a mistake:
  "I'd pay 2x or even 3x for a model that passes 95% of the time… because the 10–20% of tasks that
  fail take a lot of human time." Open question: do we evaluate models as precise instruction
  followers (narrow scope, basic verification) or as collaborators that go the extra mile?
- **Most evals are one-shot** with 20–30-line fully-specified prompts — but real first prompts are
  short and requirements emerge over turns. Laban et al.: sending the same request piece-by-piece
  in simulated conversations dropped model scores **39% on average**, mostly from unreliability
  (model answers before it has all details, then sticks to the wrong answer). Test: break
  instructions across turns, add a simulated user, hold back details to see if the model asks.

### 4. Reliability — same result on re-runs?
LiveMCPBench: 95 tool-use tasks run 23 times with the same agent+judge → best run 77%, worst 58%.
A developer could revert a harmless harness change blaming it for a score drop that was just eval
noise. Causes: open-ended/long-horizon tasks take different trajectories each run; judges flip on
borderline cases; in that study the judge rewrites the rubric from scratch each trajectory.
Tips: run evals multiple times, report confidence intervals, don't judge on one aggregate.

### 5. Sensible effort curves
Healthy: large > mid > small model, little overlap, monotonic with effort. Unhealthy: curves
overlap and performance *drops* as effort rises → eval isn't discriminative. Tip: run simple
effort curves on your eval; if unhealthy, read transcripts (false negatives/positives? broken
tasks? penalizing extra effort? grader too stochastic?).

## Section 2 — Horizons: five open questions

Target shift: from "which model scores highest" to "**which model can we trust with our work?**"

1. **Measure model reliability (not just eval reliability).** ThinkingBox (~500 business tasks,
   20 runs each): by average pass@1, GPT-5.4 (65%) beats GPT-6 Astra (58%); but on "pass all 20"
   (pass^k, from τ-bench) the order flips — GPT-6 Astra passes 231 tasks consistently vs GPT-5.4's
   128. For delegation, which do you hand work to? pass@k = capability (can do it once), pass@1 =
   average (single try works), pass^k = pass-all-k for autonomous/background use. Rough ladder:
   at 80% pass@1 (1-in-5 fail) you still review everything; at 95% (1-in-20) you spot-check. The
   pass-all-k regime has the opposite problem — saturation/false-negatives from broken tasks make
   100% unreachable.
2. **Measure human attention/effort, not just token cost.** Token-cost-wise but
   human-attention-foolish. GDPval: expert doing the work alone ≈ $360; model token cost <$1; but
   if the expert must always review (+$86) and rework (GPT-4o total $402 — *more* than the expert
   alone), the economics invert. GPT-5-style lower rework brings the total to $307, below the
   expert. Goal: reward models that verify more / think more carefully / go the extra mile. Open:
   GDPval's per-task expert time is expensive to collect — need a scalable methodology for
   knowledge work / non-verifiable tasks.
3. **Measure human-AI collaboration, not just outcome.** Evals for multi-turn adaptation, the
   model's ability to ask helpful questions that surface blind spots, and writing quality
   (shorthand/acronyms help the model but not us). Hard to build; needs realistic simulated
   users-in-the-loop.
4. **Scalably audit and harden graders.** The field invests heavily in *harder tasks* (Humanity's
   Last Exam: ~1,000 experts, $500k prizes) but little is said about grader investment. More effort
   on graders → more robust/reliable evals. Especially critical when the grader is in the training
   loop: a grader that rewards the wrong thing teaches the model the wrong thing, and unpassable
   tasks teach reward hacking.
5. **Grade work too hard or too long for experts to check.** Some work is too hard (only a few
   thousand people can review a multi-hundred-thousand-line theorem proof); some is too long (model
   works for days — beyond a human's review capacity). One route: let the real world grade —
   Vending-Bench (simulated shop profitability), Project Vend (real shops), real-world event
   forecasting — but slow feedback loops likely rule these out for training.

## Cited artifacts / named references

METR TimeHorizon1.1 / TimeHorizon2, MirrorCode, Terminal-Bench 4 & 2, AutomationBench,
FrontierCode 1.1 (Opus 5), LiveMCPBench, ThinkingBox, τ-bench (pass^k), GDPval, Laban et al.
(multi-turn degradation), Humanity's Last Exam, Vending-Bench, Project Vend, judges: GPT-4o,
o4-mini.
