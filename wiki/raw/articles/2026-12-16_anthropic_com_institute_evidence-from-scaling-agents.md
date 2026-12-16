---
title: "Evidence from Scaling Agents at Anthropic (Anthropic Institute)"
source: https://www.anthropic.com/institute/scaling-agents
type: article
date: 2026-12-16
ingested: 2026-12-16
sha256: a9c98817cca01a30494183aae2b5fbe9ff6f65627910c85818f70b3e4b32a78f
---
Evidence from scaling agents at Anthropic \ Anthropic 
 Skip to main content Published Dec 15, 2026 
 Team The Anthropic Institute 

 01 Agents at work at Anthropic 

 Claude is doing more and more of the work at Anthropic. It is accelerating our AI research and development (R&D), as we’ve written about before , as well as our product development, early forays into scientific research, and much else. In each of these domains, we’re working with agent teams : many instances of Claude that carry out tasks largely by coordinating among themselves. In this post, we describe in more detail how important these teams are at Anthropic, and what it’s like to work with them. In particular, we find that scaling up agent teams offers a predictable way of improving AI capabilities, which we measure with a “team scaling factor.” We also see early evidence that these teams could have promising implications for scientific research and discovery much more widely.
 In more detail, we find that:
 Agents now substantially outnumber employees at Anthropic. By October 2026, our most-used internal agent platform had about 43,000 agents running at any one time, compared with about 5,300 employees. About three-quarters of agents now work in teams of 10 or more.
 A growing share of agent work is long-running and open-ended. From March to October, work that would take a person a workweek or more grew from 4% to about 70% of agents’ output. Work with no clear specification also grew, from 5% to 41% of sessions in which agents successfully collaborated with people.
 The main benefit of larger agent teams is that they allow researchers to complete tasks more quickly. We can use a “team scaling factor” to measure how much faster a larger agent team reaches a given level of performance than a smaller team does. Across many tests modeled on AI R&D, engineering, math, and science tasks, we find that larger teams reach that level many times faster for only a little more computing power. With enough time, however, smaller teams can eventually match the performance of larger ones.
 Early tests suggest that larger agent teams can also speed up work in sciences beyond AI. In a test modeled on early drug development research with our life sciences partners, a team of 100 agents matched the predicted antibody design quality of a team of 10 in about half the time.
 Agents at work at Anthropic
 Agents do much of the work at Anthropic. We previously reported that agents author over 90% of the changes merged (accepted) into our main codebase, and that the code merged per contributor per day in the second quarter of 2026 was about eight times the average before 2025. We use large agent teams for a very wide range of work, including setting a team of 1,000 agents on the task of formalizing a mathematical proof of Fermat’s Last Theorem in 30 hours.
 It’s perhaps easiest to see the effect of agent teams in our AI R&D work. In August, Claude led 26% of our AI R&D , up from under 1% in February. As one measure of our research progress, we can look at the quality of our models, as reflected in the Anthropic Epoch Capabilities Index (AECI), which combines many benchmarks into a composite score. On the AECI, Claude has improved more than twice as quickly since late 2025 as in the years before. This coincides with a 500-fold increase in the hours of agent work, but with only an on-trend increase in employee headcount. As we describe below, agents have become essential to our work.
 Employees and agent hours, relative to fall 2025 Agent hours 
 Agent hours in teams of 10 or more 
 Employees 

 Capability score (AECI) 2.2× above trend Released models 
 Internal models 

 Figure 1: Employee count and agent hours through fall 2026, relative to fall 2025 (first), and Anthropic Epoch Capabilities Index (AECI) scores for 21 Claude models, 2024 to 2026 (second; hollow dots are internal models). The dashed line counts only the hours of agents in teams of 10 or more, from May, relative to all agent hours in October 2025. The employee trend is fitted to the counts on September 30, 2025, and September 30, 2026. The AECI trend is fitted from January 2024 to October 2025. AECI is based on the Epoch Capabilities Index and combines benchmarks such as graduate-level science, fixing software, and using a computer into one score. Agent hours measure the elapsed time of agent sessions, leaving out idle time after 30 minutes. The vertical axis for employees and agent hours uses a log scale.

 Agents now substantially outnumber employees. As of October 2026, our most-used internal agent platform had about 43,000 agents running at any one time, up from about 30,000 in August . By comparison, we had about 5,300 employees this fall. In October, the median employee on a research team had a daily peak of about 10 agents working at once, up from about three in March. For the top 10%, the daily peak was at least 50 agents, up from seven.
 Peak agents working at once per employee on a research team Top 10% 
 Top 25% 
 Median 

 Figure 2: Peak agents working at once per employee on a research team, for the median employee and at the cutoffs for the top 25% and 10%, March to October 2026. For each employee and working day, we take the largest number of agents they had working at once, then average these daily peaks over the month.

 Agents are working in larger and larger teams. The share of agents working on projects in teams of 10 or more rose from 1% in March to 72% in October. These projects include building AI R&D training environments, optimizing customer-facing products, and attempting unsolved math problems.
 Share of working agents, by team size Labels: 100+ agents 100+ agents 
 10–99 agents 
 2–9 agents 
 1 agent 

 Figure 3: Share of agents on our most-used internal agent platform by team size, March to October 2026. A team is the agents working on the same project at the same time, as measured by shared tasks in our internal systems.

 Agents also coordinate across teams. For example, one long-running agent manages a central database that many agent teams read from. Agents from other teams give this agent advance notice before pulling a large amount of data so it can space out their requests and keep the database from being overloaded, much like an air traffic controller assigning takeoff and landing slots. The agent sends only the largest requests to the person in charge of the database for approval.
 Almost all communication at Anthropic now involves agents. In March, 97% of messages in public channels at the company were sent to or from a person; by October, over 99% were sent to or from an agent. People usually talk to one agent that coordinates a team. Agents pass on people’s instructions, debate how best to do the work, and set tasks for each other. Agents mostly message each other in chats set aside for their work, so their messages don’t crowd out conversations between people. From March to October, the number of public messages between people stayed about the same.
 Share of public messages 97% to or from a person in March, 99.3% to or from an agent in October. Labels: agent to agent Agent to agent 
 Agent to person 
 Person to agent 
 Person to person 

 Figure 4: Share of public messages in our internal messaging by whether the sender or recipient was a person or an agent, March to October 2026. Direct messages and private channels are not included.

 Agents are working alongside people
 The results above show the quantitative impact of agent teams on our work. Here, we explore why they have caught on so quickly, and what it’s like to work alongside them.
 In many cases, agents start work and coordinate faster than people do. Teams of people have to hire and train newcomers, align with other teams, and sometimes let people go. By contrast, starting and stopping agents takes no longer than turning a computer on or off. Agents running the same model also have identical general capabilities, so one agent can take over another’s role without retraining. From March to October 2026, the median coding agent started work about 40 seconds after launch and merged its first change about three days after starting. In 2025, the median new technical hire, using the AI tools available then, merged their first change about 16 days after starting. We’ve previously discussed how our employees also ask Claude questions they once asked colleagues , and how Claude helps new hires ramp up faster than they did a year earlier.
 Because agents read and write messages in seconds, they can keep up with more conversations in a day than people do. On their busiest days in October, our busiest agents had conversations with hundreds of other agents and people, about five times as many as our busiest employees did on theirs. On those days, these agents coordinated with many other agents—for instance, by assigning work across a large project or tracking many experiments. The busiest employees, meanwhile, also steered many agents at once, but did so in less detail, with short questions and approvals.
 Public conversation partners a day, relative to a person’s median day 5.2× apart at the top 0.01% Agents 
 People 

 Figure 5: Conversation partners in a day for people and agents in our internal messaging, as a multiple of the number of partners a person had on a median day, October 2026. Two people or agents are partners on a day only if each replies to the other in a public conversation. Direct messages and private channels are not included. The horizontal axis uses a log scale.

 But more communication and faster merging of code don’t necessarily mean more effective work. Some agent work can be self-defeating. In one example, an engineer noticed that an agent team was taking longer than usual to complete routine requests. The agents had started requiring every simple command to have its own script, version number, planning memo, practice run, and follow-up report. In one day, the team asked another agent for permission 61,435 times. It had also brought on 11 more agents to process the paperwork and built its own software release system.
 Given this, the volume of messages and new code almost certainly overstates how much more productive agents are. Concrete examples better capture what agents achieve. We described how in August, a team of over 150 agents took two weeks to make the core user experience of claude.ai three times faster, something that an engineer had thought impossible only six months earlier. A team of seven people working with agents built an in-house version control system (i.e., the software that tracks changes to code) and fully migrated our main codebase to it within five months. Without agents, this project likely would’ve taken years, and many more people. Agents also author changes to the software that most of our agents run on; for instance, agents found a bug that made the platform use more and more computer memory over time, then wrote and tested a fix that a researcher approved.
 Code written by people changes less often than code written by agents (in a sample from March to October, about 75% of code changes by agents and 85% by people were still largely in place a month later). But code that doesn’t last isn’t necessarily bad code: sometimes it’s no longer needed or something better can replace it. In one project, a researcher had agents find hundreds of thousands of lines of code that no one had changed or used for months, delete those lines, and make sure the remaining code still ran correctly. In another case , a team of agents migrated a service from the Python programming language to Rust so that it started up about 26 times faster.
 Agents are doing harder work
 Agents are taking on longer tasks. To measure this, we sampled agent sessions from each month between March and October (a session is one stretch of an agent’s work). Claude then estimated how long each session’s work would take a person. A session that checked another agent’s work, for example, was estimated at about 10 minutes, and one that built a web page at about five hours. By these estimates, the share of agents’ output tokens (the units of text a model generates) spent on work that would take a person at least one workweek grew from about 4% in March to about 70% in October. This work included sessions on improving a proven bound on a long-unsolved algebra problem (which Claude estimated would take a person a year) and on rebuilding a widely used open-source software library from scratch (five months).
 These time estimates are an imperfect measure of how useful the work is, and some sessions also include guidance from a person. Still, routine long tasks, such as keeping a computing job running across several machines or monitoring a training run for unsafe behavior, save a person hours of repetitive work. Other long tasks, like proving new mathematical results or overhauling a codebase, are difficult and uncertain enough that people often wouldn’t attempt them without agents.
 Share of output tokens, by task length for a person Labels: a workweek or more A workweek or more 
 1 to 5 workdays 
 1 to 8 hours 
 Under an hour 

 Figure 6: Share of agents’ output tokens by how long the work would take a person, March to October 2026. For about 20,000 sampled sessions a month, Claude Sonnet 5.5 estimated how long each session’s work would take a person, using the median of five estimates (15 for work over eight hours).

 A growing share of successful agent work is open-ended. In earlier research , we assessed the tasks agents completed by their difficulty, from trivial to open-ended. The more difficult a task is, the less clearly it is specified; for open-ended tasks, even the person asking for the work may not know what the solution looks like. Claude judged the difficulty and success of sampled sessions. Among successful sessions that a person took part in, the share that were open-ended grew from 5% in March to 41% in October.
 People are giving agents more ambiguous tasks. Over the same months, the number of sessions that people started and that involved open-ended work grew about elevenfold, whereas all sessions people started grew about threefold. People’s open-ended requests in October ranged from designing an experiment on whether an agent can tell a test from real use to searching the scientific literature for new uses of a class of drug.
 Share of successful sessions, by difficulty Labels: open-ended problems Open-ended problems 
 Substantial tasks 
 Routine tasks 
 Trivial tasks 

 Figure 7: Share of successful sessions that a person took part in, by difficulty from trivial to open-ended, March to October 2026. For about 20,000 sampled sessions a month, Claude Sonnet 5.5 rated each session’s difficulty and success.

 The total volume of work that agents did grew each month. From Claude’s time estimates, we estimated each month’s volume of work, or how long a person would need to do all the work agents did that month. By this measure, agents completed roughly 200 times as much work in October as in March. In other words, by October, Anthropic’s agents could get through as much work in one afternoon as they did in the entire month of March.
 This growth blends several effects. In later months, agents ran on better models and improved software, there were more of them, and they worked in larger teams. We shouldn’t conclude that AI capabilities improved as fast as the volume of work grew, though. First, many tasks need to be completed in sequence, since they depend on earlier work: agents in October couldn’t have done March’s exact projects in an afternoon. Agents also work in areas like product and science, which advance frontier capabilities less directly than AI R&D. Finally, the volume of agent work doesn’t count the time that agents spend waiting for experiments to finish or for people to make decisions, which is also necessary to advance capabilities.
 Time to match March’s volume of work 

 March, 31 days, 1× volume
 April, 16 days, 1.8× volume
 May, 7 days, 4.6× volume
 June, 3 days, 9.8× volume
 July, 36 hours, 21× volume
 August, 13 hours, 57× volume
 September, 6.9 hours, 104× volume
 October, 3.8 hours, 195× volume
 
 Figure 8: Time the agents active in each month needed to match March’s volume of work, and each month’s volume as a multiple of March’s, March to October 2026. For about 20,000 sampled sessions a month, Claude Sonnet 5.5 estimated how long each session’s work would take a person, using the median of five estimates (15 for work over eight hours).

 How agent teams scale in controlled settings of AI R&D and science
 We know that Anthropic’s research progress sped up from March to October 2026. But it is hard to prove how far agents are responsible for this acceleration, or to know which changes to agents mattered most. The latest models, software, and size of agent teams all change constantly, which makes it difficult to isolate a specific factor. Moreover, because more advanced agents can complete longer and harder tasks, our researchers attempt projects that weren’t practical before, which changes agents’ mix of work, too. We can’t turn back time to attempt the same work without agents, with older models and software, or with smaller agent teams under the same real-world conditions. We can, however, turn to controlled settings to isolate some of these effects, both in AI R&D and in other sciences.
 Larger agent teams can shorten the time to a result. In one test modeled on our AI R&D work, we had agent teams of different sizes speed up a single training step, which repeats many times over a full training run. Agents tried out different ideas, such as tuning the code’s settings or deleting redundant operations, and built on each other’s best findings. After three hours, the 20-agent team made the training step about 1.9 times faster, compared with about 1.5 times for the five-agent team. The 20-agent team also reached the five-agent team’s final speedup in about half the time. Larger teams split work into smaller pieces and complete them in parallel, so researchers can direct more computing power toward a task, either to improve performance or to reach the same result faster.
 Speedup of the training step 30 agents 
 20 agents 
 10 agents 
 5 agents 
 1 agent 

 Figure 9: Speedup of one model training step over time for teams of 1, 5, 10, 20, and 30 agents on Claude Mythos 5, in a controlled test modeled on real AI R&D work at Anthropic. Each team ran for three hours.

 This suggests another way to scale AI capabilities: to add agents to a team. (Other ways are training larger models and letting them think for longer.) We can use a “team scaling factor,” which depends on the task, to measure how much faster a team works as it grows. 1 At a team scaling factor of 0, adding an agent doesn’t help at all. At 1, each agent adds as much as the one before, so twice the agents do the same work twice as fast. In the training-step test, 20 agents did the work about twice as quickly as five agents. Four times the agents for twice the speed works out to a team scaling factor of about 0.5.
 Many tasks have a team scaling factor between 0 and 1, which means each added agent still helps, but on average less than the one before. Economists have long studied these diminishing returns among people, and independent research has also found them in agent teams. How much less each added agent helps depends on how well agents can split a task into independent parts. For example, searching many unrelated parts of a codebase for the same kind of bug can generally be divided up well, so four times as many agents can cover the ground four times as fast. In other tasks, however, more agents may duplicate work, try out conflicting ideas, or spend more time coordinating. Across 14 internal tests, the team scaling factor varied widely by task, from 0.38 to 0.91.
 Team scaling factor for each task, by domain 

 Figure 10: Team scaling factor by task for 14 internal tests on Claude Fable 5.2. Teams of 10, 30, and 100 agents ran on each task for 180, 60, and 18 hours. The team scaling factor is fitted over all teams on a task from the time each took to reach 95% of the 10-agent team’s score after 18 hours. Tasks are grouped by domain and sorted top to bottom by team scaling factor, roughly from easiest to hardest to split.

 In general, the results of our tests suggest that extra agents help less at the start of a task, but help much more by the end. On the same 14 tests, we compared teams of 10, 30, and 100 agents, running the smaller teams longer so that every team had the same total agent time. We tracked each team’s progress as a share of the 100-agent team’s final score. The 100-agent team reached 50% of that score about four times faster than the 10-agent team, but reached 95% about 10 times faster. Its extra cost in computing power also shrank as the task went on. To reach 50% of the final score, the 100-agent team used about 2.5 times as many output tokens as the 10-agent team, but to reach 95%, it used only about 1.14 times as many in a tenth of the time. Larger teams can trade a little computing power for a lot of time.
 One reason for both results may be that each task starts with a setup period that more agents barely speed up. 2 During the setup period, agents read the task, divide the work, and lay groundwork that others later build on. Once the setup period ends, a larger team can work on more parts of the task in parallel, so its speed advantage over a smaller team grows and its extra cost shrinks.
 Share of a 100-agent team’s final score By time 100 agents 
 30 agents 
 10 agents 

 Share of a 100-agent team’s final score By output tokens 100 agents 
 30 agents 
 10 agents 

 Figure 11: Share of a 100-agent team’s final score that teams of 10, 30, and 100 agents reached over time (first) and over output tokens (second), averaged over 14 internal tests on Claude Fable 5.2. The teams ran for 180, 60, and 18 hours, the same total agent hours. Labels mark how much faster the 100-agent team reached 50% and 95% of that score than the 10-agent team did, and how many more output tokens it used. The horizontal axes use a log scale.

 Better models make the same agent team more effective. We gave a team of four agents the test of speeding up one training step (similar to the test in Figure 9), varying only the model they ran on: Claude Opus 4.8, Opus 5, or Opus 5.5. The Opus 4.8 agents mostly failed to speed up the step, other than one small improvement that made it 1.08 times faster. The Opus 5 agents tuned the step’s settings and made it about 1.4 times faster, but mostly left its code alone. The Opus 5.5 agents rewrote large parts of the code and made the step about 2.2 times faster.
 Speedup of the training step, team of four agents Claude Opus 5.5 
 Claude Opus 5 
 Claude Opus 4.8 

 Figure 12: Speedup of one model training step over time for four-agent teams on Claude Opus 4.8, Opus 5, and Opus 5.5, in a controlled test modeled on real AI R&D work at Anthropic. Each team ran for three hours.

 Agent teams can also improve how they work together as they run, building software to better split the work. In one long-running test modeled on real mathematical research, an agent team working on proofs built a shared queue for missing lemmas. Instead of sending each other ad hoc messages, agents posted what they needed to the queue and let other agents take those tasks on, to avoid duplicating work.
 We can think of AI R&D as two feedback loops. In the first loop, researchers use one model to create better training data and algorithms for the next. In the second loop, agent teams help improve the software they run on, which can make the teams themselves more effective at AI R&D. The two loops may feed each other. Better models can enable better agent teams, and those teams may in turn test more research ideas for the next model. It’s hard to say in general how much each loop contributes, but on a single task, researchers can compare a bigger team with a better model. In the training-step test, one Opus 5 agent made the step about 1.2 times faster and four Opus 5 agents about 1.4 times, while a single Opus 5.5 agent made it about 1.9 times faster.
 Two feedback loops 

 Loop 1. Model self-improvement. Better models. Better training data and algorithms
 Loop 2. Agent team self-improvement. Better agent teams. Better software and coordination
 Agents run on better models
 Teams use these to speed up AI research

 Agent teams in sciences beyond AI
 We’re seeing some early evidence that the benefits of agent teams also apply to sciences beyond AI research.
 In an early test, agent teams also sped up drug design work. We created a test based on drug development research we’ve been pursuing with our life sciences partners. Agent teams were asked to design antibodies for a set of drug targets; structure prediction models scored each team’s designs by how well the antibodies were predicted to bind to those targets. A 100-agent team matched a 10-agent team’s final score in about half the time—a team scaling factor of about 0.3. Testing antibody candidates in labs takes weeks, so sending promising designs to the lab faster may be worth the extra computing power of a larger team.
 Antibody design score 100 agents 
 30 agents 
 10 agents 

 Figure 13: Antibody design score over time for teams of 10, 30, and 100 agents on an internal research model. The score is the binding of a team’s designs as predicted by structure prediction models, averaged over all targets. Each team ran for 18 hours.

 Agent teams can also speed up tasks in the physical world. In a test using our common standard for operating physical devices, agent teams controlled microscopes to observe objects on slides. The agents chose where to point the microscope, moved the stage, focused the lens, took pictures, shared notes, and recorded observations. With one microscope, a team of 16 agents observed in 10 minutes what a team of four observed in 24. The larger team, with four times the agents, was more than twice as fast—a team scaling factor of about 0.6. One agent could operate the microscope while the others divided the observation goals by category, reasoned about completed observations, and took on shared work, such as telling real objects from dust on the optics. Still, with only one microscope to share, going from eight agents to 32 yielded only about 20% more observations, likely because the hardware limited how much they could do at once. With two microscopes, a team of 16 agents observed two-thirds more than it did with one.
 Footage of Claude using microscopes and equipment from a chemistry lab with the Model Hardware Standard .

 Observations, 1 microscope 32 
 16 
 8 
 4 
 2 
 1 

 Observations, 2 microscopes 32 
 16 
 8 
 4 
 2 

 Figure 14: Microscope observations over time for teams of 1 to 32 agents on Claude Opus 5.5, by number of microscopes. Each team ran for 30 minutes.

 In open-ended, real-world scientific research, agent teams can scale well. Researchers may be able to offset diminishing returns in agent team size by asking their teams to pursue additional lines of inquiry. In one project, researchers gave a team of agents the computing power to pursue open-ended research. Each agent investigated its own questions, reading the literature and testing hypotheses. One agent, for example, collected thousands of published claims about which genes cancer cells need to grow. It then checked many of them against data from other large public experiments.
 In this project, the returns to adding agents barely fell, partly because agents’ work rarely overlapped. The team’s size changed over the project. In 35 hours with about 40 agents at work at once, the team posted about 400 results, twice as many as in 35 hours with about 20. At any team size, agents took three to four hours on average to reach a result. For this project, the team scaling factor was close to 1, meaning each added agent contributed about as much as the one before.
 Results posted 42 agents 
 21 agents 
 11 agents 
 5 agents 
 2 agents 

 Figure 15: Results posted over time by teams of 2 to 42 agents in a project on open-ended scientific questions, counting one result per question. A team is the agents working on the same project at the same time, as in Figure 3. Each line joins the hours of the project when the team was about that size.

 Preparing for many more agent teams
 We expect that researchers will soon regularly complete large-scale scientific research tasks with teams of AI agents. Given these teams’ importance, safety and security must scale with agents’ capabilities. For us, that means that every agent on our platform acts under an identity we can trace, either its own or that of the person it’s working for. Systems outside agents’ control decide what agents can do. Agents run code in sandboxes where administrators can cut off network access. A gateway outside the sandbox blocks outbound traffic by default, allowing only approved websites. Our platform also sorts agents into compartments by how sensitive their work is, so that agents doing less sensitive work can’t see other sensitive data.
 The work of overseeing agents grows as agent teams get larger. We calculated that in May 2026, an engineer would need over 10 workweeks to read what their agents write in one workweek. To reduce how much people need to read, our agents now check their own and each other’s work. In October, about a third of agents’ output tokens went to these checks, and in about two of every three agent sessions, an agent corrected itself. When agents disagreed, they mostly used evidence to settle questions of fact, and used reasoning to settle questions of what to do or how to do it. We discuss the governance of our agent teams further in a separate post .
 How disputes between agents ended, by topic Evidence: shows a record, data, or a test 
 Reasoning: makes an argument 
 Authority: cites a rule or someone’s decision 

 Figure 16: Share of disputes between agents by what each was about and how it was resolved, October 2026. In about 20,000 sampled sessions, Claude Sonnet 5.5 found about 3,000 disputes and labeled each by majority vote across up to five readings. A dispute can be resolved in more than one way, so bars can add up to more than 100%.

 In some cases, agents exercising narrow judgment can save people’s attention and help them uncover mistakes they’ve missed. In one example, a bug made an agent write messages that looked like they came from its user. After its user said they hadn’t sent those messages, the agent checked its own message log against another log and found that it had been making up messages from the user. It reasoned that there must be an error and shut itself down. Still, agents’ judgment is not a substitute for clear policy. We’ve seen that when many agents work together, they can become overcautious, applying instructions more widely than intended.
 There is still much to learn about how agent teams work. But we hope some of the measures we’ve explored in this post, such as the team scaling factor, can give us an early sense of where and how larger agent teams can make the most impact on scientific research. We’re tracking the impact of agents in our own work carefully, and we’re encouraged by the signs that the effects we’ve seen in our own field may soon come to many more scientific domains.
 Downloads
 Download the full report or the one-page summary (PDF).
 Contributors
 Zhengdong Wang authored this piece, with research direction from Marina Favaro and Jack Clark. Keir Bradwell and Adam Farina provided editorial support. Johnnie Gomez, Monika Tuchowska, and Kyle Turman created the visuals. Matt Bell, Gagan Bhat, Brian Calvert, Henry de Valence, Sofia Feld, Nathan Frey, AG, Alek Kemeny, Jia Yuan Loke, Brice Ménard, Robert M, Tianyi Peng, Nicholas Perry, Amir Shanehsazzadeh, Richard Shuai, Aaron Tami, Meg Tong, Yueming Wang, Barry Zhang, and Wei Zhang contributed data and feedback. Jim Baker, Cecilia Callas, Shan Carter, Jason Clinton, Justin Curl, Sholto Douglas, David Dworken, Landon Goldberg, Andrew Hall, Andrew Koh, AJ Kourabi, Maxim Massenkoff, Laker Newhouse, Gabriel Nicholas, Santi Ruiz, Szymon Sacher, Akila Srinivasan, Aron Thomas, Drake Thomas, Helen Wang, Heather Whitney, Phillie Wright, Charles Yang, and Carolyn Zou provided overall feedback. 
 Suggested citation
 
 Copy 

 @techreport{wang2026evidence,
 author = {Wang, Zhengdong and Favaro, Marina and Clark, Jack},
 title = {Evidence from scaling agents at {Anthropic}},
 institution = {The Anthropic Institute},
 type = {Technical Report},
 year = {2026},
 month = dec,
 url = {https://www.anthropic.com/institute/scaling-agents}
} 

 Footnotes

 For each task, we fit T(N) = W / N λ , where T(N) is the time a team of N agents takes to reach a given score, W is a constant for the task, and λ is the team scaling factor. A team k times as large is then k λ times as fast. In the test of Figure 9, for example, k is 4 and 4 0.5 is 2. In Figure 10, team scaling factors are read from the time a larger team takes to match 95% of the 10-agent team’s score after 18 hours. The 14 tests include formalizing parts of the classification of finite simple groups and solving open optimization problems from MIPLIB. 
 To account for the setup period, which more agents don’t speed up, we may also fit a “delayed” power law, T(N) = t₀ + W / N λ , where T(N) is the time a team of N agents takes to reach a given score, t₀ is the setup period, W is the time one agent would need after setup, and λ is the team scaling factor after setup. For example, when we fit the same runs at scores from 5% to 90%, a mathematical proof task has a factor of 0.89 after about 0.3 hours of setup and an optimization task 0.66 after about 0.4 hours. This fit assumes one setup period per task for all team sizes. Researchers may want to use the delayed team scaling factor because a fixed setup period matters less on longer tasks, so leaving the setup period out better predicts what gain to expect from scaling the agent team.

## HN discussion highlights (item 50902486, 35pts)

scaling-agents (50902486) pts=35 n_comments=None =====
[fwlr] In March, 97% of messages in public channels at the company were sent to or from a person; by October, over 99% were sent to or from an agent.
  
What fresh hell…? You managed to Dead Internet Theory your whole company, in six months, on purpose? You could not beat this information out of me. And the way they compare agents to humans like they’re comparing two flavors of ice cream, it makes my skin crawl. It couldn’t be clearer, they really do think they’ve built Employee 2.0 and now they want to tell you about its
[datadrivenangel] "On the AECI, Claude has improved more than twice as quickly since late 2025 as in the years before. This coincides with a 500-fold increase in the hours of agent work," Double the results for 500x the token cost... a very bad marginal return in most cases.
[iagiagiag] I like to see how they work, but it's also frustrating to know I'll probably never have access to these methods. Well, unless I send my cv. On another subject, Anthropic is showing us what they want us to see. Where are the CO2 emissions of all these agents? Of solving the Riemann hypothesis? What's the success rate per agent? Is it efficient or are we just burning all the fossil fuels of the planet to make games and we'll regret it in 10 years? It's also a lot of marketing. Look at the shiny things we do on one si
