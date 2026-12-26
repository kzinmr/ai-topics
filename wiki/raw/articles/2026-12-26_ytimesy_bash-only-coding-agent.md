# Bash is the only tool a coding agent needs — ytimesy (25 Dec 2026)

Source: https://ytimesy.com/blog/bash-only
HN: https://news.ycombinator.com/item?id=51055600 (104 points, 103 comments, posted 2026-12-26)
Author: ytimesy (times blog). Capture: primary server-rendered (Chrome UA). Confidence: medium (single-author controlled experiment, 10 synthetic tasks, one machine).

Bash is the only tool a coding agent needs — 12.25.26

Most coding agents give the model at least four tools for working with files: read, write, edit and bash. ytimesy's agent has other tools too: code mode, where the model writes a small program that calls its tools, plus tools to view images, open web pages, keep a plan and start other agents. This post compares bash with read, write and edit.

The first three were there for a good reason. Earlier models were bad at editing through a shell. They broke quotes, botched sed and rewrote whole files to change one line. So when GPT-6.3 Astra and Opus 5.6 came out, the author wanted to see if they even need those tools anymore. Findings:

- All 240 runs passed, with the tools and without them.
- 20 to 38% fewer input tokens with only bash, and fewer on every one of the ten tasks.
- Nobody used read. Not once in 120 runs where it was available.
- In real work, Opus 5.6 never used the edit tool on code. It used bash.

The test: ten small tasks that go after what used to break — nested quotes, backticks, tabs in a Makefile, Windows line endings, near-identical blocks. Each has a hidden check that runs the code and fails the run if any other file changed. Four models did every task three times with all four tools, and three times with only bash. Same agent, same prompts, same machine; only the tool list differed. With only bash, the tool description was: "bash runs shell commands; read, create and change files with it too."

Every run passed (average per run, all four tools -> only bash, medium reasoning effort, list price):
- GPT-6 Astra: 24,091 -> 14,899 input tokens; 5.6 -> 4.0 steps; 36 -> 30 s; $0.100 -> $0.079
- GPT-6.3 Astra: 18,360 -> 12,368; 4.8 -> 3.5 steps; 29 -> 23 s; $0.141 -> $0.107
- Opus 5.5: 25,674 -> 20,398; 3.9 -> 3.7 steps; 20 -> 20 s; $0.046 -> $0.043
- Opus 5.6: 21,064 -> 16,945; 3.3 -> 3.1 steps; 15 -> 15 s; $0.049 -> $0.045

Given all four tools, models still picked bash (tool calls in the 120 runs where all four were available; read/write/edit/bash):
- GPT-6 Astra: 0 / 12 / 26 / 100
- GPT-6.3 Astra: 0 / 0 / 38 / 86
- Opus 5.5: 0 / 0 / 14 / 82
- Opus 5.6: 0 / 12 / 2 / 70

GPT still reached for edit when it was there. When it wasn't, it did the same edits through bash, passed the same checks, and finished in fewer steps. Fewer tokens on all ten tasks — biggest gains: change 2 of 40 near-identical blocks -44%, shell script and Makefile -40%, settings file -34%, quotes and escapes in a regex -28%.

## HN discussion highlights (item 51055600, 104pts)

- [nextaccountic] "That's the point, right? If you have a shell you actually have all tools you may ever need."
- [andai] "A bunch of bash tool usage I've noticed just ends up being one-off Python scripts, so I just added a Python shell... You can do basically all of that with bash (including the agent itself!), it seems to be a matter of efficiency or ergonomics."
- [Gigachad] "I think part of the reason for all the tools is because it's far easier to manage permissions vs bash."
- [542458] "my agents run all their commands in a sandboxed FS with no network, but I still want to give them git access - but only certain operations... so I end up building a git tool that lives outside the sandbox."
- [r_lin89] "The test catches stray edits after a run finishes. Blocking them beforehand over a shell means sandboxing the process or guessing what a command string will touch."
- [gf000] (on the "$3 VPS root" counterpoint) "That doesn't prevent uploading your private data to God knows where, or causing trouble with remote access (e.g. removing a git repo). So not a complete solution."
- [taosx] "What about apply_patch, last I tested on gpt 5.x I remember apply_patch was doing much better than edit, read, write." — [hkpatel] "I tested it on GPT 6.1 Sol in October against read, edit and write and it came about even... as the models get better they require less hand-holding."
