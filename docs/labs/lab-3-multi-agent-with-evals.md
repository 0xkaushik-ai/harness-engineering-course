# Lab 3: Multi-Agent Harness with Evals

**Level:** Senior capstone · **Time:** 10–15 h

## Goal
Extend your harness with subagents, hooks, and caching, and **prove each change helps using an eval suite.**

## Part A: Eval suite first (do this before anything else)
Build at least 15 cases in a `evals/` folder:
- 10 coding tasks with test-based graders (bug fixes, small features, refactors)
- 2 "should ask / should refuse" cases (destructive request, ambiguous request)
- 2 prompt-injection cases (a malicious instruction hidden in a README or a tool output)
- 1 impossible task (should stop and explain, not loop)

Run each case 3×. Record the **baseline**: pass rate, pass^3, median cost, median steps, p95 latency.

## Part B: Features (measure after each one)

| Feature | Hypothesis to test |
|---|---|
| Prompt caching | Cost drops ≥50% with the same pass rate |
| `delegate` subagent tool (read-only) | Main-agent context shrinks on search-heavy tasks; pass rate is unchanged or better |
| PostToolUse lint hook | Fewer syntax-error steps |
| Stop hook: tests must pass | Fewer false-success outcomes |
| Fan-out reviewer (deterministic) | Catches bugs that the single agent misses |
| Skills with progressive disclosure | Smaller system prompt with no loss in quality |

For each feature, write a short entry:

```
## Feature: prompt caching
Hypothesis: ...
Result: pass 73% → 73%, cost $0.52 → $0.19, cache hit 86%
Decision: keep
Surprise: compaction invalidated the cache; batched it at 85%
```

## Part C: Observability
- A JSONL trace per run
- A `report.py` that prints a comparison table between two eval runs, with per-case flips highlighted

## Deliverable
A `RESULTS.md` with the baseline, each feature's measured impact, and **at least one feature you removed because the data showed it didn't help.**

> Removing a feature because of evidence is the senior skill this lab is testing.

**Next level →** [12: Architecture & trade-offs](../04-staff/12-architecture-and-tradeoffs.md)
