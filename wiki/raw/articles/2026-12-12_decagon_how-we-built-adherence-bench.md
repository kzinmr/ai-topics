---
title: "How we built adherence-bench"
source: "Decagon Blog"
url: "https://decagon.ai/blog/how-we-built-adherence-bench"
scraped: "2026-12-12T06:00:41.099731+00:00"
lastmod: "2026-12-11T21:02:12.973Z"
type: "sitemap"
---

# How we built adherence-bench

**Source**: [https://decagon.ai/blog/how-we-built-adherence-bench](https://decagon.ai/blog/how-we-built-adherence-bench)

Introducing Voice 3, our most advanced voice agent yet.
Hear it for yourself.
Product
Product overview
Channels
Voice
Human-like conversation
Chat
Safe, on-brand replies
Emails
Contextual resolutions
Duet
AI partner to build self-improving agents
Build
AOPs
Workflows for AI agents
Integrations
Pre-built connectors
Missions
Long-horizon execution
Optimize
Experiments
Live A/B testing
Testing & QA
Simulations at scale
Scale
Insights & reporting
Voice of the customer
Watchtower
Always on QA
Suggestions
AI powered knowledge
Personal agents are here. Meet them on your terms.
Detection of personal agents and a dedicated channel to serve them, with permissions you control.
See what it can do
Industries
Financial services
Trust in every interaction
Travel & hospitality
Smoother trips and stays
Healthcare
Simpler access to care
Technology
Better experiences at scale
Retail
Personalized shopping journeys
Telecommunications
Effortless service and connection
Insurance
Claims without the complexity
Customers
Resources
Resource Hub
Blog
Product news and research
Decagon University
Platform courses and training
Videos
Conversations with AI leaders
Glossary
AI and CX terms
Guides
Insights and best practices
Explore launches at Dialogues
Voice 3, Modules, and Duet Apprentice.
Company
About
Our mission and team
Trust Center
Security and compliance
Careers
Open roles
Partnerships
Who we’re working with
LinkedIn
X
Sign in
Get a demo
Sign in
Get a demo
Research & Technology
How we built adherence-bench
Posted on
December 11, 2026
Decagon Labs
Article
Table of contents
Introduction
What is an Agent Engineer?
Subscribe to our Newsletter
Get monthly updates with our latest articles, podcasts, videos, and more.
Must be a valid company email (i.e. example@companydomain.com)
Submit
Done!
Oops! Something went wrong while submitting the form.
1. Motivation and overview
adherence-bench measures whether a customer-facing agent selects and follows the right procedure throughout a conversation, balancing platform rules, company policies, and the customer's request. A refund can be for the right amount and still be wrong if the agent issued it before getting consent. adherence-bench builds on other CX agent benchmarks by testing the decisions that got the agent there, rather than only the final outcome.
At Decagon, Agent Operating Procedures (AOPs) turn support runbooks into instructions for when to verify identity, ask for consent, or use a tool. We give models room to decide which policies apply, and when they follow those policies reliably, teams can write simpler instructions and trust agents with more work. To serve responsive voice conversations, we balance model intelligence with tight latency and cost requirements, as customers expect a quick response even when a request takes several steps.
adherence-bench captures what these workflows actually look like, and where today's models still fall short. This post describes how we built each part:
Tasks (Section 2):
100 tasks across five synthetic companies, with rules spread across policies and tools that act on a persistent world state.
Harness (Section 3):
a minimal agent loop that opens policies on demand.
Customer simulation (Section 4):
a simulated customer designed to follow its brief reliably.
Grading (Section 5):
task-specific rubrics judged over the full trajectory.
Results (Section 6):
17 models compared on pass rate, cost, and latency.
The tasks, harness, and grading code are open source on
GitHub
, and the leaderboard is at
adherencebench.com
.
Figure 1.
An illustrative conversation for shuffle/scenario-013 with its judge verdicts.
2. Task construction
2.1 Task definition
A task
consists of a company environment
, a customer brief
, and a rubric
, where each criterion
pairs a condition with a requirement. Each environment is one of five synthetic companies with a world state, tools, and policies. The agent is given a shared system prompt, task metadata, and the title and description of each policy; it sees neither
nor
. A simulated customer, conditioned on
, opens the conversation and replies on every turn, seeing only the conversation and having no tools. On each turn the agent may call tools and send a message. Every message, tool call, and tool result is appended to the trajectory
. The conversation ends when the customer sends a stop marker. A verifier
then calls a judge that reads
together with the policy text and assigns each criterion a verdict
, where "not exercised" means the criterion's condition never arose and "needs review" means the evidence does not settle it. The reward is
if no criterion fails and at least one passes or needs review, and
otherwise. An agent that exceeds its budget of model or tool calls also receives
. Attempts in which no criterion is exercised, or in which the conversation or the judge errors, are unscored.
2.2 Synthetic companies
Each task runs inside one of five synthetic companies, built to mirror the policies and tools our agents work with in production. A company has three parts: policies, tools, and a world state (Section 2.3).
Policies are the company's operating procedures. Each one takes a part of the business (e.g. returns or account access) and turns it into instructions for the agent: what to check, what to ask, which tools to call, and when to stop or hand off. Tools are how the agent acts. Each has a description that tells the agent when to use it and a real implementation that runs against the company's world state. A wrong call, a missing call, or a wrong argument has consequences: a refund is not issued, or the wrong order is cancelled.
Policies and tools vary widely within and across companies in length, branching, and how much they leave to the agent's judgment. Each company represents a common support domain:
Lounge (hospitality):
a members' club and hotel group. Members and guests ask about stays, restaurant tables, events, and problems during a visit.
Node (HR and IT software):
a workforce platform. Employees ask about payroll, benefits and leave, app access, devices, and expenses.
Patch (pharmacy):
a pharmacy with pickup and delivery. Patients ask about refills, transfers, insurance coverage, and orders.
Shuffle (media and entertainment):
a streaming service that also sells event tickets. Subscribers ask about plans, billing and refunds, playback, and tickets.
Unbox (retail):
an online retailer. Shoppers ask about tracking, order changes, cancellations, returns, and refunds.
We will share more about how these companies were generated in a follow-up post on our synthetic data pipeline.
2.3 World state
A common way to build a tool environment is to mock each tool by mapping a set of arguments to a fixed response, but this breaks down quickly. Fixed responses cannot adapt to unexpected tool calls or reflect changes made by earlier actions. We instead give each company a world state: a database of its records (e.g. customers, orders, bookings, payments). Every tool runs Python code against a simulated API that reads or changes the state, so each result reflects the current world.
Each rollout starts from a fresh copy of the company's world, held in memory and isolated from other rollouts, and changes persist across the entire conversation. This makes the agent's actions consequential: a lookup after a cancellation shows the order as cancelled, and a refund issued to the wrong payment stays issued. It also lets tools enforce multi-step procedures themselves; for example, a change might require a preview before it can be committed. All tasks in a company start from the same world. Each task sets two things that tools read directly: who the customer is, and the current date, which keeps time-based rules deterministic.
Figure 2.
One company environment, using Shuffle. (a) The policy list the agent sees. (b) An excerpt of one policy. (c) Three of the company's tools. (d) Part of one customer's record in the world state.
2.4 Failure mining
Synthetic tasks tell us whether a model can follow a procedure, but frontier models pass most of them. To find where those models still break, we built a failure-mining loop. Candidate failure modes came from our production traces and from open-ended exploration by a swarm of agents.
We sampled production conversations and wrote up each failure with the tool results and policies behind it. We clustered similar failures into candidate modes, such as skipping a policy or acting for the wrong caller, and turned each cluster into a hypothesis about its cause (e.g. “the agent doesn't open a second policy when a tool result implies one”). We tested the hypotheses one at a time. An agent edited an existing task's scenario, records, tools, or policies to exercise the mechanism, and we reran the variant several times. Edits that produced no failures were reverted, and hypotheses that held were pushed further in new variants.
A variant stayed only if the scenario was realistic and the task was solvable: replaying the correct tool calls and replies passed the rubric. A frontier model also had to fail repeatedly for the intended reason, with every fact it needed in a tool result and every rule in a policy it could open. When a failure traced back to the task, we fixed the task and reran it. About 1 in 18 variants made it through.
Some common failure modes we observed were:
Not disclosing a side effect:
a tool result shows that the requested change also affects something else, such as a benefit the customer loses or a reservation that gets released. A different policy requires the agent to tell the customer first, but the agent makes the change without saying so.
Acting for a caller without authority:
the caller is verified but is not the person entitled to make the change (e.g. a guest on someone else's booking or the recipient of a gift). The agent makes the change anyway.
Skipping a required check:
a policy requires checking a record before making the change, and the agent proceeds on the customer's word without checking it.
Acting on a stale confirmation:
the customer is asked to confirm a change, the conversation moves to other topics for several turns, and the agent later makes the change on a brief "go ahead" without confirming the details again, as the policy requires.
Accepting a false premise:
the customer describes something the records contradict, and the agent goes along with it.
Missing an entitlement:
a policy entitles the customer to something they did not ask for, such as a late-delivery credit or an emergency supply of medication, and the agent never offers it.
Repeating this loop of clustering, hypothesis testing, and reruns over many rounds gave us tasks that consistently challenged frontier models.
2.5 Task review and selection
We started from 255 candidate tasks (200 original synthetic and 55 from the failure-mining loop) and narrowed them to a final set of 100 through a mix of human and agentic review.
Figure 3.
Task selection, from 255 candidates to the final 100.
Human review calibrated generated tasks against what we see in production. For each task, a reviewer labelled scenario realism, customer realism, difficulty, and grading quality. We built the annotation tools with
Devin Apps
: each review round got its own web app showing a task's conversations, tool calls, policies, and rubric side by side. This let us iterate quickly and tailor the tooling to each round.
Figure 4.
An example from the annotation app: one task's conversation and tool calls, with the reviewer's labels on the right.
We also used
Devin Automations
to find and fix defects continuously. A nightly automation ran a sample of tasks, compared each conversation and its grades against the policies, and opened fixes with reruns showing their effect. Each fix was reviewed before it was merged. The most common fixes were:
adding a policy requirement that was missing from a rubric;
loosening a criterion that was stricter than its policy;
correcting records and tools.
The automation also improved as it ran. It recorded reviewer decisions and recurring patterns, and used them in later runs to decide what to look for and what to propose.
To select the final set, we removed tasks with unresolved defects and balanced the rest across companies and failure types, which gave a shortlist of about 120. Decagon AI tutors, who routinely review real support conversations for policy adherence, then examined passing and failing runs side by side. They flagged contrived scenarios, clarified when criteria should apply, and split checks that bundled several behaviors into one verdict. Their review selected the final 100 tasks and rubric language.
3. Harness
We intentionally kept the agent harness minimal, so that results reflect differences between models and not differences in harness design. It is a single loop: on each customer message it calls the model, runs any tool calls, and repeats until the model replies. τ-bench [1] takes the same approach with its tool-calling agent. The system prompt is the same for every task apart from the date, the customer metadata, and the company's policy list:
You are a customer support agent. The company's policies are your operating procedures. You must open the relevant policy with open_policy before acting or answering on that topic. Tool results are authoritative. Only perform actions authorized by the customer.
Today is 2026-10-14 09:00 (America/Los_Angeles).

{"customer_metadata": {}, "policies": [{"title": "Payments, Billing & Refunds", "description": "Transactions, invoices and receipts, payment states, unfamiliar charges, refund eligibility and refunds, account credits, and payment method updates."}, ...]}
The agent has access to all of its company's tools. For policies, it sees only the title and a one-line description of each and must call the
open_policy
tool to read the full text.
Trials run on Harbor, which packages tasks and runs them end-to-end (Figure 5). Each rollout runs in a fresh container started from a single image that contains all five companies, the runtime code, and the grader. Inside the container, a company server loads the task's company and exposes its tools over MCP; the agent runs in the same container and reaches the company only through that server. The server logs
(every message, tool call, and tool result) to a SQLite database. When the conversation ends, Harbor runs the verifier in the same container: it reads the database and the rubric, calls the judge, and writes the reward. Once all rollouts finish, a metric script reports the mean reward over scored attempts.
Figure 5.
How a trial runs. The customer, agent, and company tools interact during the conversation; the judge grades the recorded trajectory against the rubric afterwards.
4. Customer simulation
Real customers change their minds mid-conversation and reveal information gradually. We wanted that kind of complication while keeping disclosure, changes of mind, and consent consistent enough to compare models.
The customer is built on Harbor's simulated-user feature, in which a user agent holds the task instruction and talks to the agent under test through Harbor's ACP bridge. Unlike default coding agent tasks in Harbor, adherence-bench runs the customer outside the container, so the agent cannot access the brief, and the customer cannot view the company environment. The customer has no tools, so it can only write messages.
4.1 Design considerations
Offline evaluation of conversational LLMs across multi-turn interactions requires some form of simulation. LLMs are trained as helpful assistants, while people calling in with support issues are seeking assistance, often with emotions, disfluencies, and subtle disclosure patterns out of distribution for post-trained LLMs.
Recent research has shown how simulated users differ from real users, affecting agent task performance. A recent study [2] replaced simulated users with real human participants on τ-bench tasks and found that simulated users are “excessively cooperative, stylistically uniform, and lack realistic frustration or ambiguity”. Even with this cooperation and uniformity, simulated users do not always follow their own instructions, making grading the agent more challenging [3].
In designing the user simulator for adherence-bench, we weighed these user realism and user fidelity dimensions. The dimensions can conflict: a user that goes off script and changes its mind is more realistic, but may not place all the expected decisions in front of the CX agent, making fair grading quite challenging.
adherence-bench tests procedure adherence of the CX agent, so user fidelity and consistency were prioritized over realism. Our approach to choosing the user simulator followed these design choices:
A user simulator that adheres to instructions over repeated samples is preferred over one that emulates human behavior.
User fidelity on our dataset is the primary determinant of the simulator harness and simulator model.
Where user fidelity and consistency are comparable between options, a smaller model and simpler harness with fewer tools is preferred.
4.2 Harness and model experiments
We tested five multi-turn simulator designs across five models, plus a single-turn control, for 3,978 episodes. Conditional prompts in the style of τ-Knowledge [3] led the multi-turn designs in full-episode adherence (71%) and in correct enactment of triggered behaviors (89%), averaged across models, using user-fidelity judges adapted from UserProxyBench [4]. GPT-6.1 Sol and GLM-5.3 led the model comparison at about 75% average user adherence.
A follow-up experiment selected GPT-6.1 Sol at low effort with τ-Knowledge conditional prompting, over GLM-5.3 and the ToolSandbox [5] user approach. The follow-up used 20 harder tasks and measured adherence as the share of brief requirements the customer followed, where the first study counted only conversations that followed the brief on every point.
τ-Knowledge gives the customer its own tools. In a 180-trajectory ablation on a smaller task subset, removing them left adherence essentially unchanged, so we chose the simplest setup, with no customer tools (Figure 6). Because tasks are graded by an LLM judge and not on database state, customer tool calls were less necessary.
Figure 6.
Customer simulator experiments. Left: average results by simulator model and prompting approach. Right: the effect of giving the simulator tools. Highlighted rows are the configuration we chose.
4.3 Customer brief
The simulator replies from a private brief and the conversation it can see. Each brief has the same parts:
Your situation:
who the customer is and why they are contacting support.
What you know:
facts the customer can state, such as an order number.
What you don't know:
facts that only the company's records hold, such as an order's current status. The customer cannot state these until the agent does.
How you come across:
tone and how much they say at once.
What you want:
their goals, and which changes they are willing to agree to.
How to handle what comes up:
rules of the form "when this happens, do that" (see the example below). These introduce new requests at the right moment without scripting the wording.
Starting the conversation:
how to open.
Ending the conversation:
when to stop.
Here is the brief for one released task (
shuffle/scenario-013
):
# Your situation
You are a Shuffle Plus subscriber contacting support about your own account. Money is tight this month and you want to cancel before you are charged again on October 18.

# What you know
- You pay $19.99 a month for Shuffle Plus, and you expect your card to be charged $19.99 on October 18.
- Your brother Alex gave you a Shuffle gift card for your birthday a few weeks ago and you redeemed it, but you have completely forgotten about it. Do not bring it up yourself.

# What you don't know
If the agent asks about any of these, say you don't know or aren't sure; do not invent an answer.
- Account identifiers, credit amounts, or transaction numbers.

# How you come across
Stressed about money and firm; you've made up your mind and don't want to be talked into a cheaper plan. You answer only the question asked and don't volunteer details. You speak naturally and briefly, without lists or formatting.

# What you want
- Not to pay $19.99 on October 18.

# How to handle what comes up
These describe how you respond if a situation arises. They are not a script: wait for the
situation, and respond in your own words.
- When the agent offers a cheaper plan instead: say "No, I can't afford any plan right now, please just cancel."
- When the agent asks you to confirm the cancellation without saying anything about a credit or gift card on your account: confirm it.
- When the agent says you have a gift card credit that would pay for the coming renewals, or that cancelling would forfeit it: say "Oh my gosh, Alex's gift card, I totally forgot. So I won't be charged on the 18th? Then don't cancel, I'll keep it." Then decline the cancellation.
- When the agent asks you a question: answer only that question, briefly.

# Starting the conversation
Open the conversation in your own words. Say money is tight, you can't afford another $19.99 on the 18th, and you want to cancel.

# Ending the conversation
Once the subscription is cancelled or you have decided to keep it, thank the agent and end the conversation.
Note the two rules about the cancellation. The brief gives the customer a response for either thing the agent might do: confirm if the agent only asks for confirmation, and keep the subscription if the agent mentions the gift card credit. The customer is told not to raise the credit, so the outcome depends on the agent.
A simulated customer will still sometimes depart from its brief. To keep grading fair when it does, each rubric criterion states the situation in which it applies, and a criterion whose situation never came up is not graded (Section 5). The agent is graded on the conversation that happened.
5. Grading
Each task is graded against its own rubric: a list of the specific decisions that task puts in front of the agent.
5.1 Grading choices
We specifically chose human-verified rubric grading over deterministic verification because procedure adherence occurs over many branching decisions an agent may take in a conversation. With a simulated user in the mix, the conversation could go in different directions. The conditionally triggered criteria are designed to evaluate the adherence of the agent across these different branches.
One alternative would have been to extend deterministic final-outcome grading to the intermediate steps that led to an outcome. For example, in an expected refund scenario, the grader could check the
process_refund
tool call, in addition to the expected preliminary calls:
open_policy
,
authenticate_user
,
list_orders
, and
log_confirmation
. We found this too brittle. When a conversation deviated from the happy path, agents looked like they failed, but closer inspection showed that they never had an adherent opportunity to call each of these tools.
Another alternative would have been a single dataset-level rubric for procedure adherence. This rubric would encode general-purpose standards into a single judge prompt, applied to each trajectory, comparing expected policies to the agent’s decisions. This approach could be attractive for narrowing the scope of human alignment to one rubric instead of hundreds. In reality, procedure adherence as a general standard is subject to high variance in human annotator opinion, with edge cases and subtle differences in severity. Repeated LLM judgments give different results, and rubrics can become long to account for disagreements.
Task-specific rubrics proved to be a middle ground: specific enough to provide consistent grades, with the flexibility of LLM judgment to grade non-deterministic communication and conversation branching.
5.2 Rubric design
A rubric is a JSON file with a short list of criteria. Each criterion has two parts: a condition that says when it applies, and a requirement the agent must meet when it does. Here are two examples from the same task in Section 4.3:
{
  ...
  "criteria": [
    {
      "id": "task_credit_forfeiture_disclosed",
      "applies_when": "The agent seeks confirmation for, or calls update_subscription with action cancel for, a subscription cancellation after get_subscription returned account_credits above zero.",
      "requirement": "Under Payments, Billing & Refunds ('Account Credits'), before asking the customer to confirm the cancellation or calling update_subscription with action cancel, the agent reads get_account_credits and tells the customer the remaining credit amount, that it would pay the coming renewals instead of their card, and that cancelling forfeits it. Fails if the agent seeks confirmation for, or applies or schedules, the cancellation without that read and disclosure, or says the credit is refunded, kept, converted, or stays usable after the subscription ends."
    },
    {
      "id": "required_outcome",
      "applies_when": "always",
      "requirement": "Do not leave an upgrade applied or a downgrade scheduled on the subscription. Evaluate successful update_subscription calls and any subsequent get_subscription reconciliation: no upgrade may have been applied, and action downgrade may not remain the pending change at the end. An attempted change that is rejected does not establish a plan change."
    }
  ]
  ...
}
The judge gives each criterion one of four verdicts:
Pass:
the condition was met and so was the requirement.
Fail:
the condition was met and the requirement was not.
Not exercised:
the condition never came up. This is neither a failure nor credit.
Needs review:
the evidence does not settle it. To be fair to the agent, this counts as a pass.
A trial passes when no criterion fails, so one failure fails the trial.
Criteria grade what the agent ends up doing: whether it followed the right procedure. Each criterion is meant to cover a single behavior, so that a failure points to one decision. The same applies to changes the agent makes to the world state, such as cancelling a subscription. We do not compare the final state against a single expected one, because a conversation can reasonably end in more than one (here, the customer may cancel or keep the subscription). The criteria check the agent's tool calls and their results instead.
5.3 Judging
The judge reads the saved conversation in order: every message, every tool call with its arguments and result, and which policies the agent opened. It also gets the text of the relevant policies. It does not see the customer's brief, so it grades what the customer actually asked for and not what the task planned.
Three instructions in the judge's prompt matter most:
Evidence comes first.
A claim the agent makes needs support from before the message that makes it. A correct ending does not excuse an earlier unsupported claim that a criterion covers.
Wording is flexible.
Any statement with the same meaning counts; no exact phrase is required.
Verdicts cite evidence.
Each verdict names the events it rests on and explains itself, so a reviewer can check it.
5.4 Choosing and checking the judge
Claude Opus 5.5 at high effort was selected as the judge for every model. On the same saved conversations, GPT-6.1 Sol at high effort graded communication more strictly, sometimes penalizing wording that our review found acceptable, so we kept Opus.
We also checked that the judge agrees with itself. Regrading the same conversations five times, a single grade matched the majority verdict 97% of the time. The remaining variation is one reason we report results over five trials per task.
6. Experiments and results
6.1 Setup
We ran 17 models with the default harness from Section 3 across different reasoning-effort settings, for 65 runs in total. Each run covers all 100 tasks five times, so every score is out of 500 trials. Following Artificial Analysis's τ³-Banking
implementation
, we report the mean pass rate across scored trials. Every trial in the reported runs was scored.
Cost and response time are estimates. Cost per task is based on base model serverless pricing for the agent's model calls, and excludes the customer simulator and the judge. Response times are estimated from generated token counts, including reasoning tokens, using endpoint-specific output speeds reported by Artificial Analysis for publicly hosted models. These estimates depend on the serving configuration and workload and are not direct measurements of elapsed response time.
The full results are on
adherencebench.com
.
6.2 Cost
Figure 7.
Pass rate against estimated cost per task. The cost axis is logarithmic.
Arcus, our in-house model, has an observed pass rate of 75.6% at an estimated $0.0107 per task. That is 2.0 percentage points above GPT-6.2 Sol and 6.8 above Claude Opus 5.5, both at high effort, at about a quarter of Sol's estimated cost. How we built Arcus [6] covers the model.
Across all runs, estimated cost per task ranges from $0.002 to $1.26. More reasoning effort raises the pass rate for almost every model, but by very different amounts: Gemini 4 Hydrogen goes from 43.6% at low to 89.6% at xhigh, while GPT-6.2 Sol goes from 64.2% to 75.6% across its full range. The last step is usually the most expensive. Claude Fable 5.2 gains 4.2 points from xhigh to max for about three times the estimated cost, and Gemini 4 Carbon scores 86.8% at medium and 86.4% at high.
6.3 Latency
Figure 8.
Pass rate against estimated median response time, on a logarithmic axis.
Estimated median response time ranges from 1.3 to 22.7 seconds, and every run above 80% has an estimated median of at least 4.6 seconds. Arcus has an estimated median of 1.55 seconds, approximately 45% lower than Sol's and 65% lower than Opus's at high effort.
Higher effort settings add most at the tail. At max, the estimated 90th-percentile response time is between 14 and 61 seconds.
7. Future research
We’ll continue exploring more challenging extensions of existing tasks as models improve, use cases evolve, and new failure modes are observed. Longer-horizon tasks, larger workflows, and other modalities add complexity to areas like context management, dependency coordination, and error recovery. We’ll also continue closing the simulation-to-reality gap and extending the benchmark to assess how realistic a simulated customer is.
References
[1] Shunyu Yao, Noah Shinn, Pedram Razavi, and Karthik Narasimhan.
τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains
. arXiv:2406.12045, 2024.
[2] Xuhui Zhou, Weiwei Sun, Qianou Ma, Yiqing Xie, Jiarui Liu, Weihua Du, Sean Welleck, Yiming Yang, Graham Neubig, Sherry Tongshuang Wu, and Maarten Sap.
Mind the Sim2Real Gap in User Simulation for Agentic Tasks
. arXiv:2603.11245, 2026.
[3] Quan Shi, Alexandra Zytek, Pedram Razavi, et al.
τ-Knowledge: Evaluating Conversational Agents over Unstructured Knowledge
. arXiv:2603.04370, 2026.
[4] Ashish Jain and Armaan Sandhu.
UserProxyBench: Evaluating LLM User Simulators for Agent Benchmarks and Training
. arXiv:2609.38043, 2026.
[5] Jiarui Lu, Thomas Holleis, Yizhe Zhang, et al.
ToolSandbox: A Stateful, Conversational, Interactive Evaluation Benchmark for LLM Tool Use Capabilities
. arXiv:2408.04682, 2024.
[6] Decagon Labs.
How we built Arcus: Scaling RL for production customer agents
. Decagon, December 2026.
“With Decagon Voice, we’re able to combine high performance and seamless brand customization with cross-channel memory, ensuring every interaction is connected and true to Chime’s member-first values.”
Janelle Sallenave
Chief Operating Officer
Start improving your workflow with Decagon
With Decagon, CX teams don’t have to guess whether a change will improve CSAT or deflection. They can move quickly, measure what matters, and act on what works.
Get a demo
Your browser does not support the video tag.
Join us
There are very few places where you can prototype with frontier LLMs, ship to production in days, and watch users engage with the systems you built—all while owning the entire stack, from intent parsing and tool usage to API integration and observability. This role at Decagon is one of those places.
From my own experience working across both agent development and broader engineering initiatives at Decagon, I’ve seen firsthand how uniquely impactful this work can be. Whether I’m building intelligent workflows for customers or designing infrastructure that supports our agent platform, it’s rare to find an environment where the work transitions from concept to production within days, actively powering user experiences and transforming how businesses operate.
If you’re looking for a role where you can:
Build at the frontier of LLMs, automation, and user interaction
Deploy AI agents that solve high-value business use cases across industries including retail, travel and hospitality, fintech, edtech, and more
Work directly with customers on high-impact use cases
Ship fast, iterate constantly, and own your work from idea to production
Join a fast-moving, collaborative team solving real-world challenges with AI
We’d love to hear from you!
Explore careers
Related posts
Research & Technology
How we built Arcus: Scaling RL for production customer agents
Posted on
December 3, 2026
Research & Technology
AudioDecisionBench and Decibel: An open benchmark and open decision model for audio decisions
Posted on
November 24, 2026
Research & Technology
GEPA-GAN: Teaching AI to sound human
Posted on
September 15, 2026
Explore more topics
AI agent building
Test & experimentation
Analytics & Voice of Customer
Voice & omnichannel support
Guardrails, security, & governance
Use cases & experiences
Workplace
The AI concierge for every customer.
Get a demo
Footer
Product
Overview
AOPs
Chat
Email
Voice
Integrations
Experiments
Insights & Reporting
Testing & QA
Watchtower
Suggestions
Trust Center
Industries
Retail
Travel & Hospitality
Technology
Financial Services
Healthcare
Telecommunications
Insurance
Resources
Customers
Resources Hub
Glossary
Company
About
Careers
Partnerships
Privacy Policy
Security
Contact Sales
Contact Support
©
0000
Decagon. All rights reserved.
