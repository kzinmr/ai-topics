---
title: "It's time to fix your agent verification loop"
source: "Warp Blog"
url: "https://www.warp.dev/blog/fix-your-agent-verification-loop"
scraped: "2026-12-30T06:00:59.344247+00:00"
lastmod: "2026-12-29T17:00:00.000Z"
type: "sitemap"
---

# It's time to fix your agent verification loop

**Source**: [https://www.warp.dev/blog/fix-your-agent-verification-loop](https://www.warp.dev/blog/fix-your-agent-verification-loop)

Engineering
It's time to fix your agent verification loop
Ben Holmes
|
December 29, 2026
Verification is the single biggest contributor to the code review bottleneck.
This is the conclusion our team reached a couple months ago. We automated coding effectively, but when reviewing the output on the other side… we just couldn’t trust hitting “merge” with the information our agents gave us.
The main reason was distrust in our test suite. Were tests covering the right areas? Did the agent try this out before showing it to me? And are there
better
ways to test agent output, beyond unit, integration, and E2E?
If you’ve been wondering about this, it’s time to improve your agent verification loop. This post will cover three areas you can improve today, making your tests
lean, fast,
and
robust:
Lean:
Trim your test suite down to the essentials by designing those tests around behavior worth verifying, and removing unnecessary noise.
Fast:
Optimize the performance of your linter and test runner so agents can inexpensively verify their work on every turn of a conversation.
Robust:
Fill remaining coverage gaps by testing the rules that govern your application, from QA agents to property checking to formal verification methods.
TL;DR
1
Make it lean
Remove brittle tests
Tightly coupled to implementation
Testing the wrong thing
Purely tautological
Test critical flows
Model the environment closely
Use real E2E libraries, not brittle mocks
2
Make it fast
Upgrade legacy libraries
Jest
→
Vitest
ESLint
→
Oxlint
TypeScript v5
→
v7
Speed up the toolchain
Parallelize and shard test runners
Use caching
Rewrite lint checks for faster libraries
3
Make it robust
QA agent
Pre-merge:
Use computer-use tools in mock environments to verify the full-stack experience works.
Post-merge:
Run agents in a production-like staging environment with test credentials. Issues lead to revert PRs
Preview
Staging
Property tests
fast-check, Go fuzzing
Define rules that must hold for all cases.
Let the property checker generate cases to find ones that break the rule.
**a**
_é_
[x]
a!
~~b~~
#
`x`
a b
(y)
Model checkers
TLA+, TLA-ts
Model your application as a state machine
Define rules that the machine must follow
Let the model checker walk through every sequence of events to find cases that break
Initial state
Rule violated
To trust agents at the code review step, you need stronger verification across the board: unit, integration, E2E, QA testing, and formal verification methods. We’ll dive deep on each component throughout this article, but here’s a checklist you can share with your team:
Trim the “weeds” from your test suite garden.
Agents mimic the test practices they see, so make sure your codebase’s tests are worth copying. Use
Matt Pocock’s /tdd skill
to uncover poor patterns and strip tests down to their essentials. For us, this meant deleting tests that were tightly coupled to the implementation, and covering critical funnels like pricing and signup with good E2E testing tools like Playwright.
Speed up your linter and test runner.
Agents run tests at each turn of a conversation, so make sure they run fast enough to keep you in flow. For web apps in particular, start by migrating old libraries like Jest to modern tools like Vitest. For linting, enable caching if your linter supports it (see
eslint --cache
), and offload rules to faster options like
Oxlint
or
Biome
for web development. Finally, have an agent hillclimb on your CI time to find the right amount of parallelization to speed things up.
Set up a QA agent.
It’s easier to trust agent PRs when they can QA their own work. Set up a computer use agent with access to your staging environment, and have it click through common user flows to test new features and roll back issues before they reach production.
Warp Factories
helps with
computer use
and
cloud sandboxing
.
Use robust verification tools.
Standard tests only go as far as the edge cases you can think of. Now, there are tools that can consider many thousands of scenarios before you ship. Property testing methods like
fast-check
and
Go fuzzing
are a great starting point, while model checkers like
TLA+
are worth exploring for mission-critical backends to uncover race conditions.
Understand the frontier of programming languages.
There are new programming languages that build faster, mathematically verified code like
Bend
and
Rattle
. It’s too early to migrate to these languages in my opinion, but in the coming year, I suspect full-scale language migrations will be at the top of most teams’ “investigate this” lists.
Make it lean: trim your test suite to the essentials
1
Make it lean
Remove brittle tests
Tightly coupled to implementation
Testing the wrong thing
Purely tautological
Test critical flows
Model the environment closely
Use real E2E libraries, not brittle mocks
Agents love writing tests. More specifically, they love copying whatever testing patterns already exist in your codebase.
In the best case, agents will mimic best practices and ensure every PR is well tested. In the worst case, you’ll find a sprawl of noisy unit tests and inaccurate mock environments that slow your agents down, all without
really
validating their code works as expected.
Our team was definitely suffering from the sprawl. On our marketing site, where non-developers have been shipping changes with agents over the past few months, an audit turned up hundreds of test files that brought little to no value, while adding an extra 2-3 minutes of checks to each turn of a conversation.
This led our designers to stop using agents to try new ideas; the iteration loop was just too slow.
So, we set out to slim down the testing loop to its essentials. These were the most common failure modes we needed to fix, which you may find in your own full-stack web apps as well:
Tests tightly coupled to the implementation:
This was the largest bucket, with tests reaching into the internals of an app’s functions instead of testing external behavior. For our marketing site, these tests usually asserted that pages rendered the exact HTML and CSS their React components promised to render, like a
snapshot test
stitched together with CSS regexes and HTML renderers. These tests were, of course, very brittle, and would need to be rewritten as we evolved the contents of each page. We decided to drop them all.
Mocks that didn’t mirror production behavior:
Without direction or the right libraries pre-installed, models can get… creative. For example, our marketing team wanted end-to-end testing for critical flows like the “getting started” email onboarding flow. The project didn’t have end-to-end testing set up yet, and instead of reaching for
Playwright
(a popular E2E testing library for web apps), the agent decided to invent its own integration tests with the libraries it had available. This led to an awkward mock-fest to
emulate
rendering the webpage without actually doing so, using global stubs for third-party libraries like ChiliPiper that didn’t mirror the real world. A rewrite using Playwright gave us a much more accurate, and shorter, set of assertions.
Testing surfaces we hadn’t agreed to test:
This includes tests that
could
be valuable to add, but covered domains that didn’t have the value to justify the runtime. One example was our brand playground, an internal tool that doesn’t need the same testing rigor that production pages do.
Pruning these tests trimmed our marketing site’s test suite from 340 tests to 122, reducing a 102 second CI time to just 17.5 seconds (a near 6x speed increase). 102 seconds may not sound like a long time to begin with, but consider how often an agent
re-runs
the test suite throughout a conversation to verify its work. For our design team, it made the difference for whether they’d use agents at all.
We used
Matt Pocock’s /tdd skill
to uncover these buckets, and we’ve added this as a skill for agents to reference going forward. Beyond the skill though, we expect benefits to come from the codebase
itself
showing the practices we want our agents to mimic.
If you also find agents writing needless tests, see if they’re copying patterns that you wouldn’t mimic yourself, and remove them before they spread.
Lauren Tan
calls this “
gardening
” and “pulling weeds,” which I quite like as a metaphor.
Make it fast: speed up static checks
2
Make it fast
Upgrade legacy libraries
Jest
→
Vitest
ESLint
→
Oxlint
TypeScript v5
→
v7
Speed up the toolchain
Parallelize and shard test runners
Use caching
Rewrite lint checks for faster libraries
Once you've trimmed your test suite down to the essentials, it’s time to optimize its speed to tighten that collaboration loop even further.
This comes down to tuning the tools that run those tests, and in web development, there’s a surprising amount of low-hanging fruit. Just looking at JS libraries,
82% of developers still rely on ESLint
according to this year’s State of JS survey, and
78% still use Jest
over more efficient runners like
Vitest
.
On our marketing site, older TypeScript, ESLint, and Prettier setups added up to 40 to 50 seconds per
pnpm lint
run, and up to 100 seconds on the full-stack application powering
Warp Factories
. Agents love to run these checks on every turn, so it’s worthwhile to shave off as many seconds as possible. Here’s a checklist we used for our own web apps:
First,
turn on
ESLint caching
.
This is the simplest improvement you can make if it’s not enabled already. Turning on caching across our repos reduced repeat runs from a minute+ to under 2 seconds.
Next,
shard and parallelize your test runners in CI.
If you’re using cloud runners like GitHub Actions, you’ll need to balance CPU and memory costs for this to work well; it’s easier to parallelize unit tests in TypeScript vs. native end-to-end tests on an iOS app. Try having an agent find the right balance, setting a goal to minimize CI time with the right amount of parallelization. Then, ask for a comparison report and pick a baseline.
Finally,
delegate standard checks to Rust-based linters like
Oxlint
or
Biome
.
ESLint runs in JavaScript, which accounts for most of its runtime cost. Modern Rust-based linters complete orders of magnitude faster. Oxlint (now past 1.0) is the closest drop-in replacement for ESLint, especially if you already bundle your applications with
Vite
. Biome is a notable option as well, which covers both linting and formatting in one tool.
That said, neither covers 100% of the ESLint plugin ecosystem yet, particularly React Compiler rules, Tailwind CSS, or custom internal plugins. You’ll also need to use a modern TypeScript version to use Oxlint for type-aware rules. For our codebase, we landed on a hybrid setup with Oxlint for most lint rules and ESLint for the rest.
These changes reduced the lint times on our largest codebase from 1 minute 14 seconds to 50 seconds from a cold cache, a 33% reduction.
The React compiler’s recent port to Rust
seems promising to drive this down further; 30 seconds of that linting time comes from ESLint React Compiler checks alone. Plus, a 2 second cached run with ESLint caching enabled improves agent follow-up times immensely.
Combine a trimmed test suite with a cached linter, and a 15-to-20-minute agent iteration can drop to just a couple of minutes.
Make it robust: QA agents, property testing, and formal verification
3
Make it robust
QA agent
Pre-merge:
Use computer-use tools in mock environments to verify the full-stack experience works.
Post-merge:
Run agents in a production-like staging environment with test credentials. Issues lead to revert PRs
Preview
Staging
Property tests
fast-check, Go fuzzing
Define rules that must hold for all cases.
Let the property checker generate cases to find ones that break the rule.
**a**
_é_
[x]
a!
~~b~~
#
`x`
a b
(y)
Model checkers
TLA+, TLA-ts
Model your application as a state machine
Define rules that the machine must follow
Let the model checker walk through every sequence of events to find cases that break
Initial state
Rule violated
Alright, we’ve sped up the test suite and ensured that all coverage is high quality. Now let’s revisit that conversation about “trust.”
If you stop at static checks, most of your agent PRs will include a line like this:
Testing:
Ran 141 tests, 100% passing.
Is that enough for you to trust hitting “merge?” For most changes, probably not. These are some of the questions that we had:
Do these tests exhaust every possible scenario?
Did the design of frontend changes match our expectations?
If there’s a problem, will someone be able to catch it?
To address these, you’ll need to go beyond the old test pyramid of “unit -> integration -> E2E.” We’ll cover a few ideas here:
Automated QA
to have agents explore apps, pre and post merge, to uncover bugs in end-to-end flows
Property testing
to go from testing edge cases to defining “rules” that guide how your app behaves
Formal verification
to make the wrong outcome mathematically impossible (yes, really)
Navigate the app with computer-use QA agents
The first step to tighter coverage is giving agents a way to verify their work. This means sandboxing locally or in the cloud, and standing up a predictable environment in that sandbox with the tools to navigate the same way an engineer would.
For a full-stack web application, that means:
Standing up a staging database you wouldn’t mind an agent navigating.
Giving the agent auth permissions to click around the built application, isolating agent test accounts to manage what they can access.
Providing a browser and computer use tools to walk around the site, take screenshots, and ideally, record end-to-end user flows for human review. This is baked into most modern agent harnesses, including
Warp Factories
.
The trickiest part is giving the agents a production-grade environment to test the application as a QA tester might. We needed to consider authentication gateways, mocking calls to external services like Slack or Linear, and even granting the agent test credits via Stripe to send requests against our agentic features.
Ideally, the agent will run its proposed changes in this production-grade environment before merging, posting live recordings to verify its work. For us, it was prohibitively expensive to stand up a preview of our staging deployment for
every
PR branch, so we use a hybrid approach:
Pre-merge, have agents set up a mock environment
(similar to what we’d use for local development) to verify their work and publish screenshots and recordings to every PR. This means authentication and agentic features are all mocked out. Still, it verifies that the frontend matches our design expectations, and business logic is fully functional.
Post-merge, run an agent against our live staging deployment
to verify the change end-to-end. For us, this introduces logins and agentic features of our app using a Stripe test account. If it finds any show-stoppers, that agent can open a clean revert PR before those staging changes land in production.
For simpler surfaces like a marketing site, you may move all of this verification to a pre-merge step. The goal is to ensure that agents a) have some way to QA what users will do as closely as possible, and b) have the tools to roll back issues before they hit production.
We’ve modeled this flow in our own team’s setup
using a Factory Blueprint
, an
open-source specification
to define the steps an agent should follow and how tasks should be delegated across cloud sandboxes. When a PR is merged, we trigger a “post merge live QA” agent with access to our staging environment, and allow it to open revert PRs when problems are discovered:
Here’s an interactive Factory Blueprints demo
if you want to learn more about it.
Close the 90%-to-99% testing gap with property testing
Everything we’ve explored so far tries to verify the app works as expected using discrete flows:
Write a unit test that asserts X case always passes
Write an E2E test that asserts X user flow always works
QA X user flow and try a few divergent paths to see if bugs emerge
As we verify cases like this, we’re slowly uncovering the “bad states” our application can be in to prevent those states from happening.
Bad states to verify
S
–
–
–
–
Q
S
S
S
U
–
Q
S
U
–
–
S
S
Q
–
S
Static tests
7
Q
QA
3
U
User feedback
2
–
Uncovered
8
With enough reps, we may uncover 80-90% of these “bad states” and fix them in code. This was SOTA for software development up until now.
But now that agents are capable enough to code anything we ask… are there ways to get closer to 100%?
Turns out, there’s a number of tools that have existed for engineers to close the test coverage gap - they’ve just been prohibitively expensive or too complex for most teams to consider.
The simplest of these is
property testing,
particularly using sampling libraries like
fast-check
in JavaScript or
fuzzing in Golang
. Property tests let you define “properties” or “rules” that govern how your app functions, where a property must
always
hold true for any given input.
Take this example property that may govern how a Markdown editor functions:
The serializer should always convert Markdown -> HTML -> Markdown without data loss.
You could define thousands of scenarios and edge cases by hand to verify if this holds true. But it's hard for you and for agents (today at least) to exhaust them all by hand. You’d need to consider every possible combination of Markdown syntax symbols, which explodes exponentially the more symbols you support.
This is where a sampling library like
fast-check
comes in. This checker lets you start by defining a rule as we’ve done above, and hand it a dictionary of all of the possible values it should try and use to “break” that rule. In our case, this would be the set of Markdown syntax symbols to try, special characters to consider, and the overall number of documents to test. Think of this like a fancy unit test generator that can ramp through thousands of possibilities programmatically. As the checker runs, it will narrow down a wide sample set to a subset of counterexamples that break the rule.
This example asserts that any Markdown document can survive a serialization round trip, sampling 5000 documents with a variety of formatting marks and special characters:
TypeScript
import fc from "fast-check";
import { describe, it } from "vitest";

