---
title: "The Tech Stack for My First Book"
url: "https://refactoringenglish.com/blog/tech-stack-first-book/"
fetched_at: 2026-12-08T10:00:22.417822+00:00
source: "refactoringenglish.com"
tags: [blog, raw]
---

# The Tech Stack for My First Book

Source: https://refactoringenglish.com/blog/tech-stack-first-book/

I recently completed my first book,
Refactoring English
. I learned a lot in the process, but the biggest surprise was how bad software is for writing a book.
When I saw other developers talk about the custom tooling they’d built for their books, I thought, “They got bored of writing and overengineered their tools.
I’m
smart. I’ll just write a simple book with boring, off-the-shelf tools.” By the end of my book, I’d created a custom Markdown compiler, specialized linters, a visual differ, and a build system that generated custom fonts on the fly.
Reading about other authors’ toolchains helped me identify useful tools for my book, so I’m sharing what I used in the hopes that it helps other authors with their next book.
Authoring: Asciidoctor
🔗
The workhorse of my book was
Asciidoctor
, an open-source publishing tool.
Asciidoctor has one killer feature that no other tool can match: it generates PDF, EPUB, and HTML outputs from a single source tree.
The downside of Asciidoctor is… everything else about Asciidoctor.
Asciidoctor uses a markup language called
AsciiDoc
, which has a syntax I find incredibly confusing and difficult to remember. For example, if you want your book to use curly quotes, you need to write all your quotes with backticks like this:
"`Why is this the syntax for a curly quote!?!`" cried Michael.
Asciidoctor supports an extremely narrow set of layout options. I didn’t think I wanted anything exotic, but even my simple tastes fell outside of Asciidoctor’s boundaries.
Before I chose what authoring tool to use, I published early chapters on the web. My chapters included little callout boxes for good and bad examples, like this:
For security, the message is signed, and the signature is validated before further processing.
When I switched to Asciidoctor and researched how to reproduce my example boxes, I couldn’t find a way to do it. Asciidoctor has no way to express something like, “Draw a red box.”
I settled on a wonky combination of colored text and blockquotes to represent my bad examples:
Better Authoring: Hugo to Asciidoctor compiler
🔗
I got so frustrated with Asciidoctor’s syntax that I eventually vibecoded a Markdown to Asciidoctor compiler. So, I wrote in Markdown, my compiler translated my Markdown to AsciiDoc, and Asciidoctor converted my compiler’s output to PDF, EPUB, and HTML:
My custom Markdown to Asciidoctor conversion pipeline
My Markdown compiler freed me from thinking about AsciiDoc syntax. I just wrote in the markup language that was easiest for me, and I pushed the tedious syntax management into the compiler.
There were so many benefits to writing in Markdown instead of AsciiDoc, but I want to highlight the two most satisfying ones.
Eliminating boilerplate
🔗
As I mentioned, Asciidoctor didn’t have a good way of producing the example boxes I created for my web chapters. The closest I could approximate was a blockquote with custom styling, which, in AsciiDoc, looked like this:
[.bad-example-block]
--
[.bad-example-header]
× *BAD*: Use confusing jargon.
> [.bad-example]#Go is an excellent programming language for beginners because
> of its measured take on OO and its strong GC-based auto-memory management.#
--
That code has so much boilerplate, and I ran into endless bugs when I forgot a trailing
--
or
#
.
I do most of my writing using the
Hugo static site generator
, so I adopted Hugo’s shortcode format for templates. Here’s how the above example looks in my custom Markdown:
{{<example type="bad" header="Use confusing jargon.">}}
Go is an excellent programming language for beginners because of its
measured take on OO and its strong GC-based auto-memory management.
{{</example>}}
Ah, clean. Far less boilerplate and fewer opportunities to leave unbalanced keywords or special characters.
I also vibecoded an Asciidoctor plugin to render my examples in PDF to match how they look on the web:
Go is an excellent programming language for beginners because of its
measured take on OO and its strong GC-based auto-memory management.
Automating page breaks
🔗
In early prints of my book, I noticed awkward page breaks where I’d introduce an example or list, but the example was on the next page:
An awkward page break where I introduce an example but it appears on the next printed page
Asciidoctor lets you suppress page breaks with the
[%unbreakable]
option
(I can’t type it without hearing the
Kimmy Schmidt
theme song). I had to manually inspect every page of my book to look for spots that needed an
[%unbreakable]
directive, but any subsequent edits meant another manual full book scan.
I can’t type the AsciiDoc
[%unbreakable]
option without hearing this theme song.
Another problem was that I couldn’t mark my example callouts as unbreakable because the following is invalid in AsciiDoc:
// BAD: This doesn't work
[%unbreakable]
[.bad-example-block]
--
[.bad-example-header]
...
There’s a solution for the example above, but it’s verbose and hard to remember.
When I switched to my Markdown compiler, I made a Hugo shortcode that marked text as unbreakable in a way that felt intuitive to me:
{{<unbreakable>}}
Here's what you should say to your boss:
> I loved Michael's book! We should purchase a team license.
{{</unbreakable>}}
It didn’t matter what was inside the tags. The compiler just figures out the right AsciiDoc syntax to mark it as unbreakable.
I realized I could simplify my markup even more. If a paragraph ended with a colon, I always wanted it on the same page as the subsequent text, so I changed the compiler to treat trailing colons as implicitly unbreakable.
For example, the compiler sees this:
Here's what you should say to your boss:
> I loved Michael's book! We should purchase a team license.
For the above input, my Markdown compiler emits the following AsciiDoc:
[unbreakable]
====
Here{rsquo}s what you should say to your boss:
[quote]
____
I loved Michael{rsquo}s book! We should purchase a team license.
____
====
Imagine if I didn’t have a compiler and had to write all that AsciiDoc by hand?
Build system: Nix
🔗
I
discovered Nix a few years ago
, and, like every good Nix user, I now think I can solve every problem with Nix.
For the uninitiated,
Nix is a build system, an operating system, a package manager, an environment manager, and a language
. To write my book, I used Nix as a build system and environment manager.
Starting with the basics, I used Nix to build all versions of my book with a single command:
$ nix build
&&
tree -L
1
result
result
├── epub
├── html
├── html-zip
├── pdf
└── pdf-print
Most other developer authors talk about a final step where they tweak their layout with Adobe InDesign. That sounded awful to me. What happens when you want to fix a typo? Do you regenerate the PDF and re-do all your manual tweaks with InDesign again? Or do you ditch your source files and surrender all editing to InDesign?
I stuck with a single build step to generate every format of my book, and I have no regrets.
Nix + AI
🔗
The combination of Nix and AI made it so much easier to manage my book’s tooling. I’d keep running into situations where Asciidoctor couldn’t apply a layout I wanted, so I’d have AI whip up a plugin and integrate it into my build.
At times, my AI agent spotted bugs in Asciidoctor that were interfering with my build performance, so it generated a source patch for Asciidoctor and applied it locally, a workflow that
Nix makes super easy
.
My favorite Nix + AI experience writing the book was how it fixed my PDF’s font kerning. A reader pointed out that my PDF version had no pair-specific kerning even though my font supports custom kerning:
Without kerning, how my PDF initially looked.
With pair-specific kerning, after the fix
Notice that with pair-specific kerning, the font uses space more efficiently by placing part of the “o” under the “Y.”
I know nothing about fonts or kerning, so I asked AI to diagnose why my PDF version wasn’t applying my font’s native kerning. It turned out that modern TrueType fonts place their kerning information in a part of the file called the
GPOS table
. Asciidoctor
ignores the GPOS table
and instead only reads the
kern
field
, the legacy way of representing kerning information. Worse, Asciidoctor only reads the first table of the
kern
field, which holds a maximum of 10,920 character pairs, but my fonts had kerning information for 17,555 pairs.
The AI agent pointed out that I wasn’t actually using all 17,555 character pairs, so we could create a copy of the font that converts a 10,920-element subset from my font’s GPOS table and stores it in the legacy
kern
table, excluding pairs I never use (e.g., the Polish style of the
Ó
character).
The kerning issue probably would have taken me a day just to diagnose on my own, and maybe several days to fix, but AI solved it in under an hour. And because AI implemented the font repair operation as a Nix build step, I don’t have to keep the converted font in my source tree. Nix generates the custom font once, and then it uses the cached result forever.
While working on the print edition, I often fixed a layout bug only to introduce a different bug without realizing it until I did a complete readthrough of the book.
I remembered that Bob Nystrom
built a custom book diffing tool
while he wrote
Crafting Interpreters
, so I did the same thing:
# Which version to diff against? Can be any git reference.
REFERENCE_VERSION
=
'main'
nix run .#diff-against-version --
"
${
REFERENCE_VERSION
}
"
The command builds the local version and the reference version of my book, converts every page to PNG, then uses visual diffing on the PNGs to show me what changed in the rendered output. The resulting diff images look like this:
A diff view of a page in my book after I adjusted margins for blockquotes
Reader feedback: Tally + custom app
🔗
I offered the book in paid early access only three months into writing, and I wanted reader feedback to be a core part of my process. I emailed readers every time I finished a new chapter, ending each email with, “Please let me know if you have any feedback about the book!”
I sent chapter update emails to about 1,500 subscribers every month or two. In the two years of writing these emails, maybe three readers replied with specific feedback.
I got significantly more responses when I sent out structured surveys. I used a free service called
Tally
to create my surveys. The first one generated
133 responses from 1,644 total recipients
.
I’m not sure why surveys yielded such a better response. It could be that filling out a survey feels less personal, so people were more comfortable filling it out than emailing me directly. Or it could be that structured surveys give better expectations about how much time to invest.
When I saw how much more feedback I got with Tally, I wondered how I could reduce feedback friction even further. Naturally, I concluded that I should make a whole
app
for giving me feedback.
Your browser does not support the video tag.
A web app I built to collect reader feedback about my book.
I got the idea for my feedback app from
Help This Book
, a paid app for collecting reader feedback on self-published books. Julia Evans described
building something similar
for her zines.
The feedback site did elicit some valuable feedback, but I invested way too much time into it. The app took me around 50 hours to build, and I got maybe five useful insights from the feedback it collected.
Looking back, I should have just used Help This Book. I was worried about
siloing my data with a paid service
and losing it all if I ever canceled, but in retrospect: who cares? Do I need to preserve a comment on version 0.7 of my book from a year ago? It would have been worth just trying out Help This Book for a month to see what kind of feedback it yielded.
Illustrations: Professional Illustrator
🔗
I’ve been working with illustrators to complement my writing
since 2018
. Custom illustrations are a nice way to break up sections that would otherwise be a wall of text. I worked with an illustrator named
Piotr Letachowicz
, who did a great job with all the illustrations in the book.
A custom illustration that
Piotr Letachowicz
created for my book.
I’ve written before about
my workflow with illustrators
, but the basic process is that I send Piotr a bad stick figure drawing and a prose explanation of what I want, he sends me back a sketch of his first pass, and then we do a couple of rounds of feedback until we land on a final version.
Diagrams: Excalidraw + AI
🔗
For the first half of the book, I created diagrams by hand in
Excalidraw
. Here’s a diagram I drew to explain why you should
consider broader audiences
for your writing:
Diagram I created by hand in Excalidraw
For the second half of the book, I switched to generating diagrams with AI. Here’s an AI-generated diagram about how to avoid explanations that exceed the reader’s bandwidth limit:
Diagram I generated by describing the image to AI
By the end, I preferred the AI-driven workflow for creating diagrams. It’s easier for me to describe my mental picture than to draw it by hand. With AI, I can edit the diagrams right from my IDE rather than switching to another app and copying files back and forth. And unlike AI-generated
images
, which have a distracting AI stench, AI-generated SVG diagrams don’t feel distracting to me.
EPUB compatibility checks: EPUBCheck
🔗
I don’t read books in EPUB format and don’t know anything about the format except that it’s kinda-sorta HTML in a zip file.
When I created the first EPUB version of my book, I tried to inspect it manually with the open-source
Calibre e-reader
, but I quickly realized it was hard to test all the options and e-reader settings that exist in the wild.
Fortunately, I discovered
EPUBCheck
, a free tool from the W3C standards body that flags compatibility issues in EPUB files:
$ epubcheck 'result/epub/Refactoring English.epub' --failonwarnings
Validating using EPUB version 3.2 rules.
ERROR(RSC-005): result/epub/Refactoring English.epub/EPUB/_write_useful_commit_messages.xhtml(235,192): Error while parsing file: value of attribute "width" is invalid; must be an integer
Check finished with errors
Messages: 0 fatals / 1 error / 0 warnings / 0 infos
EPUBCheck completed
EPUBCheck’s big gotcha is that the latest version only checks for compliance with
EPUB 3.3
. It’s a weird limitation given that EPUB 3.3 only came out in 2023, so there are still plenty of e-readers that only understand the
3.2 format
. As a workaround, I run side-by-side checks with both EPUBCheck 5.3.0 (the latest version) and 4.2.6, the last version that covers EPUB 3.2 issues.
Fonts: Concourse and Heliotrope
🔗
I’d never thought much about fonts before working on this book. I usually just pick a free font from Google Fonts and call it a day. When I started writing the book, every free font gave the book an amateurish, untrustworthy feel.
An early version of this site that used free fonts
I started thinking about websites whose designs I liked, so I peeked at the style for
Jonas Hietala’s blog
. He uses a paid font called
Century Supra
, designed by
Matthew Butterick
, author of
Practical Typography
.
Butterick offers
eight font families
, and they all look great. I ended up choosing Concourse for headings and Heliotrope for all other text. That’s also the font you’re reading right now.
This is Concourse
🔗
This is Heliotrope.
Website: Hugo + Surge
🔗
As I wrote the book, I published excerpts to
this website
, which is a static site I generate with Hugo.
In the last few years, Hugo has fallen out of fashion, but I still love it. The killer feature for me is the speed. I keep a browser window open as I write, and the time between hitting “Save” and seeing the new version hot reload in my browser (while preserving scroll position) is a few hundred milliseconds. Before Hugo, I used Jekyll, where the latency to edit even a small site was 3-5 seconds.
I used to host with Netlify, but when they started
pricing shenanigans
, I switched to Surge. I’ve seen good reliability with
Surge
, and the founder personally responds to my feedback and implements my feature suggestions.
I intentionally designed the purchase flow so that I would own as little infrastructure as possible. I never want to worry about one of my servers going down and blocking customers from purchasing my book. The only part of the critical path I own is this website, which is a plain HTML static site with no fancy JavaScript framework. I have post-checkout webhooks, but the customer can still purchase and read the book even if my webhook processor fails.
Ebook hosting: Bunny
🔗
After readers purchase my book, I need a way to let them download it. There are paid solutions for hiding digital downloads behind a paywall, but that felt like overkill to me.
The official download link for my book is a plain-looking URL on Bunny CDN without any signature or expiring token. Customers sometimes see it and send me worried emails asking, “Can’t anyone with this URL download the book?” My answer is: yes, but if someone wanted to illegally share my book, it’s trivial for them to do that without the URL.
If the secret link eventually gets published somewhere, I can always update the page with a form that says, “Enter your email, and I’ll send you a one-time download link.” But for now, no need to solve a hypothetical problem.
Fundraising: Kickstarter
🔗
Before I was sure whether there was a market for my book, I ran a pre-sale on Kickstarter.
I like the Kickstarter model because it prevents you from half-succeeding. For example, suppose I didn’t want to write a book unless I could find at least 100 customers willing to pre-order. If I was selling pre-orders on PayPal and only sold 75, I’d have to give 75 refunds, eat the processing fees, and probably get my PayPal account shut down for suspicious behavior.
With Kickstarter, you can set an all-or-nothing goal, meaning that if you fall short of your goal, nobody pays anything, and you don’t have to process refunds. I set a Kickstarter goal of $5k and was
on track to fall embarrassingly short
, except that one of my blog posts
became popular on Hacker News
with only five days left in my 30-day pre-sale.
Sales progress during my original Kickstarter pre-sale
Payments (digital editions): Stripe
🔗
Kickstarter is good for the initial fundraising scenario, but it’s not a great solution for everyday sales, especially with their 20% fee. After a few months, I switched normal book pre-orders to Stripe.
I’m happy that Stripe exists for large companies, but the complexity is absurd for the simple case of selling a one-time digital download.
For example, sometimes I do something bizarre and niche that Stripe could never anticipate any business owner doing: I change my prices. You’d think I could just go find a form somewhere and say, “My price is currently $40, but I want it to be $35.” In Stripe, a price is not a property but rather an immutable object. You can never change a price, even if no customer has ever seen it. You can only create new prices.
Stripe doesn’t let you change a product’s price after you initially set it. It erroneously claims the price has been used in a transaction even for a price no customer has seen.
Okay, fine. Can I just create a new price and make that my book’s official price? Nope, because the public Stripe payment URL on my website points to my old price.
Hmm, what if I change the payment link to point to the new price? Nope! Payment links are also immutable.
So, I have to create a new price, create a new payment link, copy the new payment link URL to my website, retire the old link, and retire the old price…
Credit where credit is due: Stripe delivers on its core flow of collecting payments from customers and giving me the money quickly. They reliably send webhooks, and I’ve never observed Stripe having any downtime or outage that affects my business.
Print copies: Lulu Direct Buy Button
🔗
There aren’t that many vendors that both print books on demand and ship them to customers. I only found
Lulu
,
BookVault
, and Amazon KDP. I’ve had
terrible experiences selling products on Amazon
, so I want to avoid them as long as possible.
I picked Lulu for print publishing, as it had a more polished interface and a simpler sales workflow than BookVault. Lulu has a feature called Direct Buy Button where you can sell through a plain URL without setting up a complicated integration.
The fun part of print on demand is that you can print as little as a single copy, so some of my friends were surprised and confused to receive an unexpected package containing a professionally printed book, except the dedication page has their picture and a personal dedication to them.
Here’s the dedication page I sent to my friend John M., who lives overseas:
Print on Demand means you can print as little as one copy, so I sent my friend John a custom version with his photo on the dedication page.
My biggest complaint about Lulu Direct Buy Button is that
there’s no API access or webhooks
. I can’t trigger a post-checkout email or even programmatically query my sales figures. I’d like to set it up so that buying the hard copy gives you automatic access to the digital versions, but Lulu’s current setup prevents that.
I’ve been mostly happy with Lulu’s print quality. I order with their Standard Color and 80 lb pages. With the 60 lb pages, I could see through the book, but the 80 lb paper is only $2 more and feels higher quality:
60 lb. paper is thin, so the text “Can you live without it?” on the subsequent page bleeds through.
80 lb. paper has a higher quality feel and prevents bleedthrough.
The total cost to print my book is $18.86. If I sell a copy for $49, Lulu takes a 20% cut ($6.03), and I get $24.26.
Conclusion
🔗
The meta-lesson from my tool choices comes down to two principles that are often in conflict:
Use the simplest tool possible, even when it lacks bells and whistles that appeal to you.
Use tools that let you focus on your writing and not your writing tools.
I also recommend reserving dedicated time where you exclusively write and don’t tinker with your tools. If I paused writing every time I had an idea for a tooling improvement, I’d never get anything done.
Other “behind the scenes” posts
🔗
While writing my book, I found it extremely helpful to read about other developers’ process and tooling for their books. Here were my favorites:
John McAfee photo by
Gage Skidmore
, licensed under
CC-BY-SA 3.0
.
