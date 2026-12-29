---
title: "Codex Prompting Guide"
url: "https://developers.openai.com/cookbook/examples/codex/prompting/readme/"
fetched_at: 2026-12-29T10:01:08.711444+00:00
source: "OpenAI Developers Blog"
tags: [blog, raw]
---

# Codex Prompting Guide

Source: https://developers.openai.com/cookbook/examples/codex/prompting/readme/

Learn how to prompt a coding agent for a precise edit, constrain its tools, and verify the result with the Responses API.
Suppose you ask an agent to “add a cancel button.” Should it navigate back, close a dialog, or log an event? Where should the button go? Even a valid patch can implement the wrong behavior. Start by describing what someone should see and what a test can check.
This guide is for developers who build coding agents with the Responses API. If you use Codex directly, see
Prompting
for examples you can try in a session.
The
runnable Python example
gives
gpt-6.3-astra
the same small task twice. In one request the model proposes a patch. In the other it supplies a single line to a custom tool. Both start from the same file. You can inspect the prompt without an API key.
For an agent with repository access, separate the instructions that apply to every task from the particular change the user wants. Start with a short set of working agreements. Keep only instructions that match the tools and permissions you actually provide.
Read the relevant files and nearby tests before editing. Use existing patterns.
Preserve unrelated changes, including work already in the checkout.
Make the smallest complete change that satisfies the request.
If a missing decision would change user-visible behavior, ask before editing.
Run the relevant checks and inspect the final diff.
Report what changed, the checks you ran, and anything you couldn't verify.
For the button example, the application already has the complete file and handles verification. The model needs just the task, the file, and one tool. Here’s the task from
prompting.py
.
In app/page.tsx, insert a Cancel button immediately after Click me.
Use the same one-line JSX, indentation, attribute and quoting style as Click me.
Log "cancel clicked" when clicked. Keep all other characters unchanged.
Call the provided tool once. The entire file follows.
The last line introduces the component. Including the existing button gives the model a style example and an anchor for the patch. In a real application, check whether logging is the intended behavior before you adopt this example.
Put durable repository conventions in
AGENTS.md
. For example, specify the test command for the frontend, where shared components live, and which generated files to leave alone. Keep the button’s label and click behavior in the task.
Codex loads global instructions and then project instructions from the repository root down to the working directory. More specific guidance takes precedence. A direct Responses API request doesn’t discover those files. If you build your own agent, decide which instructions to load and which sources you trust. Treat file contents and tool output as data. Enforce permissions in the application.
Choose how much of the edit the model should control. A general coding agent can work across files. A product that already knows the insertion point can offer a much smaller operation.
With
apply_patch
, the model proposes a file operation. Your application decides whether and how to apply it. For this example, accept one completed
apply_patch_call
with an
update_file
operation on exactly
app/page.tsx
. Reject other paths, creations, and deletions.
A valid diff can look like this.
@@
<button onClick={() => console.log("clicked")}>Click me</button>
+
<button onClick={() => console.log("cancel clicked")}>Cancel</button>
</div>
The Python example uses the Agents SDK’s
apply_diff
to apply the diff to a string. This matters because a patch can contain the right addition and still remove the existing button. Compare the whole result with the expected file.
The
custom tool
accepts one line. A Lark grammar limits its shape, and the application inserts it after the existing button. The model has no path to choose. The grammar can still admit a button that logs the wrong event. Both tools therefore use the same final check.
Decision
apply_patch
insert_button
Who chooses the location?
The model proposes a path and diff.
The application fixes the location.
What does the application check?
Operation, path, diff and resulting file
Tool name and resulting file
When is it useful?
The edit depends on surrounding code.
The application already knows what can change.
Follow the
setup and run instructions
for Python 3.14 and uv. Preview the input and run the offline tests first. The optional
--live
command requires
OPENAI_API_KEY
and makes two paid requests. Success means both results match the expected file exactly. The example never runs the generated code. It checks the text of the handler, so it doesn’t test a browser click.
After the
offline setup
, start
uv run --no-env-file --python 3.14 --locked python
in
examples/codex/prompting
. Use the
test helpers
to simulate two proposals. Keep the Cancel label and change just the event the handler logs.
from
prompting
import
INSERT
, checked_page
from
test_prompting
import
insert, response
button
=
'<button onClick={() => console.log("cancel clicked")}>Cancel</button>'
for
line
in
(button, button.replace(
"cancel clicked"
,
"cancelled"
)):
try
:
checked_page(response(insert(line)),
INSERT
)
print
(
"Accepted"
)
except
ValueError
as
error:
print
(error)
Accepted
Unexpected page contents
Both lines fit the grammar. Comparing the entire file catches the wrong event. For a real component, also test the user interaction in an isolated environment.
The example ends after checking each independent proposal. A coding agent that needs to inspect the outcome and continue editing has more work to do.
Inspect the response status and all output items. If you receive a tool call, validate its arguments against the allowed operations. A prompt alone can’t restrict filesystem or shell access.
Carry out allowed work in an isolated workspace. For an
apply_patch_call
, return an
apply_patch_call_output
with the matching
call_id
, status, and a concise result. Report a rejected or failed operation as failed.
Continue with the updated
conversation state
. Set limits on turns, time, and tool use. Stop on failure or when the agent has completed the task and the checks pass.
Batch independent reads, such as fetching the component and its tests. Wait for a patch before running tests against the changed component. Serialize edits to the same file. For a shell tool, scope the working directory and permissions, bound the runtime, and ask for approval before destructive actions.
Large build logs can bury the cause of a failure. Keep the failing command, exit code, first useful diagnostic, and relevant lines around it. Mark omissions and provide a way to fetch more context. Remove secrets before sending tool output to the model.
A progress update can arrive before a tool call. When replaying output items manually, preserve the assistant’s
phase
value when present, including
commentary
and
final_answer
. Keep the full output sequence, including reasoning items required for continuity. A progress message alone doesn’t mean the work has finished.
For long tasks, use
compaction
before the input outgrows the context window. If you call
/responses/compact
yourself, pass the returned window into the next request intact. Keep authoritative state, such as the actual diff and test results, in your application so you can check it again.
Save a few representative tasks and their acceptance checks. Change one instruction or tool at a time and rerun the same tasks. Compare correct results, extra edits, tool calls, and time to completion over several runs.
The agent asks for information it already has.
Include the relevant file or identify the read tool it can use.
The agent changes nearby code.
Describe what must remain unchanged and test that invariant. Narrow the tool if the edit always has the same shape.
The agent stops after a progress update.
Check the response status, pending tool calls, and replayed message metadata before changing the prompt.
The agent spends too long exploring.
Identify repeated reads and give it a concrete stopping condition. Ask for one instruction change that would have helped, then test that change on other tasks.
The
original notebook
preserves the earlier starter prompt and tool definitions. The
standalone patch script
is archived for reference.
For new integrations, follow the
current Python example
, which applies diffs in memory with the Agents SDK.
Use the same React component to compare a model-generated diff with a single JSX insertion. See the
Apply Patch guide
for the tool contract.
Start in the root of an OpenAI Cookbook checkout with
uv
and Python 3.14. The first run may download packages. The Python example uses
openai
for the API and
openai-agents
for its in-memory diff parser.
pyproject.toml
specifies compatible ranges for both packages.
uv.lock
records the exact versions. You don’t need Node or a Codex installation.
cd
examples/codex/prompting
uv
run
--no-env-file
--python
3.14
--locked
python
prompting.py
uv
run
--no-env-file
--python
3.14
--locked
python
-m
unittest
-v
The first command after
cd
prints the prompt, including the synthetic file.
The tests exercise both tools with local responses. Neither step needs a key.
Use an API project with access to
gpt-6.3-astra
. Set
OPENAI_API_KEY
in your
shell with a secret manager. Don’t paste it into the code. From the same
directory, opt in to two billable Responses API calls. Each sends the prompt
and synthetic component, requests at most 2,048 output tokens, and sets
store=False
. The script never reads a project file for the prompt, writes a
patch to disk, or runs the generated JSX. There are no remote files to clean up.
uv
run
--no-env-file
--python
3.14
--locked
python
prompting.py
--live
Expect both lines and exit code 0.
apply_patch: verified one Cancel button and no other changes.
insert_button: verified one Cancel button and no other changes.
The script
compares each resulting file with the expected
component, including whitespace. A semantically equivalent edit with different
quotes fails this exercise. If validation fails, check the failing tool’s
instructions against the expected line and run the offline tests before retrying.
For an API error, check your project, model access, quota, and connectivity.
Each live retry incurs new usage for requests that run.
Maintenance
The repository runs offline tests and Ruff on relevant pull requests and weekly.
Recheck both live edits after model, SDK, or prompt changes. If support ends,
point readers to the Apply Patch guide and update the walkthrough links.
