# vercel-labs/tui — README

Source: https://github.com/vercel-labs/tui (raw README, main branch)
Fetched: 2026-12-31 (x-accounts-scan cron)
Shared by: @ctatedev (Chris Tate), 2026-12-29T19:15:13Z — "npm install tui"
License: Apache-2.0. Badge: LABS-EXPERIMENT (Vercel Labs active experiment). npm package: `tui`.

---

# tui

Fast terminal apps in TypeScript, compiled to native.

tui is a TypeScript library for terminal apps. `runApp` runs an app from a `view` function that draws the whole screen from your state, and tui handles keys, paste, the mouse, Unicode widths, and screen diffing. The same file runs on Node.js 24 or later and compiles to one native executable with [scriptc](https://www.npmjs.com/package/scriptc). tui is experimental, and its API will change before 1.0.

(Showcase image: "Six example apps, one after another: fireworks over a city skyline, koi swimming in a pond, a ridgeline of request latency, a chat streaming a Markdown answer, a first-person shooter in a stone vault, and a globe of deploy regions")

## Installation

tui is a library you import. It requires Node.js 24 or later. Install it with npm:

```console
$ npm install tui
```

tui installs scriptc with it, the compiler that builds an app to a native executable, so `npx tui build` works after this one install. Building needs clang and a linker. See the [Quick Start](https://tui-sdk.dev/docs/quick-start) for prerequisites.

The `tui` command runs the repository's examples, scaffolds projects, and builds and runs your app:

- `npx tui build [entry]` compiles an app to a native executable.
- `npx tui run [entry] -- <args>` builds it and runs it.
- `npx tui check [entry]` typechecks it and checks native compilation.
- `npx tui doctor` checks the compiler, the native toolchain, and the project.

The command does not change the library's exports.

Try the examples without a project:

```console
$ npx tui
```

Type to filter the list, choose an example with the arrow keys, and press Enter. In a terminal 96 columns or wider, the selected example runs in a pane beside the list. `npx tui hello` runs one directly.

Start a project:

```console
$ npx tui init my-app
$ cd my-app
$ npm install
```

`npx tui init` writes `app.ts` and `package.json`, with `tui` as a dependency and a pinned `scriptc` for native builds. To start from an example, pass its name: `npx tui init my-app --example dashboard`.

## Build an app

`npx tui init` writes a small `app.ts` that draws a line with `runApp`. Replace it with this app to add a list:

```ts
import { Listbox, runApp, split, text } from "tui"

const fruits = ["Apple", "Banana", "Cherry", "Grape"].map((value) => ({ value, label: value }))
let picked = "nothing yet"

runApp({
  view: (frame) => {
    const [list, footer] = split(frame.rect, "rows", [-1, 1])
    Listbox.Root(frame, { items: fruits, onValueChange: (value) => (picked = value) }, (root) =>
      Listbox.Content(root, list),
    )
    text(frame, 0, footer.y, `Picked: ${picked}`, frame.theme.muted)
  },
})
```

`node` runs the file without compiling it. `npx tui build` compiles it to one executable:

```console
$ node app.ts
$ npx tui build
$ ./app
```

`npx tui run` builds the app and starts it, and passes arguments after `--` to the app. `npx tui check` typechecks it and checks that it compiles to native code before you build.

The arrow keys move through the list, Enter picks a fruit, and Ctrl+C quits.

## What's in it

- `Listbox`, `CheckboxGroup`, `Tabs`, `Table`, `Tree`, `Input`, `Textarea`, `Dialog`, and `ScrollArea`: components drawn every frame from your state.
- `definePrimitive`: build a component on the same state, focus, and change contract as the built-in components.
- `tui/prompt`: text, select, multiselect, confirm, spinner, and progress prompts below the cursor.
- `createMarkdown` and `drawLines`: paragraphs, headings, lists, code, tables, and inline styles laid out to a width.
- `createCanvas`, `drawShader`, `createChart`, and `createImage`: pixels, braille dots, shaders, charts, and images.
- `createSpring`, `createTransition`, and the easings: numbers that move toward a target over the next frames.
- `createFilter`, `findMatch`, and `drawMatches`: matching lines in a long list; `drawMeter` and `drawSparkline` draw one value and its history.
- `widthOf`, `wrap`, and `truncate`: Unicode 17 widths; `split`, `align`, `inset`, `center`, `text`, and `paint` are rect helpers and one-line drawing.

## Built for agents

`tui/agent` is an MCP server that lets an agent read and act on a running app with `snapshot` and `act`. `createTestApp` runs an app with no terminal, so a test presses keys, types, clicks, and reads the screen back. See [Agents](https://tui-sdk.dev/docs/guides/agents) and [Testing](https://tui-sdk.dev/docs/guides/testing).

## Agent skill

Install the skill for coding agents:

```console
$ npx skills add vercel-labs/tui
```

The skill covers the app loop, components, keys, paste, mouse, layout, prompts, the agent server, and Node and scriptc builds.

## Examples

Run an example from a clone of the repository:

```console
$ node examples/fluid.ts
```

- `hello.ts`: a chat with an input at the bottom and a log that stays at its newest line.
- `table.ts`: a table of runs, with a row picked and a value copied.
- `logs.ts`: a million-line log that filters as you type.
- `motion.ts`: springs, transitions, a chart, a meter, and a sparkline.
- `shader.ts`: a ray marched torus, a tunnel, and a plasma.
- `fluid.ts`: a fluid simulation stirred by the pointer.

See every example and its source at [tui-sdk.dev/docs/examples](https://tui-sdk.dev/docs/examples).

## Performance

Native executables start in about 2 ms, up to 80x faster to the first frame than Node.js. The binary is about 50x smaller than the Node.js runtime (2.2 MB stripped) and uses about 20x less memory (about 4 MB vs 93 MB). See [Performance](https://tui-sdk.dev/docs/guides/performance) for how these are measured; the benchmark runs with `pnpm bench:node-vs-native`.

## Documentation

- [Quick Start](https://tui-sdk.dev/docs/quick-start): install tui and build your first app.
- [Command line](https://tui-sdk.dev/docs/reference/cli): every `tui` command, its options, and the environment it reads.
- [Components](https://tui-sdk.dev/docs/concepts/components): the component model, parts, and state.
- [Agents](https://tui-sdk.dev/docs/guides/agents): let an agent use a running app over MCP.
- [Performance](https://tui-sdk.dev/docs/guides/performance): start time, frame times, memory, and size.
- [Examples](https://tui-sdk.dev/docs/examples): complete programs, running in the browser.
- [API reference](https://tui-sdk.dev/docs/reference/components): every component's props, parts, and callbacks.

## License

Apache-2.0
