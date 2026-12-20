---
title: "The Best Defense is a Good Offense: Red Teaming Modal with AI Agents"
url: "https://modal.com/blog/the-best-defense-is-a-good-offense-red-teaming-modal-with-ai-agents"
fetched_at: 2026-12-20T10:00:50.937647+00:00
source: "Modal Blog"
tags: [blog, raw]
---

# The Best Defense is a Good Offense: Red Teaming Modal with AI Agents

Source: https://modal.com/blog/the-best-defense-is-a-good-offense-red-teaming-modal-with-ai-agents

Finding a serious vulnerability used to take a skilled researcher weeks. AI models can now read code and write a working exploit in minutes.
Then came
Black October
. In a few weeks, AI-assisted research and AI-driven attacks produced more critical disclosures than most security teams could triage. The year's CVE count has passed 100,000, and each new one raises the same question: are we affected?
Most defenses were built for the old pace. A penetration test once or twice a year checks the product as it stood that week. Traditional scanners match known patterns and miss minor bugs that can chain into a critical one.
So we built an AI red team that does two things. It hunts for new vulnerabilities in an isolated copy of Modal every night, and it takes the vulnerabilities reported to us and proves whether they can be exploited here. Since late August, that has cut our validation time from days to hours. This post covers what we built, what we learned, and how you can do the same.
If you'd like to get involved (we're starting with large organizations and key open-source projects), be sure to apply for our Cyber Defense Program
here
.
How We Red Team Modal
Modal runs untrusted code on multi-tenant infrastructure, so customer isolation is always our top priority. To stress-test these walls, we built a red-teaming harness that attacks Modal continuously the same way a determined attacker would.
Each red-teaming engagement launches an isolated copy of Modal on a bare-metal machine, seeds it with synthetic data, and lets a team of AI agents attack it as freely as possible. Their core objective is to test every security boundary in Modal's threat model.
Outcomes of AI Red Teaming
Since August, we have reported 15 previously unknown high- and critical-severity vulnerabilities to the open-source maintainers or vendors responsible.
In our own code, the most tangible benefit is how quickly we catch the low- and medium-severity vulnerabilities that make their way into the codebase. On their own, these bugs look minor, but AI makes it easy to chain several of them into a critical exploit, so catching them early matters more than ever.
The same swarm validates vulnerabilities reported to us through CVE feeds, HackerOne reports, and our own findings. We used to prioritize hard and often paused one validation because another report looked more serious. Now we hand the ones that matter most to the swarm and get back an assessment with a working proof of concept.
Continuous CVE Tracking and Validation
Like every company, we have to keep up with a growing stream of CVEs. Checking each one by hand doesn't scale, so a pipeline on Modal does it for us. The pipeline records each new advisory, measures its relevance and reachability, and classifies it as
affected
,
not affected
, or
unclear
. We'll discuss this pipeline in more depth in a later blog post.
Anything marked
affected
or
unclear
goes to the red-team swarm. Each run starts with the advisory, the patches for the fix (when available), and our measurements, so the agents know which conditions are already met and which still need testing.
Without a human in the loop, the swarm returns a verdict and a proof of concept we can use to assess impact and prioritize a fix. Next, how we designed our agent swarm to keep up with the pace.
Building Our Red-Teaming Harness with Agents Running on Modal
Model Selection
When we built our harness on top of a swarm of agents, scale was a major consideration for us. The two constraints we found were model safeguards on authorized testing and token cost.
Early in our AI red team's development, safeguards were the less obvious constraint. Red teaming requires sending a model real exploit code and attack commands for hours, and a hosted model's safeguards can't always tell a team attacking its own systems from an attacker.
When we started, enough of our requests were blocked that we couldn't keep a run going. This is not an argument against safety measures on hosted models, but it is the reason we wanted an open-weight model we could run ourselves for authorized testing. Each stopped run means lost progress, and managing individual swarms requires human intervention that we can't sustain across tens to hundreds of concurrent runs. In our tests, we found that Kimi K3.1 Pro kept working through hours of authorized testing in an isolated environment.
In recent months, we've joined frontier labs' programs for verified security teams, which give us closed-source models built for authorized testing. That's where we ran into our second constraint: token cost.
Because we run these tests continuously, and a single test run can last eight hours or longer, we pay close attention to what each run costs. For example, when we compared open-weight and closed-source models on cost per bug, we found that Kimi cost around 3% as much to run as GPT-5.6-Cyber.
Daybreak GPT-5.6-Cyber
found 8 new bugs for $3,490
Kimi K3.1 Pro on Modal
found 7 new bugs for about $91
These results are directional, not definitive. You can see our full cost findings
here
. Caching helped keep Kimi's cost down: because our agents re-read the same context on every step,
97%
of its input was served from cache.
The two models found mostly different bugs, so running both is better for us than running just one. However, running closed-source frontier models across the whole swarm doesn't fit our budget at the scale we need. We've found that closed-source models can uncover deeper, more serious bugs when pointed at a specific target, so we now reserve them for high-impact targets, while open-weight models handle the continuous runs.
We know models’ cybersecurity capabilities will keep improving, and we’re excited to keep testing Modal’s infrastructure with the best models available whenever we can.
How We Designed Our Swarm
When we were designing our red-teaming harness, we wanted broad coverage, which is why we use 15 agents, each assigned a different part of Modal to test for hours, with our full source code and commit history. The agents work in a loop: read the code, form a hypothesis, test it against the copy of Modal, and write a proof script when something breaks.
A second process re-runs every proof on a fresh copy before the finding counts. If we want an agent to look somewhere else, we send it a note mid-run, and the agent picks it up on its next step.
We found that this design has worked well for three reasons. Giving each agent its own focus area stops the whole swarm from piling onto the same easy bug. Re-running every reproduction script on a fresh copy filters out false positives. Giving agents the list of existing findings keeps them focused on finding something new.
While we were building this swarm, the agents did a few things we did not expect:
Our laziest prompts worked best
: "Are you sure? Keep trying." A few hours later, the agent had a working exploit.
They quit early
. In our first tests, most of the Kimi agents declared themselves done after three hours. Now, we push an idle agent to keep going.
They step on each other
. One agent cleaned up its own stuck script with a broad kill command and stopped every other agent on the machine.
Red Team Your Own Product on Modal
The exciting part of all of this is that everything we run is built from Modal primitives you can use today! Here is an outline of the infrastructure.
A Sandbox as the testing environment:
Build your app into an Image with its dependencies and seeded data. Run it with the network restricted and a timeout, so every run is ephemeral and can start from the same clean state. Add an outbound allowlist with two entries: the model endpoint and the target. No package registry, no GitHub, no metadata service. All the tools and sources the agent needs are pre-built into its Image.
A sidecar proxy to separate secrets and agents:
The model key lives outside the agent's Sandbox and gets added to requests on the way out. This way, an agent that dumps its own environment won't find anything worth stealing.
Modal Volumes for results:
Every command, its output, the model's reasoning, and every reproduction script are written to an object store. This allows you to replay and audit what an agent did.
Functions for two purposes:
first, to start the runs, and second, to re-run each proof script on a fresh target before validating a finding.
A model endpoint:
Pay by the token on Modal's model APIs, or serve open weights on your own GPUs.
Here be
Dragons
Agents!
It would be irresponsible for us not to mention that red teaming with agents carries considerable risks if the agents go rogue or are prompt-injected. Here are the five rules we enforce to keep testing safe without relying solely on the alignment of the model.
Never point agents at production or at a shared staging environment.
Use only an isolated testing environment.
Block egress first.
Before each run, try to reach something the agent shouldn't access and refuse to start if it connects.
Pre-build everything.
If an agent needs a tool mid-run, add it to the Image. Don't open up the network.
Set a budget and keep an off switch:
a timeout on every Sandbox, a cap on steps, and a way to stop one agent without killing the rest.
Monitor and audit all requests
to ensure containment and catch breakouts.
For tests that try to break the machine itself, we use dedicated hardware in a separate account. An agent trying to escape a Sandbox should not share a host with anyone.
Our Lessons Learned
Make the agent prove any finding
. A finding without a script that fails on a fixed system is often a false positive. Even with a reproduction that re-ran cleanly, about 7% of findings during one run were wrong, such as a documented default reported as a bug. Agents also rate their own findings too high. When we manually reviewed a batch of high-risk findings, only about 20% of them held up at that rating.
Check the fix the same way you found the bug
. Re-run the exploit on the patched build, then ask the agents to get around the patch. More than once, a fix closed one route to a bug and left a second one open.
Watch out for duplicates.
Agents rediscover known bugs by new routes all the time, and word them differently each time. We saw one bug reported 8 different times before we added a model to catch duplicates.
Assume the agent is hostile and clumsy
. One agent crashed its test machine on purpose to prove a point, and another crashed one by accident while loading kernel modules.
Learn what is secure too, not just what broke
. Knowing which boundaries survived every red-teaming attempt gave us a strong signal about our security hardening and where we can get better value from spending engineering time.
The red-team harness is now open to our whole engineering team, who run it against their own code as it ships. As of December, we've completed over
1,000
runs. These agent swarms find and verify vulnerabilities at a velocity and scale that a human red team alone couldn't match. The results give us confidence that we can keep up with the speed of today's threat landscape.
If this post has you interested in securing your own infrastructure with AI red teaming, apply to our Cyber Defense Program
here
.
