---
title: "Introducing GPT-6.3 Astra"
url: https://openai.com/index/introducing-gpt-6-3-astra
fetched_at: 2026-12-12T10:03:36Z
source: OpenAI News
tags: [blog, raw]
---

GPT-6.3 Astra Expanding what you can build with AI. Try GPT‑6.3 Astra (opens in a new window) Software and hardware engineering Software and hardware engineering Visual and audio intelligence Professional work Persistent mode Safety and alignment Pricing and availability Software and hardware engineering Visual and audio intelligence Professional work Persistent mode Safety and alignment Pricing and availability 
 
 We’re introducing GPT‑6.3 Astra, our new flagship model for your hardest work. It’s smarter, faster, and a better collaborator.

 GPT‑6.3 Astra sets a new frontier across coding, visual design, and professional work. Together, these advances unlock the ability to build things end to end that no model could before. On Terminal-Bench 4.1, GPT‑6.3 Astra scores higher than both Gemini 4 Neon and Claude Fable 5.2, at one-tenth of Fable’s cost per task.

 Benchmark GPT-6.3 Astra Claude Opus 5.5 Claude Fable 5.2 Gemini 4 Neon Vals Index v2.3

 Professional work 

 71.7% 

 $15.94 

 68.6%

 $24.93 

 70.4%

 $17.93 

 69.8%

 $7.36 

 AA Intelligence Index v5.0.2

 General capabilities 

 64.0

 $6.13 

 59.1

 $10.04 

 64.8 

 $26.54 

 61.5

 $6.44 

 Terminal-Bench 4.1

 Agentic coding 

 67.3% 

 $4.40 

 65.8%

 $14.30 

 65.8%

 $49.98 

 61.2%

 $5.82 

 FrontierCode-AA 2.0

 Agentic coding 

 48.4%

 $7.78 

 46.9%

 $13.46 

 48.8% 

 $43.37 

 44.4%

 $8.65 

 Vals Code Migration v1.1

 Agentic coding 

 89.6% 

 $46.77 

 80.5%

 $72.30 

 85.8%

 $68.68 

 75.8%

 $18.09 

 Terminal-Bench-Science 0.1

 Scientific research 

 78.9% 

 $10.28 

 63.3%

 $23.21 

 74.6%

 — 

 70.5%

 — 

 Harvey Legal Agent Benchmark-AA v1.1

 Multi-step legal tasks 

 17.5% 

 $13.22 

 4.2%

 $17.93 

 7.2%

 $39.84 

 5.8%

 $7.57 

 Julius DeepFinance

 Deal analysis 

 64.7% 

 $5.99 

 54.8%

 $8.63 

 62.0%

 $37.77 

 — Data Science (internal)

 Business data analysis 

 51.0% 

 $13.83 

 38.9%

 $15.74 

 43.5%

 $42.31 

 45.7%

 $5.24 

 At medium effort, a setting people more commonly use for day-to-day work, GPT‑6.3 Astra achieves the highest scores and the lowest cost per task across key benchmarks.

 AA Intelligence Index v5.0.2 Terminal-Bench 4.1 (AA) FrontierCode-AA 2.0 
 We’re increasing GPT-6.3 Astra usage by 3x compared to GPT-6.2 Astra for ChatGPT Plus, Pro, and Business users to put our frontier model within reach of more people, for more of their work. And in the API, we’re increasing the speeds at which we serve both standard and fast modes by 25%, making GPT-6.3 Astra our fastest frontier model to date.

 GPT-6.3 Astra is also a better collaborator—it communicates clearly, uses your context effectively, and better gets what you mean. Early testers especially appreciated how approachable it felt, even when working through complex ideas.

 And for the first time, Astra can perceive motion and sound directly. This allows it to understand how speech, audio, and action fit together, picking up on details that a transcript or still frames would miss.

 Software and hardware engineering 
 
 Internal designers and early testers found GPT-6.3 Astra’s frontend designs to be more stylistically creative and responsive. Across 855 website prompts, reviewers preferred the sites built by GPT‑6.3 Astra over those built by GPT‑6.2 Astra in nearly four out of five comparisons.

 Pocket Arcade Furniture store Online ice cream shop 
 GPT‑6.3 Astra is better at learning from how a team has built and tested similar features and following the project’s conventions. It’s also better at judging when to involve a developer. If a test won’t run, Astra is more likely to investigate and resolve the issue on its own.

 GPT‑6.3 Astra sets a new high of 89.6% on the Vals AI Code Migration ⁠ (opens in a new window) benchmark, which measures how well models can rewrite programs in another language without changing how they work. With a single prompt, an early tester used Astra to build a tool for bringing games to Apple devices. It translates shaders—the code behind visual effects like reflections on water—from DirectX and Vulkan to Metal, Apple’s graphics API.

 “ We put GPT-6.3 Astra in the hands of AMD engineers and asked them to use it on the challenging engineering workflows they use day in and day out. GPT-6.3 Astra handled demanding hardware tasks quickly and asked useful questions when it needed more context. This will certainly be a model we reach for in our daily engineering work.

