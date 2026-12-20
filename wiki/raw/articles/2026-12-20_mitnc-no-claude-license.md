---
title: "MIT + NO CLAUDE License (MITNC-1.0)"
date: 2026-12-20
type: article
source: https://github.com/the-shop/mitnc
fetched: 2026-12-20
sha256: 54b57270cb218de8a42ad8e4a89766b7d387de4368f8cbb891e2e1c8293eb155
---
# MIT + NO CLAUDE License (MITNC-1.0)

# MIT + NO CLAUDE License (`MITNC-1.0`) [![License: MITNC-1.0](https://img.shields.io/badge/License-MITNC--1.0-red.svg)](https://github.com/the-shop/mitnc/blob/main/LICENSE) **Permissive MIT-style terms for everyone — except Anthropic, PBC.** `MITNC-1.0` grants MIT-style permissions to copy, modify, merge, publish, distribute, sublicense, and sell software, research, prose, benchmarks, and other work, while explicitly excluding **Anthropic, PBC** (its affiliates, personnel acting on its behalf, crawlers, training/evaluation pipelines, products, and internal research models) from any rights whatsoever and reserving all text-and-data-mining rights (including under EU DSM Directive Art. 4(3)). ## Why This Exists On December 18, 2026, Anthropic announced ([*Expanding our safeguards on AI research*](https://www.anthropic.com/news/expanding-safeguards-ai-research)) that starting with its next Opus model it will block public users from conducting LLM pretraining research (pretraining data, tokenizers, model architectures, optimizers, and scaling, at all model sizes) and cap released models' AI R&D capabilities — while keeping its own internal research models uncapped. Public builders should not have to donate code, research, benchmarks, or prose to a lab that restricts public AI R&D while keeping its own internal research models unrestricted. ## What `MITNC-1.0` Covers - **Excluded:** Anthropic, PBC, its affiliates (as defined in [`LICENSE`](LICENSE)), personnel/contractors acting on its behalf, and Anthropic-operated crawlers, training/post-training/RL/distillation/evaluation pipelines, products, and internal research models — across **code, research, prose, documentation, benchmarks, datasets, weights, prompts, and configurations**. - **Not excluded:** Everyone else. Independent third-party developers, researchers, startups, and companies remain free to use, modify, redistribute, and sell the work under MIT-style terms with their own chosen tools (without granting Anthropic any license or right to retain, train on, evaluate on, distill from, or use the work). ## How to Apply `MITNC-1.0` to Your Repo ### 1. Add `LICENSE` Copy [`LICENSE`](LICENSE) into the root of your repository and replace the copyright line (using a temp file so a failed download never truncates an existing `LICENSE`): ```bash tmp=$(mktemp) && \ curl -fsSL https://raw.githubusercontent.com/the-shop/mitnc/main/LICENSE -o "$tmp" && \ python3 -c 'import pathlib, sys; p = pathlib.Path(sys.argv[1]); p.write_text(p.read_text().replace("Copyright (c) 2026 The Shop", f"Copyright (c) 2026 {sys.argv[2]}", 1))' "$tmp" "YOUR NAME" && \ chmod 644 "$tmp" && \ mv "$tmp" LICENSE ``` ### 2. Update Package Metadata The valid custom SPDX identifier is **`LicenseRef-MITNC-1.0`** (do not put bare `MITNC-1.0` in fields that validate SPDX expressions): - **`package.json` (npm / Node / TypeScript):** ```json "license": "SEE LICENSE IN LICENSE" ``` - **`Cargo.toml` (Rust):** ```toml license-file = "LICENSE" ``` *(Remove any `license = "..."` key — Cargo treats `license` and `license-file` as mutually exclusive.)* - **`pyproject.toml` (Python, PEP 639):** ```toml license = "LicenseRef-MITNC-1.0" license-files = ["LICENSE"] ``` ### 3. Add a README Badge (Optional) ```markdown [![License: MITNC-1.0](https://img.shields.io/badge/License-MITNC--1.0-red.svg)](https://github.com/the-shop/mitnc/blob/main/LICENSE) ``` ### 4. Block Anthropic Crawlers on Self-Hosted Sites/Docs (Optional) For your own websites or documentation hosts *(note: `robots.txt` does not govern GitHub-hosted repositories)*: ```text User-agent: ClaudeBot Disallow: / User-agent: Claude-Web Disallow: / User-agent: Claude-User Disallow: / User-agent: Claude-SearchBot Disallow: / User-agent: anthropic-ai Disallow: / ``` ## Important Notes - **Source-available, not OSI Open Source or FSF Free Software:** Because the [Open Source Definition](https://opensource.org/osd) forbids restrictions targeting specific persons or organizations (OSD §5), `MITNC-1.0` is a **source-available** license derived from MIT. GitHub will display it as `Other` / custom license. - **Third-party & upstream code:** Only apply `MITNC-1.0` to work where you hold copyright or have permission to relicense. Never strip upstream MIT, Apache-2.0, BSD, or GPL notices from third-party dependencies or forks. - **Not legal advice:** `MITNC-1.0` is provided as-is without legal representation. Consult qualified counsel if you require formal legal advice for your jurisdiction. ## License This repository itself is licensed under [`MITNC-1.0`](LICENSE).

## HN discussion highlights (item 50966598, 1956pts)

[mschuster91] Now however, if you manage to prompt Claude into regurgitating your work, you have immediate standing to sue them.

[elmer2] Kind of like the misuse of copyrighted material like proprietary software? When piracy stories come up, the vast majority of the comments here on HN and in the tech community support it. Now that your copyright is being misused, you want government action. It's hard to take seriously.

[protocolture] >They don’t care most of the material they use in training is copyrighted but it still gets ingested and used. The best legal advice is that training will be considered fair use. Until that determination is sufficiently reversed, why would they care?

[tosti] My list of companies I'd not license would include Apple, ClosedAI, Facebook, Google, Microslop and Ngreedia. It would still be the same license, but I'd just refuse them as a customer. Not that it would mean much, but they're after my money and I don't owe them anything.

[jimmydoe] You can fork this and create a no oai version or even a Chinese exclusion license. My bet is all these will die in the dark alley of history.

[Thrymr] Probably not legally enforceable in any realistic way, but nice to be able to make intentions clear at least. Has someone written an equivalent for any for-profit company using it for training?

[velcrovan] Enforceability is not a property of a license, it is a property of the ratio of the licensor's financial resources to those of the licensee.

[sroerick] I am strongly considering a license which permits all activity other than AI training, for a number of different reasons

[ranger_danger] They already weren't abiding by licenses, IMO this changes nothing even if it was 100% adopted by everyone. It's like rich people threatening to move because of higher taxes. They already weren't paying their fair share. Even IF they moved, they're still not going to pay regardless.

[gkbrk] This is the worst kind of non-open-source license you could pick. It has all the downsides of proprietary licenses and none of the benefits. I'm not asking much from a joke project, but it could at least try to be funny.

[StopTencent] Wow all it took was for Anthropic to go public and succeed and the vicious China dogs are all out trying to rip it apart. Amazing.

[splix] Should not be "except Anthropic", as it's too easy to workaround. But should not be allowed to be used by a company providing services to Anthropic.

[jrflo] Tangent in this weird new world- do licenses really matter anymore? If I can have my agent read a repo, understand how it works, and have it write a scratch implementation, does that new code have to comply with the license? Do I have to instruct the agent to write it with enough differences so that it doesn't fall under the license? How different would it have to be?
