---
title: "SoundSource 6.3 and New MacOS Permissions"
url: "https://weblog.rogueamoeba.com/2026/12/09/soundsource-6-3-and-new-macos-permissions/"
fetched_at: 2026-12-13T10:00:47.254043+00:00
source: "daringfireball.net"
tags: [blog, raw]
---

# SoundSource 6.3 and New MacOS Permissions

Source: https://weblog.rogueamoeba.com/2026/12/09/soundsource-6-3-and-new-macos-permissions/

Posted By Paul Kafasis
on
December 9th, 2026
We’ve just released
SoundSource
6.3, an update to our popular audio control utility. It includes a number of bug fixes and improvements, but the bigger story is the substantial under-the-hood work done in response to some rushed changes Apple is shipping in MacOS 27.3.
Permissions Changes in MacOS 27.3
In early October, Apple
announced
their intention to update MacOS’s “Full Disk Access” permission with an eye toward reducing potential threat vectors. There was no further news until Apple posted the MacOS 27.3 beta 2 in mid-November. That beta introduced
substantial alterations
to several parts of MacOS’s permissions system, not just Full Disk Access. We immediately realized that SoundSource would be affected by changes to the permission previously known as “Accessibility”.
1
SoundSource’s AirPlay streaming and Super Volume Keys features both depended on the Accessibility framework, which has long provided a way for legitimate apps to do things that are otherwise impossible with MacOS’s APIs. SoundSource was far from alone in using the permission this way. Hundreds of Mac applications utilize Accessibility to provide functionality that users want.
With the changes coming soon in MacOS 27.3, it’s clear Apple intends to alter that status quo. Accessing functionality previously enabled by Accessibility now requires the user to confirm a frankly scary dialog:
This is
a little much
.
This dialog implies that the app will access frightening amounts of personal data. SoundSource most certainly does not. Rather, this permission was the most viable way for us to provide the AirPlay and Super Volume Keys functionality. Apple isn’t wrong to suggest users should be cautious when granting powerful permissions. But as the company has increasingly locked MacOS down, it has failed to provide alternate methods for legitimate applications to offer functionality users want.
What you see above was not something we were comfortable presenting to our users. Yet without receiving the permission in question, we’d have to pare back SoundSource’s functionality. There seemed to be no good option.
Thankfully, smart thinking from our head of customer operations Chris Barajas and incredibly hard work from SoundSource’s lead developer Nathan Tiddy eventually led us to find another way forward.
2
Leveling Up Super Volume Keys
First up, we were able to modify and improve the way SoundSource’s “Super Volume Keys” feature works. Super Volume Keys ensures your keyboard’s volume keys work as expected with virtually any connected audio device. That includes displays connected via HDMI or DisplayPort, as well as other non-standard digital devices. This functionality previously required the “Accessibility” permission, but in SoundSource 6.3, we’ve rebuilt it to not require any special access at all.
As a result, Super Volume Keys is now enabled automatically for all users. That means that as soon as you open SoundSource, your volume keys will start working with every device, with no need to turn anything on. Volume control just works, every time.
Using a More Constrained Permission to Enable AirPlay Support
SoundSource offers robust support for streaming to AirPlay devices, using no small amount of sorcery to treat them like regular audio devices. It remembers connections and allows AirPlay devices to be included in groups. Doing so requires additional control over the Mac, which is why we previously relied on the Accessibility permission.
To retain this functionality, SoundSource 6.3 now runs a new “AirPlay Helper” application which SoundSource can then control. Rather than authorizing the expansive Accessibility permission for SoundSource to control the entire Mac, new users will instead provide a different, and more constrained, permission.
3
This app-scoped permission avoids the fearmongering dialog shown earlier.
Unfortunately, Apple’s process for granting even this more limited permission to AirPlay Helper is rather cumbersome. To make it as painless as possible, we’ve put together a step-by-step guide which walks users through the process as they perform it:
It’s an impressive piece of work. It’s also unfortunate that it’s necessary.
Churn, Baby, Churn
Our users will benefit from updates we’ve made in SoundSource 6.3, particularly when it comes to Super Volume Keys. But there’s a downside: we had to drop everything to accommodate Apple’s sudden revisions. Churn like this has a real, if invisible, cost. Time that could have gone toward new features was instead spent reimplementing existing ones and helping users through a clumsy process just to get things working.
Some degree of churn is inherent in software development, but this recent spate was terribly inefficient. A permissions overhaul of this scale seems far better suited to a major release like MacOS 28, rather than to a point release squeezed in at the end of the year. That would have provided developers with more than just a few short weeks to adapt our apps. It also would have given Apple more time to polish things.
4
Get SoundSource 6.3 Now
After all this work, we’re glad to get SoundSource 6.3 out to users now. Why not check it out yourself? If SoundSource is new to you, learn all about it right on the
product page
, and get the
downloadable free trial
.
For our existing users, SoundSource 6.3 is a free update. The improvements it brings are spelled out in the
full release notes
, and as always, you can get the latest right from SoundSource’s
Settings
window. Click
Check for Update
to move on up.