” Alex Starr, AMD Corporate Fellow of Applied AI “ We’ve been seeing GPT-6.3 Astra be meaningfully more efficient than comparable frontier models, using almost half the tokens and less time to get to the same or even better results. In day-to-day work, it just feels like we’re getting more intelligence, faster and cheaper. It gets to the point directly and doesn’t mince words.

” Matt Lee, Sr. Staff Engineer, Datadog 
 Physical engineering 
 GPT-6.3 Astra sets a new standard for professional engineering capabilities across mechanical engineering, electrical engineering, and simulation. Astra can take on more complex engineering tasks and is better at seeing them through. Improvements in 3D visual understanding and engineering knowledge help Astra take on time-intensive tasks like converting 3D models into 2D technical drawings, laying out complex circuit boards, and working with dense assemblies. It’s also better at working across multiple stages of an engineering project, including running simulations and using the results to refine a design for greater efficiency and performance, as we recently highlighted in our work with Mazda ⁠ .

 Technical drawing PCB placement and routing Complex components 
 Visual and audio intelligence 
 Until now, our models have relied on tools to analyze recordings, for example by transcribing speech or extracting individual frames from a video. GPT‑6.3 Astra can process sound directly as tokens, much as it does text and images, allowing it to pick up on changes in a speaker’s tone and background sounds a transcript might miss. In video, Astra can pick up on movements too subtle to notice in still frames and understand how sounds line up with the action on screen.

 GPT‑6.3 Astra can also encode video frames together, a form of compression that uses fewer tokens than processing each frame individually. This makes video analysis faster and less expensive. To catch details it might otherwise miss, Astra can also decide when to revisit a few seconds of an hour-long video at a higher frame rate or listen again to a short exchange.

 LVBench tests how well models answer questions about hour-long videos. 

 We gave GPT‑6.3 Astra an AI-generated video of a tennis rally from a single camera angle behind the server. By listening for each racket hit and watching the movements of the players and the ball, Astra reconstructed the ball’s path in three dimensions, including a perspective view showing how high the ball cleared the net, and an overhead view showing where it bounced.

 Reconstructing a tennis rally The model used the sound of each hit and the motion of the ball in an AI-generated video to estimate its path in 3D. Astra added the yellow trail to the original video and created two new views of the same rally.

 Original video Perspective Overhead Play Pause 0:00 / 0:28 Off On Ball path Audio timeline Select a mark to replay a sound. Racket hits Bounces Shoe squeaks Player grunts Crowd Commentary Jump to 0.00s Serve and return 16.65s Wide return 23.25s The final exchange 
 1 of 5 “ OpenAI’s video perception stands out for how it combines visual reasoning with audio comprehension, from lip sync to speaker attribution and camera-motion analysis. We see real potential for creative and marketing professionals with this model.

” Hannah Elsakr, Global VP, GenAI New Business, Adobe “ We were impressed by how reliably OpenAI’s video perception answered tough questions about videos from our platform. It picked up details that matter to creators, from who said what to on-screen text and subtle motion. That’s the level of detail we’re looking for as we build video Q&A into Magnific.

” Agustin Rodríguez, Head of AI Tools, Magnific “ At Higgsfield, we believe AI can help creators and advertisers bring their ideas to the screen faster while keeping them in the director’s seat. In our tests, OpenAI video perception performed best at spotting details that only show up in motion, like a camera moving past a product label faster than viewers can read it. That means less time on routine edits and more time on creative concepts.

” Toktar Akhmetov, Head of Agentic Products, Higgsfield “ Our customers expect Fin Voice to pronounce their names and product terms correctly. In our two-choice English pronunciation test, OpenAI’s audio perception matched human judgments on 204 of 215 clips and got all 30 phone-compressed clips right. That could help us check those pronunciations across more calls without listening to every clip by hand.

” David Wardrope, Staff Machine Learning Scientist, Fin “ OpenAI’s audio perception in the Responses API makes it possible to evaluate voice agents at the audio layer. Most evaluations still rely on the transcript, which can miss talk-overs, long silences, tone mismatches, and background issues that are clear in the recording. Evaluating those moments directly from the audio is a big step up from transcript-based testing.

