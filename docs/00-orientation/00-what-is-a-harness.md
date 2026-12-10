# Module 00: What Is a Harness?

**Level:** Orientation · **Time:** 45 min

## Learning goals
- Explain what a harness is in one sentence and in one diagram
- Tell apart the *model*, the *harness*, and the *agent*
- Name the core responsibilities every harness has

---

## 1. Where the word comes from

A **harness** is equipment that connects a powerful animal to the work it does. A horse supplies the power; the harness steers that power, holds it back, and attaches it to the cart.

Software has used the word for decades:

| Term | Meaning |
|---|---|
| **Test harness** | Code that runs the system under test: it sets up inputs, calls the code, and checks outputs |
| **Wiring harness** | The bundle of cables that connects a car's components |
| **Agent harness** | Code that runs an LLM in a loop: it gives the model tools, runs those tools, manages context, and enforces safety |

All three do the same job. **They connect a capable core to the real world in a controlled way.**

## 2. Model vs. harness vs. agent

```
┌──────────────────────────── AGENT ────────────────────────────┐
│                                                               │
│   ┌─────────┐   requests   ┌───────────────────────────────┐  │
│   │         │ ───────────▶ │           HARNESS             │  │
│   │  MODEL  │              │  • agent loop                 │  │
│   │  (LLM)  │ ◀─────────── │  • tool execution             │  │
│   │         │   results    │  • context management         │  │
│   └─────────┘              │  • permissions / sandbox      │  │
│   "the brain"              │  • UI, logging, persistence   │  │
│                            └──────────────┬────────────────┘  │
│                                           │                   │
└───────────────────────────────────────────┼───────────────────┘
                                            ▼
                          files · shell · web · APIs · humans
```

- **Model:** a function from text to text, nothing more. It has no memory between calls, can't touch the outside world, and has no notion of time passing.
- **Harness:** everything around the model that turns that function into a *system*.
- **Agent:** the model and the harness together, as one thing that does work.

> **Key insight:** On real tasks, two products built on *the same model* can perform very differently. The harness causes that difference. That is why harness engineering is its own discipline.

## 3. What a harness is responsible for

Every production harness handles these seven concerns. The rest of the course covers them one by one.

| # | Responsibility | Question it answers | Module |
|---|---|---|---|
| 1 | **The loop** | When do we call the model again, and when do we stop? | 01 |
| 2 | **Tools** | What can the model *do*, and how do we run it? | 02 |
| 3 | **Context** | What does the model *see* on each call? | 03, 04 |
| 4 | **Safety** | What is the model *allowed* to do? | 05 |
| 5 | **Reliability** | What happens when things fail? | 06 |
| 6 | **Interface** | How do humans watch, steer, and approve? | 07 |
| 7 | **Scale & quality** | How do we split work, measure quality, and control cost? | 08–13 |

## 4. A tour of a real harness: Claude Code

If you use Claude Code, you're already using a harness. Map what you see to the table above:

| You see... | Harness responsibility |
|---|---|
| Claude reads a file, then edits it, then runs tests | The **loop** and **tools** (Read, Edit, Bash) |
| "Allow this command?" prompts | **Safety**: the permission system |
| Long sessions get summarized automatically | **Context**: compaction |
| `CLAUDE.md` is loaded on every run | **Context**: project instructions injected into the system prompt |
| Subagents run searches in parallel | **Scale**: orchestration |
| Hooks, MCP servers, skills | **Extensibility** |

## 5. The mental model to keep

> **The model proposes; the harness disposes.**

The model only *asks* for actions, by emitting structured tool calls. The harness decides whether to run each one, how to run it, and what to report back. Every safety, reliability, and quality guarantee lives in the harness, because the harness is the only part you control with ordinary code.

---

## Exercises
1. In your own words, write a 2-sentence definition of "agent harness" that a non-engineer would understand.
2. Pick any AI tool you use (ChatGPT, Copilot, Claude Code, Cursor). List 5 things it does that the *model* cannot do alone.
3. Draw the diagram from Section 2 from memory.

## Key takeaways
- Harness = loop + tools + context + safety + reliability + interface.
- The model is stateless and can't act. The harness supplies memory and the ability to act.
- Harness quality is a major factor in agent quality.

**Next →** [01: The agent loop](../01-junior/01-the-agent-loop.md)
