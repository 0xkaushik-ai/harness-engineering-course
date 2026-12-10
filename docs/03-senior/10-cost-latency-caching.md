# Module 10: Cost, Latency & Prompt Caching

**Level:** Senior · **Time:** 2 h

## Learning goals
- Model agent cost and see why it grows faster than linearly
- Use prompt caching effectively, and know what breaks it
- Trade off model choice, latency, and quality on purpose

---

## 1. Why agents are expensive

Each step resends the **entire** context. If each step adds `d` tokens, then step `n` sends about `base + n·d` input tokens. The total over `N` steps is:

```
total_input ≈ N·base + d·N²/2        ← quadratic in the number of steps
```

A 100-step task with a 20k base that adds 2k per step sends about **12M input tokens**. That's why context management (Module 04) is also cost management.

## 2. Prompt caching

Providers cache a **prefix** of your request. On the next request, a matching prefix is read from the cache at a large discount (often about 90% cheaper) and with lower latency.

```
Request n:    [system][tools][msg1][msg2]...[msg_k]
Request n+1:  [system][tools][msg1][msg2]...[msg_k][msg_k+1]
               └──────────── cache hit ───────────┘ └─ new ─┘
```

Agent loops are a near-perfect fit, since each request extends the previous one. With the Anthropic API, you mark cache breakpoints:

```python
system=[{"type": "text", "text": SYSTEM, "cache_control": {"type": "ephemeral"}}]
# and put a breakpoint on the latest message each step so the growing prefix is cached
```

### What breaks the cache (and gets expensive)
| Cache breaker | Fix |
|---|---|
| A timestamp or random ID at the *top* of the system prompt | Put changing content at the end, or keep it stable for the session |
| Reordering or adding tools mid-session | Keep the tool list stable; load extra tools lazily at the end |
| Editing old messages (clearing, compaction) | Do it rarely and in batches, since each change invalidates the cache from that point on |
| Switching models mid-session | Each model has its own cache |

> **Senior insight:** tool-result clearing *saves context* but *invalidates the cache*. Clearing on every step can cost more than not clearing. Clear in batches, at thresholds.

Monitor `cache_read_input_tokens` versus `input_tokens` in usage. A healthy agent loop has a cache hit rate of **80% or more**.

## 3. Choosing models

| Approach | Example |
|---|---|
| **Tiered** | A fast, cheap model for subagent search; a frontier model for the main agent |
| **Escalation** | Try the cheap model first; escalate on failure or low confidence |
| **Task routing** | Classify the task, then pick the model |
| **Effort / thinking budget** | Spend more reasoning only on hard steps |

Validate every routing decision with evals (Module 09). A cheap model that needs 3× the steps isn't cheaper.

## 4. Latency levers
- **Parallel tool calls:** let the model request several reads at once, and run them concurrently.
- **Parallel subagents** for independent work.
- **Streaming:** the user perceives the response as faster.
- **Caching:** lower time to first token.
- **Fewer, better tools:** fewer wasted steps.
- **Speculative work:** pre-load likely context, such as the git status and the project file tree, in the first request.

## 5. Budget enforcement

```python
class Budget:
    def __init__(self, max_usd): self.max, self.spent = max_usd, 0.0
    def charge(self, usage, prices):
        self.spent += (usage.input_tokens * prices.inp + usage.output_tokens * prices.out
                       + usage.cache_read_input_tokens * prices.cache_read) / 1e6
        if self.spent > self.max:
            raise BudgetExceeded(f"${self.spent:.2f} > ${self.max}")
```

Enforce budgets per task, per user, and per org. Alert on anomalies, such as one task costing 50× the median.

---

## Exercises
1. Add cache breakpoints to your harness. Measure the cache hit rate and cost before and after.
2. Deliberately break the cache (put `datetime.now()` first in the system prompt) and measure the damage.
3. Run your eval suite with two different models. Plot pass rate against cost per task.

## Key takeaways
- Agent cost grows quadratically with the number of steps, so context discipline is cost discipline.
- Caching is the biggest cost lever. Keep prefixes stable and monitor the hit rate.
- Make model and latency trade-offs with evals, not intuition.

**Next →** [11: Extensibility](11-extensibility.md)
