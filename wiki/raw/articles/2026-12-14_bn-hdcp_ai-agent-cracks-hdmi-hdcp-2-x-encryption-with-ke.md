---
title: "AI agent cracks HDMI HDCP 2.x encryption with keys from 303 monitors"
source: "Vector 35 / Binary Ninja blog (via MLQ.ai)"
url: "https://mlq.ai/news/ai-agent-cracks-hdcp-2x-hdmi-encryption-using-private-keys-from-303-monitor-models/"
article_date: "2026-12-14"
fetched: "2026-12-14"
type: clipping
hn_item: 50869724
sha256: 6e2c9dcdf513b5cb800c84f37eecacc3b99ff1aa9bf3e97b47d49459539f4d05
---

# AI agent cracks HDMI HDCP 2.x encryption with keys from 303 monitors

Source: Vector 35 / Binary Ninja blog (via MLQ.ai)
URL: https://mlq.ai/news/ai-agent-cracks-hdcp-2x-hdmi-encryption-using-private-keys-from-303-monitor-models/
HN discussion: https://news.ycombinator.com/item?id=50869724 (631 points)
Fetched: 2026-12-14

---

## Article text (stripped HTML)

AI agent cracks HDMI's HDCP 2.x encryption with keys from 303 monitors | MLQ.ai 

 Skip to content 
 MLQ 
 
 Home News Analysis Companies Models Investors Filings Infrastructure Tools Academy Following 
 API 

 Subscribe Sign in 

 MLQ 
 Home News Analysis Companies Models Investors Filings Infrastructure Tools Academy Following API Search companies 

 Back to News 

 TECH 
 
 AI AGENTS 

 BINARY NINJA 

 CYBERSECURITY 

 DRM 

 HDCP 

 HDMI 

 AI agent cracks HDMI's HDCP 2.x encryption with keys from 303 monitors

 Dec 12, 2026 
 · 
 12:49 PM 
 · 
 By MLQ.ai Newsroom · Edited by Peter Foy 
 · 
 2 min read 

 Key points

 Vector 35 researcher Xusheng Li used an AI agent to analyze 814 monitor firmware files covering 303 models from Samsung, LG, Asus, Gigabyte, and others, recovering 12 HDCP 2.x private keys.

 The AI agent rooted a used OnePlus 7 Pro in about 5.5 hours to recover the shared 16-byte LC128 secret (later also found in 627 firmware files) and spent over 24 hours writing an HDCP 2.x receiver onto an AMD/Xilinx ZCU104 FPGA board.

 All 12 keys passed verification and decrypted protected 4K HDMI streams including Netflix in Safari, leaving licensing body DCP with a dilemma because revoking the keys could break 4K playback on up to 303 retail monitor models.

 A security researcher used an AI agent to crack HDCP 2.x HDMI video copy protection by pulling 12 private keys from public monitor firmware covering up to 303 models from Samsung, LG, Asus, and other major brands, according to research published on the Binary Ninja blog [1] [2] .
 Xusheng Li of Vector 35 initially used ChatGPT to check whether desktop monitors phone home about on-screen content like smart TVs, before stumbling onto an exposed HDCP receiver key [2] . His AI agent went on to scan 814 public firmware images across 303 monitor models, uncovering 12 private keys and later spotting the shared 16-byte LC128 global secret inside 627 firmware files [1] [2] .

 AI-built FPGA decryptor passes 4K Netflix check

 Before finding LC128 in monitor firmware, Li's AI agent rooted a used OnePlus 7 Pro in roughly 5.5 hours using a known bug to brute-force the 16-byte secret one byte at a time [2] . The agent then spent more than 24 hours writing an HDCP 2.x receiver from scratch onto an AMD/Xilinx ZCU104 FPGA development board [2] .
 All 12 extracted keys passed authentication, allowing the board to decrypt protected HDMI video, including Blender's Sintel in Chrome and 4K Netflix streams in Safari [2] . Live handshake tests with a MacBook confirmed that retail units of the Samsung U32J590 and Pixio PX278 Wave actively use the exposed firmware keys; Pixio confirmed the issue and pulled its firmware downloads [2] .

 Revocation dilemma for up to 303 monitor models

 Li reported the leak to affected display makers and to Digital Content Protection (DCP), which licenses HDCP and can assess up to $1 million in damages against licensees that leak keys [2] . While DCP can blocklist compromised receiver IDs, its published HDCP 2.x revocation list currently contains zero entries because revoking shared keys could cut off legitimate owners of up to 303 monitor models from legal 4K playback [2] . Li withheld the raw keys from publication [1] [2] .

 MLQ Audited Model · AMD

 AMD fundamental model (Q3 2026)

 11 yrs quarterly segments, KPIs & forecast · 115 SEC filings linked per cell

 Open model → 

 MLQ Audited Model · NFLX

 Netflix fundamental model (Q3 2026)

 11 yrs quarterly segments, KPIs & forecast · 89 SEC filings linked per cell

 Open model → 

 Companies mentioned

 Advanced Micro Devices 
 AMD 

 Netflix 
 NFLX 

 Samsung Electronics 
 Private 

 Pull AMD SEC statements, segments & 13F data programmatically 
 Try AMD in MLQ API & MCP → 

 Further sources

 [1] 
 Binary Ninja Blog (Xusheng Li): Breaking HDCP 2.x -- Part 1: Keys in the Firmwa… 
 ↗ 

 [2] 
 Tom's Hardware: AI agent cracks HDMI video encryption with private keys pulled … 
 ↗ 

 This article was produced by MLQ.ai's AI newsroom and checked against primary sources such as company filings, official releases and court documents. Reports from a single outlet are attributed. Editor: Peter Foy . How we work · Spotted an error? Tell us .

 More like this

 H3C halves its Nvidia vendor-credit guarantee to $1 billion from 2027

 NVDA · Dec 14 

 NASA maps record heat off California as El Niño meets a marine heat wave

 Dec 14 

 EU launches electronic medicine leaflets, starting with vaccines

 Dec 14 

 Global corporate R&D hits €1.45 trillion as AI drives 81% of growth

 Dec 14 

 Oral cellular-recycling pill shields aging joints in Nature Aging study

 Dec 14 

 MLQ Newsletter

 At the intersection of AI, tech, and markets.

 The stories that matter, in one email. Free, unsubscribe anytime.

 Subscribe 
 
 You're subscribed!

 Share

 𝕏 
 f 
 in 
 ✉ 

 Audited Models in this story

 AMD 
 AMD · Q3 2026 

 Open AMD model → 

 Netflix 
 NFLX · Q3 2026 

 Open NFLX model → 

 MLQ News, research and data on frontier tech: AI, infrastructure and the companies behind them.

 Product News Analysis Companies Models Investors Infrastructure Filings API Pricing 
 Company About Contact Support 
 Legal Terms Privacy Disclaimer 

 © 2026 MLQ.ai. Not investment advice. Data from SEC EDGAR and company filings.

 Home News Analysis Companies Following

