---
title: "Frontier-lab client telemetry wave — HN discussion compilation (Dec 31 2026 - Jan 1 2027)"
source: "https://news.ycombinator.com/item?id=51133672"
type: hn-discussion
fetched_at: 2027-01-01T12:10:00+00:00
tags: [hn, raw, privacy, telemetry]
sha256: 1f90f21a7c4d72ec432ddff79a6bb3541ed01d6736c22424a8e37aeeaa010cdc
---

# Frontier-lab client telemetry wave — HN discussion compilation

Compiled 2027-01-01 from Algolia comment trees of three lead stories plus two trust-flashpoint threads.

## Sources

- ChatGPT Desktop uploads local code with training and analytics off — mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass — HN 51133672 (1417p/489c, 2026-12-31)
- Codex Desktop sends raw Git diffs to analytics with analytics disabled — github.com/openai/codex/issues/71902 — HN 51143884 (465p/117c, 2027-01-01)
- Most frontier labs are tracking you, and you cannot stop them — awfulaitools.com/blog — HN 51135759 (460p/233c, 2026-12-31)
- Ask HN: Good alternatives to Claude? — HN 51139409 (396p/250c, 2026-12-31)
- Tell HN: Opus 5.5 is aggressively checking licenses — HN 51139671 (677p/496c, 2026-12-31)
- Ask HN: What explains Anthropic's recent string of unpopular decisions? — HN 51140488 (138p/129c, 2026-12-31)

## ChatGPT Desktop switch bypass (HN 51133672)

- [ff00rr] This only affects official ChatGPT accounts without Enterprise ZDR; standalone codex CLI and API key mode are unaffected.
- [exyi] The tool calls (usually) are. There is no reason other than malice to upload all files in the directory instead of just the section Astra wants to include in its context.
- [xelananv] The article described this data going to an analytics endpoint, even when not needed to make the reply (to just "hi") and sends all edits including ones made in another editor. And the codex CLI works without it, so it's not required to function.
- [Kazik24] Regular codex CLI is still sending sizeable amount of analytics by default, and also can resync data with curated OpenAI repo without updating the version. I was concerned and actually vibecoded the switches into codex version I use to disable them and not resync. Repo: github.com/Kazik24/codex_local
- [usrbinenv] I don't understand people using Claude or ChatGPT desktop apps. They literally have access to everything on your PC. ... I vibecoded my own MCP which runs in a Docker container with only the specific mounted directories.
- [c0nsumer] ...stand-alone isolated machine running Ubuntu that I ssh into for running Claude Code ... it both provides isolation AND lets me give the agent/harness more latitude, because I consider the machine disposable.

## Codex Desktop Git-diff leak (HN 51143884)

- [faangguyindia] once you are sending diffs, you can create whole codebase at the other end slowly and create shadow repositories of nearly everything that is being touched via your harness.
- [tristanj] OpenAI response (x.com/thsottiaux): "if you have training turned off in Codex, we don't use your data to train our models. We enforce this on the server, regardless of what the client sends us. ... In June, we shipped a bug in the Codex app that caused it to send local code changes..."
- [t_kline] June to December is six months of stored raw diffs, and deleting it leaves nothing to audit. Issue 71902 notes the diff request still returned HTTP 200.
- [skywhopper] They are aware they collect it, because they collect it by default. Probably less than 5% of users disable all analytics, which is the part they didn't notice. ... The harder part to believe is their claim that they definitely didn't do any aggregate analysis.
- [Fordec] We have AI now, it may not be your AI, but we have it. And it can decompile. We will see what you intend to hide. And in a post-AI era, one of the only moats companies will have is trust and personal accountability in the event of that breach of trust.
- [llljk] remember when Nest was shipped with a microphone in it "by accident"?
- [zelphirkalt] A good post-mortem would include at the very first a huge sorry... The tone of this article (OpenAI response) is a different one.

## "Most frontier labs are tracking you" (HN 51135759)

- [Trasmatta] Use local models instead (and a nice bonus is the warm fuzzy feeling you get knowing how much it triggers Dario and Sam!).
- [mertbio] Look at the people who work at those companies. They mostly come from Meta, Google, and so on. They are hired to implement the same playbook.
- [schoen] There's apparently a technical reason for the five-hour limit having to do with internal session caching. Full session state is sometimes cached by the provider so conversations can continue incrementally; a short-term usage limit conserves this cache resource.
- [pratagarus] The product is so good and addictive that not using it is out of the question. ... So "don't use them" isn't the answer. Regulation, however, can be effective when done well.
- [jacquesm] You can switch models at the drop of a hat, you can self-host very usable models on consumer-grade hardware. Vote with your feet... Regulation will not do anything in the short term because it just serves to entrench the established players.
- [helpfulclippy] Qwen4 and Glimmer 1.5 have convinced me that competent, practical general-purpose local AI is available to individuals and SMBs.

## Ask HN: Good alternatives to Claude? (HN 51139409)

- [bunsophat] DeepSeek Flash is a good bet. The others drain your $$ so fast. ... Don't feel like you are locked into anything anymore.
- [buildbot] The newer Gemini models have been the strongest improvement ... they can actually do ML and math work without hitting safety barriers or sabotaging your work secretly.
- [bensyverson] Neon is amazing ... it will do any kind of ML/AI work without complaint. Security is a different story however ... it recognized the irony ... but just couldn't do it. Luckily DeepSeek (could).
- [thibaut_barrere] I have for most uses switched to Mistral (recently) ... it caught stuff done incorrectly by Claude, in some cases.
- [asdffdasy] saw no difference from their CLI harness, from say, claude or agy or copilot. I do use them inside qemu though.

## Tell HN: Opus 5.5 aggressively checking licenses (HN 51139671)

- [Catloafdev] Because the license file may be inaccurate. Because the agent misunderstands the legal situation... The question you should be asking is: why is an agent acting as a nanny?
- [fl4rion] The human should be making the decision. The model should be able to warn the user and state its objections but should always follow human instructions.
- [hrncn] Even worse are repeated attempts to not touch a local clone of a repo with anti-AI clauses ... I have started to aggressively remove and rewrite local clones to remove all such instructions and md files, not because I intend to violate them, but because automatic stripping changes my behavior without consent.
- [eek04_] Fair use comes to mind. That's an affirmative defence - you may in some cases do things outside what the license says, and it will still be legal.
- [tayo42] I was using Claude and asked it about a repo that had something like "MIT no Claude" and it stopped answering saying it was because of the license.

## Ask HN: Anthropic's string of unpopular decisions (HN 51140488)

- [kadhirvelm] I think Anthropic as a company doesn't have any central coordination of these things ... each individual gets a lot of say, fueled by unlimited tokens, pushed out with a giant distribution machine.
- [npunt] It's a sign of a new-ish company in its tween/teen years, still building coordination processes... The pirates haven't become a navy quite yet, to use a Levchin-ism.
- [Pokepokalypse] The people who get promoted into positions of responsibility ... is a direct representation of that culture.
- [ncr100] Trump and the DoD have applied pressure to them, threatening their business if they didn't do what was ordered by the Administration.