” David Zhao, Co-Founder and CTO, LiveKit Adobe Magnific Higgsfield Fin LiveKit Adobe Magnific Higgsfield Fin LiveKit 
 Creating and communicating with video 00:00

 GPT‑6.3 Astra is our best model yet for accelerating creative work, with higher-quality outputs in domains like marketing, design, gaming, and entertainment. This model is substantially better at creating and editing videos and animations—improvements in visual reasoning and coding help it follow a storyboard more closely, create more natural movement, and make precise changes to a scene according to your vision. It’s able to create vivid worlds with a cohesive story, pacing, and dialogue, enabling more people to bring their vision to life.

 At OpenAI, our product teams have been using 6.3 Astra to take ideas end-to-end from message to functional prototypes to narrated walkthroughs, while marketing teams have used it to bring storyboards to life.

 Professional work 
 GPT‑6.3 Astra can solve more difficult problems across disciplines and complete assignments to a higher degree of polish. It’s better at keeping track of important details over the course of a long project and connecting information across documents, images, video, and apps like Slack.

 GPT‑6.3 Astra handles complex investment banking and financial modeling work more reliably. It shows stronger judgment in identifying what drives a company’s performance, spotting subtle patterns across financial documents, and explaining what they mean for investors.

 It will also power Astra for Law ⁠ , which pairs the model with specialized instructions and search tools to help legal professionals find relevant case law, draft briefs, and conduct legal research.

 1 of 4 “ Solving real-world problems in Ramp Inspect often means connecting what’s written in documents and specs with what we see in photos and video. On our new benchmark, OpenAI’s GPT-6.3 Astra ranked first, with 5x the token efficiency of the nearest competitor. What impressed us most was that, without being asked, it created a short video walking us through the solution step by step.

” Anton Biryukov, Director, Applied AI “ GPT-6.3 Astra has been a monster for content generation and is the biggest leap in quality we’ve seen so far. Testing it against other models, it’s not just passing the benchmarks on quality, it’s super efficient with token consumption.

” Daniel Vogel, Chief Operating Officer at Epic Games “ GPT-6.3 Astra is a big step up from GPT-6.2 Astra. It brings back what I love about OpenAI’s models: they’re fast, reliable, inexpensive, and action-oriented. They get to the point and do the work. Astra brings that back in a way I’m thrilled to see.

” Dan Shipper, Co-founder and CEO, Every “ GPT-6.3 Astra showed improvement in information recall on longer horizon tasks. Compared to prior models, it was more comprehensive in picking out nuanced fact patterns in workflows in investing and private credit

” Adithya Ramanathan, Head of Applied AI, Hebbia Ramp Epic Games Every Hebbia Ramp Epic Games Every Hebbia 
 Persistent mode 
 With GPT‑6.3 Astra, we’re introducing persistent mode in Codex and the Responses API. Persistent mode gives Astra more time to work on a single request than it would typically spend, even at max effort. It can work independently for hours, sometimes for more than a day, questioning its assumptions and using what it learns from each attempt to improve the next.

 For an animation, Astra can build a custom renderer and fine-tune the lighting until it looks perfect. For a game, it can simulate thousands of playthroughs to find and resolve sudden spikes in difficulty.

 We see the benefits of that extra time on two of our hardest internal evaluations. Given up to 24 hours per problem, GPT‑6.3 Astra in persistent mode scored 78.5% on a set of difficult mathematical research problems that were open when first posed, up from 67.3% at max effort. On our KernelGen 1P benchmark, which tests the ability to write correct, high-performance kernels for custom AI hardware, it scored 76.5%, up from 60.8% at max effort.

 Safety and alignment 
 We’ve expanded our safety evaluations and updated our safeguards to deploy GPT-6.3 Astra and its new capabilities.

 Since GPT-6.3 Astra can natively understand audio and video, we’ve adapted how we evaluate and safeguard these inputs. Our safety checks review transcripts of audio and video uploads, and selected video frames for biological and cyber-specific risks.

 GPT-6.3 Astra meets the same thresholds as GPT-6.2 Astra under our Preparedness Framework ⁠ : Critical for cybersecurity and High for both biological and chemical capabilities and AI self-improvement.

 GPT-6.3 Astra performed similarly to GPT-6.2 Astra on most of our alignment evaluations. We trained GPT-6.3 Astra to be more helpful and better at working through obstacles. In testing, it completed more tasks when alternative approaches were permitted. However, in some evaluations, it was also more likely to continue past warnings or take actions beyond what the user had asked it to do. These regressions were primarily in lower-severity behaviors.

 We’ve also improved GPT-6.3 Astra’s ability to distinguish between disallowed and allowed requests. In our evaluations of challenging prompts, it achieved a lower rate of unnecessary refusals while handling requests for disallowed content safely at a similar rate to GPT‑6.2 Astra.

 For cybersecurity requests, our safeguards may still block legitimate work more often than we intend. We’ll continue to calibrate these safeguards to minimize unnecessary disruptions. Individual security researchers can express interest in joining the Daybreak Blue alpha for GPT‑6 Astra ⁠ (opens in a new window) as we prepare to bring more capable models to more of the security community.

 More information can be found in our system card ⁠ (opens in a new window) .

 Pricing and availability 
 GPT‑6.3 Astra is rolling out starting today in ChatGPT and Codex for all Plus, Pro, Business, Edu, and Enterprise users, as well as in the API as gpt-6.3-astra . In the API, prices per million tokens are unchanged from GPT-6.2 Astra ($8 for input, $0.40 for cached input, and $40 for output, all per million tokens).

 We’re rolling out audio and video understanding with GPT‑6.3 Astra in ChatGPT and Codex. To get started, simply drop in a video or audio recording and ask Astra a question about it. Developers can also access audio and video understanding capabilities through the Responses API and the Agents API.

 You can enable persistent mode in your Codex settings.

 2026 Author OpenAI
