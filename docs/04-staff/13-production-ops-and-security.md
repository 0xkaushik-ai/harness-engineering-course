# Module 13: Production Operations & Security

**Level:** Staff / Principal · **Time:** 3 h

## Learning goals
- Run agent harnesses at scale: multi-tenant setups, rollouts, incidents
- Build a threat model for an agent system
- Set org-level governance: policy, audit, cost controls

---

## 1. From laptop to fleet

| Concern | Laptop harness | Production fleet |
|---|---|---|
| Execution | Local process | Queue + workers + sandboxes per task |
| State | JSON file | Durable store; resumable across worker crashes |
| Credentials | User's env vars | Scoped, short-lived tokens per task (OIDC, vaults) |
| Limits | One user | Per-tenant rate limits, quotas, fair scheduling |
| Failures | User retries | Durable workflows, idempotent tools, dead-letter queues |

**Idempotency matters:** if a worker crashes after `create_pr` succeeded but before the result was recorded, the retry must not open a second PR. Use idempotency keys for side-effecting tools.

## 2. Threat model for agents

Use STRIDE-style thinking, extended for agents:

| Threat | Example | Controls |
|---|---|---|
| **Prompt injection** | A malicious issue tells the agent to exfiltrate secrets | Egress allowlist, untrusted-content tagging, approval on outbound actions |
| **Over-privileged tools** | The agent has a prod DB write token for a docs task | Least privilege per task; scoped tokens |
| **Sandbox escape** | Agent-run code breaks out of the container | microVMs, no host mounts, patching |
| **Secret leakage** | Secrets end up in traces/logs or the model context | Redact in tools and in traces; never put secrets in prompts |
| **Supply chain** | A malicious MCP server or package | Allowlisted servers, pinned versions, review |
| **Confused deputy** | The agent uses *its* permissions for an unauthorized user's request | Act with the *requesting user's* identity and permissions |
| **Runaway cost / DoS** | A loop burns $10k overnight | Budgets, step caps, anomaly alerts, kill switch |

> **Principle:** design as if the model will eventually be fully compromised by injected text. Ask what the worst action it could then take is, and make sure the harness prevents it.

## 3. Governance

- **Policy layers:** org-managed settings (can't be overridden) > project > user.
- **Audit log:** who asked, what the agent did, what was approved and by whom. Keep it immutable and searchable.
- **Data handling:** what goes to the model provider, retention, PII redaction, and regional requirements.
- **Human accountability:** agent-authored changes still need an owner and review (for example, required review on agent PRs).

## 4. Release engineering for harnesses

Prompt, tool, and model changes are **deploys**. Treat them that way:

```
change ──▶ offline evals (gate) ──▶ shadow / replay on real traces ──▶ canary 5% ──▶ monitor ──▶ 100%
                                                                          │
                                                             regression? ─┴─▶ auto-rollback
```

- Online metrics: task success (explicit or implicit signals), escalation rate, cost per task, error rate, user interrupts.
- **Model upgrades are migrations.** Behavior shifts, prompts may need retuning, and some old scaffolding becomes unnecessary. Run the full suite first.

## 5. Incident response

Typical agent incidents and first moves:

| Incident | First move |
|---|---|
| Cost spike | Kill switch / lower budgets; find the looping tasks in traces |
| Agent did something destructive | Freeze that capability; pull the audit log and trace; restore from checkpoint |
| Quality regression after a release | Roll back; diff eval results; find the per-case flips |
| Provider outage | Fail over through the model gateway; degrade gracefully; queue tasks |

Blameless postmortems should end with **a new eval case** that reproduces the failure.

## 6. Leading the discipline

At staff level, much of your job is helping other engineers:
- Set up the **eval-first culture**: no harness change merges without numbers.
- Publish **internal patterns**: tool design guidelines, permission defaults, a safe tool library.
- Build **paved roads**: a shared harness, SDK wrappers, and a sandbox service, so teams don't each rebuild the loop badly.
- Keep watching the field. Models change every few months, so revisit your assumptions on that schedule too.

---

## Exercises
1. Write a threat model (1 page) for an agent that triages customer support emails and can issue refunds up to $50.
2. Design the rollout pipeline for changing your harness's system prompt.
3. Write a mock postmortem: "Agent force-pushed to main." Include the timeline, root cause, and the eval case you added.

## Key takeaways
- Production needs durability, idempotency, scoped credentials, and multi-tenant limits.
- Threat-model as if the model is compromised. The harness limits the damage.
- Prompt and model changes are deploys: gate them with evals, canary them, and make rollback possible.

**Next →** [Capstone](capstone.md)
