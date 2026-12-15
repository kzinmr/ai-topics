---
title: "Feed readers have colossal screaming design issues"
url: "https://dynomight.net/feed-readers/"
fetched_at: 2026-12-15T10:01:11.518101+00:00
source: "dynomight.net"
tags: [blog, raw]
---

# Feed readers have colossal screaming design issues

Source: https://dynomight.net/feed-readers/

We, as a civilization, have issues. Tiny snippets of text can’t deal, because stuff is complicated. Formal papers can deal, but they’re slow and kind of boring. So blogs are good.
Also, the things we’re attracted to often aren’t the things we
want
to be attracted to. (Who among us isn’t tempted by pie and sketchy aspartame studies?) If a company curates your media diet for you, they have incentives to exploit those attractions. So it’s good to curate your own media diet.
But how to curate a media diet? People usually subscribe to blogs by email. But there’s a high barrier for doing that. After all, isn’t it odd that in order to subscribe to me, you have to give me write access to your inbox and trust me not to share it with anyone else? And if you subscribe to lots of blogs, then your inbox will forever be in a state of chaos. (Sounds great, right? You should subscribe to me by email. Tell your friends!)
It makes more sense for me to publish a little signal that says,
I’ve written a thing
. Then, when you feel like it, you have a program check for those signals from lots of blogs and organize them in a sensible way. The good news is that we’ve had that technology for decades and every blog already supports it. You download a feed reader, subscribe to some blogs, and then you get something like this:
The bad news is that people hate this. I like it. If you like it then god bless you. Most people hate it and they don’t use it and they’re not going to use it.
For years, I was convinced that feed readers were the one true way to interface with the internet, poised to rise again and take over the world. During that time, I convinced several people to try one. A week later, I’d ask,
How is it? Great, right?
, and they’d politely mumble. What percentage were really using it a few months later? Zero percent.
Why? At a high level, I think it’s pretty simple: In many ways, the experience of using a feed reader is just not that good. Despite everything, I’m still convinced that the issues
are mostly solvable
. But doing that requires being realistic about what the problems are.
How it feels when the pixels reach your brain
Say someone goes on vacation for a week, then opens up their reader and sees the above interface. How do they feel? Most people feel like this:
If you open a social media feed, it feels like a buffet of stuff you can consume if you want. Even a physical newspaper feels like a buffet of stuff to read if you want. A reader with ever-increasing unread counts feels like a
chore
, a list of problems piling up for you to deal with. Thus, I propose, don’t do that.
1st law of feed readers:
Thou shalt not have unread counts.
How? I’m not sure exactly, because that premise leads to a design space that’s largely unexplored. But consider the simplest possible thing: Just delete unread counts and replace them with the last time each blog published.
Isn’t that removing information? And doesn’t it basically just leave you with a list of bookmarks glued to a consistent reading interface? Yes. And I’m convinced that for most people that’s better, because it feels like a list of
options
rather than
responsibilities
.
I stress that this surely isn’t the “right” way to avoid unread counts. That’s my point—it’s the stupidest possible thing. And yet, when I tried it for a while, I found that even I, feed-reader-diehard, kind of liked it better.
Why? Well, here’s what happens to me with unread counts: Alice publishes something, and I tell myself,
I should read that
. But I don’t feel like reading it right at that moment. So I leave it unread. And then I think that again and leave it unread again, over and over, for weeks, before finally admitting that I’m a pathetic person, and marking all of Alice’s posts read. In practice,
most
of my unread posts are in some phase of that cycle, because the things I really want to read, I read immediately. This was giving me a vague sense of dread, only noticeable when it lifted.
If you don’t have that problem and you love unread counts, then you should get unread counts. The whole point of feed readers is that you’re supposed to be in control. Still, I think it’s telling that essentially no social media platforms have unread counts. If we want feed readers to stop being out-competed, we need to accept that lesson.
Memetic Kessler syndrome
The above interface has a three-level hierarchy of (blog titles) → (post titles) → (words). Sometimes these are on different screens. Either way, you can’t really see what’s new without navigating around, which is in conflict with the idea of presenting a delightful menu of cool stuff.
Thus, many feed readers have a single view showing all the new posts from everyone. This is a disaster.
(How do you feel? Eager to dive in?)
Just because Alice publishes constantly doesn’t mean you want to give all your attention to Alice. Possibly it means the opposite. And solve for the equilibrium! If everyone used an interface like that, authors would be put into an arms race of publishing ever-more frequently, leading people to refuse to subscribe to more than a few blogs. Which… resembles our current reality, because that’s also what your inbox looks like if you subscribe to a lot of blogs by email. Say what you will about social media, it won’t bother you with Open Thread MMCCX unless you’ve shown interest in Open Threads I-MMCCIX.
2nd law of feed readers:
Thou shalt not show a flat list of all recent posts.
Some people defend flat lists on the grounds that the above disaster is a skill issue. You, the reader, should be curating your subscriptions to remove the noise.
Maybe. But empirically, what happens if someone opens their inbox and sees a bunch of boring stuff? Some people will think,
I need to curate my subscriptions; That sounds fun; I love curating stuff.
But for most people, their first instinct will be to close their inbox and mentally note that
open inbox = non-rewarding activity
.
And remember, you subscribed to Alice for a reason. If she wrote something good before, she’ll probably do it again. If your only option is to unsubscribe completely, then you face difficult/annoying choices that feel like WORK and RESPONSIBILITY rather than ENJOYING COOL NEW STUFF, which is bad.
3rd law of feed readers:
Thought shalt avoid forcing thy user to make difficult/annoying choices.
So what can you do? Well, you could use a different interaction model. You could add some kind of filters and make curation good/easy/fun. Or you could introduce some algorithm.
Doritos® loaded Cool Ranch® cheese snacks
If you want to stare into the dark heart of humanity, standard advice is that you should visit
youtube.com
from a device with no browsing history. Thinking I’d share a screenshot, I just tried that, but holy shit, it is not suitable for a family blog. Without scrolling, I could see nine videos, namely (1) political rage, (2) superheros, (3) war porn, (4) political rage, (5) culture war, (6) guy with weird expression, (7) thirst trap, (8) guy looking at food, (9) thirst trap. (This was from a new IP address, in incognito mode, on a computer where under normal circumstances youtube is exclusively used to listen to AC/DC.)
People often argue that I shouldn’t blame this on the poor algorithm. It’s not that it
wants
to show me political rage and thirst traps. If I made an account and only showed interest in Danish poetry, then I’d see only Danish poetry. It’s just that most people are drawn not to Danish poetry but to political rage and thirst traps, so that’s what shows up by default. In the end, we all get what we deserve.
My position is—hold on; AAH; AHHHHH; WHAT—my position is somewhat different. When I read a book, I find that it’s nice to do that in a room that doesn’t have a bunch of naked clowns frantically waving at me. Because while I don’t want to be distracted by frantic naked waving clowns, the way my brain works is that I am in fact distracted by frantic naked waving clowns. Even if I could hypothetically make the frantic naked clowns disappear by acting like I don’t know that they’re there, I see no reason that I should have to make the effort.
I think it’s crazy that most of us have accepted living in an information environment that is to some degree working against us. One of the first lessons on being human is that there’s one version of you that wants to smoke weed and eat pie and gossip and a second version that wants to make friends and learn to draw and go hiking. The second version is the better leader but must use many contrivances to keep the first version from ruining everything. Technology should aid the better version of you, not undermine it.
Much of the charm of feed readers is precisely that they don’t try to engage you, or really try to do anything. They just give you what you asked for. This feels fundamentally more healthy. But there’s an irony here, right?
Feed readers are great, because they don’t try to engage you.
So they’re less engaging than social media.
So people don’t use them.
Instead they use social media.
Does this mean that feed readers are doomed? In order to defeat tiktok, you must become it? Not at all.
Say your house has a haunted room with 5,000 bags of Doritos® loaded Cool Ranch® cheese snacks. They are restocked each morning. You can’t wall off the room. If your goal is to eat a healthy diet, then what should you buy when you go shopping?
Well, some people have lots of willpower or don’t like Doritos® loaded Cool Ranch® cheese snacks. They can buy healthy food. But other people love Doritos® loaded Cool Ranch® cheese snacks and have a hard time resisting them. If those people only buy maximally healthy food, they’ll often find themselves eating Doritos® loaded Cool Ranch® cheese snacks instead. So it’s probably best if they buy some food that’s less than maximally healthy, but still healthier than Doritos® loaded Cool Ranch® cheese snacks.
(Also, you should try to enjoy your life, which probably means sometimes buying food that’s less that maximally healthy even in the absence of a haunted Doritos room. But I digress.)
To spell out the analogy:
Food
Attention
Doritos® loaded Cool Ranch® cheese snacks
The stuff you read/watch that isn’t part of your best life
Healthy food
What you’d be reading/watching if you were living your best life
The food you buy
Your curated media diet
Haunted Doritos room
The whole internet, sitting there, optimized to capture your attention
The biggest flaw of this analogy is that it’s too weak. If everyone reading this had haunted Doritos rooms installed, most of you would probably resist the D®LCR®CSs without issue. Meanwhile, everyone has trouble resisting the Optimized Internet, because it’s the most irresistible thing ever created.
Anyway, the point is that people choose less engaging stuff all the time. It’s just that there are limits, so making something that’s
too
non-engaging is counterproductive. And there’s no single correct level of engagingness, it depends on the user’s personality and values.
4th law of feed readers:
Thou shalt be as engaging as the user wants you to be.
The central tension
I’m worried that someone might read the previous section as suggesting that the central problem in feed readers is deciding how much algorithm to use. So I want to stress that I don’t think that’s true at all. The central problem is something completely different and much harder to resolve.
While I don’t claim to know the best design, we can identify the core properties we want from a feed reader. Something like:
It shows you cool stuff.
It feels like a menu of delightful options, not a list of dreadful tasks.
Curation is easy / fun.
Even if the user doesn’t do much curation, it still does something reasonable.
I suppose you
could
build a “tiktok for blogs” with zero manual setup. I guess you’d swipe between blog posts and it would automatically learn what you like based on how much you read before swiping? As far as I can tell, that doesn’t really exist.
All my concerns about Doritos® loaded Cool Ranch® cheese snacks notwithstanding, I’d still prefer to live in a world in which everyone on the subway is staring at blog posts rather than our current reality where they’re staring at short-form video. So I cautiously wish that did exist. (Hey you, person with AI subscription, go make that exist.)
And a hypothetical tiktok for blogs need not be evil.
Algorithmic ranking is unfairly maligned
. The problem with tiktok isn’t that it uses an algorithm. The problem is that the algorithm’s sole goal is to maximize the amount of time you spend on tiktok. You could have a version that’s aligned with your goals, say by only giving you stuff you explicitly upvote or by trying to manipulate you into leaning about epistemology.
Still, that’s not what I want. I want to follow
writers
, not just read
writing
, because when I follow people over time, I build up some context that allows me to understand where they’re coming from / feel like I am friends with clever charming internet person. And I want to
choose
what I read at any given time, because I’m fickle and I don’t think it’s possible for a feed reader to predict my whims.
The lesson of history is that people
usually
like to choose. Pure algorithmic ranking is popular for—what—tiny snippets of text, short-form video, dating profiles, and perhaps music? But it’s not popular (not
pure
algorithmic ranking) for books or movies or podcasts or artwork or concerts or hiking trails or perfume or haircuts or meals at restaurants. I don’t think there’s any mystery as to why. Reading a book takes a long time, so it’s worth investing some effort to find a good one. The fastest way to decide if you’d like a tweet is to read the tweet. Blog posts are at a tricky intermediate point
where people want to invest
some
effort in choosing, but not
too
much.
So the central tension is not the amount of algorithm. Any amount is fine, provided it’s working for the user, and people probably don’t want pure algorithm anyway. Instead, consider another way of phrasing what we want from a feed reader. It should
show us what’s new; and
not fill us with dread; and
promote stuff we’d like, hide stuff we wouldn’t like; and
keep everything in a predictable place, so we can choose.
The central tension is that this appears to be impossible. Unread counts are great at showing what’s new (#1) but terrible for avoiding dread (#2) or not bothering you with stuff you wouldn’t like (#3). Algorithmic ranking is good for promoting stuff you’d like (#3) and for avoiding dread (#2) but terrible for keeping everything predictable (#4).
Is it theoretically possible that there’s some undiscovered design that somehow avoids these tradeoffs? I suppose. But I doubt it.
No magic bullet
It’s interesting to compare to podcasts. They face much the same central tension as feed readers. And yet, people actually use podcast apps! You
could
subscribe to podcasts by having the producer email them to you. But that sounds ridiculous, right?
Historically, podcasts actually grew out of blogs and feed readers. (Podcasts are, in a sense, literally
audio blog posts
.) And early podcasts apps used the same two interaction models I criticized above, namely the
Dread Sea of Unread Counts
and the
Agonizing River of Unsorted Posts
. But designers eventually noticed that people hate these. As early as 2010, Marco Arment
argued against
unread counts:
Features that I don’t personally believe in [include] an unread-count icon badge. I believe unread-count badges signify unseen items with some degree of urgency or time significance that were triggered by other people or external events.
In 2014, his Overcast app killed unread counts. Instead, users could sort podcasts into groups and prioritize shows within those groups. In 2016, the Castro app killed them by giving users a “triage inbox” of new episodes that they could add to their queue, if they felt like it. The interface made this feel optional and low-stress.
Over the following years, most other apps followed suit. Today, they offer some combination of:
A Netflix-style algorithmic mishmash of “shelves” like Continue Listening or Favorite Feeds or You Might Like.
A simple list of all subscribed podcasts, perhaps sorted by recency and/or how much you actually listen to them, and perhaps with some subtle subtle indicator of newness.
A firehose of all recent episodes from every subscription.
A queue you can manually add episodes to, perhaps auto-populated with other episodes that come next in the list you started playing from.
Per-podcast rules to automatically populate the queue. You might set Alice’s podcast to,
Keep latest episode only, at the top of queue
, while you set Bob’s podcast to,
Keep everything, at bottom of queue.
No one has found a magic bullet that made the central tension disappear. Instead, they just try to make good tradeoffs. And, because tradeoffs are unavoidable, they also offer multiple views with
different
tradeoffs.
5th law of feed readers:
Thou shalt try to make good tradeoffs.
6th law of feed readers:
Thou shalt offer different sets of tradeoffs.
We shouldn’t try to learn
too
much from podcasts. For one, I’m not sure that podcast apps are all that great. How many people really set up per-podcast queue rules? (I just wondered: Does my podcast app support that? Sure enough, there are some jagged menus that do that. I’d never seen them before and was barely even aware that the queue tab existed.)
And despite superficial similarities, podcasts and blog posts are very different. Listening to a podcast is passive. But you are currently looking at these words and hopefully not driving or cutting vegetables. Your fingers are right there, close to an active screen. So feed readers have far more scope for user interaction.
And I subscribe to ~20 times as many blogs as podcasts, because text is skimmable. Maybe that’s a personal quirk. But I also read blog posts from new people almost every day, because
text is skimmable
.  Meanwhile, you will have a hell of a time getting me to invest 30 minutes to try out a new podcast. (Turning it into skimmable text doesn’t work, because that text doesn’t really reflect the podcast listening experience.)
Overall, blogs seem to present a more tractable design problem than podcasts do. And yet, people use podcast apps, and don’t use feed readers.
Some design ideas that don’t seem totally horrible
Have I mentioned that I don’t know the best design for a feed reader? Still, I have some thoughts.
To start, what should the top-level view or views look like? One option is a list of blogs, like in the traditional interface at the top of this post. This presents two challenges namely, (a) how to indicate if there are new posts lurking behind a blog name without stressing out the user, and (b) how to promote/demote blogs that the user does/doesn’t read, without making them feel disoriented and manipulated.
Problem (a) is solved by deleting unread counts and replacing them with something more calm, like when the last update was, or perhaps an indicator that there’s a recent post the algorithm thinks you might want to check out. Problem (b) is trickier. You don’t want to drown the user with “vampire blogs”, but you also need to keep the list predictable so they can find stuff. One simple compromise is to put feeds into a few buckets based on how much the user actually reads them. Then you show all the blogs in each bucket in alphabetical order and
slooooowly
update the buckets as reading patterns evolve. On a phone that might look something like this:
Is this perfect? Definitely not. (You can’t see post titles without interacting!) But it’s one way to trade the tradeoffs, and one that behaves sanely for people who make zero curation effort.
A second option for the top-level interface is some kind of list of posts. This has the advantage of directly showing new stuff. But I still think it’s a total disaster by default, hence the 2nd law. But it’s useful in some cases. Obviously, it works for the ultra-hard feed reader completionists who use it now, small in number but dear to our hearts. It might also work if combined with some opinionated rules or filters. And it could work as a secondary
Chef’s Choice
view that doesn’t try to be comprehensive, but just shows a few things the algorithm thinks the user shouldn’t miss.
Personally, I’m fond of a third option, which is a sort of hybrid:
The idea is to show all subscribed blogs, sorted by last publication date, along with the last N posts from each, no matter how old or new. Clicking a post takes you to the post, while clicking a blog name takes you to a list of all posts from that blog. Viewed posts get a subtle color change but don’t disappear. This strikes a nice balance between presenting new stuff, keeping things organized, and not letting blogs completely take over just by publishing constantly.
I’ve been using a version of this for a few months and I like it. But I found that it didn’t really work without some additional curation. I subscribe to a
lot
of blogs, including many that often publish stuff I like but even-more-often publish Open Threads and New Podcast Alerts and Paid Posts That Cut Off After 500 Words. With a pure firehose, these make life unlivable. The hybrid interface greatly limits the damage by keeping things organized and limiting the number of posts they can show. But they’re still constantly jumping to the top to show stuff I don’t care about.
Additional curation; that sounds like fun; I love curating stuff
So, if the top-level interface just shows blog titles, then you need to decide what blogs to show in what order. That doesn’t seem too bad. But it sure would be nice to immediately show post titles. (Remember: Delightful menu of cool stuff.) But this seems to require some kind of finer-grained post-level curation. How to do that?
Well, you start by reminding yourself that people want to (a) see stuff they like, and (b) not have any magic algorithm moving around or hiding things, and (c) spend zero effort creating filters or rules. Since that’s impossible, something has to give. But what?
Well, you can ask the user to create rules. But if so, it must be
really
easy. I doubt that more than 10% of users will spend more than a few seconds on this, and only that if it’s ridiculously easy and obvious and delightful. Instead of thinking about
the easiest way to manage a powerful set of rules
, I suggest thinking about
what rules are possible given the ultra-severe constraints that human nature places on simplicity / easiness / obviousness / delight?
And yet, those simple rules must be sufficient to spark joy when they look at the list of post titles. A few boring titles are fine, but users need to see
mostly
good stuff despite expending almost zero effort. That’s just how it is.
I think there’s a promising pattern for this lurking in podcast apps. In some of them, subscribing to a podcast merely adds the episodes to your triage inbox. Then, if you want, you can mark the episodes of that podcast to get auto-queued. This effectively means there are two
subscription levels
. This is a good idea. It lowers the stakes when subscribing and it makes it emotionally easier to deal with someone who’s producing too much noise. (Instead of cutting them out of your life completely, you can just kick it back to your triage inbox.)
While I’m not a fan of triage inboxes, there are many kinds of subscription levels worth exploring, for example:
show everything immediately and keep it at the top until I finish it
show everything immediately and then let it gently fade away
occasionally show me all new posts all batched together
only show me things you really think I’ll like
occasionally add posts to some dusty secondary tab
bookmark, but never add posts anywhere.
Probably there should be 3-4 options at most. The right options depend on the rest of the app. The options need to be simple and delightful and obvious  Still, I suspect this idea could take you quite far. And what I really like is that all the levels for all subscriptions can be seen and adjusted from a single screen:
If you do this, then it’s probably a good idea to default to having an algorithm gently move things around, while letting the user user take control if they want to.
Finer-grained curation
But say you want finer-grained rules like,
please god no more Open Threads from Alice
. Forget where these rules come from for a moment. How can you make it a good experience just to
coexist
with these kinds of rules? The challenge is that people don’t want to think about them most of the time, but they also don’t want to “trust” them.
I actually think this has a pretty clear solution: If someone goes to the screen for a specific blog, they should always see all posts, including the filtered ones and
why
they’re filtered.
Suppose that view exists. Doesn’t the model for users to create rules now almost suggest itself? Users should go to that screen and hit (filters) → (number of words) → (at least) → (1000), and the screen should instantly reflect the new filter regime. If they see something being filtered that they don’t want filtered, they should hit (e.g. “economics ∈ tags”) to delete or modify it.
But don’t people hate creating rules? Yeah, probably. No one will use a feed reader that requires that. But that’s OK! It just means that you must provide a reasonable default experience for people who want a casual relationship with their feed reader. Once (if?) they’re invested and subscribed to 700 blogs, they should have the option to add rules and make that experience even better. It’s not that rules aren’t valuable, it’s just that if they’re
required
, then no one will grow into the position to experience them. If people had to learn to use pivot tables before they could use spreadsheets, then no one would use spreadsheets. And yet, lots of people use pivot tables.
But say you don’t want users to have to create rules, but you also don’t want to resort to algorithmic ranking. There is a third way. You could use algorithms not for ranking, but to
suggest rules
. If I see Open Thread MMCCX and press ☹, the algorithm could say,
You’ve ☹-ed 7 posts from alice’s blog with “Open Thread” in the title. Do you want to filter those?
But seriously, don’t people hate creating rules?
OK, yes! Maybe rules as discussed in the previous section should be part of the solution at all. But if you want fine-grained post-level curation and you don’t want rules, that leaves you with algorithmic ranking.
I see three major concerns about algorithms: They could be inaccurate, they could be evil, or they could require the user to spend too much time rating stuff. For feed readers, I conjecture that none of these are huge problems.
To start, why do people think algorithms are inaccurate or evil? Well, if you go to Netflix today, there are match % numbers, but they are worthless. If you go to tiktok, it is very engaging but also soul-shriveling. But in the long-long ago, you could rate movies with stars on Netflix and get predicted star ratings which were very good. We
know
why Netflix killed star ratings. It wasn’t because they were inaccurate. They killed them because some people don’t like rating stuff, because the things you watch are different from the things you rate highly, and because Netflix wants money.
That is to say, if you had users rate individual blog posts, I expect that algorithms would be
very
good at predicting what ratings they’d give to future posts. I think people underrate this, simply because we don’t interact with many algorithms that work that way.
And the algorithm doesn’t even need to be clever. It’s not trying to choose the best movies from the last 100 years. It just needs to take a small set of recent posts and conservatively filter out the ones the user won’t read. Often that will be very simple things like,
Don’t show Open Threads from Alice
or
Don’t show posts with more than 3000 words from Dynomight
. Think of something similar to a spam filter, except solving a vastly easier problem.
Still, isn’t it a bad experience to ask users to rate posts? Maybe. It’s a compromise. But because the problem is so easy, I think the algorithm could do very damned well with very few ratings. In steady-state, the user shouldn’t need to do more than correct the occasional mistake. Nobody looks forward to marking emails as spam, but it’s not a huge burden.
But maybe people don’t want that. Or maybe there’s too much distance between explicit ratings and behavior. If you use explicit ratings only, maybe users will give high ratings only to blog posts about Danish poetry, then they’ll look at their feed full of Danish poetry, yawn, and go back to social media, where they can get political rage and thirst traps.
Fine. Just use implicit signals like reading behavior. The amount of evil this can produce is quite small, because no matter how much you pander to the user’s grubby implicit preferences, you’re still working inside a set of user-chosen subscriptions. That still leaves you very,
very
far from social-media style engagement-maxxing.
Still worried about algorithms being evil? Then I suggest, following the 4th law, to give the user an explicit engagement slider. Let them choose how to balance their explicit ratings with the implicit preferences revealed by their behavior. Start it somewhere in the middle. Hell, start it out weighted towards engagement. No matter where they put the slider, it will still be better than the alternatives.
It’s the small things
Actually, it’s not the small things. It’s the big things. But there are also a huge number of details that feed readers often don’t get right.
Search should work. If I search for “dyn”, it should ~immediately show me ~all the blogs that start with “dyn”, sorted in some sensible way. I shouldn’t need to know what a URL is. It just needs to work.
If I start reading a post and then go back to it later, it should remember where I stopped. That’s what happens if you stop watching a movie or listening to a podcast. Yet almost no feed readers do it, leading to sub-socially-optimal production of 5871-word long manifestos about feed readers.
Footnotes should work. We need more footnotes! If you click/hover on a footnote, it should do some sort of nice popover/sidenote thing
in the reader
. Currently, some readers do an inferior thing where they jump to the bottom and back, but they only do it if the blog uses the right technical incantations
, so users have no way of knowing if clicking a footnote will do that, or open a web browser, or do nothing. It needs to always work.
Modern phones have a weird feature they call “sharing”, which is basically a general way to send signals between different apps.  The one true workflow to subscribe to a blog is (see blog post on web) → (share to feed reader) → (subscribed). Many feed readers support this already, but as far as I can tell almost no one
knows
they support it, so instead people end up hunting for special feed URLs or trying to use (broken) search. If you offer some way to search or paste in a URL, tell users
on that page
that there’s an easier way.
I want to go fast. At least, if the interface requires you to interact to see new posts from different blogs, that interaction needs to be
really
fast, because you need to do that many times just to get a sense of what’s new.
Tables should work. Even if the table is huge, it should work. (This is harder than it might seem.) And equations, blockquotes, lists, blockquotes inside of lists, expandy boxes, and multiple image formats: They all need to works.
Since I’m being so demanding, let me also suggest something that
doesn’t
need to work at first, namely multi-device sync. This is definitely a nice feature, but it’s technically difficult, because it means you can’t just build a self-contained “app”. Instead you have to have to have some way of saving and restoring state, and then build some kind of internet service thing that can resolve conflicts between different devices. This calcifies design choices when you need to stay flexible. Once you get over the idea of unread counts, it’s not worth it. Worry about it later.
Get to it
I’ve laid all this out in such ridiculous detail because I really believe this is a problem where someone with good taste can have a large impact. You don’t need to fight network effects like you would if you were trying to displace Instagram. Blogs already exist. And there’s very little that’s
technically
difficult about making a feed reader at this point. Whatever ideas you might think of, AI can probably conjure them into existence in a few minutes. But this is an extremely difficult
design
problem. What’s needed is for people with uncompromising taste to iterate over different designs and will something great into existence. (For the moment, we still need humans for taste.) So please do that. Make something delightful.
