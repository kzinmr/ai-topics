---
title: "MacOS 27.3’s Live Activity Indicator for ‘System & App Protection Override’"
url: "https://daringfireball.net/2026/12/macos_27-3_live_activity_protection_override"
fetched_at: 2026-12-09T10:00:49.112386+00:00
source: "daringfireball.net"
tags: [blog, raw]
---

# MacOS 27.3’s Live Activity Indicator for ‘System & App Protection Override’

Source: https://daringfireball.net/2026/12/macos_27-3_live_activity_protection_override

MacOS 27.3’s Live Activity Indicator for ‘System & App Protection Override’
Tuesday, 8 December 2026
Two weeks ago I wrote, mostly approvingly,
about the new “System & App Protection Override” privacy features
that had then debuted in beta 2 of MacOS 27.3 (Golden Gate). I still don’t have a problem with the new, more prominent, and slightly more onerous dialogs for granting apps exceptional privileges like Full Disk Access. Yes, the alert for granting this is
quite unusual-looking
, and it’s jarring to see thumbnails of images from your own Photos library. But these privileges are exceptional, so they deserve an exceptional interface. A big problem with the old UI for granting these permissions is that the permission-granting alerts looked so banal. This new UI is supposed to jar you into attention, not necessarily scare you off. I think it succeeds.
I do sympathize with the plight of third-party developers who create apps that rely on these privileges. This new permission-granting regime is more difficult to document and illustrate, if only because it requires clicking additional buttons. The whole point of this is that Apple believes many Mac users have been granting full-system-access permissions to applications (primarily AI agents) without understanding the scope of the permissions they’re allowing. This new permissions structure solves that. But it comes at the expense of adding a bit of a burden to users who are granting these permissions to utilities with the full understanding of exactly what they’re allowing. That seems like an unavoidable trade-off. Power users (and the makers of utilities for power users) pay the price for guardrails added for the benefit of normal users.
But the 27.3 OSes have reached RC (release candidate) status this week, and there’s one aspect of the new MacOS “System & App Protection Override” design that I think goes overboard: when any app that’s been granted these privileges uses them, it appears in a Live Activity in the menu bar. On the new M5 MacBook Pro with PROLED XDR Display, Live Activities show up in the Dynamic Island, making them even more prominent. For me (on a review unit), that looks like this:
Right smack dab in the middle of the menu bar. Nonstop. All the time. The only thing that changes is the number.
If I click it (or, Christ, tap it), I get this menu:
In this expanded state, the menu is useful, if you’re curious about the apps that trigger the Live Activity. You can click them to expand disclosures that show which privileged features they’ve invoked, and when. But in its compact default state, these Live Activities are maddening. Because I run multiple utilities that require these privileges all the time, I see this Live Activity in the Dynamic Island
all the time
.
On Mac displays without the Dynamic Island (which, at the moment, is every single Mac display other than the built-in PROLED XDR display on the new MacBook Pros), the Live Activity indicator is not as prominent, but it’s still unacceptably distracting for something that might be visible
all the time
for you, if you use certain utilities that require System & App Protection Override privileges:
In the beta releases of MacOS 27.3,
there were command-line workarounds
to disable this Live Activity feature. With this week’s RC release, however,
Apple has put the kibosh on those workarounds
to disable it.
All is not lost however. When this feature first appeared in 27.3 beta 2, the per-app settings in System Settings → Privacy & Security → System & App Protection Override looked like this:
Now they look like this, with a new switch for “Live Activities”:
If you turn that off (which requires administrator authentication to toggle), that app will no longer trigger a Live Activity each time it uses its System & App Protection Override privileges. However, there are a few catches:
You need to turn off this Live Activity switch for
every single app
that you use regularly which you do not want to trigger the Live Activity. If you use any privileged app with this Live Activity option enabled, the Live Activity will appear, and the numeric count in the Live Activity will show all apps, regardless of the Live Activity setting for those apps. Let’s say you always use four apps that require these privileges, and you disable the Live Activity Switch for all of them. When they’re the only four apps using these privileges, there is no Live Activity shown. But if a fifth app — one that you might not use all the time — uses these privileges, the Live Activity reappears, and it will show a count of 5. When you open the Live Activity menu, it shows all five apps, and there’s no indication of which one — or ones, plural — still have their Live Activity switch enabled. If you’re not sure which app is triggering it, you will need to go through them one-by-one in System Settings. Fun.
When all of the apps currently using these privileges have their Live Activity switch turned off, you get
this new menu item
in the menu bar. It cannot be hidden or removed from the menu bar. (Dedicated menu bar item management utilities — which themselves require System & App Protection Override privileges, natch — cannot remove this new menu item either, seemingly.) This is a bit annoying, but I can live with it. Menu bar item minimalists might feel otherwise.
The list of apps using these privileges includes apps that
recently
used them. So if you use an app that triggers this Live Activity, then quit the app, that app will still appear in the list for some time. I’m not quite sure how long, but I think it’s an hour. This is a feature not a bug, but it’s annoying. The idea is that if an app uses these privileges, but only briefly, you should still be alerted that something happened even if you didn’t notice the Live Activity while it was happening.
Basically, you need to go through each app in System Settings → Privacy & Security → System & App Protection Override and disable the Live Activity switch for all of the apps in the list that you use regularly (if not constantly) and do not want to be alerted to. And then, if another app — one that maybe you
do
want to be alerted to — triggers the Live Activity, your Live Activity will show
all
of the apps that recently used these privileges, and it will be up to you to identify the unusual one from a perhaps-long list.
It’s all a bit bonkers and quite confusing. Especially on the new MacBook Pros. The Dynamic Island is supposed to be
cool
. With this feature in MacOS 27.3, it instead feels like a curse — unless you figure out all of the aforementioned, non-obvious steps to prevent the Live Activity from appearing for utilities you rely on regularly. I didn’t want to spend my day writing this article, but after figuring out as much as I did, I felt obligated to. I can see why Apple didn’t want to wait for MacOS 28 next year to implement this new permissions regime, but maybe this whole thing should have been shelved for 27.4 early next year. Shipping it now in 27.3 feels a bit rushed.
Bonus Gripe: When Everything Gets a Warning, Nothing Gets a Warning
Here’s a screenshot of System Settings → Privacy & Security → System & App Protection Override on my system, right now:
Every single app in the list — including the ones scrolled off the top or bottom — gets the exact same warning text under its name: “Control your entire Mac and all apps”. Every single one of those identical warnings is also prefixed by the exact same scary-looking red-stop-sign-with-exclamation-mark icon.
A red warning icon should indicate a situation that requires your attention. At best, these icons should be yellow, indicating caution. But if every item in the list gets the exact same icon, it doesn’t matter what color or shape it is. It becomes meaningless if it’s applied to all items in the list. Another sign that this whole thing feels a bit half-baked in MacOS 27.3.
