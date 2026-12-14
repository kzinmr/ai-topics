---
title: "Opus & Sonnet keep breaking written rules in skills"
source: "Ajay Chavda (Hatamoto)"
url: "https://ajaychavda.com/blog/turn-off-superpowers-frontier-models"
article_date: "2026-12-14"
fetched: "2026-12-14"
type: clipping
hn_item: 50872677
sha256: c36f2b22ca3569e587d92aac5811dc5c8546c8f93963a8d0e2de13451ec024a0
---

# Opus & Sonnet keep breaking written rules in skills

Source: Ajay Chavda (Hatamoto)
URL: https://ajaychavda.com/blog/turn-off-superpowers-frontier-models
HN discussion: https://news.ycombinator.com/item?id=50872677 (233 points)
Fetched: 2026-12-14

---

## Article text (stripped HTML)

Opus & Sonnet keep breaking written rules in skills | Ajay Chavda 

 -->

 Skip to content 
 
 Ajay Chavda . 
 About Me 
 search 
 rss 

 Opus & Sonnet keep breaking written rules in skills

 2026-12-13 · 2 min

 If your coding agent runs a frontier model, uninstall Superpowers or other skills and keep only the checks that test the result.
 Randal Olson ran 42 real issues through Codex with three models, each with and without the plugin . Thirty came from the hard split of Longtail-SWE and twelve from SWE-bench-Live. With Superpowers, Sol solved 54.8% of them instead of 65.5%, and its median cost per issue rose from $0.75 to $2.19. Terra slipped from 56.0% to 53.6%. Only Luna, the weakest of the three, did better, going from 27.4% to 34.5%. Median runtime and cost rose for all three models. 
 Olson suspects the plugin spends effort telling a strong model "how to do something" it can already work out.
 My own logs agree
 I build Hatamoto with /pipeline, a set of agent skills much like Superpowers, plus shell scripts. Since 26 October a small extension has logged every tool call it blocked, and the count reached 3,787 by 13 December.
 Each block was a model breaking a rule already written in the skill text, for example a reviewer trying to edit code when reviewers are read-only, or the orchestrator pushing a branch it was told to hand to a gate runner. Opus and Sonnet broke our written process rules thousands of times in seven weeks. 
 The scripts is much better. The ship gate decides by exit code: tests green, a review file present, zero open P0 or P1 findings, screenshots that match the agreed mockup. It approved 869 runs for shipping with no person signing off.
 On a smaller model like Luna, Olson's numbers favour keeping Superpowers installed.
 I have not run his benchmark against /pipeline yet, and his test covers fixing one issue at a time, which is narrower than shipping a feature to production. His benchmark repository includes the scripts to rerun the comparison with your own skills.

 ← newer Company programming languages win. Hobby ones last. older → Decoding the hours I work from my git history 

 Get new posts by email. No more than one a week. 
 subscribe 
 
 Website 

 rss 
 
 this theme: ≤ 13.37 KB · 0 requests · 0 JS · 0 trackers ✓ 1 round trip 

 © 2026 Ajay Chavda · Hatamoto CMS

## HN discussion highlights

# turn-off-superpowers (item 50872677, 233p, 14c)

[jasongi] Anything in AGENTS.md, skills, prompts is merely a suggestion. If it is important a rule is not broken, it needs to be enforced through sandbox permissions and deterministic gates in the loop. I don't envy people who work on models or model wrapper features that would be constantly receiving complaints and bug reports about how a non-deterministic thing is acting non-deterministic.

[brainwad] Also even if the model were perfect at rule following, often people's prompts are full of internal contradictions, either within their own user rules, or conflicts between the user rules and the harness' system prompt.

[cyanydeez] And if youre in the cloud, the labs are never going to stop tweaking their system prompts so even if you find the "Mr. Burns" configuration of balanced gradients for you workflow, theyll upend it any time they want. Anyone stacking all these levels of indeterminism is just setting their own tormenr neus.

[topaz0] Maybe one day we'll invent a special language with prescribed syntax and semantics for specifying computations deterministically.

[rf15] it's nondeterministic stochastic association between tokens, even with a simplified understanding of the system you must conclude that adherence to your prompt is merely "likely".

[cromka] They're really shit at being run in sandboxes, it's an afterthought. They run completely unaware of how to shape the command to pass the sandbox, so they fail 9/10 times, say they can't reach the host and give up. And doesn't matter how many times you tell it it needs to check with its settings before shaping the command, it still makes the same mistake. After turning on sandboxing, I run into this about 30 times a day!

[jasongi] The best deterministic gates give instructions on what to do. Unfortunately the default instruction (especially with permission sandboxes) is some form of "permission denied" which is an implicit instruction to find a way to do the same thing that doesn't trigger the denial. I see this a lot with lint rules, you wonder why the LLM wrote code in a super weird way, and it turning out that the straightforward way triggered a lint rule that could be bypassed by writing the code differently.

[nextaccountic] I've encountered the opposite problem.. after encountering a sandbox, the agent looks for a way to undermine it, rather than work within it's bounds

[QuadmasterXLII] this might be a difference in how to sandbox, but my agents only rarely notice that they’re in a weirdly sparse vm

[embedding-shape] > They run completely unaware of how to shape the command to pass the sandbox What do you mean? They're not supposed to be the ones doing the sandboxing or interact with the sandbox, you are. You start a sandbox, with the agent inside, and for all it knows, that's your whole computer, is the goal. Not to use a skill or some exec_in_sandbox tool for the agent to use by itself via instructions.

[haraldwegner] Not just AGENTS.md and skills. Memory, retrieved context, whatever a context engine injects: it's all a suggestion, for every agent and every model. Training pulls the model back to what it was rewarded for. It hurts most with MCP tools that have a trained alternative. The agent knows grep and reading files from millions of traces, and your semantic search from one tool description. Offering the tool isn't enough. If you want it used, you have to enforce it.

[eli] And in fact those are all basically the same thing - text added to the prompt. The difference is mostly just in how they’re organized.

[jjordan0c] True, I've noticed it too, but it happens to me very rarely, because I often use hooks, so the agents don't have to remember to do certain things. For example, I have one that rewrites some commands before they run, and the agent doesn't even need to know about it. Claude maybe ignores rules a bit more than Codex. For important things I recommend hooks, so you can sleep a little easier. For less important ones, instructions are enough, and then you check what the AI did before confirming it. Don't tell me we're already tired of double-checking, it's literally the only thing left for us to do.

[Loquebantur] That's a very weird and very common misconception, AI would absolve you of everything important. If you had ETs arriving on Earth, capable of all kinds of wonders, would you let them do your business logic for you? How far exactly would your trust go? With today's LLMs, people trust based on very little experience, mainly because so many others do the same thing. They imagine, if anything happens, they wouldn't be alone.