const literal = fc.string({
  unit: fc.constantFrom("a", "b", " ", "é", "📝", "*", "_", "~", "`", "[", "]", "(", ")", "#", "!"),
  minLength: 1,
  maxLength: 40,
});

describe("Markdown serialization properties", () => {
  it("preserves literal punctuation as text across a round trip", () => {
    fc.assert(
      fc.property(
        literal.map((v) => v.trim()).filter(Boolean),
        (value) => {
          expectInlineRoundTrip([text(value)]);
        },
      ),
      { numRuns: 5_000 },
    );
  });
});
Running this test against
a real Markdown editor I’ve built called Hubble.md
uncovered 8 edge cases right away, one being deceptively simple: saving a file with a single
#
character at the start of a paragraph.
Of course, fuzz checkers are only as good as the rules you have defined, the breadth of the dictionary, and the number of samples you test. But they’re an invaluable and cheap tool to stress test backend services and discrete functions like our serializer here. This is why backend languages like Golang have built-in utilities for this;
Go fuzzing
is a mainstay for our security team.
Model-checking race conditions with TLA+
With property checking in place, our test coverage map should have more states uncovered:
Bad states to verify
S
P
P
P
P
Q
S
S
S
U
P
Q
S
U
P
P
S
S
Q
–
S
Static tests
7
Q
QA
3
U
User feedback
2
P
Property checks
7
–
Uncovered
1
Still, this leaves a gap for the last mile of logic that thousands of samples can’t catch. On mission-critical systems, passing 10,000 generated cases might still keep you up at night wondering whether the production incident sits on sample 10,001.
That's why foundational systems like
AWS S3
lean on
formal verification:
a way to mathematically prove that a rule holds for
every
reachable state, rather than relying on random sampling.
One of the most battle-tested ways to do this is
model checking
using tools like
TLA+
. This tool focuses on sequences of events, making it a great fit for testing against race conditions in backend systems.
Similar to property testing, model checking lets you define rules (called
invariants
in TLA+) that govern your application, and uses a model checker called TLC to find cases that break those rules. But to ensure that the model checker can test
every
case, instead of an arbitrary sample, we need to introduce a new concept: the
model.
Think of models as state machines, with sets of
actions
you can perform to move from one state to the next. The model checker will test all possible sequences of those actions within a given bound, and check whether each state of the app matches what we expect.
For example, say we add a cloud sync service to our Markdown editor from earlier so notes stay in sync across multiple devices. Each device can edit files locally while offline, then sync its changes with a central server once it reconnects.
When two devices edit the same file, there's one invariant we always want our sync engine to follow:
Syncing a note should never silently overwrite an unseen edit from another device. Keep both versions using a conflict file.
There’s a few actions we can model to test this, where
(client)
is the device that fires the action:
Edit(client)
- modify the file locally
SyncRead(client)
- pull the latest changes from the server
SyncWrite(client)
- push the updated state back to the server
There’s also a few states these actions could affect in our app:
server { content, version }
- the state of a given note on the server
local(client) { content, version, isDirty }
- the state of a given note on the client
conflicts
- set of conflict versions tracked
If we tried to verify this with property checkers like
fast-check
, we could fire random sequences of
Edit
,
SyncRead
, and
SyncWrite
calls and check the resulting state to see what breaks. But how many random samples would we need to generate to try every possible scenario? 100? 1000? 1 million? It’s possible to compute a guess, but it would probably be a
much
larger sample than it needs to be.
It helps to think of these states less like a random sequence, and more like a “graph” we can explore of all possible scenarios. As we explore, we can keep track of the state our app is in, and use this to dedupe similar outcomes and decide what to test next.
Client
A
edits
Client
B
edits
Client
B
edits
Client
A
edits
A and B both have edits
Explore once from here
A set of sequences that both land on the same state. When this happens, we can dedupe and continue exploring from that point.
This reduces our problem space dramatically, and makes it possible to explore every scenario without guessing.
Model checkers like TLA+ will generate and explore this graph automatically based on the states and actions you specify. That said, it’ll only exhaust all of the scenarios within the “bounds” that you set. Here are some bounds we might set for our sync engine:
We want to test at least
3 clients
connecting and syncing their changes at once
We want to consider different timing scenarios, where one client could cycle through an “edit” and a “sync”
2 times
before another client completes that cycle once
You could ratchet this up to more clients and cycles depending on the load you expect that system to have. But in practice, a small scope should be sufficient to catch production failures. This follows the “
small scope hypothesis
” practiced by teams like AWS, where almost any concurrency bug shows up with 2-3 clients interacting at once.
Running a TLA+ model of
a real sync service I’ve been building
, I uncovered a few examples where the app was incorrectly losing edits
without
generating a conflict file. It also caught a race condition where a local save could wipe out remote edits without the user noticing. TLC explored 46,826 states to figure this out, and I would have needed 46,826 matching unit tests, or hundreds of thousands of property check runs, to reach that conclusion otherwise.
Before adopting TLA+ right away, there are drawbacks to TLA+ worth keeping in mind:
Models can drift from production code:
Traditional checkers like TLA+ use their own specification language (
.tla
files run on a Java checker) separate from your app. This is like checking a “blueprint” of your app rather than the underlying code, and you’ll need to keep the two in sync as your backend evolves. Newer projects like
TLA-ts
are starting to close this gap for web projects by transpiling application code directly into TLA+.
Checkers only guard the rules you define:
Just like
fast-check
, model checkers are only as good as the rules you come up with. Still, defining high-level rules for how a system
should
behave is far easier than dreaming up thousands of failure sequences by hand.
Mathematically verified code
Once you’ve added property testing to your applications, and model checking for critical backend systems, your test coverage should be more than sufficient.
Still, you might be wondering what the future of programming looks like if we take it to its natural conclusion: verifying
everything
as thoroughly as possible so code just… can’t be wrong. That’s where newer programming languages like
Bend
and
Rattle
come into play.
Bend is a new programming language that can verify, with mathematical certainty, that a function works as expected for any given input. Similar to TLA+, it uses rules (called “laws” in Bend) to understand what must hold true, and it considers every possible scenario to assert your application is sound.
But unlike TLA+, it isn’t limited to modeling sequences of events; it can model
any
line of code that you write. Bend uses mathematical proofs to accomplish this, bringing the same proof-checking approach used by math theorem provers like
Lean
to verify entire software programs.
In practice, Bend lets you write your implementation using
.bend
files, with a compiler to bridge this code into common application languages like JavaScript. Alongside this code, you can define “laws” that this code should follow, with
law
blocks declaring properties that must hold across all inputs.
I’ll confess that
writing
these proofs is quite tricky, and the use of a new programming syntax doesn’t help much with human understanding. Below is a sample
LAWS.bend
file an agent wrote for me to verify a utility for updating backlinks on a Markdown document whenever a file moves on the filesystem. This law asserts that the path is
always
updated correctly no matter the input:
Text
import Base
import ./paths.bend as Paths

