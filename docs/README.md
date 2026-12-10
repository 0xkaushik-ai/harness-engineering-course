# Harness Engineering: From Junior to Senior

A self-paced course on **agent harnesses**: the software that wraps a large language model (LLM) and turns it into an agent that can act. Claude Code, Cursor, Devin, and the OpenAI and Claude Agent SDKs are all harnesses.

> **One-line definition:** The model decides what to do. The harness makes it happen, safely and repeatably, and makes the result observable.

---

## Who this is for

| You are... | Start at | You will leave able to... |
|---|---|---|
| A junior engineer who has called an LLM API | Module 0 | Build a working agent loop with tools from scratch |
| A mid-level engineer who has shipped one LLM feature | Module 4 | Make an agent reliable: context limits, permissions, retries, streaming |
| A senior engineer | Module 8 | Design multi-agent systems, evals, cost control, and extension points |
| Aiming for staff or principal | Module 12 | Own harness architecture, run it in production, and set direction |

---

## Roadmap

```
LEVEL 0  ORIENTATION
  └─ 00  What is a harness?

LEVEL 1  JUNIOR: "Make it work"
  ├─ 01  The agent loop
  ├─ 02  Tools: giving the model hands
  ├─ 03  Messages, roles & the context window
  └─ LAB 1  Build a minimal harness (~150 lines)

LEVEL 2  MID: "Make it reliable"
  ├─ 04  Context management & compaction
  ├─ 05  Permissions, sandboxing & safety
  ├─ 06  Errors, retries & recovery
  ├─ 07  Streaming, UX & human-in-the-loop
  └─ LAB 2  Harden your harness

LEVEL 3  SENIOR: "Make it scale"
  ├─ 08  Subagents & orchestration
  ├─ 09  Evals & observability
  ├─ 10  Cost, latency & prompt caching
  ├─ 11  Extensibility: hooks, MCP, skills, memory
  └─ LAB 3  Multi-agent harness with evals

LEVEL 4  STAFF / PRINCIPAL: "Make it right for the org"
  ├─ 12  Architecture & trade-offs
  ├─ 13  Production operations & security
  └─ CAPSTONE  Design review of your own harness

APPENDIX
  ├─ Glossary
  ├─ Self-assessment & interview questions
  └─ Reading list
```

## Files

| # | Module | File |
|---|---|---|
| 00 | What is a harness? | [00-orientation/00-what-is-a-harness.md](00-orientation/00-what-is-a-harness.md) |
| 01 | The agent loop | [01-junior/01-the-agent-loop.md](01-junior/01-the-agent-loop.md) |
| 02 | Tools | [01-junior/02-tools.md](01-junior/02-tools.md) |
| 03 | Messages & context window | [01-junior/03-messages-and-context.md](01-junior/03-messages-and-context.md) |
| L1 | Lab: minimal harness | [labs/lab-1-minimal-harness.md](labs/lab-1-minimal-harness.md) |
| 04 | Context management | [02-mid/04-context-management.md](02-mid/04-context-management.md) |
| 05 | Permissions & safety | [02-mid/05-permissions-and-safety.md](02-mid/05-permissions-and-safety.md) |
| 06 | Errors & recovery | [02-mid/06-errors-and-recovery.md](02-mid/06-errors-and-recovery.md) |
| 07 | Streaming & UX | [02-mid/07-streaming-and-ux.md](02-mid/07-streaming-and-ux.md) |
| L2 | Lab: harden it | [labs/lab-2-harden-your-harness.md](labs/lab-2-harden-your-harness.md) |
| 08 | Subagents & orchestration | [03-senior/08-subagents-and-orchestration.md](03-senior/08-subagents-and-orchestration.md) |
| 09 | Evals & observability | [03-senior/09-evals-and-observability.md](03-senior/09-evals-and-observability.md) |
| 10 | Cost, latency & caching | [03-senior/10-cost-latency-caching.md](03-senior/10-cost-latency-caching.md) |
| 11 | Extensibility | [03-senior/11-extensibility.md](03-senior/11-extensibility.md) |
| L3 | Lab: multi-agent + evals | [labs/lab-3-multi-agent-with-evals.md](labs/lab-3-multi-agent-with-evals.md) |
| 12 | Architecture & trade-offs | [04-staff/12-architecture-and-tradeoffs.md](04-staff/12-architecture-and-tradeoffs.md) |
| 13 | Production ops & security | [04-staff/13-production-ops-and-security.md](04-staff/13-production-ops-and-security.md) |
| CAP | Capstone | [04-staff/capstone.md](04-staff/capstone.md) |
| A | Glossary | [appendix/glossary.md](appendix/glossary.md) |
| B | Self-assessment | [appendix/self-assessment.md](appendix/self-assessment.md) |
| C | Reading list | [appendix/reading-list.md](appendix/reading-list.md) |

Runnable starter code is in [`labs/code/`](labs/code/mini_harness.py). Tests live in [`../tests/`](../tests/test_mini_harness.py) (`pytest`, no API key needed).

## How to study

1. **Read, then build.** Each module ends with exercises, and every level ends with a lab. Do the labs; reading alone won't teach you this.
2. **Keep one codebase.** Lab 1's harness grows through Labs 2 and 3. By the capstone you will have built your own small Claude Code.
3. **Use a real harness while you learn.** Run Claude Code (or a similar tool) alongside the course. For each module, ask: *how does the tool I'm using solve this?*
4. **Check yourself.** At the end of each level, answer the questions in [appendix/self-assessment.md](appendix/self-assessment.md) out loud, without notes.

**Suggested pace:** about 1 week per level if you study part-time. That makes 4 to 6 weeks in total.

## Prerequisites

- Python 3.11+ (the examples use Python; the ideas carry over to any language)
- An Anthropic API key (`export ANTHROPIC_API_KEY=...`); any tool-calling LLM API will also work
- Basic HTTP/JSON knowledge and comfort with the command line
