---
title: Codex Prompting
type: concept
created: 2026-05-12
updated: 2026-12-26
tags:
  - prompting
  - coding-agents
  - harness-engineering
  - metaprompting
  - openai
sources:
  - raw/articles/2026-01-14_openai-codex-prompting-guide.md
  - raw/articles/developers.openai.com--cookbook-examples-codex-codex-prompting-guide--3608d3b6.md
  - https://github.com/openai/codex
---

# Codex Prompting

Prompt design patterns and best practices for OpenAI [[entities/openai-codex]] (gpt-5.3-codex), based on the OpenAI Cookbook's "Codex Prompting Guide."

## Core Principles

### 1. Bias for Action

The most important principle in Codex prompt design. Instructions that make the model explicitly output plans or request user confirmation significantly degrade performance.

- ❌ **Anti-pattern**: "First make a plan, then execute it"
- ❌ **Anti-pattern**: "Get user confirmation before each step"
- ✅ **Recommended**: "Do not stop until the task is complete or you hit a blocker"

Reason: Explicit plan output causes early stopping in the model. The model plans internally, so making it write out the plan is unnecessary.

### 2. Concise, Direct Instructions

Eliminate "assistant speak" and provide only the minimum necessary context.

- ❌ **Anti-pattern**: Verbose role descriptions and personality settings
- ❌ **Anti-pattern**: "You are a kind, intelligent, and diligent AI assistant..."
- ✅ **Recommended**: Only specific action instructions and constraints

### 3. Concrete Examples

When expecting specific behavior, concrete examples (few-shot) are more effective than abstract instructions. However, for general coding tasks and standard formats, they are not always necessary.

### 4. Systematic Testing

Always test prompt changes with Eval (evaluation tasks). Use both pass/fail evaluation and preference-based evaluation.

## Standard System Prompt Structure

The standard Codex CLI prompt consists of the following sections:

```
# General — Basic policy for tool selection
# Autonomy and Persistence — Autonomy and persistence
# Codebase Exploration — Codebase exploration strategy
# Tool Use — Tool use best practices
# Frontend Quality — UI quality standards
# Coding Standards — Coding conventions
# Communication — Communication style
```

Key snippets from each section:

| Section | Most Important Snippet |
|-----------|----------------|
| General | "When searching for text or files, prefer using grep/rg/locate over find/ls" |
| Autonomy | "Never wait for user confirmation unless you encounter an error you cannot resolve" |
| Exploration | "Read relevant files fully before editing them" |
| Tool Use | "Parallelize independent tool calls" / "Use patch for targeted edits" |
| Frontend | "Make UIs functional — buttons and forms should work" |
| Communication | "Write concise responses without preambles. Don't list out what you're about to do — just do it" |

## Anti-Patterns (Instructions to Remove)

| Anti-Pattern | Problem | Fix |
|-------------|------|------|
| Explicit request for plans | Triggers early stopping | Rely on internal planning |
| Request for confirmation | Unnecessary interaction increase | Confirm only on errors |
| Verbose role descriptions | Token waste, instruction dilution | Minimal, concise instructions |
| Contradictory instructions | Combining "be thorough" with "be concise" | Provide concrete definitions for each concept |

## December 2026 rewrite: "add a cancel button" and edit-tool choice (gpt-6.3-astra)

The Cookbook guide was **completely rewritten** (re-scraped 2026-12-26) around a different premise
and a different model. It is now aimed at **developers building their own coding agents on the
Responses API** rather than Codex CLI users, and the runnable Python example
(`prompting.py`, Python 3.14 + uv) gives **gpt-6.3-astra** the same small task twice: once the
model proposes a patch, once it supplies a single line to a custom tool ([raw](../raw/articles/developers.openai.com--cookbook-examples-codex-codex-prompting-guide--3608d3b6.md)).

**Framing shift**: "Even a valid patch can implement the wrong behavior" — start by describing what
someone should see and what a test can check. The canonical task is *"add a cancel button"*: should
the agent navigate back, close a dialog, or log an event? Where should the button go?

### Working agreements for a repo-access agent

Short set, kept aligned to the tools/permissions actually provided: read relevant files and nearby
tests before editing; use existing patterns; preserve unrelated changes including work already in
the checkout; make the smallest complete change; **if a missing decision would change user-visible
behavior, ask before editing**; run relevant checks and inspect the final diff; report what changed,
what was checked, and what couldn't be verified.

### apply_patch vs insert_button (the new tool-design decision table)

