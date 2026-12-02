---
title: "Nvdriver clean-room Rust Nvidia driver (HN thread)"
type: article
source: https://news.ycombinator.com/item?id=50698903
hn: https://news.ycombinator.com/item?id=50698903
points: 939
fetched: 2026-12-02
sha256: 221e7c7e52fcf8a885b667cfb4385c398a8cac5bb39d2baffa6f1bff45e8ea1a
---

# Nvdriver clean-room Rust Nvidia driver (HN thread)

# HN discussion (item 50698903, 939 points, top comments)

**[mattr03]** Genuine question: how can you claim your code is a clean-room re-implementation when you're using LLMs?

**[gspr]** Words don't have meaning anymore. Prediction: People are gonna flock to your comment saying "this is a good thing!", "why are you defending nvidia?", and so on, completely missing the point.

**[preisschild]** Yep. This isnt even restricted to nvidia/proprietary software. Its also applicable to copyleft licensed software

**[embedding-shape]** First, I think they meant "Clean-room design", not "Clean-room engineering", the latter I don't see why you couldn't do with LLMs, while obviously the first is really hard (impossible?). The repository itself just says "clean-room ... Rust Linux kernel driver for NVIDIA GPUs" and doesn't actually clarify which one of those it's referring to, I'm guessing the first? But yeah, as you say, wouldn't make sense given the tooling involved.

**[mungoman2]** This is technically grey but politically it is very clear that washing via LLM is acceptable.

**[gspr]** > This is technically grey but politically it is very clear that washing via LLM is acceptable. This isn't about the technical, legal, ethical or political aspects of LLM-washing. It's about f'ing words! Clean room means something! OP chose to add those two words even though they don't fit at all.

**[papua_is_being_]** I'm assuming the authors never ever saw the source. Are you suggesting the LLM model was trained on leaked nvdriver code, proprietary snippets? Maybe it is not strictly 'clean-room' since who knows what the LLM may have seen but in a court of law, how would Nvidia prove conclusive unambigious copyright infringement?

**[gspr]** > Maybe it is not strictly 'clean-room' since who knows what the LLM may have seen So it's a "room" implementation, then. The adjective clean is meant to convey something, not "oh well, who knows anyway". So it's an implementation in a room that may or may not be clean. > but in a court of law, how would Nvidia prove conclusive unambigious copyright infringement? "Well, it's maybe murder, but they'll never find the body".

**[zelphirkalt]** If an LLM wrote code, it is also one of the authors. Did it see parts of Nvidia's driver code? Does the statement that authors didn't see the source still hold then? It is pretty much is guaranteed to be the case, that one of the authors is an LLM, when the repo presents itself as a working driver for Nvidia graphics cards, yet has laughable 40 commits. Any hobby static blog implementation will have more commits than that, and we are talking about one of the, if not the most complex driver out there. This smells severely vibe-coded from the get go. Which in turn means the LLM is basically the main author/contributor.

**[DannyBee]** Lawyer here - they don't have to prove conclusive unambiguous anything. The standard is access and substantial similarity. Most time would be spent arguing about access and whether the LLM effectively had access. Civil law standard in general is preponderance of the evidence - Ie evidence tips slightly in your favor. Unambiguous proof type standards are very rare

**[Yoric]** I feel that it's very likely that the LLM model was trained at least on existing open-source drivers, no? If so, wouldn't this already mean that it's not 'clean-room' (although not in the sense you're using)?

**[larodi]** all of this is clean room for as long as nobody proves LLMs were not trained on everything they could reverse-engineer in advance. because it actually seems a very good idea, and particularly if we are taking measures to first shuffle it a little, and clean the traces of it in post-training. until then, though, most software will already have been reversed and rewritten. ordinary joe and jane's wouldn't mind that much, trust me on this, if they even understand what all the hassle is about.

**[LinXitoW]** Nvidia would be insane to create a precedent that any proprietary code in the training data would mean ALL code created from it violates licenses. That would single handedly destroy the main driver of (reasonable) AI adoption, coding.

