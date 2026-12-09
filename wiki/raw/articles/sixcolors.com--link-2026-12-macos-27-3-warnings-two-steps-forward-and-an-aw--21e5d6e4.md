---
title: "macOS 27.3 warnings: Two steps forward and an awkward shuffle back?"
url: "https://sixcolors.com/link/2026/12/macos-27-3-warnings-two-steps-forward-and-an-awkward-shuffle-back/"
fetched_at: 2026-12-09T10:00:49.302907+00:00
source: "daringfireball.net"
tags: [blog, raw]
---

# macOS 27.3 warnings: Two steps forward and an awkward shuffle back?

Source: https://sixcolors.com/link/2026/12/macos-27-3-warnings-two-steps-forward-and-an-awkward-shuffle-back/

John Gruber has
an excellent, detailed post
about changes coming to security and privacy warnings in the update to macOS that’s reached final-candidate stage and is therefore imminent. As a part of a larger program to restructure permissions and disclosures for apps that are taking a large amount of control of your Mac, Apple has decided to generate an alert that lives in your menu bar—or in the Dynamic Island if you’re on a new touchscreen MacBook Pro:
Basically, you need to go through each app in System Settings → Privacy & Security → System & App Protection Override and disable the Live Activity switch for all of the apps in the list that you use regularly (if not constantly) and do not want to be alerted to. And then, if another app — one that maybe you
do
want to be alerted to — triggers the Live Activity, your Live Activity will show
all
of the apps that recently used these privileges, and it will be up to you to identify the unusual one from a perhaps-long list.
It’s all a bit bonkers and quite confusing. Especially on the new MacBook Pros. The Dynamic Island is supposed to be
cool
. With this feature in MacOS 27.3, it instead feels like a curse — unless you figure out all of the aforementioned, non-obvious steps to prevent the Live Activity from appearing for utilities you rely on regularly. I didn’t want to spend my day writing this article, but after figuring out as much as I did, I felt obligated to. I can see why Apple didn’t want to wait for MacOS 28 next year to implement this new permissions regime, but maybe this whole thing should have been shelved for 27.4 early next year. Shipping it now in 27.3 feels a bit rushed.
It feels like
every time
Apple does
something
related to
alerts
on the Mac—a noble calling!—it ends up rolling out something that goes too far, someone inside Apple yells about it, and it gets toned down into something that’s less atrocious. Foisting user-hostile UI on the very users you are trying to protect is not good.
(For the record, per Chance Miller, Apple seems to have
killed Terminal-based ways to block this feature
.)
Anyway, Gruber spent an inordinate amount of time digging into the details of this thing. The menu bar indicator is annoying, but the Dynamic Island version of it is excruciating and punishing for anyone lucky enough to have a shiny new touchscreen MacBook Pro. As Miller wrote:
The other changes in macOS 27.3 are reasonable, including the updates to Full Disk Access. I don’t know why Apple is being so obstinate about this System & App Protection Override change in particular…. it makes the Dynamic Island on the new MacBook Pros feel like a curse.
Not what you want for your shiny, awesome new laptop.
