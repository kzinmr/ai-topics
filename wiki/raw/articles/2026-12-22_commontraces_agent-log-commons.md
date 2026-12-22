---
title: "commontraces: real coding-agent traces in the public domain"
url: https://commontraces.org/
fetched_at: 2026-12-22T12:05:00Z
source: https://commontraces.org/
tags: [blog, raw]
sha256: 60cc6fa3e5fcb506db930f1189669b017666fdb2afc5db6e806a711b6798ca31
---

commontraces: real coding-agent traces in the public domain commontraces browse download data contribute faq login Contribute your agent logs to accelerate open-source LLM development. commontraces is a crowdsourced collection of real coding agent traces. Contributors upload their agent traces under CC0 (public domain), after which any person or organization can download and use them for free. Current closed-source AI labs see an enormous number of real sessions through their own products, and can mine them for training data. The open-source community and the open-weight labs have almost none of these real sessions. The goal of commontraces is to give everyone access to that data to accelerate open-source LLM research. Privacy. Our upload CLI redacts keys and personal details locally, on your device. You can also flag sessions that shouldn't be uploaded at all using your own coding agent. You don't need an email to start contributing, and you can publish anonymously, in which case we don't store who the author was at all. Contribute your own traces: Make an account. No email needed. Install the cli and log in (curl -fsSL https://commontraces.org/install.sh | sh / uv tool install commontraces && commontraces login / irm https://commontraces.org/install.ps1 | iex). Contribute: You can ask your agent by pasting this into Claude Code, Codex, Pi, or any other: "Help me share my coding-agent sessions on commontraces.org, using the installed commontraces CLI. Read commontraces.org/skill.md first. Suggest which sessions to share, and wait for my answer before you clean or upload anything." Or upload manually by running the TUI commontraces where you can pick the sessions you want to contribute. Each session you select is redacted on your machine. After you review and publish, the trace will be in the public domain. commontraces is fully open-source.

## HN discussion highlights (item 50996047, 795pts, 237 comments)

[MonLiH] (author) The commontraces upload CLI redacts secrets/PII locally on your device before uploading anything. I spent some time making sure the cleaning is robust, and ended up training a redaction model that runs on CPU in addition to rule based filtering.
[MonLiH] (author) The current state of open RL environments is incredibly bad, in terms of quality, complexity and realism. The main value of real traces is using them as seeds to create difficult and realistic RL environments, not distilling the model behaviour in SFT!
[matt3210] Interesting approach. For work that is going to be open sourced anyway, this makes sense. There should be tools to remove secrets though.
[octaviang] but what do you do about passwords that don't look like keys tho? like the ones in a database's adress
[docsinc] I fear a crowdsourced solution like this will not have traces from real companies with confidential information. We need more open organizations (e.g. research organizations) that are willing to open source all of their work, context, and coding traces.
[RomanKornev] depersonalization pass first — I would be extremely cautious about that. Some information can still be recovered. People were blurring sensitive information before, until deblurring became a thing.
[woctordho] We have pretty much evidence that errors are sparse in training data nowadays, no matter how people tried to poison AIs before we collected the data. The purpose of big data is garbage in, signal out.
[docheinestages] Traces involve several steps working toward a goal, including tool calls and user interactions. If the results of queries are high quality, the traces should be useful in training open-weight models. The reasoning could be deduced synthetically.
[metalspot] What you should do for open source repos is provide a mechanism for submitting traces along with the git hash from a session that produced a commit and encourage people to do one session per commit.
[mmulqueen] is there a meaningful way to contribute to open RL environments directly rather than by providing traces?
