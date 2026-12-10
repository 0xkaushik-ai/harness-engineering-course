# Module 12: Architecture & Trade-offs

**Level:** Staff / Principal · **Time:** 3 h

## Learning goals
- Reason about harness architecture at the system level
- Make and defend the big trade-offs: autonomy, generality, build vs. buy
- Design harnesses that improve as models improve

---

## 1. Reference architecture

```
┌──────────────────────────── FRONT-ENDS ────────────────────────────┐
│   CLI      IDE plugin      Web app      CI / headless      API     │
└───────────────┬────────────────────────────────────────────────────┘
                │ events (stream)          ▲ commands (prompt, approve, interrupt)
┌───────────────▼──────────────────────────┴─────────────────────────┐
│                           ENGINE                                   │
│  loop · step guards · retry · message validation                   │
│  ┌──────────────┐ ┌───────────────┐ ┌──────────────┐ ┌──────────┐  │
│  │ Context mgr  │ │ Permission    │ │ Hook runner  │ │ Orchestr.│  │
│  │ budget/compact│ │ engine/modes  │ │ lifecycle    │ │ subagents│  │
│  └──────────────┘ └───────────────┘ └──────────────┘ └──────────┘  │
└───────┬──────────────────┬────────────────────┬────────────────────┘
        │                  │                    │
┌───────▼──────┐  ┌────────▼────────┐  ┌────────▼─────────┐
│ Model gateway│  │ Tool runtime     │  │ State store       │
│ routing,     │  │ built-ins + MCP  │  │ sessions, memory, │
│ caching,     │  │ inside SANDBOX   │  │ checkpoints,      │
│ budgets      │  │                  │  │ traces            │
└──────────────┘  └──────────────────┘  └───────────────────┘
```

Invariants to protect:
1. **The engine does no I/O to users.** It emits events, so any front-end works.
2. **Every action goes through the permission engine and the hooks.** There are no back doors.
3. **The state store holds the source of truth.** Any session can be resumed, replayed, and audited.
4. **The model sits behind a gateway**, so you can swap or route models without touching the engine.

## 2. The big trade-offs

### Autonomy vs. control
```
Copilot (suggests) ── Assistant (asks often) ── Agent (asks on risk) ── Autonomous (runs unattended)
```
More autonomy means more throughput and more risk. The right point depends on **reversibility** (can the action be undone?) and **blast radius** (what's the worst case?). Many products expose *modes* so the user chooses.

### General vs. specialized
- **General harness** (bash + files): flexible and handles new tasks, but harder to make safe and to evaluate.
- **Specialized harness** (narrow tools, fixed workflow): predictable, safe, easy to eval, but brittle on new tasks.
- In practice: a general core with specialized *workflows* or *skills* on top.

### Thin vs. thick harness
- **Thick:** lots of scaffolding, such as forced planning steps, rigid state machines, and heavy output parsing. This compensates for weaker models.
- **Thin:** give the model good tools and context, then get out of the way.

> **The bitter lesson for harnesses:** scaffolding that compensates for model weaknesses becomes *overhead* when models improve. Senior architects regularly **remove** harness complexity and re-run evals to check. Build so that removing things is easy.

### Build vs. buy
| Build your own when | Use an SDK / existing harness when |
|---|---|
| The harness *is* your product's differentiation | You need an agent *in* your product, quickly |
| You have unusual security or runtime constraints | Standard coding/ops/research tasks |
| You have eval infrastructure to prove it's better | You lack the team to maintain an engine |

Options in between: agent SDKs (for example the Claude Agent SDK) give you a production loop, tools, and context management, and you add your own tools, hooks, and UI.

## 3. Design for change
- **Model-agnostic interfaces:** tool calling, streaming, and caching differ by provider. Abstract them at the gateway, but don't reduce everything to the lowest common denominator.
- **Versioned prompts and tools:** treat them as code, with reviews, changelogs, and evals in CI.
- **Feature flags** for harness behaviors, so you can A/B test them in production.
- **Replayable traces:** re-run old trajectories against a new harness version.

## 4. Writing a harness design doc

A staff engineer's harness design doc should answer:
1. What tasks and users? What does success look like (the eval definition)?
2. Autonomy level and permission model, with reasons.
3. Tool inventory, with the risk class of each tool.
4. Context strategy for the longest expected task.
5. Sandbox and network model; threat model including prompt injection.
6. Cost model: expected tokens per task, caching plan, budget limits.
7. Observability: traces, metrics, alerts.
8. Rollout: eval gates, canary, rollback.
9. **What we'll remove when models get better.**

---

## Exercises
1. Draw your Lab 3 harness as an architecture diagram. Which invariants does it break?
2. Write a 2-page design doc for a "PR review agent" for your company, using the 9 questions.
3. Pick one piece of scaffolding in your harness, remove it, and run the evals. Was it still needed?

## Key takeaways
- Separate engine, front-ends, tools, model gateway, and state. Protect the invariants.
- Decide autonomy from reversibility and blast radius.
- Build harnesses that are easy to simplify as models improve.

**Next →** [13: Production ops & security](13-production-ops-and-security.md)
