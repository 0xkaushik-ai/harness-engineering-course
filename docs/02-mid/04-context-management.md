# Module 04: Context Management & Compaction

**Level:** Mid · **Time:** 2 h

## Learning goals
- Explain why long-running agents degrade, and how the harness prevents it
- Implement the context strategies: truncation, clearing, compaction, and offloading
- Choose a strategy based on the task

---

## 1. The problem

Every step adds tokens. Eventually one of two things happens:
1. **Hard failure:** the request exceeds the context window, and the API returns an error.
2. **Soft failure, which is worse:** long before the limit, quality drops. The model loses track of early instructions, repeats work, and gets confused by stale tool output. This is often called *context rot*.

> **Senior framing:** context is not storage. It is the model's *working attention*. Treat it as your scarcest resource.

## 2. The strategy toolbox

Ordered from cheapest to most powerful:

### a) Limit at the source
Don't let big outputs in to begin with.
- Truncate tool results (Lab 1).
- Paginate: `read_file(path, offset, limit)`.
- Prefer targeted tools: `grep` returns 10 lines where `cat` returns 10,000.

### b) Tool-result clearing
Old tool outputs are rarely needed verbatim. Replace them with a stub:

```python
def clear_old_tool_results(messages, keep_last=5):
    tool_msgs = [m for m in messages if is_tool_result_msg(m)]
    for m in tool_msgs[:-keep_last]:
        for block in m["content"]:
            if block["type"] == "tool_result" and len(str(block["content"])) > 500:
                block["content"] = "[old tool output cleared to save context]"
```

The model still sees *that* it read the file, so its reasoning still makes sense, and it can re-read the file if needed.

### c) Compaction (summarization)
When usage passes a threshold, for example 80% of the window, ask the model to summarize the conversation, then **replace the history with the summary**:

```python
def compact(messages):
    summary = call_model([*messages, {"role": "user", "content": COMPACT_PROMPT}])
    return [{"role": "user", "content": f"<summary_of_previous_work>\n{summary}\n</summary_of_previous_work>\n"
                                         "Continue the task from where you left off."}]
```

A good `COMPACT_PROMPT` asks the model to keep:
- the original goal and the user's explicit requirements
- decisions made, and *why*
- files changed and the current state
- open TODOs and the next step
- errors seen and what fixed them

> **Pitfall:** compaction loses information. Exact user wording, error messages, and constraints are the first things to disappear. Tell the summarizer to quote the user's requirements verbatim.

### d) Offloading to external memory
Write state to files instead of keeping it in context:
- A `TODO.md` / `progress.md` the agent updates as it works.
- A scratchpad directory for intermediate results.
- Long-term memory files that persist across sessions (Module 11).

After compaction, the agent re-reads the file, and the details are back.

### e) Delegation (isolation)
Send a large exploration to a **subagent** that has its own fresh context. Only the conclusion comes back (Module 08).

## 3. Measuring usage

You can't manage what you don't measure. Each API response includes token usage:

```python
used = resp.usage.input_tokens + resp.usage.output_tokens
if used > 0.8 * CONTEXT_WINDOW:
    messages = compact(messages)
```

Log usage per step. When you plot it, you'll see exactly which tool calls are the expensive ones.

## 4. Choosing a strategy

| Situation | Best strategy |
|---|---|
| Huge logs or files | Limit at source: truncate, grep, paginate |
| Long coding session, many files read | Tool-result clearing, then compaction |
| Multi-hour or multi-day tasks | Offloading (progress files) + compaction |
| Broad search ("where is X used?") | Delegate to a subagent |
| Short Q&A | Nothing; don't over-engineer |

---

## Exercises
1. Add token logging to your Lab 1 harness. Which tool uses the most tokens?
2. Implement `clear_old_tool_results` and test it on a 40-step task.
3. Write a `COMPACT_PROMPT`. Then compact a real session and check: could *you* continue the task from the summary alone?

## Key takeaways
- Quality degrades well before the context limit.
- Order of defense: limit at source → clear → compact → offload → delegate.
- Compaction loses information, so preserve requirements verbatim and use progress files.

**Next →** [05: Permissions & safety](05-permissions-and-safety.md)
