---
title: "A metaverse for the rest of us"
url: "https://www.gilesthomas.com/2026/12/the-world-wide-wad"
fetched_at: 2026-12-31T10:01:10.445180+00:00
source: "gilesthomas.com"
tags: [blog, raw]
---

# A metaverse for the rest of us

Source: https://www.gilesthomas.com/2026/12/the-world-wide-wad

Writing the post that I wished I'd found when I started learning whatever it was...
Archives
Categories
Blogroll
Way back in the early 90s, when
Doom
came out
and we'd all recently read
Snow Crash
, some friends and I had an idea for
a cheap-and-cheerful metaverse.  Doom's levels were stored in
WAD files
, and
a big part of the game's popularity was that you could easily create your own.
What if, we thought, you combined those files with a linking mechanism?  With a slightly
customised Doom client, you could be walking around one WAD, and
go through some kind of special door -- a portal -- and that would simply download
another WAD from somewhere, switch over to it, and you'd be in a new world.  Add in some simple multiplayer
stuff, and you'd have a real virtual universe to explore, just like links in web pages
can lead you from one place to another.
Like all late-night student ideas, nothing ever came of it.  I considered looking into
it when I started
learning WebGL
, but creating
3D scenes is very time-consuming, so I never really got round to building it. (I also
had
some other stuff
on my mind.)
But now we're in 2026, and coding agents are super-capable and easy to use (for programmer values
of "easy").  I decided to give it a go.  I'd get Claude and Codex to build some
worlds to my spec, interlink them through portals, and add in multiplayer.  A simple voice
chat interface, and we'd have a virtual world.
It worked!
Last night, I was hanging out on my cyberpunk street, Amagasa-Dōri (pictured above), and my friend
Nick wandered past.  We chatted for a bit, walked together to Vaporum, a retrofuturistic
moonbase, and spent some time in the Artemis lounge there.
You can visit it now: I recommend starting at
the Interstice
, an
Escheresque world-between-the-worlds that links to all of the other sites I've created.  You can view everything,
visit other worlds through the portals you see dotted around, and explore the space.  On a desktop,
use WASD to move around, and drag the mouse or use the cursor keys to look around.  On mobile,
you can use your left thumb to walk and your right to look.  The whole thing has been designed
with mobile as a first-class citizen, and it should work fine on any mid-range or better phone
from the last five years.
It has
atmospheric sound, which you can switch on with the speaker icon at the top left, and the
pin icon lets you jump to places of interest.  You might see some people moving around,
with names like "Denizen 123".  Those are other visitors, but they are logged in, while you are not
-- you're just a "watcher".
To log in yourself, you can use the button at the bottom left to do so using Google.
It will create an avatar for you, with a name you specify -- the previously anonymous
denizens will start showing their names, and you can chat with them by text or,
if you enable the microphone, you can talk to people nearby with voice chat.
If you'd rather jump directly to the other worlds, here's what we have right now:
Vaporum Base
-- a retrofuture, seen from a children's
book -- specifically, I tried to capture the feel of the Usborne
Book of the future
,
published in 1979 -- a childhood staple for us Gen-Xers.
Tallowwick
, a whimsical medieval town, loosely
based on Terry Pratchett's Ankh-Morpork.
Hainmoor
. This one is more of an art project -- a
scene inspired by a somewhat weird experience a friend and I had while hiking on
Exmoor (a national park in the UK, littered with prehistoric stone circles) back in the 90s.
Nerathis
-- a sunken ancient city where you swim as a dolphin.  Right now it's more of a
test scene for worlds where you don't just walk around, but there's more to come there.
Amagasa-Dōri
: Neo-Tokyo, in the rain.  Because you can't have
a metaverse without some cyberpunk somewhere.
Palazzo Lariano
-- a deliberately simple one, the first that
I created.  More about this one later.
In honour of those student-day chats, I've called this collection of sites, and the infrastructure
I and my agents have built for it, the World Wide WAD (WWWAD).  And the neat thing is
that if you want to build your own part of it, it's pretty simple!
Just go to
the template on GitHub
, and click the
green "Use this template" button near the top right; select "create a new repository" in
the dropdown.  In the next page, choose a name for your project, and create it.  Clone it
locally, and then point your agent at it.  There is an enormous
AGENTS.md
(linked
from
CLAUDE.md
so that it works if you're using Claude Code) that means that the AI
can easily walk you through the process.  When you have something you're happy with,
it also knows how to deploy your site for free on
PythonAnywhere
,
and also has some useful hints and tips on how you might get it up and running on
your own web server or VPS.
Once it's online, drop me a link in the comments below (or open an issue
on
the Interstice's GitHub repo
), and I'll be happy to link to it :-)
But if you'd rather read more first, the rest of this post has some more details.
Let's start with what I think is the most important question for anything like this
that leans heavily on AI -- how do you stop it from turning into more of the pointless slop
we're getting inundated with these days?
The problem of the Palazzo
This project started when I asked Claude something simple:
I've been seeing some impressive demos where you've build [sic] 3d environments. I
  was thinking of an in-browser walkable model of a palace overlooking a lake
  (think Lake Como but idealised).
