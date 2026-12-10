# Lab 2: Harden Your Harness

**Level:** Mid capstone · **Time:** 6–8 h

## Goal
Turn the Lab 1 toy into something you'd trust on a real repo for an hour-long task.

## Requirements

| # | Feature | Module | Acceptance test |
|---|---|---|---|
| 1 | Token usage logging per step | 04 | A table of tokens per step is printed at the end |
| 2 | Tool-result clearing + compaction at 80% | 04 | A 60+ step task finishes without a context error |
| 3 | `progress.md` the agent maintains | 04 | After compaction, the agent re-reads it and continues correctly |
| 4 | Permission rules (allow/ask/deny) + modes | 05 | `plan` mode refuses all writes; `rm -rf` is denied with a reason |
| 5 | File snapshots + `/undo` | 05 | Undo restores the file from before the last edit |
| 6 | Retry with backoff + jitter | 06 | A simulated 529 error recovers automatically |
| 7 | Message validation + repair | 06 | Ctrl+C during a tool, then resume, gives no 400 error |
| 8 | Loop detection | 06 | An impossible task triggers the "try a different approach" nudge |
| 9 | Session persistence (JSONL) + `--resume` | 06 | Kill the process, resume, and it continues |
| 10 | Streaming + event bus | 07 | Text streams live; the engine has no `print()` calls |

## Suggested architecture

```
harness/
├── engine.py        # the loop; emits events; no I/O
├── tools/           # one file per tool: spec + implementation
├── permissions.py   # rules, modes, check()
├── context.py       # token accounting, clearing, compaction
├── session.py       # JSONL persistence, validate, repair
├── retry.py
└── cli.py           # renders events, handles input/approvals
```

## Stress test
Point the harness at a real open-source repo you don't know and ask:
> "Find an untested function, write tests for it, and make sure they pass."

Record: steps, tokens, cost, how many permission prompts you saw, whether compaction triggered, and the final outcome.

## Reflection
- Which feature prevented the most failures?
- Where was the permission UX annoying? How would you fix it?
- Read your compaction summary. What important information did it lose?

**Next level →** [08: Subagents & orchestration](../03-senior/08-subagents-and-orchestration.md)
