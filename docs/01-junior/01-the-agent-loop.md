# Module 01: The Agent Loop

**Level:** Junior · **Time:** 1.5 h

## Learning goals
- Write the core agent loop from memory
- Understand `stop_reason` and why it drives the loop
- Know the three ways a loop ends: done, limit reached, or error

---

## 1. A chatbot is one call. An agent is a loop.

A chatbot makes one request and gets one reply:

```
user ──▶ model ──▶ answer
```

An agent loops until the task is done:

```
user ──▶ model ──▶ tool call? ──yes──▶ run tool ──▶ append result ──┐
            ▲                                                       │
            └───────────────────────────────────────────────────────┘
                         │ no
                         ▼
                      answer
```

The whole idea fits in about ten lines:

```python
messages = [{"role": "user", "content": task}]

while True:
    response = call_model(messages, tools)
    messages.append({"role": "assistant", "content": response.content})

    if response.stop_reason != "tool_use":
        break                                  # model says it's done

    results = [run_tool(block) for block in response.content
               if block.type == "tool_use"]
    messages.append({"role": "user", "content": results})
```

**Learn this pattern by heart.** Every harness, however complex, is built around this loop.

## 2. `stop_reason`: the signal the loop runs on

Each model response says *why* the model stopped generating:

| `stop_reason` | Meaning | What the harness does |
|---|---|---|
| `end_turn` | The model finished its answer | Exit the loop and show the answer |
| `tool_use` | The model wants to call one or more tools | Run them, append the results, and loop |
| `max_tokens` | The output hit the token cap mid-answer | Continue the answer or raise the cap (Module 06) |
| `stop_sequence` | A custom stop string was hit | Depends on your design |
| `refusal` | The model declined | Show it to the user; don't retry blindly |

> **Junior mistake:** deciding whether the model is "done" by parsing its text, for example looking for "I'm finished". Use `stop_reason`. It is structured and reliable.

## 3. Turns, steps, and iterations

Terms you will hear:

- **Turn:** one user message and everything the agent does in response.
- **Step / iteration:** one trip through the loop, meaning one model call plus its tool executions.
- **Trajectory:** the full sequence of steps for a task. You will debug these all the time.

A simple question can take 1 step. A real coding task can take 50 to 200 steps.

## 4. Stopping conditions (always have more than one)

The model is not the only thing that should be able to end the loop. A production loop has **guards**:

```python
MAX_STEPS = 50

for step in range(MAX_STEPS):
    response = call_model(messages, tools)
    ...
    if response.stop_reason != "tool_use":
        return final_text(response)
else:
    return "Stopped: step limit reached."      # guard 1: step cap
```

Common guards:
1. **Step limit.** Stops infinite tool loops.
2. **Token / cost budget.** Stops runaway spending.
3. **Wall-clock timeout.** Stops hung tasks.
4. **User interrupt.** Ctrl+C, a "stop" button.
5. **Repetition detection.** The same tool called with the same input three times in a row probably means the agent is stuck.

## 5. The loop's state is just the message list

This matters a lot: **the model is stateless.** On every call you send the *whole* conversation again. The `messages` list is the agent's entire short-term memory.

This leads to three things you'll work on later:
- Context grows with every step, so it eventually overflows (Module 04).
- You can **save and resume** an agent by serializing `messages` to disk.
- You can **edit the past**, for example removing an old huge tool output, and the model never knows.

---

## Exercises
1. Write the loop from Section 1 on paper without looking.
2. List 3 situations where an agent without a step limit could loop forever.
3. Why do tool *results* go into a `user` role message rather than an `assistant` one? (Hint: who produced them? Look ahead to Module 03.)

## Key takeaways
- Agent = model call in a loop, driven by `stop_reason`.
- Always add guards: steps, budget, time, interrupt.
- The message list *is* the state. Save it and you can resume, inspect, or rewrite the agent.

**Next →** [02: Tools](02-tools.md)
