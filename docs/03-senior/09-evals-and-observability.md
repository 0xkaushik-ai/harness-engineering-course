# Module 09: Evals & Observability

**Level:** Senior · **Time:** 3 h

## Learning goals
- Build an eval suite that tells you whether a harness change helped
- Choose graders: code, model, or human
- Instrument a harness so any failure can be debugged from its trace

---

## 1. Why evals are the senior skill

Junior engineers change the prompt and try a few examples. Senior engineers change the prompt and **run 200 tasks, comparing pass rate, cost, and latency against the baseline.**

Agents are non-deterministic, and harness changes have non-obvious effects. A tweak that fixes one task can break five others. **Without evals, you're guessing.**

## 2. Anatomy of an eval

```
Task          → input prompt + starting environment (repo snapshot, files)
Run           → harness executes (possibly N times; agents are stochastic)
Grade         → did it succeed? (+ cost, steps, latency)
Aggregate     → pass rate, pass@k, mean cost, regressions vs. baseline
```

```python
@dataclass
class EvalCase:
    id: str
    prompt: str
    setup: Callable[[Path], None]       # create the starting repo state
    grade: Callable[[Path, Trace], bool] # check the outcome

def run_suite(cases, harness, trials=3):
    rows = []
    for case in cases:
        for t in range(trials):
            workdir = fresh_sandbox(); case.setup(workdir)
            trace = harness.run(case.prompt, cwd=workdir)
            rows.append({"case": case.id, "trial": t, "pass": case.grade(workdir, trace),
                         "tokens": trace.tokens, "steps": trace.steps, "secs": trace.secs})
    return summarize(rows)
```

## 3. Graders

| Grader | Example | Strengths | Weaknesses |
|---|---|---|---|
| **Code (deterministic)** | Do the tests pass? Does the file contain X? | Cheap, objective, reliable | Only works for checkable outcomes |
| **Model-as-judge** | "Does this explanation correctly identify the root cause?" with a rubric | Handles open-ended output | Biased and noisy, so calibrate it against humans |
| **Human** | Expert review | The gold standard | Slow and expensive |

**Prefer outcome checks over process checks.** Grade "the tests pass", not "it called `pytest`". There are many valid paths to the same result.

## 4. Building the dataset
- **Start from real failures.** Every bug report becomes an eval case.
- **Cover the distribution:** easy, medium, and hard tasks, plus adversarial ones (prompt injection, impossible tasks).
- **Include "should refuse / should ask" cases**, not just "should succeed".
- **20 good cases beat 500 sloppy ones** when you're starting out.
- **Watch for contamination:** public benchmarks may be in the model's training data.

## 5. Statistics, briefly
- Run several trials per case, because one trial is anecdote.
- With 50 cases, a 4-point pass-rate change is usually **noise**. Look at per-case flips.
- Track **pass^k** (passes all k trials) for reliability, as well as pass@k (passes at least one).
- Always report cost and latency next to quality.

## 6. Observability: traces

Every run should produce a **trace** you can replay:

```
trace_id: 7f3a…
├─ step 1  model  in=12,403 out=210  1.8s   → tool_use grep("load_config")
│  └─ tool grep  0.1s  ok  14 lines
├─ step 2  model  in=12,980 out=95   1.1s   → tool_use read_file(config.py)
│  └─ tool read_file  0.0s  ok  6,201 chars
├─ ...
└─ end  stop=end_turn  steps=14  tokens=210k  cost=$0.41  outcome=pass
```

Record: the full messages, every tool input/output, timing, token usage, permission decisions, errors, and retries. Use OpenTelemetry-style spans so the traces work with standard tooling.

**Key metrics dashboard:** success rate, p50/p95 steps, p50/p95 latency, cost per task, tool error rate, permission denial rate, compaction frequency.

## 7. Reading trajectories

The most valuable debugging skill in this field is **reading transcripts.** Questions to ask while reading:
- Where did it first go wrong? (The first bad step is the root cause, not the last.)
- Did it have the information it needed? (A context problem.)
- Did it misunderstand a tool? (A description problem.)
- Did it ignore an instruction? (A prompt problem, or too many conflicting rules.)

---

## Exercises
1. Write 10 eval cases for your harness: 7 should-succeed, 2 should-ask, 1 impossible.
2. Run them 3× each. Change one thing (for example, the tool descriptions) and compare.
3. Add trace export (JSONL) and write a script that prints the trace tree above.

## Key takeaways
- Evals turn harness engineering from guessing into engineering.
- Grade outcomes, run multiple trials, and track cost and latency alongside quality.
- Trace everything, then read the traces. That is where the insights come from.

**Next →** [10: Cost, latency & caching](10-cost-latency-caching.md)
