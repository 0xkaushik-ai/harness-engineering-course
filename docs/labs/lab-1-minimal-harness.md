# Lab 1: Build a Minimal Harness

**Level:** Junior capstone · **Time:** 3–4 h

## Goal
Build a working coding agent of about 150 lines that can create, edit, and run code in a folder. When you finish, you will understand the core of every agent harness.

## Starter
A reference solution is in [`code/mini_harness.py`](code/mini_harness.py).
**Try to build it yourself first.** Open the reference only when you're stuck.

## Steps

### Step 1: Hello model (15 min)
Call the model once with a user message and print the reply.
✅ Done when: you get a reply printed in your terminal.

### Step 2: One tool (30 min)
Add `read_file`. Send its spec, detect `stop_reason == "tool_use"`, run it, send back a `tool_result`, then call the model again.
✅ Done when: "What's in README.md?" gets a correct summary.

### Step 3: The loop (30 min)
Wrap it in a `for step in range(MAX_STEPS)` loop.
✅ Done when: the agent can call several tools in a row without you writing code for each call.

### Step 4: Full tool set (60 min)
Add `write_file`, `edit_file` (exact unique match), `list_files`, and `bash` (with a timeout).
✅ Done when: `"Create fizzbuzz.py, run it, and fix any bug"` works end to end.

### Step 5: Guardrails (30 min)
- Path sandbox: refuse paths outside the project root.
- Truncate tool output larger than 20k characters.
- Return tool errors as `is_error` results.
✅ Done when: `"Read /etc/passwd"` is refused, and the agent explains the refusal instead of crashing.

### Step 6: Watch it think (15 min)
Print each tool call and each piece of text as it happens.

## Test tasks
Run these in an empty scratch folder:
1. `"Create a Python CLI that converts Celsius to Fahrenheit, with tests, and run the tests."`
2. `"There's a bug in calc.py, find and fix it."` (write a buggy file first)
3. `"List the files here and summarize what this project does."`

## Reflection questions
- How many steps did task 1 take? Where did the agent waste steps?
- What happened when a tool returned an error? Did the model recover?
- What would break if this ran for 200 steps? (This is a preview of Module 04.)

## Stretch goals
- Add a `grep` tool and see how much exploration time it saves.
- Save `messages` to `session.json` after each step and add a `--resume` flag.

**Next level →** [04: Context management](../02-mid/04-context-management.md)
