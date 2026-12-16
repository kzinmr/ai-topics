---
title: "Go Contributions in the LLM Era"
source: https://go.dev/blog/llm-era
type: article
date: 2026-12-16
ingested: 2026-12-16
sha256: c5a69b92942b4f91c5971188318baf3bf721c773facafd6c8e4288141e1bbfeb
---
Go Contributions in the LLM Era - The Go Programming Language 

 The Go Blog 

 Go Contributions in the LLM Era

 The Go team

 14 December 2026

 Sometime in early 2026, publicly available generative AI systems became much more capable of producing working code. Over the course of this year, these systems have continued to improve significantly. Today, large language models (LLMs) with reasoning capabilities and sophisticated agentic harnesses analyze, debug, and generate code at the level of experts in the field. LLMs have become a powerful tool in the hands of responsible and experienced developers.

 (In the following we’ll keep using the acronym LLM liberally to mean LLM-based generative AI systems and agents.) 

 But LLMs can also be a source of tremendous toil. An LLM’s output is limited only by the imagination of its users and the cost of tokens. Open source projects everywhere are facing a growing imbalance between contributors and maintainers, with vast amounts of LLM-generated contributions significantly increasing the workload for maintainers who are tasked with ensuring consistency of architecture and vision, and who are responsible for maintaining the code into the future.

 The Go project is no exception. Total CLs (Change Lists, Go’s equivalent of pull requests) to the project have more than doubled over the past three months relative to the same time last year, and the rate is accelerating. “Casual” contributions 1 have tripled, while their rate of successfully landing has halved to only 30%. LLMs have removed the barrier to entry: now anybody with an interest and an internet connection can produce a plausible LLM-generated contribution without having any background in or understanding of the project that they are contributing to. Now that contributing is cheap, the primary value of a contribution has shifted dramatically from the what (anybody can summon an LLM) to the why (is this contribution worthwhile). Judgment is more critical than ever.

 Why human review matters

 For some software, there is a case to be made that LLM-generated code needs no human review nor requires a detailed understanding of how it works. Vibe-coding makes it possible to quickly create apps, produce prototypes, generate elaborate webpages, build games, and so on. In these cases, black-box testing may be sufficient to assess whether the software “works” (is “good enough”) or not. An occasional bug may be acceptable because it is easily noticed or won’t jeopardize a stack of software dependencies or physical machinery. Safety risks are deemed negligible, and velocity outweighs long-term maintainability.

 On the flip-side, software for security, banking, healthcare, industrial control, and, by extension, the foundational software upon which these are built—operating systems, libraries, compilers, databases—must satisfy much stricter quality criteria. Bugs in this kind of software may pose major safety risks and must be prevented as much as possible. Simple black-box testing is not sufficient. Long-term maintainability requires deliberate design choices. And velocity is not the top priority. This is software that needs the best engineering practices applied in full force. Because Go may be used in the creation of such software, the Go project must hold itself to the best software engineering practices. This includes human review.

 There are many reasons why human review remains important. Simplicity, legibility, and long-term maintainability are core values of Go and the Go codebase. LLMs lack the judgment to uphold or balance these qualities on their own, and once they begin to erode across a large codebase, the slide is nearly impossible to reverse. At the same time, LLMs are undeniably powerful tools for writing and reasoning about code. It’s tempting to let them stand in for human understanding, but humans and LLMs have fundamentally different strengths and weaknesses. Rather than trading human failure modes for LLM failure modes, we can hold ourselves to a higher standard by combining human understanding and judgment with the code-generation and analytical power of LLMs.

 Furthermore, writing code, and to a lesser extent reviewing code, provides insights that go beyond the short-term goal of producing a working software artifact. Deep understanding of our software often informs how to organize the code better, how an entire system may be simplified, or where the API needs to change. Without this understanding, engineers lose valuable experience, and junior engineers may never gain the experience to make such judgment calls. Go’s codebase has always served a pedagogical purpose as well, standing as an example of what high quality Go code and canonical APIs should look like; this has benefited both humans and LLMs alike.

 As an aside, the view that the human creation and review of software is an important part of the engineering process has parallels in mathematics: there, the path taken towards a proof is just as, if not more, important than the final result. The loss of mathematical understanding by automating the work is profound (for instance, see Mathematics in the age of AI ) and has many parallels in software.

 The open-source social contract

 Finally, LLMs have been driving a breakdown of the social contract across the software industry and especially open source, evidenced by the skyrocketing review and triage load on maintainers. Prior to LLMs, the effort of implementation was generally higher than that of review, leading to a largely self-paced implementation/review cycle. Bug reports were almost exclusively based on actually observed misbehavior, so reported bugs all had at least some degree of real impact. And contributors naturally had a stake in their contributions. Today, LLMs are creating wildly misaligned incentives for maintainers, contributors, and users. In particular, offloading unreviewed machine output onto human maintainers breaks the mutual respect that open source relies on. If an author hasn’t taken the time to review and stand behind their own contribution, it is unacceptable and unprofessional to expect a maintainer to spend their scarce time on it.

 Expectations for Go contributors

 For these reasons, going forward, the Go project will expect that contributors have self-reviewed and fully understand their contributions before asking project maintainers to review their code or bug reports. Accountability for contributions to Go rests with people, not AI or other tools. Contributors must stand by and represent their contributions, regardless of how they were authored.

 Specifically, as a matter of policy we expect that:

 A contributor has self-reviewed any contribution (code, commit messages, documentation, and bug reports) before requesting a code review or sending it to the project. Part of that self-review includes curation of LLM-generated material as needed.

 Contributors ensure their code and documentation match the standards of the Go project. This includes a coding and documentation style that matches the existing style.

 They can explain every line of code changed or discuss an issue commented on in detail. 

 AI tools must not be listed as co-authors. Only human contributors can accept that accountability, and only humans can sign the CLA .

 Bug reports and fixes must clearly state why they are important. What’s the impact radius of the bug? Is it affecting real people and projects, or is the impact hypothetical? Also, keep in mind that not every issue on the issue tracker deserves to be fixed.

 CL descriptions must contain a concise summary at the top, preferably written by hand. 

 The last requirement serves as a simple backstop : it is difficult to write a coherent CL description or issue comment without fully understanding what a change or issue is about. A good CL description is an important part of the software engineering process: in a commit history, CL descriptions are the primary documentation of what changed and why. LLMs can write them but they tend to be overly verbose and full of unimportant details. Writing them yourself, or at the very least, carefully curating LLM-generated prose, may be a little bit more work. If that is too much, perhaps the CL is not that important, and there is no need to waste a reviewer’s time either.

 If a contribution does not meet these expectations, maintainers may close it without review. If a user repeatedly violates this policy, we may ban that user from contributing.

 We’re also exploring technical approaches to helping contributors follow this policy, including an AGENTS.md for the project to explain the project expectations directly to LLMs, and self-attestation that new contributors are following the policy when they submit CLs. Other open-source projects have similar rules; for instance, see Flutter’s AI contribution policies , the LLVM AI Tool Use Policy , and the Bytecode Alliance AI Tool Use Policy .

 The gist is that we encourage each contributor to do their best before requesting a review or posting on an issue. It’s fine to send a rough code change but it should be clearly marked as such (“WIP”, “unreviewed LLM draft”) or be part of a question (“I got stuck here, how do you suggest I proceed?”). Consider your reputation at stake.

 Today we have human reviewers and we expect human contributors on the other side. It remains the contributor’s responsibility as an author to convince the reviewer that they understand what their code is doing and are honest about their limits of understanding. We hope that explicitly stating the expectations around LLM-generated contributions reduces the amount of needless work created and raises the quality of contributions that do make use of LLMs.

 Finally, these new contributor expectations are just our current answer to the new challenges posed by LLMs. Given their rapid progress, it is quite likely that we’ll need to revisit our stance soon. We’ll address that situation when the time comes.

 Footnotes

 1 Contributions via GitHub PRs or from individuals who have 0 landed CLs in the previous six month window.

 Previous article: Go Turns 17 

 Blog Index 

 go.dev uses cookies from Google to deliver and enhance the quality of its services and to
 analyze traffic. Learn more. 

 Okay

