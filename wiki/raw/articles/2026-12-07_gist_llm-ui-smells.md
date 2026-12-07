---
title: "LLM UI Smells and How to Avoid Them (Taylor Finley gist)"
url: "https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb"
fetched_at: 2026-12-07T11:05:00+00:00
source: "gist.github.com"
tags: [ai-slop, vibe-coding, content-quality]
---

# LLM UI Smells and How to Avoid Them (Taylor Finley gist)

Source: https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb

Star 694 ( 694 ) You must be signed in to star a gist

Fork 75 ( 75 ) You must be signed in to fork a gist

Clone this repository at <script src="https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb.js"></script>

Save birep/bb865b2799d3f86d55fde62d7911afbb to your computer and use it in GitHub Desktop.

Code Revisions 7 Stars 694 Forks 75 Embed Select an option

Clone this repository at <script src="https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb.js"></script> Save birep/bb865b2799d3f86d55fde62d7911afbb to your computer and use it in GitHub Desktop. Download ZIP LLM UI Smells Raw LLM_UI_SMELLS.md LLM UI Smells & How to Avoid Them

"The worst thing you can have in cinema is an unmotivated camera move. If you're panning across a scene, you better be following something moving through it, and that thing must have importance to the story. Otherwise, it's just 'Look at me, I'm a director' bullshit. A dolly-zoom that doesn't convey vertigo is just a director showing off a trick."

The exact same sickness has infected AI-generated software. LLMs constantly inject the digital equivalent of unmotivated camera moves: scroll parallax for the sake of parallax, ambient glowing purple orbs, glassmorphism blur filters, and gratuitous metadata eyebrows.

This guide outlines why models generate UI slop, catalogues the loudest smells, and provides practical rules for building restrained, human-grade interfaces.

1. The Core Philosophy: The Motivated Move

In filmmaking, camera placement, lighting, and movement exist solely to serve the narrative and orient the audience. In UI/UX design, visual flourish and layout exist solely to orient the user, communicate state, and reduce cognitive friction .

Slop: Adding an animated gradient border, a glowing backdrop blur, a pulsing green dot, and a monospace eyebrow because "it looks like modern software."

Craft: Asking, "Does this flourish communicate a state change or guide attention to a high-priority action?" If the answer is no, it is unmotivated. Cut it.

If an element does not help a user understand what the tool does, where they are, or what action to take next, it is visual noise.

Understanding the root cause helps you diagnose and prevent it:

Distributional Convergence (The "Statistical Mean"): LLMs generate the most probable next token. Unconstrained, an LLM's visual choices converge on the statistical average of every generic Tailwind/Dribbble/tutorial page scraped between 2019 and 2024: purple gradients, rounded cards, Inter font, 3-column feature grids.

The RLHF "Flamboyance" Trap: Models are tuned using human feedback. Evaluators rating responses quickly tend to reward output that looks high-effort, flashy, and complete at a glance. Flashy marketing fluff, decorative badges, and whiz-bang styling score higher with hasty reviewers than quiet, functional restraint.

Context Leakage (The Agent "Thinking Out Loud" on the Canvas): When an LLM is prompted with implementation details, instructions, or goals, it frequently bleeds that internal prompt context into user-facing copy and decorative headers. A developer says "Make this run client-side in the browser" , and the LLM plasters "100% Client-Side WebAssembly Processing" across the header.

Smell 1: Monospace "Eyebrows" & Tactical Furniture

The Smell: A tiny, uppercase, tracking-spaced, monospace label stamped above every single header or card: 01 — FUNCTION, NOT FORM // ACTIVE | 37 UNITS or // SYSTEM STATUS: OPTIMAL .

Why it happens: The model tries to make a generic container look "technical", "structured", or "futuristic." It's decorative cargo-culting.

The Fix: Remove the eyebrow. If the header alone ( Project Settings ) communicates what the section is, you don't need // 02 — CONFIGURATION MODULE .

Smell 2: Context Leakage in Copy & Headers

The Smell: The UI constantly explains its own backend, architecture, or prompt parameters to the end user: "Built with Hugo. Written from Neovim."

"All files processed locally in your browser for privacy." (on an internal utility)

"One campus. One app." (leaking the executive client brief)

"Real services, no mocks." (in code or test descriptions)

"Your upload is in the queue." / "Not processed yet." (the server's state, not the person's)

[Save 3 contacts as known people] (a database field, relation: known , turned into a label)

Why it happens: The model cannot separate instructions given to it from what the user needs to read .

