# Capstone: Design Review of Your Own Harness

**Level:** Staff · **Time:** 1–2 weeks

## Goal
Show staff-level judgment by producing what a staff engineer would bring to an architecture review.

## Deliverables

### 1. Design doc (4–6 pages)
Pick a real use case at your job or in a project you care about, for example a PR reviewer, an on-call triage agent, a migration bot, or a docs assistant. Answer all 9 questions from [Module 12 §4](12-architecture-and-tradeoffs.md#4-writing-a-harness-design-doc).

### 2. Working prototype
Built on your Lab 3 harness, or on an agent SDK if you justify that choice in the doc.

### 3. Evidence pack
- Eval suite (≥25 cases) including safety and injection cases
- Results table: baseline vs. final, with cost and latency
- At least 3 ablations ("we removed X and here's what happened")

### 4. Threat model + rollout plan
From Module 13.

### 5. "Future of this harness" section
What you expect to delete when the next model generation arrives, and how you'll find out.

## Review rubric

| Dimension | Junior | Mid | Senior | Staff |
|---|---|---|---|---|
| **Loop & tools** | Works on the happy path | Handles errors, limits | Clean abstractions, parallel tools | Paved road others can reuse |
| **Context** | Truncation | Compaction + progress files | Measured strategy, cache-aware | Strategy justified by evals and cost model |
| **Safety** | Path checks | Permission modes | Sandbox + injection defenses | Threat model, governance, audit |
| **Quality** | Tries a few prompts | Some test cases | Eval suite + traces | Eval-gated releases, ablations |
| **Communication** | Explains code | Explains decisions | Explains trade-offs | Changes how others build |

Aim for "Staff" on at least three rows.

## Present it
Give a 20-minute review to peers (or record it). The best signal of seniority: **when someone asks "why did you do X?", you answer with data or a clear trade-off, not "it seemed better".**