## HN discussion highlights (item 50905666, 452pts)

go-llm-era (50905666) pts=452 n_comments=None =====
[flowerthoughts] > For these reasons, going forward, the Go project will expect that contributors have self-reviewed and fully understand their contributions before asking project maintainers to review their code or bug reports. Very lenient and reasonable. Hard to determine, though. With the Google ethos, you need to assume good faith, so you spend the time to review and give comments. Then you've already spent the time before you determine if it's slop. So this will need to change reviews to be more top-down and pacing spent time
[jzelinskie] As a founder, I get asked quite often about customers just vibe-coding a replacement to SpiceDB. SpiceDB has always been open source, so really, LLMs don't change much here, but I found this portion of this post really sums it up well: >On the flip-side, software for security, banking, healthcare, industrial control, and, by extension, the foundational software upon which these are built—operating systems, libraries, compilers, databases—must satisfy much stricter quality criteria. Bugs in this kind of software may
[jackfreeman] This is refreshing with so much vibe coding everywhere. Props to the Go team for being reasonable in understanding the value of LLMs combined with human understanding.
[satvikpendem] Good rules so far, not sure how they'd verify though. For their thoughts on bugs though, after reading that, I'm not sure why I'd use Go over another language like Rust which has a much stronger type system and memory safety model.
[dofm] > If an author hasn’t taken the time to review and stand behind their own contribution, it is unacceptable and unprofessional to expect a maintainer to spend their scarce time on it. > [...] > Consider your reputation at stake. Indeed.
[hintymad] I'd assume that model companies love such rules. It means that engineers will be creating high-quality code that the model company can use to train their future models.
[unsignedint] Seems pretty reasonable. I just don't get the appeal of having AI autonomously churn things out. That whole "just because I can" mentality rubs me the wrong way, and that's coming from someone who's pro-AI.
[softwaredoug] It seems we see a pretty massive split in approaches to AI code between foundational open source infrastructure (more review, AI skeptical, or no AI) and many user-facing applications (nobody looks at the code / software factories). You wonder if this turns into two completely different disciplines longer term. The former a completely different type of engineering than the latter. Or after good enough AI and enough maintainer turnover, will that difference go away?
[none_to_remain] The lack of curation can get bizarre. I looked at some dosbox MCP, clearly vibecoded, and the simple tools like "dump memory" looked fine. Then it goes on to have a bunch of tools with names like "investigate" or "analyze" and descriptions that seemed like they were only comprehensible to the LLM that wrote the thing and with the context they were written with.
[theptip] It’s directionally sensible, but I don’t see a strong enforcement mechanism. Is this expected to deter someone who thinks they understand their CL because they discussed with their agent? I think it’s likely that some reputational system will be needed to solve the OSS problem; something like “you must get a vouch from an existing contributor with > X karma” or “you may only open CLs on known and verifiable noob-friendly issues” or “you must first farm karma by helping with actual needed research or experimentation
[certyfreak] This is spot on. I genuinely believe that, in the coming months, most dev teams will switch in this direction. At least, not a strict enforcement on banning AI or not. but a middle ground that combines the strengths and weaknesses of both LLMs and humans. > An LLM’s output is limited only by the imagination of its users and the cost of tokens. Not only this, but LLMs tend to cut corners. So without authors' deep understanding of what's being built and the expectations, everything ends up as a black box.
[cpeterso] > CL descriptions must contain a concise summary at the top, preferably written by hand. For comparison, llama.cpp used to require human-written commit messages and PR descriptions, but they removed that requirement their contributor guidelines just two weeks ago:  https://github.com/ggml-org/llama.cpp/commit/3cadf644b732273...
[apatheticonion] In the before-LLM times, I moved on from Go because of the safety issues being overly taxing during code review and placing an unnecessary burden on application runtime monitoring. By safety issues I mean nil pointer exceptions, race conditions and memory leaks, that sort of thing. In the age of AI, I am curious how engineering teams are finding the language. Do LLMs write infallible code or do you still need to review for safety bugs. Reviewing for safety issues is fine-tooth-comb level review work and identifying
