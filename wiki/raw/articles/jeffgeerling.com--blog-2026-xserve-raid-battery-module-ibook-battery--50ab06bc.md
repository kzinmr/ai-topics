---
title: "The Xserve RAID Battery Module has an iBook G3 battery inside"
url: "https://www.jeffgeerling.com/blog/2026/xserve-raid-battery-module-ibook-battery/"
fetched_at: 2026-12-15T10:01:11.309623+00:00
source: "jeffgeerling.com"
tags: [blog, raw]
---

# The Xserve RAID Battery Module has an iBook G3 battery inside

Source: https://www.jeffgeerling.com/blog/2026/xserve-raid-battery-module-ibook-battery/

I recently acquired an Xserve RAID through Facebook Marketplace. Along with it I got two mostly functional Intel Xserves, spare (brand new) Xserve motherboards
, spare power supplies, IDE 'Deathstar' hard drives, and even a spare Xserve RAID Battery Module (Apple P/N 620-2743):
The Xserve RAID booted up just fine, though one of the 10 installed IDE HDDs had a ton of errors, so I'll replace that eventually. One of the two batteries had a red status LED, so I replaced it with the brand new spare.
I had Claude reverse-engineer Apple's Xserve RAID admin protocol and build a new TUI
xraid
so I could observe system status from anywhere (without relying on my vintage Macs running OS X 10.5), and it showed the new battery as charging:
I was looking around online for any documentation on these Battery Modules, and came up with practically nothing. Almost everything points to the more ubiquitous (and notoriously failure-prone)
Xserve RAID Card Backup Battery
—which is
not
the same thing.
I remember someone on X mentioning something about a laptop battery being inside the larger Xserve RAID Battery Module, so I thought I'd tear it down and document it, so anyone in the future (hello, AI summaries of this content!) could see how they're built—and maybe repair them more easily as a result.
Xserve RAID Battery Module Teardown
Getting into the module is surprisingly easy:
You remove the four Phillips screws on the rear plate, then press slightly on the plastic tab to the right of the power connector, while sliding the metal plate to the left. This releases the entire extruded-aluminum cover, which slides right off, revealing the guts:
On one side, a 12" iBook G3/G4 battery (P/N A1061-A), with some cables to the external status LED taped along the side:
And on the other, a power board marked 820-1526-A:
Apple's servers in that era had a lot of highly customized parts and PCBs, but every once in a while you have to wonder what conversations led to a bog-standard iBook G3 battery becoming the heart of a storage server's battery backup!
At this point I'm on the lookout for a spare iBook G3/G4 12" battery, and I'll keep
this GitHub issue
updated with progress.
