---
title: "Introducing OoOpsie"
url: "http://xania.org/202701/introducing-ooopsie?utm_source=feed&utm_medium=rss"
fetched_at: 2027-01-02T10:00:58.213918+00:00
source: "xania.org"
tags: [blog, raw]
---

# Introducing OoOpsie

Source: http://xania.org/202701/introducing-ooopsie?utm_source=feed&utm_medium=rss

Introducing OoOpsie
Written with LLM assistance.
Details at end.
A few months back I sat down to chat with a few folks from JetBrains for a podcast
, and one of the questions was
something like “what would you do if you had lots of spare time?” My answer was that I’d always wanted a way to watch a
real CPU run code out of order. It’d be the culmination of all my hobbies
:
Compiler Explorer
and
compilers,
emulation
and simulation, and reverse engineering
how out-of-order CPUs work
. It had always been a dream, and I had vague plans to
look into it when I retired.
Then on Christmas Eve I was preparing for a
live session
I was doing on Christmas morning, and thought: well, with AI maybe I
don’t have to wait.
So here’s
OoOpsie
, the
O
ut-
o
f-
O
rder
P
ipeline
S
imulator and
I
nteractive
E
xplorer
. It runs a program on a simulated CPU, in your browser
, and you can step through it one
clock cycle at a time.
The hatched instructions are on the wrong path, but the CPU won't find that out for another four cycles.
What it shows
You probably know this, but modern CPUs don’t run your program in the order you wrote it. They fetch a whole bunch of instructions, work out which ones
are ready to go, and run those first. When they get to a branch they
predict
which way it’ll go and carry on fetching from
there; if the prediction was wrong then everything after the branch gets thrown away, and they start again from the right place. They have sophisticated caches that try to hide the latency of memory, and predict memory accesses too.
You can see all of that happening in OoOpsie: instructions being fetched, sitting in the scheduler waiting for their inputs,
overtaking each other, and then retiring in the original order. The built-in programs come with guided tours, and you can write your own
code too – it’s sent off to Compiler Explorer to be compiled.
Instructions on the wrong path really do execute in OoOpsie, too, just like on a real CPU
. They compute values and pull lines into
the cache
before they get thrown
away, and that’s enough for
Spectre
to work without any special code for it in the simulator
.
The CPUs
You can pick from 34 at the moment
. The first was a “toy” core
that’s a bit easier to follow, and since then it’s gained
Intel cores from the
8086
to Granite Rapids, AMD’s Zen 2 to
Zen 5
, three Arm
Neoverses
, a
RISC-V
, and a
DEC Alpha
.
The oldest is the
IBM 360/91
from 1967, whose floating point unit is where
Tomasulo’s algorithm
comes from
. Being able to just tell an LLM “hey can you add
some new cpu
please” and have it appear within a few hours is mind-blowing, honestly.
It does a few consoles as well. I used to
work in games
, and one of the example programs is the vertex loop from
Red Dog
, a Dreamcast game I worked on that came out in 2000. In
the comments
I’d written down which cycle I thought each
instruction would run on (“7 hooray!”), and they add up to 32 cycles per vertex.
OoOpsie makes it 33
,
so 24-year-old me wasn’t as wrong as I thought he’d be!
Red Dog's vertex loop on the Dreamcast's SH-4, which can run two instructions at once.
How accurate is it?
The programs really run, and on nearly all the out-of-order cores each instruction’s result is checked against a much simpler interpreter as it retires. The timing is
harder, as the manufacturers don’t publish much of what you’d need to know. For ten of the Intel and AMD cores we measured the
instructions ourselves
on real machines, a few of them rented from
AWS
, and some borrowed briefly from work (thanks!). The
BHive
project has published timings of
lots of short blocks of code on a real Skylake, and we’re within 10% of theirs for 89% of the 5,000 we tried.
That’s all short snippets, though: none of the cores have been compared with real hardware on whole programs yet, and several of the older
ones are pretty approximate. The “What’s real” page on the site says what we know about each one.
We’ve leant heavily on people who’ve spent years working out what’s inside these chips and publishing it.
Agner
Fog
kindly let us use numbers from the instruction tables, and everyone else is in the site’s credits (it’s a long list).
Who wrote it
Claude
did: all the code, and nearly all the words on the site, with considerable guidance from me to try and get it sounding a little less…LLMey. I decided what the code should do, how it should look, what approaches to take, how to make it modular, advised on testing, ran tests on my own
machines to see if it matched, and argued about how it should all fit together.
On the first day, for example, there was a caption that said “Fetch starts in cycle 29”. I asked why, and Claude said the caption was badly worded and
it’d get it reworded. It wasn’t a caption problem, though! Fetch starts at cycle 0, and then there’s a
LOOOOONG
wait
while the first instructions come from memory. The simulator had that right, but the display didn’t show any fetching
until cycle 29. LLMs are powerful tools, but like any tool they need to be used carefully and advisedly. I can’t imagine I caught all of the issues, so I’m hoping that now it’s public I can crowdsource any fixes.
I have very mixed feelings about all this. I would never have had the time to make it without Claude, but it doesn’t feel like it’s “mine”.
I’m thinking of myself as the
executive producer
, I suppose. I do take responsibility for it though, so if you find something wrong please tell me at
bugs@ooopsie.dev
and I’ll get it fixed.
Having a go
It’s at
ooopsie.dev
, and it runs in your browser. It works on a phone, but it’s quite a lot better on a big screen. One day I’ll make a website that works on a phone screen but I’m pretty rubbish at it, it seems.
The “Show me around” button is the place to start.
Let me know what you think on
Bluesky
or
Mastodon
!
Disclaimer
This article was written with
LLM assistance
: Claude interviewed me, wrote a draft from my answers and from things I’d said while we were building OoOpsie, and then I went in and hacked it around to fit what I wanted to say.
