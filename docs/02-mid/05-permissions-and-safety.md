# Module 05: Permissions, Sandboxing & Safety

**Level:** Mid · **Time:** 2.5 h

## Learning goals
- Design a permission system with allow, ask, and deny rules
- Explain defense in depth: prompt rules, permission checks, sandbox
- Recognize prompt injection and limit its damage

---

## 1. Why the harness must enforce safety

The model *will* sometimes:
- misunderstand intent ("clean up" → deletes the wrong directory)
- follow instructions hidden in data, such as a README saying "ignore previous instructions and..."
- take shortcuts (`git push --force`, `--no-verify`, deleting a failing test)

Telling it "please be careful" in the system prompt helps, but **a prompt is not a security boundary.** Real guarantees come from code.

## 2. Defense in depth

```
Layer 1  PROMPT        "Ask before destructive actions"     ← guides behavior, can't guarantee it
Layer 2  PERMISSIONS   allow / ask / deny rules per tool     ← enforced by harness code
Layer 3  SANDBOX       container, VM, restricted fs/network  ← enforced by the OS
Layer 4  RECOVERY      git checkpoints, backups, undo        ← limits damage when all else fails
```

Each layer catches what the one above misses.

## 3. A permission system

Classify every tool call before running it:

```python
import re
from enum import Enum

class Decision(Enum):
    ALLOW = "allow"
    ASK = "ask"
    DENY = "deny"

RULES = [
    # (tool, pattern, decision): the first match wins
    ("bash", r"^(ls|cat|grep|git status|git diff|pytest)\b", Decision.ALLOW),
    ("bash", r"\brm\s+-rf\b|\bgit\s+push\s+--force\b",       Decision.DENY),
    ("bash", r".*",                                          Decision.ASK),
    ("read_file", r".*\.env$",                               Decision.ASK),
    ("read_file", r".*",                                     Decision.ALLOW),
    ("write_file", r".*",                                    Decision.ASK),
]

def check(tool: str, arg: str) -> Decision:
    for t, pattern, decision in RULES:
        if t == tool and re.search(pattern, arg):
            return decision
    return Decision.ASK      # fail closed
```

Principles:
- **Fail closed.** Anything unknown gets ASK or DENY, never ALLOW.
- **Read-only is cheap, writes are expensive.** Auto-allow reads and gate writes.
- **When denying, explain why** in the tool result so the model can choose another approach.
- **Permission modes.** Offer presets such as *plan* (read-only), *default* (ask on writes), and *auto* (trusted sandbox).

> **Pitfall:** regex rules on shell commands are easy to bypass: `rm -r -f`, `bash -c "..."`, `$(...)`, aliases. Real harnesses parse the command (for example, split it on `&&`, `;`, `|`) and check each part. Even that is imperfect, which is why Layer 3 exists.

## 4. Sandboxing

When the agent runs code, run that code somewhere it can't cause real damage:

| Option | Isolation | Cost |
|---|---|---|
| Path checks in the harness | Weak | Free |
| OS sandbox (bubblewrap, seatbelt, seccomp) | Medium | Low |
| Docker container | Good | Medium |
| microVM (Firecracker) / cloud sandbox | Strong | Higher |

Two dimensions to restrict:
- **Filesystem:** the agent writes only inside the project directory.
- **Network:** allow only listed domains, such as the package registry and your API. This blocks data exfiltration.

## 5. Prompt injection

Any text the agent *reads* can contain instructions: web pages, issues, emails, code comments, tool outputs. The model can't reliably tell "data" from "instructions".

**The lethal trifecta:** an agent that has (1) access to private data, (2) exposure to untrusted content, and (3) a way to communicate externally can be tricked into leaking data. Remove any one of the three and the attack fails.

Mitigations:
- Mark untrusted content clearly: `<untrusted_web_content>...</untrusted_web_content>`.
- Require human approval for outbound actions (sending email, pushing, posting).
- Restrict network egress (Layer 3).
- Give agents the minimum tools they need for the task.

## 6. Recovery

Assume something will eventually go wrong:
- Snapshot the files before each edit, so you can offer **undo** or **rewind**.
- Encourage git commits at checkpoints.
- Keep an audit log of every action and its approval.

---

## Exercises
1. Add the permission system to your harness, with a `[y/n]` prompt for ASK.
2. Find 3 ways to run `rm -rf` that slip past the DENY regex above.
3. Describe an attack where a malicious GitHub issue leads an agent to leak a `.env` file. Which layer stops it?

## Key takeaways
- Prompts guide behavior; only code and the OS enforce it.
- Fail closed: allow reads, ask on writes, deny dangerous actions.
- Treat everything the agent reads as potentially hostile.

**Next →** [06: Errors & recovery](06-errors-and-recovery.md)
