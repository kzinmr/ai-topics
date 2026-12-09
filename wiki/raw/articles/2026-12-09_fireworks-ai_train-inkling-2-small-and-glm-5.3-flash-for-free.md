---
title: "Train Inkling 2 Small and GLM-5.3-Flash for free: Personalize your LLM at scale"
source: "Fireworks AI Blog"
url: "https://fireworks.ai/blog/train-inkling-2-small-and-glm-5.3-flash-for-free"
scraped: "2026-12-09T06:00:12.596806+00:00"
lastmod: "2026-12-08T15:51:45.000Z"
type: "sitemap"
---

# Train Inkling 2 Small and GLM-5.3-Flash for free: Personalize your LLM at scale

**Source**: [https://fireworks.ai/blog/train-inkling-2-small-and-glm-5.3-flash-for-free](https://fireworks.ai/blog/train-inkling-2-small-and-glm-5.3-flash-for-free)

Odds are you’re no stranger to skill files. Off-the-shelf models are strong but not necessarily aligned to the behaviors you care about. That’s where skills come in. Your agent can read the same skill file a thousand times but it will still need it on the next request. If those instructions rarely change, it’s worth asking yourself: what would it take to make that behavior part of the model?
We put that question to the test with two skills: Caveman for concise developer answers and PEP 8 for Python coding style. For each skill, we:
Generated training data via rejection sampling:
GLM-5.3-Flash answered questions with the skill in its prompt. We kept only responses that passed the skill’s checks.
Ran supervised fine-tuning (SFT):
We trained on those answers without the skill file, putting the behavior into the weights.
Tested on new requests:
We evaluated the trained model without the skill file on unseen examples.
After SFT, we tested the trained models without the skill files and observed similar scores on new requests, all while using fewer tokens. We estimated that
serving the trained adapters would cost up to 51% less
than running the base model with the skills in its prompt.
Each training run (including data generation and rejection sampling) took at most 40 minutes and cost less than $2.
Through January 7, you can try it for free on Inkling 2 Small or GLM-5.3-Flash.
If you already use a skill to guide how your agent behaves, you have a starting point for training your own model. Use our
cookbook
and
Fireworks training skills
with your coding agent to try the experiment with a skill of your own. Free training requires the latest
Training SDK, version 1.2.44
.
Start training for free →
Up to 51% lower serving costs
The trained models scored about as well without the skill files as the base model did with them in our original evaluation. Leaving those instructions out also reduced estimated serving costs by
51% for Caveman and 42% for PEP 8
, even compared with keeping the skill instructions cached.
Compared with the base model plus skills, removing the skill files from the trained model reduced the average tokens consumed for each request. Across the evaluation, the model used an average of 1,086 fewer input tokens per Caveman request and 665 fewer per PEP 8 request. These were short questions, so the instructions accounted for most of the input.
We estimated serving costs using our new
Specialized Model Inference
(SMI), which lets you run your trained LoRA adapter without managing a dedicated GPU deployment. You pay per token at the base model’s serverless prices, with no added charge for loading an adapter and no idle charges. You can use a model trained to your preferences without needing a large, steady workload to justify hosting it.
Estimates use saved input and answer tokens, not billing records, and exclude training costs and unrecorded reasoning tokens. Actual savings depend on caching and total token usage.
How much of the behavior carried over?
Lower serving costs only help if the model still follows the skill. We tested each model on 16 questions it hadn’t trained on, sampling four answers per question for consistency. An answer had to meet all the skill’s requirements to pass.
Here’s one held-out Caveman question. The trained model answered in 42 words and passed all four checks without the skill file. The base model exceeded the 60-word limit even with the instructions.
The trained models came close to the original prompted scores without receiving either skill file. These are small evaluations, and scores varied between runs, so treat this as a promising result to test against your own skill files.
From skill files to model weights
To get those results, we needed training examples that demonstrated the behavior we wanted. We generated synthetic data by prompting GLM-5.3-Flash with each skill, then used rejection sampling to keep responses that passed our checks. Much of the work came down to reward design: what constitutes successful execution of a skill?
For Caveman, rewarding brevity alone could encourage the model to omit important information or safety warnings. For PEP 8, style compliance meant little if the code didn’t work. We evaluated Caveman responses using a combination of LLM-as-a-judge and programmatic checks, while PEP 8 relied on compilation checks, unit tests, and style judging.
These evaluations served as binary reward signals for data selection. By retaining only responses that passed, we aimed to teach the model new skills without degrading its underlying capabilities.
That left us with only 57 training examples for Caveman and 76 for PEP 8, generated from 24 training questions per skill.
When creating the training data, we removed the skill file from the training prompts, leaving only the original questions paired with the verified answers. This became our SFT dataset.
We trained a separate LoRA adapter for each skill, giving us the two trained models to evaluate.
Try it with a skill you already use
Pick a skill you’d like your model to follow without being asked. Use the
cookbook
and
Fireworks training skills
with your coding agent to run the experiment.
Inkling 2 Small and GLM-5.3-Flash are free to train through January 7.
Start with our GLM-5.3-Flash recipe for Caveman or PEP 8, then try a skill of your own. You’ve already written the instructions. Now you can test whether a model can truly learn them.
Start training for free →
Training