**[Pannoniae]** IMO a better question is, "does it need to be clean-room?" (I think the answer is no) So you're right, it's probably not clean-room. I think the author (or his LLM) just added those words to sound fancy. EDIT: I was dead wrong and I will take the L. Check this. https://github.com/QuixiAI/nvdriver/blob/master/AGENTS.md Yes it mentions REA, it's just decompiling the drivers, this is 0% clean-room

**[hackernudes]** If you use the agents to decompile the driver, then document it, then have another agent (session?) implement it based on the documentation, does that count as clean room?

**[egeozcan]** I claimed clean-room for a red alert 2 YR engine project I have: https://github.com/egeozcan/glasnost#how-glasnost-is-made-cl... I don't call it licensed clean-room because you need lawyers as scrubbers to be able to claim no implementation details were actually shared to the clean room. My scrubber was a claude instance, soo... If this is about training data, I think that wouldn't hold up in court against a project, but I'm no lawyer.

**[spystath]** If an LLM touches your code is impossible to know if it's cleanroom or not, so better default to "no". In practice I don't think it matters.

**[JacobAsmuth]** What is the credence you'd put on Anthropic having had access to Nvidia's driver source code, and that if they did, they used it for pre-training? For me personally it's about 0.0000001% (the approximate density of the hypothetical dataset in the pre-training, assuming a 100T token pretrain with 2M LoC driver)

**[imtringued]** Presumably because the LLM didn't have access to the binaries in the development process but if that was the case, it would be more interesting if they published their CUDA driver conformance suite. Or at least let you run your own driver against it.

**[InsidiousWombat]** well the LLM industry and govt that supported it decided that not only stealing content to train your LLM is "fair use" but that the code output can't be really called copying (or even copyrighted in the first place) so that's just a fallout of that

**[phendrenad2]** Because "clean room unless the courts decide that all code written since 2024 is now potentially infringing on someone's code that was in the training data, single-handedly crashing the world economy" doesn't have quite the same ring to it, you know?

**[MitPitt]** Proprietary drivers were a problem for running consumer-tier Nvidia GPUs (like RTX series) in datacenters. Open-source drivers will make renting compute cheaper, hopefully.

**[SillyUsername]** It will probably lower the price of newer GPUs while increasing the worth of the old ones. That's a good thing imho.

**[the8472]** Our head of IT told me that insurance also is a problem because the consumer GPUs aren't rated for DC use the DC's own insurance wouldn't cover fire risks. And getting custom insurance was way out of their wheelhouse.

**[mootothemax]** All of my Christmases have come at once! A while back I built up a 4u supermicro system with 8x GV100 32GB cards in it, plus a bunch of power, RAM and disk. It is the single noisiest server I've ever encountered. Even by server standards, it sounds monsterous , and I feel sorry for my neighbours sitting inside other buildings when it's first starting up. Noise aside, it's been an absolute blast to test and experiment with, but the GV100 limitations have been extremely painful to live with, and it _sounds_ like this project makes all of that disappear. I will report back... eventually.

**[embedding-shape]** > but the GV100 limitations have been extremely painful to live with, and it _sounds_ like this project makes all of that disappear All the issues/limitations you've encountered with the GV100 been software/firmware limits placed there by NVIDIA? Could you give some examples what you hope would be solved by this alternative firmware?

**[mootothemax]** >> Could you give some examples what you hope would be solved by this alternative firmware? Sure! The big ones are covered by this: > nvdriver also unlocks HBM2 memory clocks to 1107 MHz (V100S factory spec, +26.2% memory bandwidth, 1,041.7 GB/s per card / 8.33 TB/s across 8× V100) alongside dynamic P0 boost (1290 MHz all-bin stable default / 1425 MHz golden-bin OC, 1380 MHz XBAR, and a 1 Hz on-die thermal guard) All of which I've noticed and been expressly annoyed by, but didn't know enough of anything to really sit down and attack. The HBM2 memory is speed makes a surprisingly big difference if - and it's a big if - this makes them align with the two regular V100 16GBs that I tested against, cos those two cards are stupid fast in comparison, especially for anything cross-PCI. I also have a few nvlink bridges between the GV100s that have been sorely underutilised, and without knowing anything, I'd be interested to see whether that's part of this driver set, or whether it's now much easier to take advantage of.

