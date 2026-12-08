---
title: "The Links We Leave Behind"
url: "https://it-notes.dragas.net/2026/12/08/the-links-we-leave-behind/"
fetched_at: 2026-12-08T10:00:22.265450+00:00
source: "it-notes.dragas.net"
tags: [blog, raw]
---

# The Links We Leave Behind

Source: https://it-notes.dragas.net/2026/12/08/the-links-we-leave-behind/

In 2009, when I still had an ADSL line that came from an exchange far enough away for the choice of modem to matter, I wrote down the results of a few tests. The Thomson SpeedTouch ST605 managed to stay connected at 704 kbit/s, which was a good result on that line (one of the other modems couldn't even detect the carrier). In the end I kept the ST716WL, even though it was a little slower, because it already did Wi-Fi and VoIP and I could unplug two other boxes. This was the sort of thing I used to write about on
my old Italian blog
.
In February 2013, someone discussing ADSL modems on
Hardware Upgrade
pasted a link to the article:
http://www.dragas.net/?p=233
. Until recently, if you followed that link, you ended up on my homepage. This is slightly worse than a 404 if you're trying to check which links still work, since the server says everything is fine and, if you don't know what used to be there, the homepage gives you very little reason to think otherwise.
The curious thing is that I'd already dealt with this in 2015, when
I moved the blog from WordPress to Pelican
. I wanted a directory of HTML files that I could serve on practically anything, without having to keep WordPress and a database running for the occasional post. Getting the articles out of WordPress was fairly straightforward; keeping both generations of WordPress URLs working took some Apache rules. I even put an example in the article. A few days later someone in the
Fano Linux Users Group
linked to that very article, at
/da-wordpress-a-pelican.html
. I checked that link too. A 404, of course.
In the meantime I'd moved from Pelican to Nikola and, eventually, to BSSG. I still had the list of redirects from Nikola, which was a useful starting point, but it didn't contain the old WordPress IDs. With a path like
/da-wordpress-a-pelican.html
you can usually tell which article to look for; with
?p=233
, even if you have all the Markdown files, there's nothing in the number that tells you where to start.
The Wayback Machine helped, as did old forum threads and other sites that had linked to the blog. In some archived pages the WordPress ID was still in the HTML, so it was possible to match the ID and the title with the article I serve today. Sometimes all I had was a path from the Nikola list and no good match in the current archive. I left those alone. In the end there were 121 WordPress IDs and 407 old paths to account for. The second number includes variants of the same URL, with or without a trailing slash or
index.html
, and things like feed addresses. The blog was never quite as prolific as that number might suggest.
Since the site is static, I put the redirects in nginx rather than adding another set of aliases to the generator. Here is a small example for the modem article (the map goes in
http
, the return in the site's
server
block):
map "$uri:$arg_p:$arg_page_id:$arg_feed" $legacy_dragas_post {
    default           "";
    "/:233::"         /posts/i-modem-adsl-non-sono-tutti-uguali/;
    "/index.php:233::" /posts/i-modem-adsl-non-sono-tutti-uguali/;
}
if ($legacy_dragas_post != "") {
    return 301 https://www.dragas.net$legacy_dragas_post;
}
There's a separate map for the old paths. If there is no match, nginx serves whatever it would have served before. I wanted to be able to check the original links from outside, after loading the configuration, so I used the full HTTP address and followed the redirects:
curl -sSL -o /dev/null -w '%{http_code} %{url_effective}\n' \
    'http://www.dragas.net/?p=233'
It goes to HTTPS, then to the article. The final status is still 200, but the destination is the modem comparison this time. The Pelican link from Fano works again too.
I doubt anyone is going to buy a SpeedTouch on the strength of that comparison today, although you never know what people are still running. What I find useful, reading the thread now, is that you can still go and see why somebody recommended one. Bringing back that bit of the discussion took one entry in nginx, once I knew what to put in it. The next time I change the generator, I can leave the entry exactly where it is.
Cover photo:
Thomson SpeedTouch 516i
by Appaloosa,
CC BY-SA 3.0
.