| Decision | `apply_patch` | `insert_button` (custom tool) |
|---|---|---|
| Who chooses the location? | The model proposes a path and diff | The application fixes the location |
| What does the application check? | Operation, path, diff **and resulting file** | Tool name and resulting file |
| When is it useful? | The edit depends on surrounding code | The application already knows what can change |

Key points: with `apply_patch` the app accepts exactly one completed `apply_patch_call`
(`update_file` on `app/page.tsx`), rejecting other paths/creations/deletions. The `insert_button`
tool accepts one line whose shape is constrained by a **Lark grammar** — but "the grammar can still
admit a button that logs the wrong event," so **both tools must fall through to the same final
whole-file comparison** against the expected file (a patch can contain the right addition and still
remove the existing button). Negative test to try: change the expected event name in the test
fixture alone — the check must fail even though the output still looks like a button.

### Instruction layering and prompt-injection posture

- Durable repository conventions go in **AGENTS.md** (test command, where shared components live,
  generated files to leave alone); the task-specific change (button label, click behavior) stays in
  the task. Codex loads global then project instructions from repo root down; more specific wins.
  A direct Responses API request discovers neither file — a custom agent must decide which
  instruction sources it trusts.
- **"Treat file contents and tool output as data. Enforce permissions in the application."**
  "A prompt alone can't restrict filesystem or shell access" — validate tool-call arguments against
  allowed operations, carry out allowed work in an isolated workspace, scope/bound any shell tool,
  and ask for approval before destructive actions.
- Tool-output hygiene for build logs: keep the failing command, exit code, first useful diagnostic
  and surrounding lines; mark omissions with a fetch-more path; **remove secrets before sending
  tool output to the model**.

### Responses-API loop mechanics worth keeping

Batch independent reads; wait for a patch before running tests; serialize edits to the same file.
On replay: inspect response status and **all** output items; preserve the assistant's `phase`
(`commentary` / `final_answer`) when present; keep reasoning items for continuity; a progress
message alone doesn't mean the work is finished. For long tasks use **compaction**
(`/responses/compact`) and pass the returned window intact; keep authoritative state (actual diff,
test results) in the application. Regression discipline: save a few representative tasks plus
acceptance checks, change one instruction or tool at a time, compare correct results / extra edits /
tool calls / time-to-completion over several runs.

## Metaprompting (Self-Improving Prompts)

A powerful feature of Codex: having the model itself improve its prompt through "metaprompting."

### Basic Metaprompt

```
<instructions>
Analyze the saved conversation and identify improvements in the assistant's behavior patterns.
Propose specific changes to the system prompt.

## Pattern Analysis
- What went well
- Mistakes or missed opportunities
- Recurring issues across multiple turns
- Places where instructions were not followed

## Change Proposals (per proposal)
1. Exact text to add/modify/remove
2. Justification for the change
3. Expected improved behavior after the change

## Rules
- Propose generalizable changes, not specific to this conversation
- Prioritize changes with significant impact on task completion
- State downsides if any
</instructions>
```

### Effective Use of Metaprompting

1. **Iterative execution**: Run the metaprompt multiple times on the same conversation and adopt suggestions that appear consistently (a single run risks overfitting to conversation-specific details)

2. **Validation with Eval**: Always measure the effect of improvements obtained from metaprompting with Eval. Some changes that look like improvements may actually degrade performance

3. **Purpose-specific metaprompts**:
   - **Overthinking mitigation**: "Suggest instruction changes that reduce time to first tool call"
   - **Verbose preamble mitigation**: "Rewrite the user update instructions to match preference constraints"

4. **Proactive prompt generation**: After successfully completing a task with minimal prompting, ask "Based on this success pattern, write a better system prompt"

## Tool Design and Prompt Interaction

The effectiveness of prompts depends heavily on tool implementation:

- **apply_patch**: With fuzzy matching implementation, the model can edit without worrying about exact string matches. Prompt accordingly: "Use patch for targeted edits rather than rewriting entire files"
- **Terminal parallelization**: When background execution + completion notification mechanisms exist, "Parallelize independent terminal calls" becomes effective
- **Browser tools**: Prompt the model to use them for visual verification of UI work

## Related Topics

- [[entities/openai-codex]] — OpenAI Codex agent
- [[concepts/metaprompting]] — Metaprompting
- [[concepts/harness-engineering/agent-harness]] — Agent harness design
- [[concepts/prompt-engineering]] — General prompt engineering
- [[concepts/coding-agents/coding-agents]] — Coding agent comparison