law source_move:
  for +oldSource: Paths.Path
  for +oldLink: Paths.Link
  for +newSource: Paths.Path
  {Paths.resolve(newSource, Paths.rebase(newSource, Paths.resolve(oldSource, oldLink))) == Paths.resolve(oldSource, oldLink) : Paths.Path}
It takes a great deal of trust in our agents to move to abstract systems like this. Still, with the right infrastructure in place (QA testing, supplementary test coverage, raw model intelligence), we may let agents write these proofs for us and trust that they’re sound. This leaves the “laws” as the final piece where human judgment is needed, leaving all of the code to the machines.
There are a couple of languages popping up to take this idea further, namely Anthropic’s programming language called
Rattle
. This language is a step up on Rust in terms of performance, while using mathematical proofs with their own proof assistant, AnTT, to verify correctness. There’s also
Blood
, a language from the OpenCode team that promises similar gains. I expect 2027 to be an interesting time with wildly new tools and language migrations coming within reach.
Start with the lowest-hanging fruit
Hopefully this gave you an idea of how to improve your verification loops today, from the simplest improvements to the most complex.
I’d suggest starting with the lowest-hanging fruit: run
/tdd
and remove some bad unit tests, update your linters to newer tooling, and try a property test to see what edge cases it uncovers. Then, try out some deeper testing flows, like a QA agent to click around your applications and model checks like TLA+ for especially critical systems.
If you want to go deeper on
fast-check
, TLA+, and Bend, I recorded a full
formal verification tutorial on YouTube
. You can also check out
Warp Factories
(and our hands-on
Warp Learn
course) if you want to automate these testing flows, specifically for enforcing testing practices and setting up a QA agent.
Start your software factory
Book a demo and we’ll walk you through the workflows that map to your stack.
Build A Factory
Related articles
Dec 17, 2026
|
Engineering
12
min
How to eval your coding agents
12
min
Dec 16, 2026
|
Engineering
8
min
Package management for factory components
8
min
Dec 9, 2026
|
Engineering
12
min
How to build a software factory that self-improves
12
min
Dec 8, 2026
|
Engineering
8
min
Software factories vs. agent teams: how to choose
8
min
Nov 29, 2026
|
Engineering
6
min
Agent risk assessment: The cure to your code review problem
6
min
View all articles
