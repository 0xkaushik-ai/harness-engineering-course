# Module 07: Streaming, UX & Human-in-the-Loop

**Level:** Mid · **Time:** 1.5 h

## Learning goals
- Stream model output and tool progress to the user
- Design approval flows that don't wear users down
- Build interfaces that let humans steer an agent in progress

---

## 1. Why streaming matters

An agent step can take 10–60 seconds. If nothing appears on screen during that time, the user assumes it's broken. Streaming:
- shows text token by token, so first output appears in under a second
- shows *which tool is running*, with live output for long commands
- lets the user interrupt early when the agent is clearly going the wrong way

```python
with client.messages.stream(model=MODEL, max_tokens=4096, system=SYSTEM,
                            tools=TOOL_SPECS, messages=messages) as stream:
    for event in stream:
        if event.type == "content_block_delta" and event.delta.type == "text_delta":
            print(event.delta.text, end="", flush=True)
    resp = stream.get_final_message()   # full message, for the loop logic
```

> Tool-call inputs stream as partial JSON. Don't parse or run them until the block is complete.

## 2. Event-driven architecture

Production harnesses separate the **engine** from the **UI** with an event stream:

```
Engine ──emits──▶ events ──▶ CLI renderer
                          ├─▶ Web UI (SSE / WebSocket)
                          ├─▶ Log file
                          └─▶ Telemetry
```

Event types: `text_delta`, `tool_start`, `tool_output`, `tool_end`, `permission_request`, `step_end`, `error`, `done`.

This lets the same engine run as a CLI, an IDE plugin, a web app, or a headless CI job. **Design for this from day one.**

## 3. Approval UX: avoiding fatigue

If you ask for approval too often, users click "yes" without reading, and the approvals stop meaning anything. Ask too rarely and you risk damage.

| Technique | Effect |
|---|---|
| "Allow always for this command/pattern" | Fewer repeat prompts |
| Permission modes (plan / default / auto) | Users pick their risk level up front |
| Show *what will change* (a diff, the exact command) | Informed decisions |
| Batch approvals ("approve this 5-step plan") | One decision instead of five |
| Auto-allow safe operations (reads, tests) | Only risky actions interrupt the user |

## 4. Human-in-the-loop patterns

- **Plan mode:** the agent explores read-only, proposes a plan, the human approves, and then it executes. Good for large changes.
- **Clarifying questions:** a structured `ask_user` tool with multiple-choice options, instead of the agent guessing.
- **Steering mid-run:** the user types while the agent works, and the harness injects the message at the next step boundary.
- **Checkpoints / rewind:** "go back to before step 12".

## 5. Output design

- Keep the final answer short and scannable: what changed, where, and what's left.
- Make file references clickable (`path/to/file.py:42`).
- Report failures honestly. Don't let the UI hide errors.

---

## Exercises
1. Convert your harness to streaming.
2. Refactor: make the engine emit events, and write a separate CLI renderer that consumes them.
3. Add an `ask_user` tool and a "plan mode" flag that only allows read-only tools.

## Key takeaways
- Stream everything. Silence looks like a crash.
- Separate engine from UI with events, so one engine supports many front-ends.
- Good approval UX means fewer, better-informed decisions.

**Next →** [Lab 2: Harden your harness](../labs/lab-2-harden-your-harness.md)
