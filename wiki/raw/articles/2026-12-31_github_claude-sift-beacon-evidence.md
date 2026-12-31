---
title: "Claude Sift Beacon Evidence (GitHub DavidBellamy) — HN discussion record"
type: article
source: https://github.com/DavidBellamy/claude-sift-beacon-evidence
url: https://github.com/DavidBellamy/claude-sift-beacon-evidence
hn: https://news.ycombinator.com/item?id=51130170
date: 2026-12-31
created: 2026-12-31
sha256: 63199715ff77e245c731409e9760a06f181eb2bd073f75f0f8cd10824901734d
---

# Claude Sift Beacon Evidence (HN 51130170, 418 pts)

## README (raw cache evidence repo)

# Raw Claude Desktop Cache Evidence: Sift Science (`s-cdn.anthropic.com`) Unedited Chromium Simple Cache (`*_0`) files extracted from macOS Claude Desktop (`~/Library/Application Support/Claude/Cache/Cache_Data`) showing third-party fraud tracker **Sift Science** loaded via CNAME cloaking (`s-cdn.anthropic.com` → `b-0.hexagon-cdn.com`) and receiving plaintext private chat titles alongside account UUIDs and device fingerprints. > **Context:** Anthropic lists Sift on its public Subprocessor List for *"Fraud and abuse detection."* What these raw files demonstrate is **(1)** first-party CNAME cloaking behind `s-cdn.anthropic.com`, and **(2)** that Sift’s default page-view beacon received **plaintext private conversation titles** (including a personal health query) tied directly to a Claude account UUID, chat URL, and ~75 hardware/browser fingerprint parameters. Message body text was **not** in this beacon. I chose this particular beacon file among many for illustrative purposes. This beacon file does not represent the most sensitive information of mine that was sent to Sift. --- ## Files Included | File | Size | SHA-256 | What It Contains | | :--- | ---: | :--- | :--- | | `198745b96454e578_0` | 6,437 B | `ccc793dd6ed197c16f9cdf82435b9e3a77eacec06779a955d269728b92145d0c` | Raw `HTTP/1.1 200` beacon response (`2026-09-11 20:46:34 GMT`) from `https://s-cdn.anthropic.com/images/497750.gif` carrying `t=B12%20and%20pins%20and%20needles%20relief%20-%20Claude`, `/chat/ `, account/session IDs (`ui`, `uu`, `S`), ~75 fingerprint params, 1×1 `GIF89a` body, and embedded `Sift Science, Inc.` DigiCert TLS certificate chain. | | `2fc9766c30157916_0` | 25,301 B | `6c5d32245caddeb4190a95ea18685689c6baebcce3290d45fe22eb02c75ebd5f` | Raw cached `https://s-cdn.anthropic.com/s.js` (`2026-11-24`, gzip-compressed Sift script bundling `fingerprintjs2` + `hexagon-analytics.com`) with embedded `Sift Science, Inc.` TLS cert chain. | | `SHA256SUMS.txt` | 170 B | — | Checksums for both raw files. | --- ## Verify These Files Locally ```bash # 1. Verify hashes shasum -a 256 -c SHA256SUMS.txt # 2. Inspect outbound URL, HTTP 200 response, and Sift Science TLS cert in the raw beacon strings 198745b96454e578_0 | grep -E 's-cdn\.anthropic\.com|HTTP/1\.1|Sift Science|hexagon-cdn' # 3. Decompress and inspect the cached s-cdn.anthropic.com/s.js header (FingerprintJS2 + Sift) python3 -c 'import zlib; d=open("2fc9766c30157916_0","rb").read(); print(zlib.decompressobj(16+zlib.MAX_WBITS).decompress(d[d.find(b"\x1f\x8b\x08"):]).decode()[:600])' ``` --- ## Check Your Own Mac (Claude Desktop) Anyone who has used Claude Desktop on macOS can independently check their own local cache: ```bash grep -a -r -l 's-cdn.anthropic.com/images/' ~/Library/"Application Support"/Claude/Cache/Cache_Data | head -n 1 | xargs -I {} strings "{}" | grep -E 's-cdn\.anthropic\.com/images/|HTTP/1\.1|Sift Science|hexagon-cdn' ``` *Note: If you share your own terminal output publicly, scrub `S=`, `ui=`, and `uu=` first (append `| sed -E 's/([?&](S|ui|uu)=)[^&]*/\1 /g'`).*