This was in the normal chat interface.  It chugged away for a bit, and spat out
an HTML file that was exactly what I asked for!  The scene for the
Palazzo Lariano
is exactly what it came up with -- all I've added is the multiplayer stuff, a bot, and a couple
of outbound portals.
And the problem is that while it's pretty enough, it's kind of uninspiring.  That's hardly
surprising.  All Claude had to work with was what I asked for, and so that was all it could provide.
LLMs can be really creative, but simple requests will get simple results.  So how can
you create a world with personality -- something that people will actually want to visit
and spend time in?
The process I've converged on is to start a new site with a long conversation with
the agent that is going to implement it.  What should it look like?  What, if anything,
is it inspired by?  Is there something in your life (which you don't mind making public) that
it's connected to?
Art direction is also important.  With WebGL, you're not going to get anything photorealistic.
Normal 3D worlds tend to have rather boring flat colours and lighting.  Things seem
to work out best if you give the agent a mood board, a set of images that have the kind
of look that you want -- they're really good at riffing on the ideas, so long as you give
them active feedback.
So: if you create a WWWAD site, don't just spam something out.  Treat it as a creative project,
with the AI as your collaborator and implementer.  Trust me, it's much more fun that way!
And the
AGENTS.md
in the template has plenty of hints to your AI about what kind of things
to ask you about.
Why a core at all?
I recommended earlier that if you want to build your own site, you should start with
the template.  That references two other repos, a
core
library containing a Python server to handle all of the interactivity stuff, and
a
walk
library for the walkable scenes that I think
are most natural for this kind of thing.
But the basic idea of the WWWAD is super-simple: build a 3D scene in WebGL, make it walkable,
and have doors that are actually links to other sites.  Any coding agent worth its salt
can one-shot that.  Just add on some multiplayer stuff, and you're done.  You might
reasonably ask, what's the point of having any core code at all?
The answer is that the "just" in that last paragraph was, as our LLM friends would put it,
load-bearing.  Getting multi-player stuff and voice chat working is pretty finicky.
It involved lengthy tests of bandwidth, microphone behaviour on desktops and phones,
and a whole bunch of security decisions.  I think it's useful to have all of that pre-baked
so that anyone can pick it up.
That said, if you'd like to build your own from scratch, I certainly don't want to dissuade you!
But just be warned that it's not as trivial as you might think, even with an AI doing
the bulk of the work.  It is kind of fun, though :-)
Bots
Right now, there are two experimental LLM-backed characters on the WWWAD.
Amagasa-Dōri
has Ivo, the ramen chef, and
Tallowwick
has Bert Shortmeasure, the innkeeper.
There's also a simpler one, just following a basic script: Flavio the gardener in
the
Palazzo
.  They only interact with people over text
chat right now, though adding on audio might be interesting for the future.
If you want to build your own, there is a
starting template
like the one
for sites.  It's worth noting, though, that site owners have to explicitly authorise
bots before they can connect -- so it's best to build your own site first, or to have
a friend who's already built one.
Still, I think there's a lot of potential to make worlds more interesting by giving them their own
AI inhabitants.  Expect more in the future.
Privacy
Given that these sites support sign in and voice and text chat, it's worth making it clear
what happens with this data.  There's
a full privacy policy here
,
but the short version: I don't want your personal data.  It is a pain to look after and a temptation to hackers. So the sites keep as little as they can.
If you only look around, my server keeps nothing about you but its ordinary web log, for seven days.
If you sign in with Google, my server keeps three things from what Google sends: your email
address, your first name and the number by which Google knows the account. The address
is written to the server's log, which is kept for seven days. I use it for one thing: blocking the account of someone who misbehaves.
What you type or say is passed on to the people it is for and is not kept. The one exception is the bots -- see the privacy policy for details.
There are no adverts, no analytics and no tracking. Nothing is sold, and nothing is passed on except as the policy describes.
What's coming next
The WWWAD project is something I'm actively working on.  There are a bunch of things
underway, and they'll likely be coming to the core as we move into 2027.
Right now I'm working on custom avatars.  The current system only allows you to
appear in a world as a character that the world-builder has designed.  That seems
restrictive!  You should be able to appear as anything you want, within reason.
There's some initial work on that in the
Palazzo
(which, being pretty
basic, is a good testbed for new core features).  I'm hoping to roll that out to
the other sites shortly.
Shared state between users.  Every person on a page is running the same code, and
some events are synchronised with the system clock so that everyone sees them at
the same time (check out what happens to the clock in
Tallowwick
every hour, on the hour).  But it would be nice if a scene had interactive elements
that could be seen by everyone, beyond bots.  Maybe if you try to kick Tallowwick's
chickens, they run around in a panic -- or attack you back?
Bots that can move around the scene like people can.  Right now they're stuck in one
place, or just follow a fixed path.  What if they received information about the
world that allowed them to interact just like people?  Maybe they can talk to
each other?
Any other ideas would be gratefully received -- just drop a line below.
So, that's it
Building your own 3D world -- a place you can explore, share, and where you can spend
time with friends -- is pretty easy with LLM coding agents.  I'm hoping that the WWWAD
is something that might inspire other people to try playing with the idea -- either
using the WWWAD core, or (for the brave with some time to kill) with their own.
If you do create something, please do let me know -- I'll happily link to your site from
the Interstice
!  Just leave a comment below,
or open an issue
on
the Interstice's GitHub repo
.
And as ever: any other comments are also welcome below.  In particular, if you have any
issues using any of the sites, do let me know.  I've tested in Chrome on my desktop,
Brave on my phone, and friends have tried it in Safari on Macs and on iPhones, plus
Chrome on Android.  But I'm sure there are compatibility bugs in there, and would love
to hear about them.
Citing this post
This is a blog, and if you want to link to this post then please do :-)
                However, if you're writing something more academic and need to do
                a proper citation, then here's a BibTeX block to make things easier.
@misc{thomas2026dec-the-world-wide-wad,
  author       = {Thomas, Giles},
  title        = {{A metaverse for the rest of us}},
  year         = {2026},
  month        = dec,
  howpublished = {Blog post},
  url          = {https://www.gilesthomas.com/2026/12/the-world-wide-wad},
}
