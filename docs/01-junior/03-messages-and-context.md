# Module 03: Messages, Roles & the Context Window

**Level:** Junior · **Time:** 1.5 h

## Learning goals
- Know what goes in the system prompt, user messages, and assistant messages
- Understand tokens and the context window
- Assemble a well-structured system prompt for an agent

---

## 1. Anatomy of a request

```
┌──────────────── one API request ────────────────┐
│ system:   who you are, rules, environment info  │  ← set by the harness
│ tools:    [read_file, edit_file, bash, ...]     │  ← set by the harness
│ messages:                                       │
│   user:      "Fix the failing test"             │  ← human
│   assistant: [text, tool_use]                   │  ← model
│   user:      [tool_result]                      │  ← harness, on the model's behalf
│   assistant: [text, tool_use]                   │
│   user:      [tool_result]                      │
│   ...                                           │
└─────────────────────────────────────────────────┘
```

- **`system`**: stable instructions. This is the harness's main lever for shaping behavior.
- **`user`**: whatever comes *into* the model: human text *and* tool results.
- **`assistant`**: whatever comes *out of* the model: text, tool calls, and sometimes thinking.

Messages alternate between user and assistant. Tool results go in a user message because they come from outside the model.

## 2. Tokens and the context window

- Models read **tokens**, which are word pieces. A rough rule: 1 token ≈ 4 English characters ≈ ¾ of a word.
- The **context window** is the maximum number of tokens in one request: system + tools + all messages + the output.
- Everything costs tokens: your system prompt, *every tool's schema*, and every file the agent has read.

A typical coding session fills the window like this:

```
system prompt + tool schemas   ████                         ~5–20k
project instructions (CLAUDE.md) █                          ~1–5k
conversation & reasoning       ████████                     grows
tool results (files, logs)     ████████████████████         grows fast ← usually the biggest
```

> **Insight:** In agents, *tool outputs* use most of the context, not the conversation. A single `cat` of a big log file can use up a large share of your budget. Module 04 is about managing that.

## 3. What a good agent system prompt contains

Production harnesses assemble the system prompt **dynamically** on each run:

```python
def build_system_prompt(env) -> str:
    return "\n\n".join([
        IDENTITY,            # "You are a coding agent that..."
        BEHAVIOR_RULES,      # how to work: read before edit, run tests, be concise
        TOOL_GUIDANCE,       # which tool for which job
        SAFETY_RULES,        # what never to do
        f"<env>\ncwd: {env.cwd}\nos: {env.os}\ndate: {env.today}\ngit: {env.is_git}\n</env>",
        load_project_instructions(env.cwd),   # e.g. CLAUDE.md / AGENTS.md
    ])
```

| Section | Why it matters |
|---|---|
| **Identity & goal** | Sets the role and how much autonomy to take |
| **Working style** | "Read before editing", "verify with tests", "keep answers short" |
| **Environment** | The model can't know the cwd, OS, or date unless you tell it |
| **Project instructions** | Repo conventions, build commands, what to avoid |
| **Safety** | Destructive actions, secrets, what to confirm with the user |

## 4. Principles for agent prompts

1. **Explain why, not just what.** "Don't run `rm -rf` because the user's work can't be recovered" works better than "NEVER rm".
2. **Be specific about output.** "Final answer: 1–3 sentences, then a list of changed files."
3. **Avoid conflicting rules.** If two instructions disagree, the model picks one unpredictably.
4. **Put stable content first and changing content last.** This makes prompt caching work (Module 10).
5. **Use XML-style tags** (`<env>`, `<project_rules>`) to separate sections clearly.

---

## Exercises
1. Count it: if your system prompt is 3k tokens, 6 tool schemas are 2k, and the agent reads ten 400-line files (about 5k tokens each), how full is a 200k window?
2. Write a system prompt (under 300 words) for a "read-only code explainer" agent.
3. Why does the date belong in the environment block? Give a bug it would prevent.

## Key takeaways
- System = harness instructions. User = human input *and* tool results. Assistant = model output.
- Everything costs tokens, and tool outputs cost the most.
- Build the system prompt dynamically: identity, rules, environment, project instructions.

**Next →** [Lab 1: Build a minimal harness](../labs/lab-1-minimal-harness.md)
