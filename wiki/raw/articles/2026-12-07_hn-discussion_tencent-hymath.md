---
title: "HN discussion: Making open-source models reliable research assistants for mathematicians (Tencent HyMath, HN 50784883, 921 points)"
url: "https://news.ycombinator.com/item?id=50784883"
fetched_at: 2026-12-07T11:05:00+00:00
source: "hn-algolia"
tags: [hn-discussion, llm-math]
---

# HN discussion: Making open-source models reliable research assistants for mathematicians (Tencent HyMath, HN 50784883, 921 points)

Source: https://news.ycombinator.com/item?id=50784883

NOTE: Primary source https://hy.tencent.ai/research/hymath?langVersion=en is a client-rendered SPA behind an auth-gated API (api.hy.tencent.ai returns 401); full text unretrievable at capture time. This raw is the HN comment thread reconstruction. Key thread facts: HyProver claimed to solve 5 unsolved open problems; Chinese models (Hy4, Kimi K3.1 Pro, DeepSeek V4.1 Flash, Qwen4-Max, GLM-5.4) run under conditions described as honest/non-benchmaxxed; model-as-judge criticized; Lean/formal-proof verification advocated by commenters; Hy ~35 on Artificial Analysis Intelligence index cited.

**Foobar8568**: I feel that this "study" has a level of honesty rarely seen in major LLM labs. And IMHO it also shows how much open-weight models are actually benchmaxxed.

**createnewthings**: This is a pretty good study. Benchmaxxing has been a problem and real world performance varies a lot. I wont put all the open-weight in the same category though.

**yewenjie**: > The Chinese models (Hy4, Kimi K3.1 Pro, DeepSeek V4.1 Flash, Qwen4-Max, and GLM-5.4) were run under the Claude Code harness, while the GPT models were run under Codex. Each problem was run independently at least twice. Final proofs were graded by GPT-6 Astra (max) as the judge model, supplemented by human expert verification. It's a very weird flex to say you used your competitors' harness and competitor's model as the judge, and then also post results where your model is half the pass rate of the competitor's second best?!?!

**xyzsparetimexyz**: Should they have benchmaxxed and cheated instead?

**joe_the_user**: Maybe it's not a ... "flex"?

**0x6c6f6c**: Perhaps it's not a flex but rather a fair assessment?

**phillc73**: I actually see the problem is that they used a model as judge. The judging really should have been some kind of deterministic mechanism, which leaves nothing open to interpretation. Use a model to write a judging criteria, verify the criteria and then use THAT to judge.

**kingkongjaffa**: Isn't it literally easier and more verifiable to have the proofs written in Lean*/some other formal proof software, than rely on another LLM to judge the proof? https://lean-lang.org/

**drnick1**: I mean those are universally seen as the benchmark. So it's honest. Not everyone needs a cutting edge model to solve math problems. At lot of IT work is far less high brow. Besides, top US models are increasingly safety restricted and have become nearly useless for decompilations, extraction of assets, etc. GLM with Codex or OpenCode for the harness works great for that sort of stuff. You don't need frontier intelligence for this sort of thing, it's well understood, but tedious work.

**shaaaade**: show me on the doll where the open weight model touched you

**blaaarg123**: it's crazy to see how hard anthropic is locking their products down considering the competition is not that far behind for most use cases. That plus Dario is going to be anthropics downfall.

**Aboutplants**: The moat is only 6 months long, we keep having to learn this

**Joel_Mckay**: Another Shrek movie will be here by summer 2027. Market corrections tend to correlate with these movie releases. =3

**Apocryphon**: This is all very impressive but could this also show that, contrary to frontier lab hype over the last few months, so-called unsolvable problems aren’t what they’re cracked up to be? I know these are far from Millennium Prize problems, but, 65 of them?

**opello**: Do people talk about open problems as unsolvable? This seems like a peculiar take otherwise, because of the George Dantzig story. Or maybe a subtle commentary on the state of research mathematics and where human effort goes or has gone?

**SAI_Peregrinus**: Open problems are a distinct category from unsolvable problems. Unsolvable problems are those where it's been proven that no solution exists, e.g. "squaring the circle" was proven to be impossible in 1882. Open problems are those where a solution is unknown and were it's not known that a solution is impossible.

**Apocryphon**: The article seems rather fast and lose with the terminology: > Drawing from the research literature and consulting domain experts, we curated 140 explicitly posed, unsolved open problems And the rest of the article just refers to them as open.

**dare944**: I don't think any of the AI labs have solved an unsolvable problem.

**QuesnayJr**: There are lots of papers that say "Here's a question that we don't know the answer to." It doesn't automatically mean that they're hard.

**Somewhy**: > open-sourcing HyProver I think similar frameworks are used by OpenAI and Antproik, but they are not in the user space.

**psnehanshu**: What's "Antproik"?

