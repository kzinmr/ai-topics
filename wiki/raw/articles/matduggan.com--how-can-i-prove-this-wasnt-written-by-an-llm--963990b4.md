---
title: "Untitled"
url: "https://matduggan.com/how-can-i-prove-this-wasnt-written-by-an-llm/"
fetched_at: 2026-12-15T10:01:11.520827+00:00
source: "matduggan.com"
tags: [blog, raw]
---

# Untitled

Source: https://matduggan.com/how-can-i-prove-this-wasnt-written-by-an-llm/

Recently I was notified that something I wrote was submitted to Hacker News. Since I don't submit my stuff there, I was as surprised as anyone. The thought "what have I done to deserve this" passed through my head.
To be fully transparent, as if I have another private gear, I don't care if people post my stuff there. Post away. Print it off and use it to line a bird cage. But for whatever reason of all the online communities in all the gin joints in the world, the readers there seem to be laboring under the following mass delusions:
I care a
lot
about them in particular reading my stuff. I don't and in fact no community produces as many vile and frankly bizarre emails as HN. They're welcome to read it, but I take feedback from
https://lobste.rs/
more seriously. I feel like of the two groups, fewer people on lobste.rs work in sales cosplaying as tech executives.
That I am running some sort of con, luring them here on behalf of some sort of commercial interest and if you can't imagine which one, insert your own. Now if you look at the site, this doesn't make a lot of sense since I don't have a newsletter....or ads.
I also don't have tracking cookies, web ads, etc. In fact the only tracking information I was able to find on my website was because of embedded YouTube videos which I didn't realize they did.  Now I get offers to pay me non-trivial amounts of money to put "sponsored posts" onto the site. I have never done it. I won't promise you
I will never do it
because if someone offers me a million bucks....that's gonna be a game-time decision. But I have turned down around $8,000 which I like to think demonstrates some small level of moral high ground.
But something I wrote recently a lot of people immediately dismissed it as "LLM trash". This criticism stuck in my mind. You are welcome to call my writing terrible, but at least I should get credit for actually writing it. Am I, in fact, a robot? Is it possible I died in 2015 when I was on that plane to Dallas that hit extremely bad turbulence and this is hell? I abandoned that existential crisis and went back to the first problem and came up with a first pass idea.
How To Prove A Negative
So there were 2 ideas I started with. One was I could take everything I write here, put it in a repo, then just make the repo public. I didn't like this idea for a few reasons. Sometimes I like to write stuff in the Ghost CMS editor, sometimes I use Vim, but if I had to pick one I'd prefer the CMS editor because its easier to figure out what the end result will look like.
The other thing is that it doesn't help, because I'll forget to commit (like I always do) and then it'll just look like a giant blob of text suddenly appeared. It'll be signed by me, but it doesn't solve my fundamental problem. Could I set up the thing to automatically save and then auto-commit and push? Probably, but also I don't know if I want every single draft of everything I write up on the internet for anyone to just poke around and see every failed idea I've ever had. If you hate the stuff I actually publish, god help you if you saw my drafts.
The second one was to abuse the Ghost CMS webhook system and "abuse" is the
operating word as it was not built for this. Could I fire a webhook every time the CMS auto-saved on a draft so you would see that the draft was built and how it was built piece by piece. I'm an obsessive re-writer, so it's not like I bang out one of these in one pass anyway, so the output would show the "diffs" of all the work as I apply them.
It ended up looking like this:
I'm annoyed I have to do this
Let me be clear about where the blame sits, because I've been called a lot of things this month, and "defensive" is one I'll accept freely. I'm
deeply
annoyed that there is not a reliable watermarking that all LLM providers are legally required to adhere to. We watermark money. We chip dogs. But I feel like this is probably the best least work way that will allow me to continue to do stuff while allowing people
who care a lot
about whether stuff is LLM generated to do their own detective work.
If I get more time, I'd like to add the OpenTimestamps work:
https://opentimestamps.org/
so that there's no possibility of timestamp manipulation. But I think for right now this is the most I care enough to do. Also crypto stuff makes me want to throw up.
You are welcome to go through the source code for this:
https://gitlab.com/matdevdug/minimal-ghost-theme/-/tree/main/provenance-worker?ref_type=heads
Or go see the evidence yourself:
https://provenance-log.mat-2fe.workers.dev/verify/how-can-i-prove-this-wasnt-written-by-an-llm
This is what the end result should look like and I'll plan on publishing this underneath all posts from here on out.
If you know of a better free way to do this, let me know at
https://c.im/@matdevdug
