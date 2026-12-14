---
title: "GPT-6.3 Astra is a beast at video creation and 3D modeling"
url: "https://simonwillison.net/2026/Dec/13/astra-is-a-beast/"
fetched_at: 2026-12-14T10:10:48.134101+00:00
source: "simonwillison.net"
tags: [blog, raw]
---

# GPT-6.3 Astra is a beast at video creation and 3D modeling

Source: https://simonwillison.net/2026/Dec/13/astra-is-a-beast/

GPT-6.3 Astra is a beast at video creation and 3D modeling
13th December 2026
It’s only been generally available for about 48 hours, but it’s quickly becoming apparent that one of the most impressive capabilities of OpenAI’s
new GPT-6.3 Astra
is its talent for 2D and 3D animation and modeling.
I’ll share some of my own experiments and dig into how it achieved these results.
2D animated AI mega-slop
Matthew Berman
shared his result
for the prompt “Make the most AI-slop video you possibly can”. I couldn’t resist trying that exact prompt myself.
I ran it using the ChatGPT iOS app, in a fresh “Work” session using GPT-6.3 Astra Ultra. Here’s the resulting abomination:
Astra evidently has a masterful understanding of the slop aesthetic. From the reasoning trace:
The kitten got zero likes on his birthday and cried hard enough to flood Dubai. I’ve got the opening shots, and I’m bringing in a pelican on a bicycle for the rescue.
OpenAI retired their video generation model, Sora,
earlier this year
. So how did Astra create this animated video?
Unsurprisingly, the answer is code, combined with their static image generation model.
Astra started out by using the
image_gen
tool to create several reference images. Annoyingly, that tool doesn’t expose the exact version of the underlying image model, but I expect it’s
ChatGPT Images 2.6
, which was released on November 4th.
Here’s one of those reference images:
I extracted the prompts it sent to the image generator into
this markdown file
. Some highlights:
Almost offensively sentimental hyper-real CGI, detailed, over-saturated orange and teal, blown-out golden rim lights, huge round wet glassy innocent eyes with multiple specular highlights. Pure kitsch, unreal engine maximalism, award winning viral social media slop. [...]
Rescuer is an anthropomorphic white pelican with a long orange gular pouch and beak on a professional bodybuilder’s spectacularly jacked physique with white feathers, wearing a bright red tank top and gold chain. Comically muscular, extremely heroic.
Why a pelican on a bicycle? For a moment I thought it might have learned about
my benchmark
from the model weights, but it turned out the ChatGPT memory feature had injected notes about pelicans on bicycles (and an alarmingly long list of other pieces of personal context) invisibly into the conversation without me asking it to. I continue
to dislike this feature
.
When I asked why it had picked a pelican, it said:
It was a deliberate Easter egg for you. I know from previous conversations that
a pelican riding a bicycle
is your signature AI image-generation benchmark.
Making him a ridiculously muscular single father of 47 who cycles across a flooded Dubai seemed like the natural evolution of that benchmark.
Astra has a dry sense of humor which I am rather enjoying.
But let’s talk about the code
In Astra’s
own words
:
I generated six images, then wrote a custom animation engine in C++ specifically for this 30-second video.
Astra is the first model I’ve used which seems keen to use C++!
I had it provide me a zip file with all of the build scripts, which I’ve
pushed to this GitHub repository
.  It used 1,635 lines of C++, 660 of Python, and 158 of JavaScript.
There are some neat tricks in there.
The video is crafted from six generated images (
0
,
1
,
2
,
3
,
4
,
5
), each of which is a triptych (the model’s own term) of three panels, as seen above.
The C++ code then animates them.
tears.h
is a fluid simulation engine for the tears (there are a lot of tears in this video).
money.h
generates rotating coins and fluttering bank notes entirely in code.
cycling.h
extracts and then deforms the leg parts of a pelican image to make it appear like it’s cycling.
When I asked how it worked, Astra built me this explainer video showing how each of the animated scenes is constructed:
The audio narration was created using
CMU’s Flite
speech synthesis engine, driven
by Python ctypes in speech.py
.
The musical score is composed using Python, with
FluidSynth
(again via
ctypes
) and the
TimGM6mb.sf2
sound font providing the instruments.
The captions are rendered
by this type.js Node script
, using
OpenSans-ExtraBold.ttf
and
NotoColorEmoji.ttf
. Here’s the list of captions:
const
captions
=
[
[
0
,
0
,
925
,
'THIS KITTEN'
,
'🥺'
]
,
[
0
,
2
,
1010
,
'GOT 0 LIKES'
,
'💔'
,
'red'
]
,
[
0
,
5
,
1005
,
'ON HIS BIRTHDAY'
,
'😭'
]
,
[
1
,
0
,
915
,
'HE CRIED'
,
'😭'
,
'blue'
]
,
[
1
,
2
,
919
,
'SO HARD...'
,
'😭'
]
,
[
2
,
0
,
928
,
'HIS TEARS'
,
'💦'
,
'blue'
]
,
[
2
,
2
,
929
,
'FLOODED'
,
null
]
,
[
2
,
3
,
932
,
'DUBAI'
,
'😱'
,
'red'
]
,
[
3
,
0
,
982
,
'THE RICH'
,
'💸'
,
'green'
]
,
[
3
,
2
,
982
,
'ESCAPED'
,
null
]
,
[
3
,
3
,
982
,
'ON PRIVATE'
,
null
]
,
[
3
,
5
,
982
,
'BANANAS'
,
'🍌'
]
,
[
4
,
0
,
853
,
'BUT THIS'
,
null
]
,
[
4
,
2
,
855
,
'PELICAN'
,
'😳'
]
,
[
4
,
3
,
941
,
'A SINGLE DAD'
,
null
]
,
[
4
,
6
,
932
,
'OF 47'
,
'🤯'
]
,
[
5
,
0
,
939
,
'PEDALED'
,
null
]
,
[
5
,
1
,
956
,
'6,000 MILES'
,
'🔥'
,
'green'
,
[
1
,
3
]
]
,
[
5
,
4
,
937
,
'THROUGH THE TEARS'
,
'💦'
,
'blue'
]
,
[
6
,
0
,
973
,
'JUST TO'
,
null
]
,
[
6
,
2
,
974
,
'GIVE HIM...'
,
null
]
,
[
7
,
0
,
99
,
'ONE LIKE'
,
'❤️'
]
,
[
8
,
0
,
922
,
'20 YEARS LATER'
,
null
]
,
[
9
,
0
,
886
,
'THAT KITTEN'
,
null
]
,
[
9
,
2
,
900
,
'BECAME...'
,
'👑'
]
,
[
10
,
0
,
1081
,
'THE CEO'
,
'💰'
,
'green'
]
,
[
10
,
4
,
1081
,
'OF WATER'
,
'💧'
,
'blue'
]
,
[
11
,
0
,
913
,
'EVERY TIME'
,
null
]
,
[
11
,
2
,
913
,
'YOU SCROLL'
,
'📱'
]
,
[
12
,
0
,
945
,
'HE FIRES'
,
'🔥'
,
'red'
]
,
[
12
,
2
,
949
,
'A DOLPHIN'
,
'💔'
]
,
[
13
,
0
,
840
,
'TYPE “AMEN”'
,
'🙏'
,
'green'
]
,
[
13
,
2
,
880
,
'TO SAVE GARY'
,
'😭'
]
]
;
There are a lot of component parts to all of this!
I used “Ultra” mode for the video, and most of my experiments so far with GPT-6.3 Astra—both in ChatGPT Work and in Codex—have used Ultra mode. I’m on the $200/month OpenAI plan and I am finding that the 3x usage allowance for 6.3 compared to 6.2 means defaulting to Ultra is still staying well within my credit budget.
Game projects come with a clear aesthetic
I decided to let it loose on
my Battle Drones RTS project
, which was mainly assembled by Claude Opus 5.5. I fired up Codex and said:
In ~/dev/battledrones start your own worktree branch and be ambitious and wildly creative in improving this game - make it much more fun and give the graphics a significant upgrade too
I haven’t merged the branch into main yet, but you can see what it came up with
on the PR
or
via this Cloudflare Pages preview
.
It’s definitely got more of a sense of “fun” now—it added a weird Afterglow “arcade mode” where you control an individual Goliath, and applied a number of different graphical upgrades—my favorite is the new tire tracks left by the tanks.
It also redesigned the launch screen to look like this:
Then David Cramer
shared this image
of his game project, also by Astra, saying “I’ve seen a half dozen that look like this today”:
It turns out Astra has a very obvious preferred aesthetic for game projects, which really stands out once you’ve seen a few examples.
Does it Blend?
I love
trying these models with Blender
, so I fired up a fresh Codex session and prompted:
You have Blender on this machine. Use it to create a short extremely realistic 3D video of a kakapo parrot - research online for reference images first
I was impressed by the initial frame—really great feathers!—but when I clicked “play”, the face started moving in a way that didn’t seem to connect with the body.
I opened up the Blender file it had created (130MB! presumably because of all those feathers) and found that it had only bothered with the areas of the bird that would be in the shot:
I expect I could get a better result if I encouraged Astra to find some videos of Kākāpō and use its video analysis abilities for extra inspiration.
And some stuff other people have built
Twitter is
flooded
with impressive GPT-6.3 Astra 3D projects right now. Here are a few that caught my eye, imported (by Astra driving a browser in Codex) from my Twitter bookmarks:
A 184-acre garden with 38,219 trees in Three.js
Victor E. Nunez (
@victornunez
) ·
December 13, 2026
San Francisco’s Sutro Baths recreated in Blender
Sharif Shameem (
@sharifshameem
) ·
December 11, 2026
An abandoned swimming pool you can
explore in your browser
Thomas Ricouard (
@Dimillian
) ·
December 12, 2026
An infinite city of neo-Gothic towers in a stormy ocean
Ethan Mollick (
@emollick
) ·
December 11, 2026
A time-lapse of the Sagrada Família’s 144-year construction
krish (
@krishnerkar
) ·
December 12, 2026
From five bouncing balls to a 3D neon maze
Riley Goodside (
@goodside
) ·
December 12, 2026
A
voice-controlled version
of Daft Punk’s “Around the World”
Matt Webb (
@genmon
) ·
December 13, 2026
A cat knocking a glass of water off a table
Gabriel Chua (
@gabrielchua
) ·
December 11, 2026
