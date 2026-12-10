# Module 08: Subagents & Orchestration

**Level:** Senior · **Time:** 2.5 h

## Learning goals
- Know when multiple agents beat one, and when they don't
- Implement a subagent as a tool
- Choose an orchestration pattern and reason about its failure modes

---

## 1. Why use more than one agent?

There are three real reasons. Watch out for the fake ones.

| Real reason | Explanation |
|---|---|
| **Context isolation** | A subagent reads 50 files and returns a 200-word answer. The parent's context stays clean. |
| **Parallelism** | Independent work runs at the same time, which cuts wall-clock time. |
| **Specialization** | Different prompts, tools, or models per role (a cheap, fast model for search; a strong model for design). |

| Fake reason | Why it's fake |
|---|---|
| "It's more like a human team" | Analogies aren't requirements |
| "Agents can debate and catch mistakes" | Sometimes. Measure it (Module 09). |
| "It's more advanced" | Each handoff loses information and costs tokens |

> **Senior judgment:** start with one agent. Add a subagent only when you can name the specific benefit you need: isolation, parallelism, or specialization.

## 2. A subagent is a tool

The simplest and most robust pattern:

```python
TASK_TOOL = {
  "name": "delegate",
  "description": "Spawn a subagent with fresh context for a self-contained task "
                 "(e.g. broad codebase search). Returns only its final report. "
                 "Write a complete brief: it cannot see this conversation.",
  "input_schema": {"type": "object", "properties": {
      "brief": {"type": "string"},
      "tools": {"type": "array", "items": {"type": "string"}}},
    "required": ["brief"]},
}

def delegate(brief: str, tools: list[str] | None = None) -> str:
    sub_tools = restrict(tools or READ_ONLY_TOOLS)          # least privilege
    return run_agent(brief, tools=sub_tools, max_steps=25)  # same loop, new context
```

Key design points:
- **The brief is everything.** The subagent knows only what is in the brief. Weak briefs produce weak results.
- **Give it the fewest tools it needs.** Research subagents should usually be read-only.
- **Return a summary, not a transcript.** Isolation is the reason you spawned it.
- **Prevent recursion explosions:** cap the nesting depth (usually 1–2 levels).

## 3. Orchestration patterns

```
1. ORCHESTRATOR–WORKERS             2. PIPELINE
   ┌──────────┐                        A ──▶ B ──▶ C
   │   lead   │                        (plan → implement → review)
   └─┬──┬──┬──┘
     ▼  ▼  ▼                        3. FAN-OUT / FAN-IN (map-reduce)
     w  w  w  (parallel)               split ──▶ w w w w ──▶ merge

4. GENERATOR–CRITIC (loop)          5. ROUTER
   gen ──▶ critic ──▶ gen ...          classify ──▶ specialist agent
```

| Pattern | Good for | Watch out for |
|---|---|---|
| Orchestrator–workers | Research, broad search | Workers duplicating effort; vague briefs |
| Pipeline | Well-understood multi-stage tasks | Errors in early stages carry forward |
| Fan-out/fan-in | Reviewing 100 files, many independent subtasks | Merge quality; cost bursts |
| Generator–critic | Code review, verification | The critic agreeing with the generator; endless loops |
| Router | Support bots, mixed workloads | Misrouting |

## 4. Deterministic vs. model-driven orchestration

- **Model-driven:** the lead agent decides at runtime which subagents to spawn. This is flexible but unpredictable.
- **Deterministic (workflow):** code defines the graph, and agents fill in the nodes. This is predictable, testable, and cheaper.

```python
# deterministic: code controls the flow
findings = parallel([run_agent(f"Review {f} for bugs") for f in files])
verified = [f for f in findings if run_agent(f"Verify adversarially: {f}").is_real]
```

> **Rule:** if you can draw the flowchart in advance, write it as code. Let the model orchestrate only when the shape of the work is truly unknown.

## 5. Hard problems
- **Shared state:** two parallel agents editing the same file. Fixes: isolated workspaces (for example git worktrees), or giving each agent ownership of specific files.
- **Verification:** an agent told "check if X is a bug" tends to confirm it. Ask adversarial questions instead ("try to prove this is *not* a bug").
- **Cost:** N agents cost roughly N times as much. Fan-out can cost 10–15× a single agent.

---

## Exercises
1. Add a `delegate` tool to your harness. Compare token usage on "find every place config is loaded" with and without it.
2. Build a fan-out review of 5 files with a deterministic merge.
3. Build a generator–critic loop. How do you stop the critic from always approving?

## Key takeaways
- Use multiple agents only for isolation, parallelism, or specialization.
- A subagent is just a tool that runs the same loop with fresh context and a good brief.
- Prefer deterministic orchestration whenever the flow is known.

**Next →** [09: Evals & observability](09-evals-and-observability.md)
