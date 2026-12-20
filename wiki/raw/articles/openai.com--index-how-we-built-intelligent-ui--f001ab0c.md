---
title: "How we built Intelligent UI in ChatGPT"
url: "https://openai.com/index/how-we-built-intelligent-ui"
fetched_at: 2026-12-20T10:02:51.700268+00:00
source: "OpenAI News"
tags: [blog, raw]
---

# How we built Intelligent UI in ChatGPT

Source: https://openai.com/index/how-we-built-intelligent-ui

There’s almost no limit to the kinds of questions and tasks people bring to ChatGPT. In the four years since launching it, our models have become much more capable of answering questions and getting things done, mostly in text. Eventually, the answer format itself became a limit to tapping our models’ usefulness. A model that understands a difficult idea, for example, should be able to draw a diagram to make it click. A model that understands what you’re trying to do should be able to build a tool to help you take action.
To give ChatGPT expressive freedom while keeping the speed and native feel of chat, we built Intelligent UI, a system that allows ChatGPT to answer questions with a user interface designed just for that answer. In this post, we’ll explain how we built Intelligent UI by introducing a new, more expressive response format that determines both what the user sees and how they can interact with it. Supporting this format required our team to build a new server-side compiler, a client runtime, and platform-native renderers into ChatGPT’s response stack. These changes make up some of the largest updates to ChatGPT’s response system since its original launch.
Why do star trails curve?
Why do star trails curve?
Star trails curve because Earth rotates.
What changed in this draft?
What changed in this draft?
Launch moves to Thursday, and Support now signs off.
Diff
Original
Revised
The beta opens
Tuesday
Thursday
. Get approval from Design
and Support
before launch. Invite 50 teams.
The beta opens Tuesday. Get approval from Design before launch. Invite 50 teams.
The beta opens Thursday. Get approval from Design and Support before launch. Invite 50 teams.
Teach me to clap three against two.
Teach me to clap three against two.
We’ll use your left hand for 2 and right hand for 3.
Scale my recipe from 3 bagels to 7.
Scale my recipe from 3 bagels to 7.
For 7 bagels, multiply the 3-bagel recipe by 7/3.
Bread flour
525 g
Water
315 g
Salt
14 g
When are we both awake?
With 7 am–11 pm days, you overlap for 8 hours.
Plot my last eight 5Ks.
You’ve gone from 28:10 to 25:40.
26:00
27:00
28:00
1
2
3
4
5
6
7
8
Selected run
Run 8 · 25:40
Versus first run
2:30 faster
ChatGPT answers can now take many different shapes.
For ChatGPT’s first few years, Markdown worked well as the default response format. It gave the model a compact, token-efficient way to format text, and its syntactic simplicity allowed us to render an answer progressively as it streamed. Markdown was also well represented in our pretraining data, so our models already knew how to write it. However, Markdown is limited to text-only responses and basic formatting, like tables and headings. We’d known for a while that we wanted to make answers more visual and interactive because, even when the model had a good answer, text alone sometimes made it hard to understand information or put it to use. To move beyond text responses we started with two familiar approaches to augmenting Markdown: 1) letting the model write HTML directly and 2) letting it configure and place an answer card we’d designed in advance.
Inline HTML was the obvious first step. Our models already knew how to write it, and it was straightforward to display in a browser or a mobile WebView—we didn’t need to rewrite our product code around it. We shipped a version that let the model write inline HTML directly inside a ChatGPT response, giving it considerable freedom to create a visualization or interaction for a particular request. However, HTML had two important limitations that prevented us from using it widely as the default format for ChatGPT responses:
HTML is slow to generate. Even a small inline experience can require a substantial number of tokens just to describe its layout, styling, and behavior. We reserved HTML for requests where someone could start the work, step away, and come back to the result.
On mobile, we have to render HTML in a WebView. This created performance limitations—our apps sometimes crashed when multiple WebViews were open—and, even when the answer looked right, it felt like a web page embedded in the conversation. The seam between the HTML and the rest of ChatGPT was obvious.
HTML turned out to be excellent for one-off mini apps, site building, and even some inline diagrams. But we couldn’t justify putting it in the path of every response we served. It was too slow and too awkward.
Dimension
Markdown
Prebuilt card
HTML / JS
Intelligent UI
Model expressivity
Range of requests
Response speed
Platform-native rendering
Streaming
Limited
Partial
Strong
Each response format we’ve used in ChatGPT came with its own tradeoffs.
Prebuilt answer cards gave us a different tradeoff. Our teams designed and built each card ahead of time, choosing what it could show and how it would look. For common requests with predictable formats, like checking the weather or displaying a stock’s price history, answer cards were fast and beautiful. The model could specify the parameters in just a few tokens, and our clients could render a polished, native interface.
However, answer cards could become much less useful with even a small change in the user’s ask. For example, our prebuilt weather card showed a forecast for one location. If someone wanted to compare the weather in two cities, ChatGPT could show the card twice, but it couldn’t put the forecasts side by side to make the comparison easier. Investing in designing, building, and testing a card for each new user request didn’t make sense. Across the
billions of messages
⁠
our users send to ChatGPT each day, the diversity and scope called for far more interfaces than we could reasonably anticipate and build ahead of time. Even if we built all of these interfaces (perhaps agentically), the model would still need to do more work deciding whether each request could benefit from a card and, if so, which one.
Compare Sunday’s weather in Seattle and Portland
Before · Prebuilt answer cards
Both cities look cool on Sunday, with Portland a few degrees warmer than Seattle.
Seattle, WA
53°
F
C
Patchy Fog then Partly Sunny
Sat
54°
43°
Sun
53°
40°
Mon
53°
46°
Tue
57°
46°
Wed
57°
49°
Thu
56°
49°
Fri
57°
47°
Portland, OR
56°
F
C
Areas Of Fog then Mostly Sunny
Sat
55°
42°
Sun
56°
40°
Mon
57°
47°
Tue
60°
44°
Wed
58°
47°
Thu
58°
46°
Fri
58°
45°
After · Intelligent UI
For
Sunday
, both Seattle and Portland are looking pleasantly dry, with sunshine developing through the day. Portland will be slightly warmer and sunnier earlier.
Seattle vs. Portland
Seattle, WA
53°F
Fog → Sun
Low: 38°F
Portland, OR
56°F
Mostly sunny
Low: 39°F
Which city wins?
Winner: Portland
Warmer:
Portland by about 3°F.
More sunshine:
Portland, especially in the morning.
Drier:
Both are essentially rain-free.
Cooler mornings:
Seattle has more persistent fog.
My recommendation
If you’re planning outdoor activities,
Portland has the edge.
It’s a better bet for morning walks, brunch patios, and exploring outdoors.
Seattle should be lovely too, but I’d plan outdoor activities for the afternoon once the fog clears.
Bottom line:
Bring a light jacket in either city. Expect crisp mornings, comfortable afternoons, and very little chance of rain.
ChatGPT answers the same question with prebuilt cards versus with Intelligent UI.
Our experience trying to build richer answers with Markdown, HTML, and answer cards clarified what we wanted in ChatGPT’s responses:
The expressive range of HTML
to create the right interface for each answer.
The polish of answer cards
so that even an interface we never anticipated would feel at home in ChatGPT on each platform.
The responsiveness of everyday chat
to give users rich answers at the speed they’ve come to expect.
Our bet with Intelligent UI was that we could do all three: keep the power of HTML and still make it feel fast and polished on every platform, like it was always part of ChatGPT.
We kept a few principles in mind when considering our model’s new response format, leading us to a combination of choices that allowed us to balance across multiple independent priorities—factors like expressivity, speed, polish, native feel, familiar syntax, and token efficiency. The result is a format that communicates model intelligence in rich and novel ways.
JavaScript
const [n, setN] = useState(10)
JSX
${n * 2} raised
<button onClick={() => setN(n + 1)}>
  Sell a cookie