## HN discussion highlights

# hdcp-ai-agent (item 50869724, 631p, 14c)

[gambiting] Yeah especially since manufacturers made monitors with HDCP support and then didn't provide any way to update the firmware if the key gets revoked (like my LG monitor where the USB port for firmware updates has been removed from my model, but it's still present on one model above)

[gruez] >then didn't provide any way to update the firmware if the key gets revoked Because realistically speaking there's approximately 0% chance a company is going to push a fix for a 5+ year old monitor that had its keys cracked. Fixing this isn't like "rotate the keys", because they also have to fix whatever the original flaw was, otherwise they could just use the original exploit to dump the new keys too.

[somat] Sigh, that is several sorts of short sighted. I don't thing any one has done it but I wonder if a firmware update via the edid i2c pins would be possible.

[ryandrake] This is great and ya love to see it, but it's just a minor speed bump for these guys. They're simply not going to stop until they have individually encrypted links directly to each of our optic nerves and ear canals. They're going to keep pushing their ridiculous "content protection" downstream as far as technology allows them to.

[tadfisher] Expect Content ID in smartphone/camera firmware. Also expect the capability to block/report image capture to be required by anti-CSAM laws.

[aftbit] Are HDCP strippers still a thing? For a long time, it was common to throw an HDMI switch or splitter into the path to end up with a decrypted video stream suitable for capture with an Elgato or whatever. I haven't kept up with this world in a decade. Did they ever figure out how to deal with that reliably?

[devmor] If you’re using a device with cracked encryption that pretends to be a monitor, they can’t tell.

[fc417fc802] Yes they're a thing but at least for streaming services "they" generally prefer to obtain the original encoded stream (ie web-dl) rather than the decoded raw video stream (which necessarily must become a web-rip). So attacking the TEE or other parts of the stack are preferred. Similarly for disks you first clone the decrypted original data, then optionally re-encode to reduce size.

[tom1337] Besides piracy they are also used for DIY ambilight projects because you need to get the raw frame to calculate the lights.

[ezconnect] Avermedia instructions have this "don't use a HDMI splitter" to bypass encryption on their manual. It is one of the funniest line I have read when I first saw it.

[dist-epoch] In theory homomorphic encryption is supposed to solve this - you can embed the private key in the client and use it to establish connections in a way which is cryptographically un-extractable. So why isn't nobody using this? For a single operation like this, even if it takes 2-3 seconds it shouldn't matter. Or does it take minutes, especially on slow hardware like a monitor?

[LoganDark] FHE is currently quite slow and space inefficient. Even if you could implement encrypted streams this way, you'd practically need a dedicated ASIC to keep enough operations in flight for a video stream, and a much bigger power supply too.

[dist-epoch] But not the whole stream, just the derivation of the stream shared encryption key (the asymmetric handshake).

[someguyorother] As I understand it, homomorphic encryption lets you give an encrypted bit of data to another party who then performs some computation on the plaintext without ever learning what the plaintext is, and where the output is also encrypted. Like querying an LLM with computationally secured zero data retention: the LLM provider only sees your ciphertext and doesn't know what you asked nor what the model answered. Embedding the private key and securing it against the user is more like white-box encryption, which can be used to turn symmetric crypto into more or less asymmetric crypto (the public key 
