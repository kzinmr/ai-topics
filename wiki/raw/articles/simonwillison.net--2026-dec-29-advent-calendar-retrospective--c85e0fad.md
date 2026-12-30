---
title: "Datasette video advent calendar retrospective"
url: "https://simonwillison.net/2026/Dec/29/advent-calendar-retrospective/"
fetched_at: 2026-12-30T10:00:30.524536+00:00
source: "simonwillison.net"
tags: [blog, raw]
---

# Datasette video advent calendar retrospective

Source: https://simonwillison.net/2026/Dec/29/advent-calendar-retrospective/

Datasette video advent calendar retrospective
29th December 2026
From December 1st to 25th I published
a short daily video
illustrating one of the features that we added to the Datasette ecosystem of tools over the course of 2026. I recorded 22 of these videos and Alex Garcia made the other 3. Here’s a retrospective on the Datasette advent calendar project.
Project goals
I had two goals in mind when I decided to take on this project.
The first was to fill a sizable gap in Datasette’s documentation: we shipped a
lot
of stuff this year, but most of it is documented just as README updates, release notes, and the occasional blog post. Part of building software is explaining what you’ve built and video demos are an excellent platform that we had mostly ignored.
The second was more personal: I still drag my heels at the thought of releasing a video, and I’d like to be a lot more proactive in producing this kind of content. Forcing myself to make one per day felt like a great way to get some reps in, build up my skills, and reduce the overall friction for producing videos in the future.
That’s absolutely worked. I have a great flow now for putting together a usable edited video, taking as little as half an hour for five minutes of content. I expect to be producing a whole lot more screencast style video content as a result.
Big feature launches
In December 2024 OpenAI ran a promotion they called the
12 days of OpenAI
. It was a mixed bag: they combined major launches (o1, Sora, o3 preview, ChatGPT Pro) with relatively minor updates (ChatGPT Search, Santa mode, ChatGPT in Apple Intelligence). As a result, those big feature launches got a little drowned out.
I made the exact same mistake with my 2026 advent calendar! I launched ten major new features as advent calendar videos:
The initial goal of the calendar was to describe work that had taken place earlier in 2026. The above ten projects were all completed in December, using the advent calendar videos as artificial deadlines to help get them over the hump.
With hindsight, shipping that many new platform features sprinkled across 25 videos over the course of a few weeks wasn’t the most effective way to release all of that new stuff.
Alex Garcia’s video contributions
Alex stepped in for 3 of the 25 days. I learned something new from each of his videos:
Recording and editing the videos
I used
Descript
for my recordings. Descript records the screen and the webcam at the same time, then provides a transcript-driven editing interface where you can delete individual words or sentences, or edit against an audio waveform version of the recording.
Descript also has animation support. I used this a few times, mainly to zoom in on relevant areas of the screen, but I found it fiddly to use and I’m still not 100% confident I know how to configure a zoom in and zoom out at the exact points where I want them to happen.
I quickly learned that the key to productively recording a demo is to hit start, then work through the rough plan of the demo in order as a single take. Any time I mispronounced a word or came up with better phrasing I would leave a short silent gap and then perform the same action again. If I needed to look something up in another window I would go ahead and do that, staying quiet to make it easier to edit out that portion later on.
The result was often 15-20 minutes of footage. I found editing that down through deleting repeated sections to be much quicker than trying to build an edit by pasting together clips.
I recorded audio through a Blue Yeti microphone for most of the videos, and via the MacBook Pro’s own microphone for a couple where I wasn’t at home. I ran Descript’s “Studio Sound” audio filter against them to remove background noise and reduce the clicking sound from the keyboard.
I edited my earlier set of videos manually in Descript, mostly deleting segments and words by hand and occasionally trying out Descript’s own AI editing tools.
Then GPT-6.3 Astra and later Claude Opus 5.6 came out, both claiming improved skills at video editing. My last few videos were edited entirely by those models, and since I’m not at all experienced at video editing they did a comparable (if not slightly better) job than my own hand-editing.
My general flow was this:
Hit record, then shoot 10-20 minutes as a single take.
If that take felt flawed (I came up with a better demo flow halfway through, for example) I might record a second take, start to finish.
Run “Studio Sound” in Descript.
Edit the video to try to get to a final version.
Export a local copy as MP4.
Run that MP4 through MacWhisper to generate SRT subtitles.
Have Claude Code or Codex read those subtitles, confirm that everything seems to make sense, and edit them to fix things like the spelling of Datasette.
Upload the MP4 to a private YouTube video and set the edited SRT as the custom English subtitles.
Watch it on YouTube as the final preview before going live.
Later on, once I started having the models edit for me, I would export the unedited (but audio improved) MP4 from Descript, generate the subtitles with MacWhisper, and then tell Claude Code or Codex to edit the video file while giving it both the MP4 and the subtitles SRT to work from.
Using coding agents to edit video
GPT-6.3 Astra supports audio input and has a special video understanding skill, which works by feeding in frames from the video.
Claude Opus 5.6 doesn’t accept audio input, but it can still do a surprisingly good job of editing. It can generate waveform images and use them as vision input, and also runs all sorts of code snippets to analyze the audio.
Both models are skilled at using ffmpeg. They make frequent use of contact sheets, creating a grid of frames as a single image to efficiently understand the layout of the videos.
I didn’t use a single prompt for this. Instead, I had a long running conversation that I used to edit multiple videos over the course of the month. I provided feedback on earlier edits, which meant that for later edits I could just say e.g. “edit day 23” and it would know to look in
~/Dropbox/Presentations/2026/advent/day23
for the
.mp4
and
.srt
files and edit those to match the feedback I had given it on previous days.
Here’s the starter prompt from the first time I used Codex for a video edit:
In ~/Dropbox/Presentations/2026/advent/day15 edit Day 15 Fly Sprites.mp4 - use the .srt to help start the process
This is going to be a tricky edit because I messed up at one point and had to re-do a lengthy segment - there are a bunch of false starts, and there's even a bit where I switch desktop and switch back again
Building the annotated transcripts
I’ve never liked publishing videos or slides as solo artifacts. My
annotated-talks tag
dates back to 2007 with different attempts I’ve made to turn my talks into more useful long-form content.
Writing up a talk as an article can take multiple hours. For this project I decided to see if I could get Claude to do that work for me.
I’m very happy with the results,
collected here
. Each video got a full page that combined the lightly edited video transcript (links added, where appropriate) with static screenshots of key points in that video.
Here’s the prompt I used to kick off that process:
Try using yt-dlp to get the best available English subtitles for the most recent video
Then fetch the video file itself
Then attempt to assemble an HTML page version of the video where you combine the very lightly edited transcript interspersed with frames from the video which you identify - use your judgement for how many frames, I'm thinking less than 20 (maybe even less than 12)
I later switched to having it use local copies of the MP4 and SRT files, as described above.
I had Claude run a preview server so I could review each transcript before publishing it. I asked for very few changes, and running each of these in the same chat session meant that changes I did ask for were automatically reflected in later transcripts.
I eventually had Claude Code extract this pattern into a
video-transcript-page skill
.
Something I like about this flow is that it mostly avoids the risk of sloppy AI-generated prose, because the words that appear on the page are a lightly edited version of what I said out loud while I was recording the video.
Recovering a crashed Descript session
On my last day of recording I had a disaster: Descript was running slowly at processing the recording, so I quit and restarted the app, only to find that the screen recording video from my session was now a black rectangle with no content!
I dropped a screenshot into Claude Code along with the following prompt:
Descript just appeared to lose my screen recording - that black should be what I saw on screen
I need you to dig around in the Descript cache and see if you can recover the lost data
Claude found and recovered the original video files, and I then had it construct the final edit from those raw files alone. I had it run NVIDIA’s RE-USE speech enhancement model (with
Timmy6942025/reusemac
) to clean up the audio for me.
By the numbers
At the time of writing the full set of 25 videos has had 20,164 views total, with an average of 807 and a median of 647. Seven of those videos have exceeded 1,000 views:
Large CSV imports in Datasette
(day 1)—1,585 views
Datasette Charts
(day 2)—1,137 views
Datasette Agent—an AI assistant for analyzing data in SQLite
(day 5)—1,376 views
Datasette Apps—build custom HTML+JS apps against your data in Datasette
(day 6)—1,475 views
The LLM CLI tool with reasoning, OpenAI endpoints, and integration with Datasette
(day 7)—1,599 views
Running local LLMs like Qwen inside Datasette to analyze data and build custom apps
(day 9)—1,346 views
shot-scraper video, to help agents make videos of their work
(day 13)—1,625 views
I’m not disappointed by those numbers, given the goals of the project. It will be interesting to see how they perform over a longer time period, now that they form part of Datasette’s overall documentation footprint.
Lessons for next year
The advent calendar project produced a total of 2 hours and 16 minutes of video—all those little 5-10 minute segments add up!
I do not think it’s reasonable to expect many people to be interested enough in my various projects to sit through that much content over the course of a month.
So I don’t think I’ll be reusing this exact advent calendar format in the future. Instead, I expect to produce similar length videos throughout the year for projects that would benefit from direct demos.
Using an advent calendar as a way to get the reps in on a new skill is absolutely something I’ll do again. See also
the formidable power of escalating streaks
from January 2024.
