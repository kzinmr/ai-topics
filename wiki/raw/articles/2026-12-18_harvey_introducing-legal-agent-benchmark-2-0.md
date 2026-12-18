---
title: "Introducing Legal Agent Benchmark 2.0"
source: "Harvey Blog"
url: "https://www.harvey.ai/blog/introducing-legal-agent-benchmark-2-0"
scraped: "2026-12-18T06:00:05.406829+00:00"
lastmod: "2026-12-17T17:00:00.000Z"
type: "sitemap"
---

# Introducing Legal Agent Benchmark 2.0

**Source**: [https://www.harvey.ai/blog/introducing-legal-agent-benchmark-2-0](https://www.harvey.ai/blog/introducing-legal-agent-benchmark-2-0)

:Harvey:
Products
Platform
Overview
→
One platform for all legal AI work
Agents
→
AI agents designed for legal work
Vault
→
Store and analyze legal documents
Knowledge
→
Legal, regulatory, and tax research
Spaces
→
Secure, shared legal workspaces
Command Center
→
Analytics to lead AI transformation
Memory
→
AI that remembers your preferences
Review Tables
→
Connected, cited tables your team builds on
Legal Work Orchestration
→
Orchestrate legal work with agents
Apps
Contract Intelligence
→
AI contract review and negotiation
Horizon Scanning
→
Track and act on regulatory changes
Intake
→
Capture and resolve legal requests
Facts & Chronologies
New
→
Connect facts, strengthen your case
Connect
Connector Library
New
→
Connect your tools to Harvey via MCP
Ecosystem
→
Use Harvey wherever you work
Solutions
Overview
For In-House Teams
→
For Law Firms
→
For Mid-Size Firms
→
Industries
Healthcare & Life Sciences
→
Energy & Utilities
→
Technology
→
Media, Entertainment & Telecom
→
Public Sector
→
Aviation and Aerospace
→
Financial Services
→
Practice Area & Teams
Litigation
→
Transactional
→
Innovation
→
Compliance
→
Featured
A New Era of Collaboration for Legal and Professional Services
→
Law firms and professional service networks have been using Harvey to build new service models and add value collaboratively.
Customers
Security
Resources
Blog
→
Product updates, insights, and behind-the-scenes from the Harvey team
Resources Hub
→
The latest videos, webinars, guides, and reports from Harvey
Research
→
Research on the frontier of legal AI
FORUM
→
Harvey’s signature event
Press Kit
→
Official logos and brand guidelines
Support Hub
→
Product documentation and trainings
Services
→
Harvey’s experts, working alongside your team
Featured
Four Legal AI Workflows to Help Mid-Sized Firms Take on More
→
Explore four practical legal AI workflows that help mid-sized law firms expand capacity, improve matter economics, and take on more complex work.
Company
About
→
Who we are and what we're building.
Careers
→
Join our team and help Harvey shape the future of professional services.
Newsroom
→
Press releases and partnership announcements.
Featured
Harvey Raises $550M at a $15.5B Valuation to Help Legal Teams Own Their Intelligence
→
Login
Request a Demo
Products
Platform
Overview
One platform for all legal AI work
Agents
AI agents designed for legal work
Vault
Store and analyze legal documents
Knowledge
Legal, regulatory, and tax research
Spaces
Secure, shared legal workspaces
Command Center
Analytics to lead AI transformation
Memory
AI that remembers your preferences
Review Tables
Connected, cited tables your team builds on
Legal Work Orchestration
Orchestrate legal work with agents
Apps
Contract Intelligence
AI contract review and negotiation
Horizon Scanning
Track and act on regulatory changes
Intake
Capture and resolve legal requests
Facts & Chronologies
New
Connect facts, strengthen your case
Connect
Connector Library
New
Connect your tools to Harvey via MCP
Ecosystem
Use Harvey wherever you work
Solutions
Overview
For In-House Teams
For Law Firms
For Mid-Size Firms
Industries
Healthcare & Life Sciences
Energy & Utilities
Technology
Media, Entertainment & Telecom
Public Sector
Aviation and Aerospace
Financial Services
Practice Area & Teams
Litigation
Transactional
Innovation
Compliance
Featured
A New Era of Collaboration for Legal and Professional Services
Law firms and professional service networks have been using Harvey to build new service models and add value collaboratively.
Customers
Security
Resources
Blog
Product updates, insights, and behind-the-scenes from the Harvey team
Resources Hub
The latest videos, webinars, guides, and reports from Harvey
Research
Research on the frontier of legal AI
FORUM
Harvey’s signature event
Press Kit
Official logos and brand guidelines
Support Hub
Product documentation and trainings
Services
Harvey’s experts, working alongside your team
Featured
Four Legal AI Workflows to Help Mid-Sized Firms Take on More
Explore four practical legal AI workflows that help mid-sized law firms expand capacity, improve matter economics, and take on more complex work.
Company
About
Who we are and what we're building.
Careers
Join our team and help Harvey shape the future of professional services.
Newsroom
Press releases and partnership announcements.
Featured
Harvey Raises $550M at a $15.5B Valuation to Help Legal Teams Own Their Intelligence
Request a Demo
Login
US
EU
AU
Technical
Introducing Legal Agent Benchmark 2.0
Announcing LAB 2.0, the next major version of our Legal Agent Benchmark.
by
Harvey Research
•
Dec 17, 2026
Today we’re announcing Legal Agent Benchmark 2.0 (“LAB 2.0”), the next major version of our core benchmark for evaluating agent capabilities to perform long-horizon legal tasks. LAB 2.0 is an entirely new set of tasks. It also introduces several major changes to LAB 1.0 including more realistic environments, open-world tasks, and better calibrated scoring. Combined, these changes help us evaluate agent capabilities to deliver meaningful work product across a variety of legal practice areas and settings.
The largest change in LAB 2.0 is in grader design, with a focus on holistically measuring what matters to lawyers. Determining whether agents can not only complete tasks but complete them well becomes imperative as lawyers scale themselves by delegating to and reviewing work product from agent swarms. LAB 2.0 does so by comparing models head-to-head, using automated graders built to predict which task output a lawyer would prefer as well as the features that drive those preferences. Cognition’s
FrontierCode team
succinctly describes the shift from “is an agent’s work correct” to “is it good”.
To calibrate these graders, we had hundreds of lawyers review thousands of comparisons between leading models on LAB 2.0 tasks. In addition to which output they preferred, we asked them whether the output was good enough to be
usable
and whether it was
complete
enough to send as their own work product. While many models produce usable work, leading models produce complete work less than 25% of the time.
Notably, even in cases where lawyers found both work products satisfactory, they often had a strong preference towards one that was more deeply reasoned, displayed superior judgment, or simply was presented more clearly. Even where models are good enough, there remains substantial room between good and great.
In the rest of this post we discuss what we learned from LAB 1.0, how those learnings informed LAB 2.0, initial results, and what’s next.
Building LAB 2.0
LAB 2.0’s core benchmark is 100 tasks: 40 litigation, 40 transactional, 10 in-house, and 10 regulatory. Each task area is diverse across relevant practice areas and industries from our standard LAB taxonomy extended to additional specialty and emerging practice areas.
Figure 1. Practice areas and specialties covered by LAB 2.0 tasks. New practice areas or industries from LAB 1.0 are marked with an *
These tasks are set in larger, more realistic, and more diverse environments. LAB 2.0’s synthetic file systems are around 4x larger than those of the LAB 1.0 held-out tasks and around 7x larger than public LAB 1.0 tasks. In addition, agents in LAB 2.0 have access to snapshotted web search via Parallel
Lookback
, as many tasks require researching case law or statutes to supplement the matter file.
Figure 2. Distribution of tasks by number of documents across LAB 1.0 public, LAB 1.0 private, and LAB 2.0.
Environment Quality
A major focus of LAB 2.0 was not just scaling environments but improving their quality through novel approaches to generating and reviewing synthetic data. LAB 1.0’s public tasks had a long tail of defects from material factual conflicts to rubric criteria whose factual predicates were not in the source documents. For LAB 2.0, we built agents to identify and remediate these defects and others identified by expert review. These agents built on the classes of defects found in 1.0, creating a flywheel between expert findings and scaled review.
Figure 3. Defects per 10,000 words in LAB 1.0 public, LAB 1.0 private, LAB 2.0, and median of sampled, publicly-available benchmark tasks from human-constructed knowledge work benchmarks released in 2026.
Combined with expert review, these agents allow us to dramatically reduce defects from LAB 1.0 to below the rate we find in comparable, human-constructed benchmarks even while scaling environment size. We plan to publish a full post-mortem on 1.0's defects separately, and we're grateful to everyone whose feedback helped us find them.
Reward
LAB 1.0 used rubrics as the legal analogue of the unit tests that grade coding benchmarks. Rubrics are good at checking whether a response reached the right conclusions, but often do not capture everything that matters to legal work. LLM-judge inconsistencies and the difficulty in reducing complex judgments to rubric criteria also created noise that made close rankings unstable and scoring systems like all-pass artificially difficult.
Rubrics also make it hard to reward qualities like clear writing or sound judgment that have multiple right answers or that may be difficult to predict in rich, open-ended environments. The pre-written nature of rubrics also makes it difficult to anticipate unexpected defects such as
hallucinations
and to weight the value of different features correctly in all cases.
Empirically, rubric scores on LAB 1.0 only partly predicted human preference, for both
base
and
post-trained
models. While rubrics remain highly informative, we wanted to rethink grading in building LAB 2.0.
For LAB 2.0, we had over 100 lawyers review outputs from a dozen models across all 100 LAB 2.0 tasks. They ranked the outputs they saw on each task and marked which were:
Usable:
Sufficiently complete, correct, and well-written to be a helpful start to the task; or
Complete:
Sufficiently high-quality that a lawyer would use the work product as is or with minimal corrections.
Lawyers distinguished between drafts on reasoning, judgment, coverage, accuracy, and clarity. Even when they rated two responses as equally usable (or unusable), lawyers still held strong preferences for which output they thought was better.
Figure 4. Rates at which humans voted various models’ work products usable and complete on LAB 2.0 tasks. GPT-6.3 Astra is estimated by performance against models and partial human review.
We then built a generative reward model (
GRM
) that closely emulated expert preference between two models. We used our expert votes as held-out data to determine whether GRMs agreed with lawyers on individual comparisons, and whether they reproduced lawyers' overall ranking of models. They do both: they agree with individual lawyers more often than lawyers agree with each other, and they reproduce the pooled lawyer ranking closely, swapping order only between models that lawyers themselves couldn't reliably separate.
Figure 5. Agreement between different pools of raters and between LLM and human judges on LAB 2.0. Kendall’s τ is 1.00 for all groups if models that are not separable to 90% confidence are treated as interchangeably ordered.
Personalization
Lawyers agreed in more than two-thirds of comparisons. But this agreement was increased by comparisons between models with clear differences in output quality. Lawyers routinely (though not always) agreed that Astra did better work than Luna or that Opus outperformed Haiku. Most of their disagreement centered on which frontier model produced the best work, where lawyers agreed only 38% of the time on the best model for a task.
These disagreements largely reflect meaningful differences in what lawyers value in an agent’s work product. Raters routinely identified the same strengths and weaknesses between model responses, but weighed those pros and cons differently in selecting their overall preference. Some lawyers valued comprehensive analysis that allowed them to work from the broadest perspective as they dug into a matter. Others valued concise, clear analysis that they could more readily turn into a final draft. While they shared common values around accuracy, judgment and writing quality, they disagreed on how these values traded off in specific cases.
To better model these personal preferences, we designed our GRMs to not only emit an overall preference, but to submit preferences on a series of key attributes which we saw lawyers consistently value in their qualitative feedback:
Reasoning:
quality of analysis and judgment.
Accuracy:
lack of hallucinations or misrepresentations.
Completeness:
coverage of material information required in the deliverable.
Instruction Following:
fit for purpose of deliverable and lack of superfluous, repetitive or irrelevant information.
Tone:
writing quality and suitability for purpose.
Style:
formatting and presentation of the deliverable.
Results
We then scaled grading across open and closed source models. We primarily report results of each model at its maximum reasoning level on overall GRM preference.
Figure 6. Pareto Frontier on LAB 2.0
We find that model performance on LAB 2.0 generally tracks overall model intelligence as reported by aggregate indexes like Artificial Analysis’
Intelligence Index
. Departures from this index are typically on factors not measured by other evaluations such as models that are unusually strong or weak on tone, style, or accuracy. To better understand these features, we also rank models by sub-axis, considering a game won if our LLM-judge preferred the model on that axis even if it preferred another model overall.
Figure 7. Best model by axis and range of model distribution per axis.
Ranked this way, the best overall model wins on core elements of legal work: quality of judgment, strength of writing, and format of its deliverables. But other models show unique strengths in avoiding misstatements, surfacing all relevant information, and not straying beyond the scope of the task or including redundant information.
The variance in axis-level performance is also reflected in task performance as different work emphasizes different qualities. While Fable 5.2 is the best model overall, it is the consensus best model in 43% of tasks with other top models taking the number one spot on tasks that are uniquely suited to their strengths. The frontier is also far below the ceiling of absolute quality, with human reviewers concluding that top models produced complete work product for less than 25% of tasks. We plan to track the frontier along both fronts as models continue to improve.
What’s Next
We're releasing a set of example LAB 2.0 environments on Hugging Face. We aren't releasing the grader, to avoid contaminating LAB 2.0's scoring. Instead, each released environment comes with a conventional rubric. Rubrics aren't how we score LAB 2.0, but we built these to correlate closely with GRM scores on completeness and to correlate reasonably well with overall preference and objective aspects of reasoning. We hope they're a useful proxy for anyone running models on these tasks and we expect to publish more research on better-aligned rubrics.
Rank Agreement With
Sample Tasks (Spearman / Kendall)
LAB 2.0 Rubrics Overall (Spearman / Kendall)
GRM: Overall Preference
0.91 / 0.78
0.83 / 0.64
GRM: Most Complete
0.95 / 0.81
0.96 / 0.86
GRM: Strongest Reasoning
0.90 / 0.78
0.82 / 0.64
LAB is also becoming a continuous benchmark, taking inspiration from Terminal-Bench 4. With 1.0 we were reluctant to change tasks or grading, worried that scores would drift and people would read a change in our methods as a change in the models. Given how quickly models are improving, we now think correctness matters substantially more than continuity. LAB 2.0 launches as 2.0.0 with numbers incrementing on new benchmark tasks, material changes, and minor updates respectively.
Over time, we plan to move the remaining publicly available LAB tasks to a clear and consistent versioning scheme, and to provide clearer delineation between public research tasks, private benchmark tasks, and additional variations as we continue to map the diversity and complexity of legal work.
Acknowledgements
LAB 2.0 would not have been possible without the community’s incredible feedback on 1.0, as well as many teams who helped us figure out how to build a better 2.0. We are incredibly grateful for the support from Anthropic, Artificial Analysis, Baseten, grubel, Mercor, NVIDIA, the OpenAI for Law team, Reflection AI, Snorkel AI’s Charles Dickens and Ramya Ramakrishnan, Surge AI, Trajectory’s Dian Ang and Arjun Karanam, and Vals.
And in particular the teams at Mercor, Snorkel, and Surge who helped us source lawyers from across various practice areas to scale review and preference ranking across tasks.
Next Up
How We Built Excel Understanding for Harvey's Agents
Fine-Tuning Retrieval Models for Legal Research
Pushing the US Open-Weight Frontier
Unlock Professional Class AI for Your Organization
Request a Demo
Copyright © 2026 Harvey AI Corporation. All rights reserved.
Products
Overview
→
Agents
→
Vault
→
Review Tables
→
Knowledge
→
Spaces
→
Command Center
→
Contract Intelligence
→
Horizon Scanning
→
Ecosystem
→
Intake
→
Partnerships
→
Memory
→
Legal Work Orchestration
→
Facts & Chronologies
→
Solutions
Innovation
→
Transactional
→
Litigation
→
In-House
→
Law Firms
→
Mid-Sized Firms
→
Healthcare & Life Sciences
→
Energy & Utilities
→
Technology
→
Media, Entertainment & Telecom
→
Aviation and Aerospace
→
Financial Services
→
Compliance
→
Company
Customers
→
Security
→
About
→
Careers
→
Newsroom
→
Law Schools
→
Resources
Blog
→
Resources Hub
→
FORUM
→
Harvey Academy
→
Help Center
→
Legal
→
Privacy Policy
→
Press Kit
→
Your Privacy Choices
→
Follow
X
→
LinkedIn
→
YouTube
→
Instagram
→
Copyright © 2026 Harvey AI Corporation. All rights reserved.