The Fix: Audit every string through the user's eyes. Does the person using this tool care about your build tool or architectural constraints? If not, delete it.

Smell 3: Pulsing Badges & Fake Telemetry

The Smell: Pulsing neon green or blue radar dots beside labels that have no reason to pulse: An ACTIVE badge on a student ID profile that is always active while logged in.

A VERIFIED pill next to an internal system logo.

LIVE , SYNCED , or SYSTEM READY badges on static pages.

Why it happens: The LLM's training data is packed with SaaS landing pages showcasing simulated dashboards.

The Fix: Badges are for exceptional state changes (e.g., DISCONNECTED , ERROR , SYNCING (3 items left) ). If a state is normal and perpetual, do not display a badge. Never animate a badge unless it represents an in-flight background process.

Smell 4: The Generic Purple / Aurora Monoculture

The Smell: An unprovoked #6366f1 / #8b5cf6 indigo/violet primary button, 135° diagonal gradients, and giant blurry gradient "aurora" blobs in the background.

Why it happens: It is the single most over-represented color scheme in modern template libraries.

The Fix: Ground your palette. Use high-contrast neutrals with a single, deliberate, brand-specific accent color. Never use a gradient where a flat, confident solid color works better.

Smell 5: "Fingernail" Cards & Card Inception

The Smell: Cards featuring a curved notch or colored pill tab sticking out of the top edge ("fingernails"), or nesting cards inside cards inside cards inside a repeat(auto-fit, minmax(280px, 1fr)) grid.

Why it happens: LLMs struggle with whitespace and visual hierarchy. Rather than using typographic scale or margins to separate content, they wrap everything in a bordered container ( border border-slate-200 rounded-xl p-4 shadow-sm ).

The Fix: Separate content with spacing, divider rules, or subtle typographic hierarchy. Establish priority: make the primary workspace large and asymmetric; make secondary details compact.

Smell 6: Emoji & Icon Over-Decoration

The Smell: Every header, navigation link, and bullet point has an emoji prefix: 🚀 Fast Performance

Why it happens: LLMs reach for emojis as a zero-dependency shorthand for iconography.

The Fix: Ban emojis in UI controls and headings entirely. If an action or navigation item needs an icon, use a consistent, single-weight icon set (e.g., Lucide, Phosphor, Heroicons) and ensure the icon adds clarity, not just color.

Smell 7: Performative Marketing Copy ("Study-Group Slop")

The Smell: Every screen reads like an insecure startup landing page: Verbs: Elevate, Supercharge, Unleash, Streamline, Empower, Unlock, Transform.

Taglines: "Experience the power of task management with our cutting-edge intuitive interface."

Empty syntactical formulas: "It's not just a dashboard — it's your command center."

A hint beside a button that repeats the button: [Add a reference] "Add a reference to something whose value you know, then type its value."

A disabled button labelled with an instruction: [Select items to import]

Why it happens: RLHF annotators reward enthusiastic, polished-sounding prose. When an LLM doesn't know what a screen does, it fills the void with vacuous corporate optimism.

The Fix: Write literal, humble, human copy: Bad: "Supercharge your team's velocity with next-generation issue tracking."

Good: "Assign bugs, track progress, and ship updates."

Bad: "Welcome back, Alex! ✨ Ready to unleash today's potential?"

Bad: [Add a reference] with a sentence explaining it.

Good: [Add a known value] and no sentence.

Smell 8: The Second-Order "Tasteful AI" Trap