</button>
Bake sale
$20 raised
Sell a cookie
A minimal Intelligent UI response can be composed from Markdown, JavaScript, and JSX.
Our north star was the expressivity of HTML when needed, with defaults that made even a complex interface look and feel like a natural part of ChatGPT. Simple conversational prompts might call for a text response, while an information-seeking query might call for images, comparisons, diagrams, or a quiz. We needed our response format to have the range to support all of these use cases.
Can you show me how the main dimensions of a wristwatch are measured?
The four main dimensions of a wristwatch are
case diameter, lug-to-lug length, case thickness, and lug width.
Together, they determine how large a watch looks and how comfortably it fits your wrist.
Wristwatch dimensions
AUTOMATIC
40 mm
Lug-to-lug · 48 mm
20 mm
Lug width
FRONT VIEW
12
mm
SIDE VIEW · CASE THICKNESS
Illustrated using a typical 40 mm wristwatch.
What each measurement means
Dimension
How it’s measured
Typical range
Case diameter
Across the case, excluding the crown
36–44 mm
Lug-to-lug
From the top lug tips to the bottom lug tips
42–52 mm
Case thickness
From the case back to the top of the crystal
8–15 mm
Lug width
Between the inner edges of the strap attachment points
18–22 mm
How different sizes look on the wrist
Lug-to-lug length is arguably the most important measurement for fit.
Ideally, the lugs should not extend beyond the edges of your wrist. A 42 mm watch with short lugs can actually fit better than a 40 mm watch with long lugs.
Explain to me why the sun appears to set in a different location when I am on the coast in the middle of the year versus the end of the year.
The Sun appears to set in different locations throughout the year because of Earth’s
23.4° axial tilt
.
In the Northern Hemisphere, the Sun sets farther northwest in summer and farther southwest in winter.
It sets almost directly west during the spring and autumn equinoxes.
How the sunset moves throughout the year
December
SW
March / Sept.
W
June
NW
Looking west over the Pacific Ocean from the California coast.
Winter
Southwest
Equinox
Due west
Summer
Northwest
Why Earth’s tilt causes this
23.4°
June
Tilted toward Sun
23.4°
December
Tilted away
Sun
Earth’s axis maintains its orientation as it orbits.
Summer:
The Northern Hemisphere tilts toward the Sun. The Sun travels a longer, higher path across the sky and sets farther north.
Winter:
The Northern Hemisphere tilts away from the Sun. The Sun follows a shorter, lower path and sets farther south.
Spring and autumn:
Neither hemisphere tilts toward the Sun, so it sets approximately due west.
How much does it move?
Along the San Francisco Bay Area coast, the sunset direction changes by approximately
60°
over the course of a year.
Simulated date
June 21
Sunset bearing
300°
W · 270°
S
N
Winter
Summer
Jan
Apr
Jul
Oct
Dec
Winter
Spring
Summer
Move the slider to see how the sunset shifts along the horizon throughout the year. Bearings are approximate.
The effect is particularly noticeable on the coast because you have an unobstructed horizon and fixed landmarks against which to compare the Sun’s position each evening.
Scroll through each answer to see how to measure a wristwatch or try the sunset simulator.
Intelligent UI accomplishes this range of expression by letting the model compose its interfaces with a set of low-level primitive components in JSX syntax, with interactivity through JavaScript. If you squint, this looks like HTML, though instead of HTML’s
div
and
span
, you’ll see a set of components we created, such as
box
and
text
. Choosing the components’ granularity was consequential—they must be low-level enough that the model can compose an interface we haven’t anticipated, yet abstracted enough that the model doesn’t have to rebuild every detail of a full UI system every time. For interactivity, the model can author JavaScript with familiar React concepts like state, bindings, and callbacks. Here, again, granularity is important. We need fully featured JavaScript with sufficiently powerful state primitives that are appropriate and safe for all platforms.
It was important for us to build on syntax and programming constructs our models already knew well from pretraining (their broad initial training on text and code). This meant that as we trained each model for Intelligent UI, it could lean more on familiar knowledge and allow us to spend our time teaching it taste and judgment instead of a new syntax. We experimented with many approaches, like more bespoke languages, before leaning heavily into existing standards: Markdown, JSX, and JavaScript, with any deviations carefully restricted to security or latency requirements. Our resulting format is MDX-like but uses our own component library.
We wanted the model to have considerable freedom over how it laid out an answer while keeping the result recognizably ChatGPT. Some visual coherence came from post-training, but we built much of ChatGPT’s style into the components’ defaults. Every component had to look good with no properties set, both on its own and in combination with the other components in an answer.
These defaults are important in a product that needs to be as fast and polished as ChatGPT. When an engineer builds an interface, they can run it, notice that the spacing looks off, and fix it before shipping. A model building an artifact through a tool loop can do much the same. But an everyday ChatGPT answer starts streaming within seconds, and our users see the interface while the model is still writing it. The more layout, styling, and behavior each component supplies by default, the fewer decisions the model has to get right on that single pass and fewer tokens it has to spend on the details.
Both latency and compute cost scale with the number of tokens the model generates, so we had an incentive to make the format token-efficient for both our users and for the infrastructure serving them. For example, both Markdown and component defaults serve dual purposes. Our models are already pretrained on Markdown and Markdown is quite token efficient; strong component defaults ensure good UI style and require fewer tokens to build the interface. Saving tokens here allowed us to spend more tokens where it counted most, on unique layout or interactivity, and made more common answers and layouts fast.
To ensure that the response is streamable, we auto-close JSX tags and Markdown, allowing us to deliver the content in small chunks and make the response more fluid. This allows components and layout to stream even while they’re only partially written by the model.
In model-written HTML responses, any interactivity is often delayed until the JavaScript is written at the end of the response. Users have to wait for that code before they can interact with the answer. In Intelligent UI, we let the model write special delimiters around blocks of JavaScript, so the model can write the minimal code for a control just before the control appears. That lets users interact with one part of the answer while the rest is still streaming.
Content
Agentic work
Model-authored UI code
Content appears
Control usable
With Intelligent UI, you can see and use an answer as it streams.
Finally, we knew that some answers would call for capabilities beyond the format we’d designed. For example, a complex game may want a full-featured 3D library, or a chord explorer might benefit from the Web Audio API. For those cases, we let the model write HTML inline, and we pass in ChatGPT’s shared styles so it feels like part of the same answer.
Intelligent UI introduced three new components to the ChatGPT response stack: a server-side compiler that turns the model’s response into a JavaScript program, a client runtime that executes the program and handles user interactions, and platform-native renderers that turn the program’s output into the interface users see and use.
MODEL
SERVER
CLIENT
MODEL
Model output
## Launch …
<checkbox …/>
<checkbox …/>
---
{done}/2 done
SERVER
Compiler
Builds JS as tokens arrive.
CLIENT
Runtime
Runs JS and reconciles the UI.
Launch tasks
Draft notes
0/2 done
Partial JS
program
Render
updates
User interaction
Server action
Saved state
The Intelligent UI response stack turns model output into a native interface.
To support the new level of expressivity afforded to the model, our server compiles the model’s response into a JavaScript program that can be run on each of our clients to display the output.
The compiler helps answers display faster and feel responsive as they stream. For example, once a JSX start tag is complete, the compiler supplies an implicit end tag so the client can display the component while the model is still writing its children. Compiling on the server also lets us start asynchronous server-side work, like image fetching, as soon as the model requests it. If the model wants to show an image of the Eiffel Tower, it can write a search query where the image belongs in the answer. As soon as that tag is complete, we start the image search while the model continues writing, then patch the result into place when it’s ready.
Once the compiler sends a program to the client, we need a place to run it. Each client ships with a JavaScript runtime to execute the compiled program, keep track of the answer’s local state, and handle interactions from the user. When the program or state changes, the runtime’s custom reconciler figures out which parts of the interface changed and sends those updates to the renderer to draw.
Because the runtime executes model-authored code, it runs in an isolated sandbox. Running the code directly on
chatgpt.com
⁠
(opens in a new window)
would give it the privileges of the page itself, including the ability to change content outside its own answer. The code runs in the sandbox and sends safe UI updates through the runtime to the renderer, which applies them to the answer. The code can also perform actions through a limited API.
As the model streams the program, the user may already be changing its state, and those changes should persist as the rest of the response arrives. For example, if the user moves a slider while the answer is still streaming, the next version of the program shouldn’t send the slider snapping back to its initial value. To preserve this interactivity while streaming, the runtime preserves component identity and state across these updates, so the slider stays where our user left it as the rest of the interface arrives.
Isolated runtime
Application host
Model-authored JS
Code and local state
UI updates and
allowed actions
Host bridge
Native app
Applies UI updates
Handles allowed actions
Direct network request
Blocked at the boundary
No direct access to external endpoints
Isolated runtime
Model-authored JS
Code and local state
UI updates and
allowed actions
Host bridge
Application host
Native app
Applies UI updates
Handles allowed
actions
Direct network
request
Blocked
No direct access to
external endpoints
Model-authored code runs in a sandbox.
The majority of ChatGPT conversations start on mobile, and our users expect a high level of polish in a response. We needed to continue meeting that bar with Intelligent UI. This is why for mobile clients, the components are rendered as native views for seamless integration with platform gestures, animations, navigation patterns, overlays, maps, image viewers, and other system-level experiences. Each client takes the updates from the runtime and renders the interface directly within the conversation.
Executing model-written code via the runtime and renderer also gave us new security boundaries to defend. For example, letting the model
fetch
from the runtime could let the model send data outside of ChatGPT. To harden the system, we ran our
Daybreak
⁠
-enabled models in mass automated red-teaming exercises, including attempts to get synthetic data to a honeypot (decoy) endpoint we controlled. Any successful attempts were then hardened until our most sophisticated models could no longer succeed. By virtue of our models’ cyberdefense capabilities and persistence, Intelligent UI is now one of our most tested codebases, despite its increased capability surface area.
Daybreak helps us scale red-teaming.
We also used Codex to optimize the performance of this new response stack. Intelligent UI required adding a compiler, runtime, and renderer in the critical path of every ChatGPT request, but in early load tests, turning these on more than doubled server CPU usage on every workload we tried. With Codex agents profiling different parts of the stack in parallel, our engineers landed dozens of sometimes quite subtle optimizations in a few days. By launch, we had reduced the incremental CPU cost to a low single-digit percentage.
Intelligent UI opens up the possibility of software that adapts to users in the moment. ChatGPT can create interfaces personalized to each user, tailored to the task at hand, and responsive to how they choose to interact—through text, voice, or touch.
This technology is also changing how we approach product development at OpenAI. Previously, our teams designed, built, and refined sets of interfaces that the model could choose from. With Intelligent UI, the model can design its own interfaces once it understands what you’re trying to do. This fundamentally changes where we invest our product efforts. Now, we build and shape the system that creates these interfaces, teaching models the principles of good design and engineering so they can apply them in situations we never anticipated.
Looking ahead, as models improve, the interfaces they create can improve with them. Over time, our models will discover more personal and effective ways to communicate with users than we could ever design manually. Intelligent UI is the first step toward this interface to AGI, enabling us to better express the full extent of our models’ intelligence in ChatGPT.