**[tinco]** Air cooling modern hardware is crazy. For a photogrammetry startup I built a half rack of quad-GPU + AMD ThreadRippers. I bought a bunch of 15k RPM 80mm fans on mouser that didn't even come with connectors, at 100% blast they were basically air cannons. The servers had to be on-premise because of data privacy reasons so I built a mini-datacenter in the garage under the office that had double doors. Obviously you weren't allowed to close them when someone was inside because of fire safety reasons, but the noise difference of adding the second door was surprising. It went from too loud for the people in the garage to work on their drone maintenance comfortably to not much louder than a noisy machine sitting in the corner.

**[sandworm101]** Noise and cooling are still arts more than science. I recently built a home AI server in a rack. I did the normal cooling stuff (insane fans) and it was loud. I just accepted that. Then I wanted to add some GPUs but didn't have space. So as an experiment while waiting for a bigger rack enclosure I tried one of those open "mining" frames for 50$. Surrounded by open air, the GPUs were happy enough without any extra fans. And it was quiet, more quiet than my desktop gaming rig. Counterintuitively, the ramshackle frame was quieter and cooler than a "professional" rack mount. It is silently sitting in the corner of my apartment right now. Only when I ask Qwen-27b to do something substantial do the fans even twitch!

**[Onavo]** Why didn't you go with liquid cooling and heat pump the energy out to a proper condenser/cooling tower setup? You can jury rig one pretty easily they are all fairly simple to build with parts of McMaster-Carr (the cooling tower, not the condenser, that one is best to get off the shelf). https://www.mcmaster.com/products/cooling-systems/ https://www.titanrig.com/alphacool-eiswand-360-cpu-water-coo...

**[plasticchris]** Air cooling is great, unless you have high density. I can run a bunch of gpus flat out with almost no noise since they are spread around on the floor and a very large very slow fan is blowing on them.

**[evoluketion]** Forgive my naivety, but what sort of work are you doing that justifies such a monstrous local machine?

**[embedding-shape]** This submission is an hour old, there are tons of questions around in the thread already, why not answer the existing questions instead of creating a new sub-thread? I see this in lots of posts. The submission is N hours old, then someone related to the company pops up, ignores all existing posts but creates their own comment asking for feedback, more people ask the same questions, some gets answered, more gets ignored. Why not just answer existing questions instead? I'm more confused about this than anything else, doesn't really hurt anyone, but gets worse when questions gets asked multiple times in different places because of this.

**[myrmidon]** It's much more practical to monitor one thread for new questions than to monitor all of them.

**[SillyUsername]** Do you intend to add the hardware hacks for others in the series like Pascal (e.g. the HBM2 one)? Also thanks, you're doing God's work making sure there's a future for old data centre GPUs in a world where modern GPUs are artificially constrained by price, availability and abandoned support.

**[faldore]** I've added all the hacks I'm aware of - If I've missed any, give me links, happy to add it!

**[g-b-r]** As several others already said, how can you call it clean-room when it was made by reverse-engineering Nvidia drivers?

**[faldore]** Reverse engineering and clean-room development aren't mutually exclusive. Reverse engineering, including decompilation, can be part of a clean-room process. The relevant question is whether there's sufficient separation between the analysis of the original implementation and the development of the replacement, not whether reverse engineering occurred at all.

**[g-b-r]** By the way, the Nvidia terms that you accepted if you downloaded the driver forbid reverse engineering; and in any case, the drivers are likely to be employing some patent, for which even a true, legal, clean room process would require a grant.

**[lesspassiveobse]** Does the P2PDMA mean I can pull weights off of an nvme array straight into VRAM without crossing RAM/CPU? Does this unlock SR-IOV/vGPU on cards that don't expose it normally or just remove licence checks?
