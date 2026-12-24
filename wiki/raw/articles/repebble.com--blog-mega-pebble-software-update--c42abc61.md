---
title: "Mega Pebble software update!"
url: "https://repebble.com/blog/mega-pebble-software-update"
fetched_at: 2026-12-24T10:01:09.198868+00:00
source: "ericmigi.com"
tags: [blog, raw]
---

# Mega Pebble software update!

Source: https://repebble.com/blog/mega-pebble-software-update

VIDEO
TLDR
I thought Pebble software was pretty much done…
When I started working on Pebble again, the hardware to-do list was pretty obvious. Make new watches! I was close to running out of my personal supply. But software? I’d spent 10 years getting notifications and controlling my music with pretty much the same PebbleOS. I was quite happy.
Then I spent a year watching y’all hack on PebbleOS, and create beautiful new watchfaces and apps. Now our software to-do list is about a kilometer long 😂 Don’t worry, it’s really important to me to keep PebbleOS simple, clean and playful, but over time expect to see some more cool stuff land!
Quick update on Pebble Round 2 shipments. I know many of you are somewhat patiently and excitedly waiting for yours. More than half of all pre-orders have been shipped out. We’ll send
confirmation invites
to rest of you within 2-3 weeks. The manufacturing line is now spitting them out and things are rolling smoothly. You can always go to
orders.rePebble.com
and check your order status. I sincerely apologize for the delay and would have loved to get you your round much sooner. But I hope that once you finally get your watch onto your wrist, you'll know that it was worth the wait.
We’ve spent the better part of 6 months working on a new part of PebbleOS called
plugins
. Basically, they’re a way to put little bits of information on your watchface.
See the watchface above? It shows my next meeting, how much battery I have left on my watch and my phone, and the weather. Pretty standard stuff, right?
Up until now, each watchface developer had to code each of those 4 of those things. Remember having to add weather API keys into each settings page?
Now one dev can write a little plugin to show some bit of information and any watchface can use it. Folks have already created plugins for live bus and train schedules, sports scores and even blood glucose levels!
To download plugins, open the Pebble app on your phone and go to
Apps → Plugins
(or browse
apps.rePebble.com/plugins
. Find one you like and tap
Add
. Want to know when the next full moon is? Of course there’s a
plugin for that
🌕
We’ve built a bunch of plugins into the Pebble app. Say I want to know when my next meeting is, whether it’s going to rain and how much battery I have left on my phone. A watchface can get all 3 from the built-in
Calendar
,
Weather
and
Phone
plugins.
On Android,
Music
can show you what’s playing (including the album art!) and
Notifications
can show you the latest message you received.
The two watchfaces above are
Pinion
and
PondeRing
. Go into Pinion’s settings on your phone. Elliot’s built an entire watchface designer in there! Drag the time around or change the background. As you’re fiddling with it on your phone, it changes on your wrist.
We made a little app called
Dashboard
. Pick 4 things you’d like to see together on your wrist. Who wouldn’t want to know what song is playing and whether they left the living room lights on?
Plugins can also
do
things (we call them actions). In the video I use the
Google Home
plugin in Dashboard to turn off the studio lights. In hindsight, a slightly silly thing to demo while filming a video.
Remember the Weasleys’ clock in Harry Potter? Each hand told you where a member of the family was.
My wife and I share our locations with each other on Google Maps. So I wrote a little
Location Sharing
plugin for myself. Then I added it to
Modern
by Łukasz Zalewski. Maybe someone will  make the actual Harry Potter clock as a watchface 🙂
Does a watchface need access to my calendar? Well, that depends on whether I want it to show my next meeting! Tap the watchface in
My Apps
in the Pebble app to see
what it’s asking for and why
, and change its permissions.
I absolutely love
Arcminute
. But it’s much too beautiful to be sullied with something as unimportant as today’s date.
Unfortunately, I quite often want to know what day it is. So I set my bottom button to Quick Launch
Dashboard
.
We finally made a
Find My Phone
app. Install it, open it on your watch and press
Select
. Your phone rings even if it’s on vibrate only and stuck under couch pillows. Press it again to stop.
Know someone who sends you messages one line at a time?
Aliaksandr
added conversation grouping on Android. One entry for Maya. Click to read all 3 messages.
On your watch, go to
Settings → Notifications → Group by Sender
. Pick
1 Day
,
1 Week
or
All
.
On Android you can now get
picture notifications
. That’s the photo my 3D printer sends me when it finishes a print. It’s called Silly Pants. I can’t remember why.
I quite like being able to find a notification on my Pebble that I accidentally swiped away on my phone. Apparently this drives some of you absolutely nuts 😂 Want it gone from both? On Android, open the Pebble app and go to
Settings → Watch → Notifications
and turn on
Sync Notification Dismissals
.
I like fitting as many apps on the screen as possible. I’d also like to be able to tell whether I’m supposed to show up for bagels at 8 or 9. So now you can
pick two different text sizes
!
On your watch, go to
Settings → Display → Text Size
. Pick
Smaller
,
Default
or
Larger
for your menus and
Timeline
.
Then go to
Settings → Notifications → Text Size
. Pick
Larger
for bigger messages, or
Same as System
to match your menus.
Now imagine
drawing an emoji
pixel by pixel. Done? Great, now do it again at 3 other sizes 😂 A huge thank you to everyone who’s drawn
hundreds of these little works of art
!
Seeing
album art
on my wrist makes me disproportionately happy. We got this working on Android a few months ago.
Alex
added iOS support. Thanks Alex! In the Pebble app, go to
Settings → Watch → Music
and turn on
Show Album Art
.
Dark mode
!! On your watch, go to
Settings → Themes → Dark Mode
and pick
On
or
Schedule
. You can even pick an accent colour. Thanks
Andrew
and
Raj-jyot
!
On Pebble Time 2 I can have a white backlight during the day and
switch to red at sunset
. Thanks Nick! In the Pebble app, go to
Settings → Watch → Display → Backlight Color
and turn on
Change Backlight Color at Night
.
Want to turn it off?
Cover the screen with your palm
. Thanks Josiah! (You’ll need
Touch
enabled under
Settings → Watch → Display
.)
“Is it going to rain today?” What I’d really like to know is “Can I bike home at 5 or should I leave at 4?”
Scroll down to the
hourly dial
in Weather and press Select until you see the blue circles. The more blue in each circle, the more likely you are to get wet that hour.
Pebble now uses the
angle of your wrist
to help tell if you’re asleep or just lying there. You can see
a week of sleep
on Pebble Time 2 and
6 months
in the Health tab on your phone. If you haven’t set up Pebble Health, turn on
Settings → Health → Health Tracking
on your watch.
You can also
hide apps
without uninstalling them. In the Pebble app, open
My Apps
, tap an app and turn off
Show in watch launcher
.
Want to
pick which tab opens first
? In
Settings → Phone → Appearance → Bottom Bar
, drag it to the front and turn on
Start on first tab
.
Wear your Pebble on your right wrist? Arnav
moved the little icons
in menus and Timeline over to the left, next to the actual buttons! On your watch, pick
Settings → Display → Orientation → Left-Handed
.
Tired of us bugging you to update your Pebble? In the Pebble app, go to
Settings → Phone → General
and turn on
Update PebbleOS Automatically
. You can even pick when.
You can set up to
5 Quiet Time schedules
. On your watch, pick the days and hours in
Settings → Quiet Time → Schedule
. Thanks
Justin
!
Already using
Focus on iPhone or Do Not Disturb on Android
? In the Pebble app, go to
Settings → Watch → Notifications
and turn on
Respect Phone Do Not Disturb
. Thanks
Vlad
!
Forgot to start a workout? Pebble Health picks up walks and runs automatically. On Time 2 you can now see your
average heart rate
afterwards. For more frequent readings, turn on
Settings → Health → HR During Activity
on your watch.
Joshua
added a vibration pattern that spells PEBBLE in Morse code. It’s… a lot. Try it on your watch under
Settings → Vibrations → Notifications → Pebble Morse
.
We’ve worked hard to improve battery life on Pebble. One trick was to
wake up the processor less often
between glances. Between June and December, median battery life on Pebble 2 Duo went from 19.5 to
35.4 days
! Pebble Time 2 picked up another 3 days. Round 2 is at about 11 days.
You can
check yours
in the Pebble app. Open
Watches
, tap the three dots next to your watch and pick
Battery Life
. This requires
Send watch analytics
under
Settings → Phone → Diagnostics
.
We added a
microphone API
to the Pebble SDK a few weeks ago. You guys have already built a
guitar tuner
,
Earshot
(what’s that song playing?) and an app to
measure how much you snore
. Sorry, how much your
partner
snores.
I’m not much of a Minecraft player, but someone built a whole 3D world you can walk around in on your wrist! That’s
Pebblecraft
on the left. On the right is
Pebbletosh
. Yes, that’s a little Mac desktop. You move the mouse around by dragging your finger across the screen of your Pebble Time 2.
Two schools of thought on how much stuff to put on a watchface.
Big Time
makes it very, very easy to see what time it is.
DATALOAD
tells you pretty much everything else as well.
I love the little dot matrix weather forecast on
Retro Face
, the flip clock on
Sensory
and the way
Ultra
squeezes all that data around the dial.
We’re working on an Index app for Pebble (works with or without Index 01), receiving and making phone calls on Pebble Time 2 (yes really!) and a new Chat app for Pebble that supports Beeper, SMS and even sending and receiving iMessage on iPhone!
Thanks to everyone who’s been hacking on Pebble. I can’t tell you how much fun it is to see your tweets, Reddit posts,
forum
posts, and emails you send us. Thank you so much for making Pebble awesome!
