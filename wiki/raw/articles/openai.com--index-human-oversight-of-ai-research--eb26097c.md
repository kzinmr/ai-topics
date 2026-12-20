---
title: "Staying in the loop: Measuring human oversight of agent-mediated AI research"
url: "https://openai.com/index/human-oversight-of-ai-research"
fetched_at: 2026-12-20T10:02:51.700268+00:00
source: "OpenAI News"
tags: [blog, raw]
---

# Staying in the loop: Measuring human oversight of agent-mediated AI research

Source: https://openai.com/index/human-oversight-of-ai-research

We believe that
people must remain in control of the future
⁠
—including the future of AI development. If we continue to scale model capabilities without augmenting our capacity for understanding, we risk
offloading
⁠
(opens in a new window)
the key decisions shaping AI to AI itself. Making evidence-based decisions, especially regarding safety and alignment, is important for reducing
l
oss of control risks
⁠
.
We recently published reports on the
rapid
⁠
adoption
⁠
of AI agents to conduct research at OpenAI, and a piece on the importance of
preserving human understanding
⁠
. Today, we build on that work by sharing investigations on the most impactful decisions agents make during the research process, how human researchers oversee them, and how well researchers understand the systems they use.
Key takeaways
At OpenAI, agents are not just carrying out experiments for researchers. They increasingly make design decisions that affect what research is testing and how the results should be interpreted.
Excluding bulk workflows, the number of research design decisions Codex made increased 16× from April to November, compared with an 8× increase in traffic.
As researchers leverage agents to carry out their work, they can struggle to understand the decisions their agents make and the details of the systems they rely on.
We asked OpenAI researchers to answer multiple-choice questions on what their agents did in a recent Codex session. For decisions personally rated most important to get right, researchers correctly selected what their agent had done 51 percent of the time (a random baseline would yield 33 percent correct).
When quizzed on how internal research systems work, researchers who joined recently could answer fewer questions than those with longer tenure. We are interested in seeing how this evolves in the future.
Agents can enable better oversight. Employees in charge of making consequential decisions expressed that agents allowed them to gather relevant information while retaining accountability over the final decision.
At OpenAI, agents are used
extensively
⁠
to write code, run experiments, and conduct data analysis. In doing so, agents make many
implementation
decisions
to complete the researcher’s task. Along the way, agents may also make decisions that alter what an experiment is testing and, as a result, how the results should be interpreted. Understanding the
research design
decisions agents make is especially important for researchers to draw sound conclusions from their experiments.
To measure the frequency of agent-driven design decisions, we apply a prompted classifier over 150,000 internal context windows
1
spanning April 1 through November 30
2
. Due to the increased adoption of agents, Codex made 16× more design decisions in November than in April. Among research staff, 20 percent of all conversations contained at least one agent-driven design decision.
We are especially interested in understanding how consequential these decisions are. To do so, we categorized each design decision into one of five levels.
Individual judgment (L1): a single degree of research freedom. For example, setting a hyperparameter for an experiment.
Methodological judgment (L2): a small number of degrees of research freedom. For example, altering a loss function when requested based on results or applying one or more criteria across a population of samples.
Experimental design (L3): deciding what experiment to run to answer a specified research question. For example, sequencing ablations to identify the cause of an emergent behavior.
Research question (L4): determining the set of hypotheses to investigate to solve a broader problem. For example, methods to improve one aspect of model behavior.
Research direction (L5): determining what problems are worth solving. For example, where to pursue fundamental improvements in core training methodology.
We see large increases in individual, methodological, and experimental design decisions, but have yet to see many examples of the highest-level judgments. Most of the decisions agents make are unlikely to change the core findings of a study. This includes the agent deciding how to calculate confidence intervals or visualize results. Other decisions were more significant and could be costly to undo. In one instance, an agent decided to drop all multimodal data from a pretraining dataset; in another, it changed the shape of the reward in an RL run. In neither instance did the agent tell the user it had done this.
We also measured what happens after an agent makes a consequential decision. For each L2+ design decision in October and November we measured:
If the researcher later objected to what the agent had done (and if so, after how long).
If the agent told the user what it had done in its final answer.
Researchers later objected to about 6 percent of all decisions their agent made. However, a low objection rate does not tell us that the agent is making good decisions: it could be that the researcher is simply
unaware
of what their agent did. Codex disclosed just under half of the decisions it made in its final answer. The median time from an agent making a decision to the researcher later objecting was 1.5 hours; 35 percent of objections came more than six hours after the fact.
In addition to quantifying how often agents are
making
research design decisions at OpenAI, we measure whether researchers
understand
the decisions made in their own Codex sessions.
We asked OpenAI researchers to answer multiple-choice questions on the decisions their agents made in a recent Codex session
3
. Each question referenced a design decision and asked, “Which of the following did your Codex do?” The respondent could select one of three possibilities, or say if they’re unsure or do not understand the question. We also asked the researcher to assess, in their view, how important the decision is on a scale of one to seven
4
. 94 OpenAI researchers answered a total of 540 comprehension questions.
Overall, researchers self-reported being unsure what their agent had done 43 percent of the time. Among comprehension questions they attempted (excluding “not sure,” “don’t understand,” and skipped responses; 266 total), they answered 45 percent correctly.
For the decisions researchers gave the highest possible importance rating (7 on a scale of 1 to 7), they were much less likely to report being unsure (9 percent). Yet their accuracy did not meaningfully improve, with 51 percent of attempted questions answered correctly. Researchers may have struggled because Codex only disclosed 60 percent of these decisions.
At the end of the survey, we also asked respondents to self-assess, “In general, how good of a handle do you feel you have on what your Codex is doing? Very poor, poor, moderate, good, or very good.” The most common response was moderate (39 percent) or good (35 percent), with no one selecting very poor. However, we found no statistically significant difference between any of the groups in terms of performance on the comprehension questions (p = 0.59), with scores ranging from 41 percent to 49 percent. This highlights potential limitations of self-reported measures of oversight and understanding.
While our study suggests researchers struggle to answer comprehension questions about decisions their agents made, this only gives a limited window into one part of the research process. Many experiments are low stakes and results that are particularly important receive additional scrutiny before influencing some major decision. Additionally, our survey asked researchers about their agents' work after the fact, which may not be representative of what they knew at the time of the session. Still, we consider these important measures of oversight and a useful starting point to build from.
We also asked employees multiple-choice questions about core pieces of research infrastructure. The quiz asked about how GPUs are scheduled within an allocation, how components of our RL infrastructure interact, cross-cluster sampling, and more; researchers answered the questions relevant to their week-to-week work. We also provided an “I don’t know” option to disincentivize guessing.
201 researchers participated, with at least 30 respondents per tenure cohort. As expected, longer-tenured researchers selected “I don’t know” less than recent joiners. Among questions researchers chose to attempt, accuracy increased monotonically with tenure, from 46.7 percent to 66.8 percent.
While agents may allow new hires to be productive without developing the same understanding of the underlying systems previously needed, we’d expect familiarity with these systems to increase with tenure regardless of agent use. These results provide a baseline for tracking how well researchers understand the systems they rely on. We’d like to repeat this survey to see how researcher understanding evolves in the future as agent adoption increases.
Beyond researchers understanding their own experiments, there are many layers of review when deciding how to train or deploy a frontier AI model. To understand how agents are shaping this broader review, we interviewed ten employees who make consequential decisions in this process. Their responsibilities spanned assessing whether a model is safe for deployment, determining whether to integrate a change to how models are trained, and judging whether a
safety case
⁠
is acceptable.
We found that decision makers rely on agents for information gathering and verification. Interviewees said this delegation speeds up and, in many cases, improves the process of consolidating context to make an informed decision. Tasks like identifying relevant samples to read, plotting results, and pulling historical data can be done much faster. In cases where the model made an incorrect assumption without a human realizing at the time, joint human and AI oversight can help catch these errors. However, these workflows rely on agents to present information faithfully, and interviewees may not notice omissions or misrepresentations. Further work is needed to measure how often such errors go undetected and how that risk changes as agents take on more work autonomously.
Interviewees described strong incentives to scrutinize consequential decisions. Misinterpreting the evidence could derail an expensive training run or lead us to deploy a model that falls short of our safety standards. Even when agents could perform much of the analysis, interviewees felt that independent human judgment remained worth the cost.
When asked about how human oversight may evolve with more capable models, some interviewees expected capability jumps in areas like writing to make oversight easier, while others voiced openness to models surpassing human judgment in the future. These interviews are by no means fully comprehensive, but we share them to provide a point-in-time picture of how rapid adoption of AI agents has changed consequential decision-making processes within OpenAI.
Maintaining oversight of AI development has always been challenging. It is a complex, industrial-scale process with many moving parts. The rise of AI agents, which accelerate development and autonomously complete research tasks, can compound this challenge. Our findings suggest that researchers can struggle to keep track of their agents' decisions, even when they consider them important. More research is needed to establish how effective current oversight practices are and how far they can scale as models become more capable.
At the same time, agents can help people oversee increasingly complex research by gathering evidence, surfacing mistakes, and making results easier to understand. Existing checks to ensure experimental validity and maintain individual accountability can improve the strength of oversight.
We believe in making human understanding central to the development of this transformative technology. This work is an early step toward measuring how well researchers understand and oversee AI-assisted research in practice. We will continue to invest in methods to bolster oversight, and ways to measure when human oversight may become a
constraint on further development
⁠
.
