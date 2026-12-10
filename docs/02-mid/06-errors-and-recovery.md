# Module 06: Errors, Retries & Recovery

**Level:** Mid · **Time:** 1.5 h

## Learning goals
- Classify harness failures and handle each class correctly
- Implement retries with exponential backoff and jitter
- Detect and break agent loops

---

## 1. Three layers of failure

| Layer | Examples | Who handles it |
|---|---|---|
| **API / infrastructure** | 429 rate limit, 529 overloaded, 5xx, network timeout | Harness: retry |
| **Tool execution** | File not found, command fails, timeout | Model: give it the error and let it adapt |
| **Agent behavior** | Loops, gives up, hallucinates success, goes off task | Harness: detect and intervene |

> **Rule of thumb:** infrastructure errors are retried *by the harness*. Tool errors are reported *to the model*. Behavior errors are *detected* by the harness.

## 2. Retrying API calls

```python
import random, time

RETRYABLE = {429, 500, 502, 503, 529}

def call_with_retry(fn, max_attempts=6):
    for attempt in range(max_attempts):
        try:
            return fn()
        except APIStatusError as e:
            if e.status_code not in RETRYABLE or attempt == max_attempts - 1:
                raise
            retry_after = e.response.headers.get("retry-after")
            delay = float(retry_after) if retry_after else min(60, 2 ** attempt)
            time.sleep(delay + random.uniform(0, 1))     # jitter avoids a thundering herd
```

- **Don't retry 400s.** A malformed request fails the same way every time. Fix the bug instead.
- **Respect `retry-after`.**
- **Add jitter**, so a thousand clients don't all retry at the same instant.
- Official SDKs already retry some errors. Know the defaults before you wrap them again.

## 3. Common request-shape bugs (400s)

These come from harness bugs, not from the model:
- A `tool_use` without a matching `tool_result` (often after a crash or a user interrupt)
- Two consecutive messages with the same role
- Compaction that removed a `tool_use` but kept its `tool_result`

**Fix:** validate the message list before every request, and write a `repair()` function that inserts a synthetic result such as `"[interrupted by user]"` for any orphaned `tool_use`.

## 4. `max_tokens`: output cut off

If `stop_reason == "max_tokens"`, the answer was cut off mid-generation. Options:
- If a tool call was cut off, its JSON may be incomplete. Don't run it. Retry with a higher `max_tokens`.
- If text was cut off, ask the model to continue.

## 5. Behavioral failures

| Symptom | Detection | Intervention |
|---|---|---|
| **Loop:** same call repeated | Hash `(tool, input)` and count repeats | Inject: "You've tried this 3 times. Try a different approach." |
| **False success:** "Tests pass!" when they didn't | Check against real tool output | Run verification yourself and report the actual result |
| **Premature stop** | Task-specific check (did the tests run?) | Prompt the model to continue |
| **Wandering** | Step count far above typical | Step cap, or ask the human |

```python
from collections import Counter
seen = Counter()

def detect_loop(block) -> bool:
    key = (block.name, json.dumps(block.input, sort_keys=True))
    seen[key] += 1
    return seen[key] >= 3
```

## 6. Interrupts and resumability

- On Ctrl+C mid-tool: kill the subprocess, append `"[interrupted by user]"` results, and keep the message list valid.
- Persist the session after every step (JSONL works well), so a crash loses at most one step.

---

## Exercises
1. Wrap your model call in `call_with_retry`. Simulate a 529 error to test it.
2. Write `validate_messages()` and `repair_messages()`.
3. Add loop detection and watch it trigger on a deliberately impossible task.

## Key takeaways
- Retry infrastructure errors, report tool errors to the model, detect behavioral errors.
- Validate the message list. Most 400s are harness bugs.
- Persist after every step and handle interrupts cleanly.

**Next →** [07: Streaming & UX](07-streaming-and-ux.md)