The Smell: In an attempt to avoid generic Tailwind purple, the LLM over-corrects to a predictable "indie-hacker aesthetic": Background: Warm oatmeal / cream paper ( #FBF9F5 )

Typography: High-contrast editorial serif (Fraunces, Playfair, Cormorant) paired with JetBrains Mono

Decorative double slashes ( // ) on tech headings

Why it happens: The counter-trend to slop has itself become a statistical average.

The Fix: Match the design language to the actual medium and problem domain. An enterprise inventory tracker shouldn't look like a 19th-century apothecary catalogue.

4. The Filmmaker's Rulebook: Quick Checklist

Before shipping any UI screen or component, run it through this audit:

Every animation, gradient, and border exists to communicate state or hierarchy.

Monospace tags and numbers are only used for genuine terminal output or serial numbers.

Badges and status pills only appear for dynamic, critical, or non-default states.

Pulsing green dots on static things; Verified badges on internal apps.

User-facing copy discusses the user's task, not the developer's tech stack or prompt history.

"Processed client-side in browser" or "Built with modern React hooks" .

Direct, plain-spoken, functional nouns and verbs.

Elevate, Unleash, Supercharge, Seamless, Intuitive, Empower .

Whitespace and type contrast structure the layout.

12 identical rounded bordered cards on a rigid grid.

Clean, monochrome or single-palette icons with dedicated functional meaning.

Emojis ( ✨ , 🚀 , 🔥 ) decorating headers and buttons.

If a design choice only exists to announce that the creator knew how to make it, delete it.

Build tools that get out of the way. Make every pixel motivated.

Copy link Copy Markdown When Apple enforces consistency across UX applications, they call it a HIG.

When we package up reusable UI into a library, they call it a Design System.

Just like your gist - this whole thing was obviously written by an LLM. I genuinely do not understand why people "get mad about AI usage" in posts and comments so obviously written by AI themselves, yet here we are.

My thoughts on "slop" are just to judge it on its merits, case-by-case. After over a decade of maintaining a portfolio site and blog (in all its iterations), I recently re-rolled the front-end with an LLM, and it came with the full suite "smells": Eyebrows, hover states, CSS var color palette, etc.

But it's fine. It's actually... dare I say... Nice.

There's an unspoken guideline in the monotony of LLMs that accidentally establishes a baseline UX in the repeated "slop" it produces that begets expectation, pattern, habit, and usability. Maybe you like it; maybe you don't, but you rarely question how to use it.

The way LLMs write CSS (something many developers avoid) is also more streamlined than the Wild West of hand-written CSS (which many have not had to do, long before LLMs, since we have design systems and component libraries).

I'd never defer to an LLM whenever I want to be original and produce something of novel value: Design, some music, most writing. But as a displacer of design systems and component libraries it's been pretty great.

In my view, you now have an "infinite component library" that all adheres to a common UX.

There was an error while loading. Please reload this page .

dannyheskett commented Dec 6, 2026 &#8226; edited Loading Uh oh!

There was an error while loading. Please reload this page .

Copy link Copy Markdown In my view, you now have an "infinite component library" that all adheres to a common UX.

Right, but the starting point should be.. coherent and good, not emoji headers and non-sense. Hence the smells guidelines, which I think are great.

It's a similar problem that people in business context of LLMs experience: it's hard to separate work and work-like output. They can be maddeningly hard to pull-apart. If I want a colleague or subordinate to monitor a system, and pro-actively address faults before users report faults, for example, I might ask them to prepare a daily report of suspicious audit events, summarize it, and send it to me. The goal of that work is not to produce the report, but rather, to examine the audit records, interpert them, and take action. Skipping to the end - sending the report - is "work like", but what I wanted was the work. The report being sent is just the byproduct. It is super easy in the age of AI/LLM's to get the later, and miss the former.

A "good looking dashboard" trained from thousands of SaaS dashboards are easy to approximate, but the purpose of a dashboard is to facilitate decision making and management. Producing a good looking dashboard is work-like product, while producing a system that is manageable and does valuable work is the goal. Related, but not always directly correlated.

There was an error while loading. Please reload this page .

Copy link Copy Markdown not emoji headers and non-sense.

LLMs haven't been that bad in a while, in my experience. Decent models (not even the best) are capable of pretty good UI now. It helps a lot to provide an example in the prompt, or otherwise be as technical as possible in your prompt (speak "Codelish").

A "good looking dashboard" trained from thousands of SaaS dashboards are easy to approximate, but the purpose of a dashboard is to facilitate decision making and management.

Sure, agreed. But if you have a "good looking dashboard trained from 1000s of SaaS" I think you solve the problem for most. There's virtually no SaaS feature I could throw at an LLM that it can't do well.

There was an error while loading. Please reload this page .

Copy link Copy Markdown Have you tested how much of the "smells" you speak of arise from the llm or the harness? From what I have seen the harness has a large influence on the UI.

There was an error while loading. Please reload this page .

dhenson02 commented Dec 6, 2026 &#8226; edited Loading Uh oh!

There was an error while loading. Please reload this page .

Copy link Copy Markdown I will incorporate a lot of what is in here in a way my agent can use - maybe a skill or multiple, or driving iterations + memories, I dunno yet, need to try different things.

And that's the biggest thing: you definitely need to iterate if you're relying on design and copy from your LLM. There is no LLM that can one-shot it all with high quality UI that makes sense and text written that doesnt spit out spiffy buzz words and short phrases that sound market-y (thanks, I know I'm very good with words, too).

Once someone solves this issue, the way backend code has been "solved" (nothing is solved, but there is a vastly higher degree of trust we have in frontier models for this than we have before, and that sort of leap will completely change the game).

There was an error while loading. Please reload this page .

Copy link Copy Markdown This is quite nice. I will add that the design system should not feel like slop, before committing to the entire application.

I've found that on various projects, LLMs are much, much more convincing when implementing pages that have an existing design system or a few existing pages to take from.

For this, I would suggest getting inspiration from a variety of both historical and modern sources that are not traditional UI applications. Sites like Fonts In Use or even going to a local library or museum will help you create a more unique design language. But congratualtions, you just got tricked into being a designer ;).

There was an error while loading. Please reload this page .

Copy link Copy Markdown This is helpful. Thank you! I shared this URL with Astra and asked it to read through it before generating the UI, and the resulting UI was noticeably less sloppy.

I understand the point about getting the same UI patterns, the same mistakes, and the same unnecessary elements over and over again. I use the term "AI slop" mostly because it's a current buzzword, but I wouldn't necessarily mean it as slop. It reminds me of the days when we used Bootstrap everywhere and most websites were looking very similar.

I think what AI produces, even with those unnecessary elements, is still a good starting point. It's just the first iteration, and I can always remove or adjust things as needed in next iterations.

What I do: "review every element and every label in the UI, asses if it useful and provides any value to the user or not, create a plan for what to keep and what to remove."

That said, I think this is a good write-up that could make a useful AI skill for producing less sloppy UI right from the first iteration. So, I just wanted to say thank you for putting this together.

There was an error while loading. Please reload this page .

Copy link Copy Markdown https://ishadeed.com/article/web-personality/

There was an error while loading. Please reload this page .

Copy link Copy Markdown https://ishadeed.com/article/web-personality/

There was an error while loading. Please reload this page .

Copy link Copy Markdown https://ishadeed.com/article/web-personality/

There was an error while loading. Please reload this page .

Copy link Copy Markdown text made me puke so much does it stink of AI written text, and it criticizing AI smell is so meta ironic and hypocritical

There was an error while loading. Please reload this page .

Copy link Copy Markdown The mockup at the end is terrible.

All of this design work took less than 1 hour in Figma

A homepage and with it the global components (e.g. navigation, footers, etc...) deserve the most consideration. Based on my experience, you'll end up with an average of 7 main design iterations passes on any serious website before you start implementing it.

That mockup as it stands is a nice starting point. It wouldn't be too hard to spend a few more hours on that mockup and end up with something better than all the slop marketing pages.

Remember, the whole point is to avoid getting stuck with something looking like this:

There was an error while loading. Please reload this page .

Copy link Copy Markdown Remember, the whole point is to avoid getting stuck with something looking like this:

As someone who did this job during the core years this technology probably trained on my work, maybe I'm biased.

There was an error while loading. Please reload this page .

Copy link Copy Markdown Remember, the whole point is to avoid getting stuck with something looking like this:

As someone who did this job during the core years this technology probably trained on my work, maybe I'm biased.

There was an error while loading. Please reload this page .

Copy link Copy Markdown Remember, the whole point is to avoid getting stuck with something looking like this:

As someone who did this job during the core years this technology probably trained on my work, maybe I'm biased.

Your work and liked shots look more like you'd only lean about 2/3 towards the " every ****ing website " parody version of the coffee site over the unique mockup.

My personal bias would rather look at the 10 year old version of coke's website over the current one.

There was an error while loading. Please reload this page .

Copy link Copy Markdown Remember, the whole point is to avoid getting stuck with something looking like this:

I don't agree, the AI version is much much worse. Lots of meaningless elements, no personality at all, generic layout. The Figma design shows a nice use of graphics, more inspired typography, layout that resembles the coffee packaging.

As the article says, this would be a first version that you could easily further improve.

I wonder which would convert better, the final version of the original design or the sloppy AI one.

There was an error while loading. Please reload this page .

Your profile isn't public, I'd be interested in your like as I also much prefer the 2016 coke website.

There was an error while loading. Please reload this page .

Copy link Copy Markdown I like when there's lots of errant undesigned problems with css and things look at bit off, it's human!

There was an error while loading. Please reload this page .

Copy link Copy Markdown One I'd add: asking the user for things the assistant could check itself. I wrote an agent skill that kept asking "what framework are you using?" while sitting in a repo with a package.json. Telling it to read the project files before asking anything cut its questions roughly in half.

The opposite smell is treating a vague "sounds good" as permission for everything in a plan. For anything that sends, publishes or costs money, I now require a yes that names that specific action.

There was an error while loading. Please reload this page .

&copy; 2026 GitHub, Inc. Footer navigation
