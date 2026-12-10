# Module 11: Extensibility: Hooks, MCP, Skills & Memory

**Level:** Senior · **Time:** 2.5 h

## Learning goals
- Design extension points so users can customize a harness without forking it
- Understand MCP (Model Context Protocol) as a tool interface standard
- Implement hooks, skills (on-demand instructions), and persistent memory

---

## 1. Why extensibility

No harness author can anticipate every team's tools, rules, and workflows. Mature harnesses provide **extension points** at each layer:

| Layer | Extension point | Example in Claude Code |
|---|---|---|
| Instructions | Project instruction files | `CLAUDE.md`, `AGENTS.md` |
| Tools | External tool servers | MCP servers |
| Knowledge | On-demand instruction packs | Skills |
| Behavior | Lifecycle callbacks | Hooks |
| Agents | Custom agent definitions | Subagent definitions |
| Memory | Persistent cross-session notes | Memory files |
| Commands | User shortcuts | Slash commands |

## 2. Hooks: deterministic control over a probabilistic agent

A hook runs **your code** at lifecycle events:

```
SessionStart → UserPromptSubmit → PreToolUse → [tool runs] → PostToolUse → Stop
```

```python
HOOKS = {"PreToolUse": [], "PostToolUse": [], "Stop": []}

def run_tool_with_hooks(block):
    for hook in HOOKS["PreToolUse"]:
        verdict = hook(block)               # may return {"deny": "reason"}
        if verdict and verdict.get("deny"):
            return error_result(block, verdict["deny"])
    result = run_tool(block)
    for hook in HOOKS["PostToolUse"]:
        hook(block, result)                 # e.g. auto-format edited file
    return result
```

Typical uses:
- **PostToolUse on edit:** run the formatter or linter and report errors back to the model.
- **PreToolUse:** block writes to `migrations/` and enforce team policy.
- **Stop:** refuse to finish until the tests pass, which forces a verification step.
- **SessionStart:** inject the current branch, open tickets, and environment info.

> **Key idea:** prompts ask the model to behave; hooks *guarantee* behavior. When something *must* always happen, use a hook.

## 3. MCP: Model Context Protocol

MCP is an open standard that lets any harness talk to any tool server:

```
Harness (MCP client)  ◀──JSON-RPC (stdio / HTTP)──▶  MCP server (GitHub, DB, Slack, ...)
     discovers: tools, resources, prompts
```

Benefits: write a tool once and use it in every compatible harness. Concerns a senior engineer must weigh:
- **Context cost:** 20 servers × 10 tools each means a large schema overhead in every request. Use lazy or deferred tool loading, where only tool names are sent up front and full schemas are fetched on demand.
- **Trust:** a third-party server's tool *descriptions and outputs* go straight into your model's context, which makes them a prompt-injection vector.
- **Auth:** OAuth flows, token storage, and per-user credentials.

## 4. Skills: on-demand expertise

A **skill** is a folder of instructions (and optionally scripts) that the agent loads *only when relevant*:

```
skills/
└── release-notes/
    ├── SKILL.md        # name + one-line description (always visible) + full instructions (loaded on use)
    └── template.md
```

This is **progressive disclosure**: the system prompt carries one line per skill, and the full content enters context only when the model calls `use_skill("release-notes")`. You get hundreds of capabilities at the context cost of a list.

## 5. Memory: persistence across sessions

The model forgets everything between sessions. Memory systems store **durable facts**:
- user preferences ("prefers pnpm, terse answers")
- project facts that aren't in the code ("deploy freeze until Jan 5")
- feedback ("don't mock the DB in integration tests; it burned us before")

Design questions:
- **What to store:** facts that are non-obvious and likely to stay true. Not code structure, which can be read from the repo.
- **How to retrieve:** always-loaded index + on-demand detail files, or search.
- **Staleness:** memories go out of date. Store dates, verify against reality before acting, and delete wrong ones.
- **Privacy:** memory is user data, so give users the ability to view and delete it.

## 6. Plugin architecture

When you design a harness, treat extensions as first-class:
- A stable, versioned extension API
- Isolation: a buggy hook shouldn't crash the engine (timeouts, error boundaries)
- Clear precedence: org policy > project settings > user settings
- Discoverability: `/help`, listing installed extensions

---

## Exercises
1. Add a hook system. Write a PostToolUse hook that runs a linter after edits, and a Stop hook that requires passing tests.
2. Connect your harness to one MCP server, or write a tiny one, and use its tool.
3. Implement skills with progressive disclosure. Measure the context saved compared with always loading them.

## Key takeaways
- Extensibility lets users adapt a harness without forking it.
- Hooks provide guarantees; prompts only express preferences.
- MCP standardizes tools, but watch context cost and trust.
- Skills and memory use progressive disclosure to add capability without bloating context.

**Next →** [Lab 3: Multi-agent harness with evals](../labs/lab-3-multi-agent-with-evals.md)