**lsb**: What's most impressive is that they're only a 35 on the Artificial Analysis Intelligence index, and some of the models that they compare themselves to are triple the size (hy4 is 800b parameters, 50b active), and they _still_ found all this interesting stuff. I'd bet money that the newest local qwen models, with the right harnesses, could also find interesting new results in math

**aleqs**: The artificial analysis index is complete bullshit

**dahart**: Ignorant question: why? And what’s better? (Or are you suggesting it’s not possible to rank models?)

**pr337h4m**: Just a vibe, but a single number doesn’t seem to make much sense. Capability-specific benchmarks are far more informative.

**augment_me**: I use a collection, for benchmark tasks you can weigh many of them together: https://artificialanalysis.ai/ https://epoch.ai/eci?view=graph&tab=release-date https://arena.ai/leaderboard https://www.vals.ai/home https://bjin.github.io/go-codegolf-benchmark/#leaderboard Then I also have a local set of tasks that I use in my daily coding that are quite complex (for example implement numerically stable batch-invariant NVFP4 forward + backwards on a B300) with a bunch of tests. DeepSeek for me hits above weight for almost all implementation task compared to the public benchmarks. For prose and implementation/frontier optimization my N=1 contribution from the last 2 weeks is that the new Google models are cracked. Astra + Opus fail to improve certain things and reason from first principles where Neon does. Astra is a little bit better than Opus though for my tasks so I use that when Neon quota runs out.

**aleqs**: Why? Look at the people behind the company and where the money is coming from. It should be immediately obvious. It's also very obvious that they promote certain companies/models over others.

**nchmy**: I have no way to evaluate the benchmarks etc, but I was struck by how not long after deepseek and other Chinese models upended the industry, artificial analysis completely changed their scoring and suddenly deepseek etc were scoring MUCH worse than gpt, Claude etc

**aleqs**: Just look at who is behind this company and where their money comes from, it's so obvious. HN is filled with astroturfing bots these days promoting anthropic and openai (not talking about you).

**coliveira**: It only shows that who controls the benchmarks also controls the narrative. They can choose anything they want to be a benchmark, and they work with the US labs, so it is easy to find something where the US models are doing better and include it.

**CoolestBeans**: It might also suggest however that math proof is not a great barometer for reasoning ability.

**root_axis**: This would make sense since Lean does the heavy lifting in terms of codifying incremental progress across a swarm of agents. Most other problems don't have something like Lean to act as an automatically verifiable substrate for problem solving, thus they require more distilled intelligence to tackle.

**camdenreslink**: So we just need to convert all human problems to pure math problems, no sweat.

**koito17**: I hope this provides motivation for people to try using dependently-typed languages for more than just proof assistance. Probably the most common argument I hear against dependent types is "they are neat and all, but it's impractical to use for [mundane CRUD app]." That or someone mentions Rice's Theorem in passing and tries insinuating it's a waste of resources to maximize use of static analysis (especially strong, static typing) in determining program correctness. Lean is a bit of a lucky case because Mathlib has a decent history of development and has good coverage of undergrad-level algebra, combinatotics, number theory, etc. I know some people whose PhD theses involved Lean and mathlib, well before people tried using LLMs for coding.

**athrowaway3z**: > Most other problems don't have something like Lean to act as an automatically verifiable substrate for problem solving, thus they require more distilled intelligence to tackle. I see this take a lot, and to me it reads more like reluctance to entertain the idea of what the next decade may bring. Even before AI - we were already automating laboratories doing thousands of tests overnight. The speed and ease at which people can scale up custom solutions to automate more tasks is exploding. And in terms of difficulty i suspect the largest is that you need a lot more people to sign off, compared to spinning up a lean compiler. But that is a culture thing. Some will be running ahead. I suspect in 2 years this idea of math/code being especially 'easy' for an AI to solve will shift to an understanding that its mostly the limitation of giving it the right tools.

**__MatrixMan__**: I agree, but I'd go further and question whether most other problems are soluble in any amount of distilled intelligence. Sometimes you just need access to materials that you don't have, or a bigger particle collider, or enough patience to wait for some organisms to mature, or somebody who is willing to get dirty or do something dangerous.

**CoolestBeans**: Yeah if anything it demonstrates how critical verifiers are in capability . My current theory is that most capabilities are verification-bound not reasoning-bound.

**QuesnayJr**: It really doesn't do the heavy lifting. Frontier models would be just as good at math even if they didn't use Lean at all (and most of the solutions in the big OpenAI drop didn't come with Lean solutions). It's just that they are good at outputting Lean proofs, and we can check a Lean proof much faster than we can read a long mathematical manuscript.

**epolanski**: Formal verification is a set of (often orthogonal) tools.

**jmspring**: My wife was asking me about the recent issue with AI and cryptanalysis and the impact on everyday people (she uses her phone, avoids the computer if. Necessary). I mentioned that models are able to bring a lot of compute as well as find nuances that a human may not be able to. I agree reasoning about math problems might not be the best barometer of over all model capability (depends on what you are doing) - but they are helping in areas previously difficult to handle.
