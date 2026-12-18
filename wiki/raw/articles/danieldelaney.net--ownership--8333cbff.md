---
title: "It’s harder to own things but you can still do it"
url: "https://danieldelaney.net/ownership/"
fetched_at: 2026-12-18T10:00:44.538321+00:00
source: "danieldelaney.net"
tags: [blog, raw]
---

# It’s harder to own things but you can still do it

Source: https://danieldelaney.net/ownership/

It’s harder to own things but you can still do it
I want a TV. They don’t make TVs anymore. They make Roku and Fire TV machines. 70-inch advertising billboards for our living rooms that spy on us.
I want movies. They don’t sell movies anymore. The streaming companies sell a temporary license to a rotating selection of movies (and advertisements) I’m not interested in.
The 2006 film
Idiocracy
predicted a future in which humans would tolerate the Fire TV operating system.
Their businesses are predicated on the idea that my desires are subordinate to their profits. In short:
I want to use technology, but technology wants to use me.
Regaining some human dignity in this age of digital serfdom is not the easiest or cheapest route, but it can be done. How? What would I do to take back my media experience if I were starting from scratch?
The short answer is that I would not use the operating system that comes with the TV at all. In fact, I would never connect the TV to the Internet. Instead, I’d install
Linux
on an inexpensive desktop computer or
mini PC
, plug it into the TV over HDMI, and exclusively use the TV that way. And I’d use
a wireless keyboard with a built-in trackpad
so I could conveniently operate the whole thing from my couch.
A previously intolerable Fire TV, now acting as a dumb display for Jellyfin on Debian Linux.
Just using a real computer instead of the TV operating system is already a huge improvement. The ads and spyware are gone, or at least inert.
But what if I want to leave the streaming services behind, too? Suppose I want a real library of TV shows and movies on my own hard drive. How would I get the video files? How would I set up a nice browsing and playing experience, like Netflix but without the Netflix? I’ll explain it all.
Making everything easy with AI
In the old days, setting up a sophisticated media server was a real project. With an AI agent that can operate my computer via the command line, it’s just a matter of describing what I want. That way I don’t have to install or configure anything. AI does it for me. I could just point it at this page and it could take things from there.
If I had the hardware for it, I’d run everything locally. But GPUs are expensive, so right now I compromise and use cloud providers. There are plenty of good options. Lately I’ve been enjoying Google’s Neon model via
Antigravity
.
Downloading media
Where discs are available for purchase, I could rip them and put them on my hard drive. But discs aren’t always available. What then? I’d need another legal way to obtain legal files, legally.
I’d want
qBittorrent
. But I wouldn’t want it talking over the clear Internet, because ISPs often frown on BitTorrent traffic. I’d put it in a Docker container that can only reach the Internet over an encrypted tunnel. In other words, I’d use
Gluetun
. And I’d configure it with a friendly, reputable provider like
Proton VPN
.
Finding media
Okay, so I’m running my box of freedom with my free operating system, I have a program for getting media, and my traffic is private. Now where do I find things to download?
Enter
Prowlarr
, a local tool that searches for torrents. I’d install that and configure some indexers, which are the data sources. A good starter set might include EZTV, Knaben, LimeTorrents, The Pirate Bay, TorrentDownload, and YTS.
Keep in mind that while these will return results for the latest TV shows and movies, and qBittorrent properly configured with Gluetun would make those downloads completely private, legally you’re only supposed to download public-domain movies, Linux distributions, and the like.
To legally participate in your culture, you must reward media corporations for disrespecting you.
Media servers
Now that I have my movies, how will I watch them? I’d use
Jellyfin
for a Netflix-like browsing and viewing experience.
I love ebooks, and I’d handle those much the same way. I built the free and open-source
Endpaper
as the Jellyfin of ebooks, so I can read without being harassed by Amazon.
Need help?
Some of these can be complex to set up, but I believe we should be working toward a world in which they are the default. If you need help defeating the corporations,
just ask
and I’ll add more information.