## HN discussion highlights (item 51130170, 418 pts / 159 comments)

TITLE: Claude Sift Beacon Evidence | 418p | points | url=https://github.com/DavidBellamy/claude-sift-beacon-evidence

[jacquesm] From his Twitter post: I had already stopped using Claude, but I just found a third-party fraud tracker that Claude installed unknown to me - Sift Science - disguised under an anthropic domain (s-cdn.anthropic.com). My Mac’s local cache proves that across hundreds of background requests, Sift was sent my Claude account ID, a detailed hardware fingerprint of my Mac, specific chat URLs, and *the plaintext titles of my private conversations which describe personal health queries

[r_lee] > view beacon received plaintext private conversation titles (including a personal health query) I just don't see how on earth anyone could defend this? this isn't because Anthropic is under some smear campaign, only now are people looking into the shit they're doing. I really wonder what the Claude Code binary has in it, as that has to run even if you use pi via it etc.

[vlyan] >I just don't see how on earth anyone could defend this? because social media is full of paid marketing&#x2F;HR shills. other affiliated parties also rarely ever disclose it. ANT could put the fucking prima nocta in its ToS and you would see lengthy posts defending it.

[blfr] Doesn't Anthropic get plaintext of all my conversations, including all the health details, not just titles?

[cameldrv] The amount of personal information that Claude has, based on its conversations, is almost hard to imagine. People who seriously use it hook up their email, give it full access to their hard drive, attach it to other messaging, give it their medical records, etc. Some people even use it as a robo-therapist and tell it all of their private inner thoughts. Your screen resolution and git branch name are very small potatoes compared to the rest of that, and perhaps that's why Anth

[Ampersander] They created the Machine God. Why can't they do as they please? Just as it is God who decides what is right an wrong in religious fantasy worlds, it is Anthropic that sets objective morals in the real world.

[ungovernableCat] The most successfully practiced form of Effective Altruism for some reason always ends up being just machiavellianism

[InsideOutSanta] I'm not sure anyone at Anthropic really understands what their Claudes are actually doing, and given how misaligned and distrustful the most recent releases have become, they're probably not honest to Anthropic's employees either. Somebody at Anthropic needs to get an OpenAI subscription and clean up their mess. (To be perfectly clear, even if LLMs made the decision to release all of this spyware, that in no way absolves Anthropic. In fact, it makes the whole situation even s

[Havoc] We are talking an org here where "this is gonna kill us all but lets do it anyway" passes the smell test

[fauigerzigerk] Haven't they always erred on the side of deceit? First they secretly sabotaged model outputs. When they got caught (back in June) they "apologised" and promised to keep doing the same thing transparently from now on. They introduced new refusal reasons and an explicit fallback setting, but the stream dishonest and manipulative decisions just never ends. Every time they are found out, it just prompts them to find a better way to deceive people. It's simply their ideology comin

[radiospiel] I am confused. Claude sends conversations that go through and are generated by clause anyways to a anthropic controlled URL, and that is scandalous how? I guess I miss what the problem is here exactly.

[sen] They're sending plain-text of your conversations + identifiable user account details to a random third party, and going to lengths to hide it, implying that they know people wouldn't approve.

[srgb_vs_cmyk] I am also confused. It is 2026 and we are discussing if people need privacy? On HN of all places? Even people who still "trust" Anthropic, won't extend it to random third party. Do you also think similar https:&#x2F;&#x2F;phoenix.security&#x2F;gemini-chat-title-leak&#x2F; wasn't a security breach?

[trentor] You are not confused. Thats what Claude does but we are talking about the sift extension which sends it to a third party. It says right so in the readme. Sidenote: Why are german it guys always confused by obvious privacy related stuff? On reddit there were comments like yours for umber finch as well. Is it sarcasm that doesn't translate well?

[invaliduser] Is uninstalling Claude enough to get rid of all their malware? Do I need to reinstall the OS? Serious question.
