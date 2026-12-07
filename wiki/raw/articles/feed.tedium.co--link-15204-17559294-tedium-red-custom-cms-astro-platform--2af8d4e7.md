---
title: "What It’s Like To Build A Custom CMS For Yourself"
url: "https://feed.tedium.co/link/15204/17559294/tedium-red-custom-cms-astro-platform"
fetched_at: 2026-12-07T10:10:30.422786+00:00
source: "tedium.co"
tags: [blog, raw]
---

# What It’s Like To Build A Custom CMS For Yourself

Source: https://feed.tedium.co/link/15204/17559294/tedium-red-custom-cms-astro-platform

As long-time readers of Tedium are probably aware,
we screw with our content systems pretty often. All the time, even.
Over the years, we’ve redesigned the site four times, and switched CMS platforms from Ghost, to Craft, to Eleventy. Today, we’re not changing the primary design of Tedium; minus a few tweaks here and there, it’s staying put. But what is changing is happening under the hood.
Since about August or so we’ve been experimenting with the idea of building a custom system for our content, built on top of
Astro
. I call this system Tedium Red, after the fact that all of my major creative works have worked in a specific hue of red over the past 17 years or so. The first site to move over was
Boxed News
, a newsletter built from the ground up to use this CMS.
An example of Tedium Red’s backend, as shown on this post.
But I also had aspirations to move other sites over to it, just to have everything work roughly the same.
ShortFormBlog
went over last week, and our domain-ownership side quest
DairyCrates.com
went over yesterday. (For comparison of complexity: ShortFormBlog has 30,000 posts that were previously spread over two sites; DairyCrates.com has two.)
(For the die-hards:
Midrange
is not yet on Tedium Red, but it is on Astro.)
Today, Tedium finally joins the rest of the Tedium Red lineup. And other than a few quality-of-life improvements, including an improved search engine and a long-desired dark mode, it’s mostly the same site as it was yesterday.
Boxed News, tweaking a web tile on the Tedium Red backend. The tile includes live content.
But under the hood a lot of stuff is happening, including the ability to build complete emails within the CMS, better image-management capabilities, and the ability to create custom design languages on the fly.
So, why do something as insane as create a private, white-labeled CMS setup for my writing? A few reasons:
The benefits of static, the perks of a backend.
We had a pretty good thing going with our prior CMS, Craft, which had some pretty solid GraphQL support, allowing us to put the actual content on a static Eleventy site. However, one challenge we were running into was that, every time we wanted to fix a spelling error on the site, it required a full push, which could take as long as five minutes.
Craft
, whose team has been more than gracious over the years, is a fine CMS. But as I was mostly running a static site, I was running into nagging maintenance issues that would have pushed a bigger rethink anyway. If I’m going to make a change, why not bite the bullet and make it a full-on leap?
Maybe it’s finally time to look past PHP.
Back in 2024, I explained how, at the tail end of 2018, I went on
a long research excursion through the many content management systems
before I landed on Craft. I found myself shocked when I realized that CMS platforms based on
PHP
were pretty good and other ecosystems less mature. But a lot has changed since then, most notably the emergence of Astro as a very flexible base for building a content site, not just on the front-end, but the backend as well. This can be seen through
Cloudflare’s work with Emdash
. I considered leaning into Emdash, but ultimately decided that building around my own stack was best.
A separation of concerns.
The basic workflow of a Tedium Red CMS site is this: I work on any design or backend needs on a local build, which then gets automatically pushed to an admin interface, and then, once approved, gets manually pushed to the live site, which has no ability to log in. Security is a key reason for this. The admin interface is only accessible via Tailscale, meaning that I’d have way bigger problems than a missing password if an intruder got in.
Maximizing consistency, minimizing platform exposure.
By moving to my own content system, I can use the same tooling for everything. Previously, ShortFormBlog lived on a combination of WordPress and Tumblr, DairyCrates was randomly on Ghost, and Tedium was on its hybrid Craft/Eleventy setup. By moving to one thing, it makes it easier to deliver images through one service, or build content using the same shapes. (We’re ride-or-die for bbcode-style shortcodes over at Tedium LLC.)
I can whip up something quickly—and use it everywhere.
One thing I focused on building for Tedium Red was a system so every piece of content could be delivered in multiple forms, be it web, email, RSS, or frontiers unseen. This came in handy this past week when the concept of
Web Tiles
went semi-viral on the AT Protocol. That allowed me to lean into my work to
deliver a straight-up newsletter in a post
, no need to visit the website.
If the goal is to go POSSE
, in IndieWeb terminology, it’s better to build the underlying infrastructure to make that easier to do.
There are further content optimizations to be made, I’m sure. I could probably make the sites cross-post with one another easily, or build a way that to turn any long-form Tedium issue into a custom-printed zine that lands at your door.
For years, doing stuff like this either required a lot of manual work or would have to rely on plugins that kind of did what we were hoping for, but not quite. (And yes, there was a little help on this, mostly Claude and Deepseek.)
One early experience I had with the latter involved us relying on a Tumblr plugin for WordPress that made it easy to crosspost our content cleanly. This became a talking point in
articles about ShortFormBlog
from back in the day. But one day, Tumblr changed its API, and the developers of the plugin had moved on. We were forced to come up with a new system to upload, around which point we discovered Markdown.
It worked out in the end—Tedium Red’s editor is built around a mix of Markdown and shortcodes. But if we’re actually structured to anticipate our needs, rather than being at the mercy of a project that might not have the juice or the shifting tides of a random platform, that gives us way more flexibility to jump on the next thing.
I think it should be clear that, beyond writing, the parts of actually building a site are what make me excited about publishing. It’s my goal to improve on those parts while I’m delivering stories about salsa jars. I hope that point comes out clear in this post.
CMS-Free Links
A big shout to the Video Game History Foundation,
which put an incredible amount of work into explaining what exactly happened when
Nintendo attempted to work with the state of Minnesota
on a lottery game. It obviously died immediately when politicians were confronted with the prospect, but hear me out: It would have been way better than Draft Kings or Polymarket any day of the week.
Oh no.
Yo
.
A couple thoughts on
Pitchfork
:
First, highly recommend the excerpt from Ryan Schreiber’s new book
that
Vulture
published this week
, which discusses the still strange Condé Nast deal. And second, the current
Pitchfork
Sunday Review is one of my favorite albums,
American Music Club’s
Everclear
. There won’t be a dry eye in the room after listening to it.
--
Find this one an interesting read?
Share it with a pal
! Oh yeah, if you want to support our hard work, the
Tedium Shopping Network
is a great spot to land.
