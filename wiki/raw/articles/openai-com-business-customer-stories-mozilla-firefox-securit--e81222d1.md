---
title: "How Mozilla used GPT-6 Cyber to find 146 Firefox bugs"
url: https://openai.com/business/customer-stories/mozilla-firefox-security
fetched_at: 2026-12-12T10:03:36Z
source: OpenAI News
tags: [blog, raw]
---

December 11, 2026

 How Mozilla used GPT‑6 Cyber to find 146 Firefox bugs Mozilla built an agentic GPT‑6 Cyber workflow that found 146 Firefox bugs in about three weeks, including 17 high-severity issues.

 Contact sales Company size: Enterprise Region: North America Industry: Technology Products: Daybreak, Codex 146

 Bugs found in about 3 weeks of live testing

 ~8x

 Bugs discovered and fixed across Mozilla’s security program in 2026 compared with 2025, as reported in October

 17

 High-severity bugs within the 146 findings

 Share Finding and verifying vulnerabilities with GPT-6 Cyber Finding and verifying vulnerabilities with GPT-6 Cyber Architectural hardening and variant scanning Finding and verifying vulnerabilities with GPT-6 Cyber Architectural hardening and variant scanning Mozilla used GPT‑6 Cyber to identify new vulnerabilities in Firefox, a browser it had spent decades hardening. In about three weeks of testing on current Firefox code, Mozilla reported finding 146 bugs, 17 of which were high-severity. 

 The team built an agentic workflow around GPT‑6 Cyber to inspect Firefox code, test suspected vulnerabilities with Mozilla’s fuzzing tools, and produce reproducible test cases and suggested fixes. Verified findings move into Mozilla’s engineering review process, where browser engineers assess the evidence, develop the final patches, and have another engineer review them before they are merged into Firefox’s codebase. This process turns validated findings into security improvements that protect Firefox’s millions of users. 

 “Every vulnerability we fix makes Firefox safer for our users. OpenAI cyber models, like GPT-6 Cyber, help our engineers find more bugs, fix them, and ship security updates to millions of users.” — Brian Grinstead, Distinguished Engineer at Mozilla Finding and verifying vulnerabilities with GPT‑6 Cyber Mozilla built the workflow around testing tools its security researchers already used, with a thin Python wrapper around the Codex SDK providing orchestration. The pipeline combines scans of selected code with commit scans and searches for patterns related to known bugs. Mozilla’s technical documentation and threat model guide target selection, alongside file-level risk factors such as memory safety and exposure to web content. 

 Each target goes to an agent in its own virtual machine, with access to Firefox’s source code and Mozilla’s fuzzing tools. The agent develops theories about potential vulnerabilities and tests them. A finding must pass a deterministic check, such as producing a test case that crashes Firefox. A second agent checks whether the finding is valid, including whether the first agent altered the code to create the crash, and assesses its severity against Mozilla’s threat model. “Between those two gates, we actually have an extremely low false positive rate,” Grinstead says. 

 The pipeline also produces a suggested patch and test case. A browser engineer evaluates the evidence and checks whether the patch addresses the underlying problem, rather than only the demonstrated crash. The engineer makes any necessary changes and submits the fix for another engineer’s review, which also covers code conventions and regression testing. 

 “Reproducible test cases and fixed patches keep our engineers in the driver's seat, but help them get fixes out the door quickly.” — Brian Grinstead, Distinguished Engineer at Mozilla Mozilla uses the feedback from that work to improve the pipeline. The team brings together comments from Bugzilla, Slack, and code review to identify recurring problems in generated patches and reports. If engineers need a test written for a particular harness, for example, the team can add that guidance to the agent’s instructions. Engineers’ everyday review work becomes a source of improvements to future runs. Across Mozilla’s broader security program, both discovery and fixes have increased substantially. 

 “We’re finding roughly eight times as many bugs as in 2025. Just as importantly, we’re fixing roughly eight times as many, too.” — Brian Grinstead, Distinguished Engineer at Mozilla Mozilla’s collaboration with OpenAI had already helped it ship fixes ahead of the 2026 Pwn2Own hacking competition. Shortly before the event, OpenAI’s cyber team reported vulnerabilities that Mozilla fixed and moved into updated Firefox releases. According to Grinstead, some registered attacks relied on those same bugs, and no competitor successfully compromised Firefox at the event. 

 Architectural hardening and variant scanning In addition to finding new bugs, GPT‑6 Cyber has changed how Mozilla approaches known issues. In some cases, GPT‑6 Cyber has found ways around existing security protections, revealing that vulnerabilities previously considered low-risk were actually high-severity. “GPT‑6 Cyber helps us prioritize the vulnerabilities that matter most and identify where we can strengthen Firefox’s layered defenses,” Grinstead says. 

 Mozilla uses GPT‑6 Cyber for variant scans as well, where the agent searches for patterns related to known security bugs across the codebase. In one run, the team used 198 targets derived from high-severity bugs fixed in 2023 and found 14 new bugs, including three rated high-severity. Across the team’s scanning program, variant scans accounted for the majority of bugs found in September, making them a central part of Mozilla’s approach. 

 Mozilla is now focused on improving suggested patches and expanding commit scanning to catch vulnerabilities in newly added code. “We’re working toward a future where browser security bugs are tremendously hard to find,” Grinstead says. “We don’t know exactly when we’ll get there, but that would be a better world than the one we started with.” 

 Join the new era of work More than 1 million businesses around the world are achieving meaningful results with OpenAI. Contact sales Get OpenAI for Business updates Product updates, practical guides, upcoming events, and more.

 Email address * By subscribing, you agree to receive emails from OpenAI. You can unsubscribe at any time. Read our Privacy Policy ⁠ .

 Subscribe Keep reading Intuit and OpenAI build NightFalcon to secure complex workflows Dec 3, 2026 

 How GoDaddy brings OpenAI Daybreak into everyday security work Dec 2, 2026 

 How iFood scales coding agents across 15,000 repositories Nov 24, 2026
