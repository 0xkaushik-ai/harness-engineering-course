# Harness Engineering: From Junior to Senior

[![CI](https://github.com/0xkaushik-ai/harness-engineering-course/actions/workflows/ci.yml/badge.svg)](https://github.com/0xkaushik-ai/harness-engineering-course/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue)

A free, self-paced course on **agent harnesses**: the software that wraps a large language model and turns it into an agent that can act. Claude Code, Cursor, and the agent SDKs are all harnesses.

> **The model proposes; the harness disposes.**
> The model decides what to do. The harness makes it happen, safely and repeatably, and makes the result observable.

You start by writing a 150-line agent loop and finish able to design, evaluate, secure, and run production agent systems.

---

## Course map

| Level | Theme | Modules | Lab |
|---|---|---|---|
| **0 · Orientation** | What is a harness? | [00 What is a harness](docs/00-orientation/00-what-is-a-harness.md) | |
| **1 · Junior** | *Make it work* | [01 Agent loop](docs/01-junior/01-the-agent-loop.md) · [02 Tools](docs/01-junior/02-tools.md) · [03 Messages & context](docs/01-junior/03-messages-and-context.md) | [Lab 1: Minimal harness](docs/labs/lab-1-minimal-harness.md) |
| **2 · Mid** | *Make it reliable* | [04 Context mgmt](docs/02-mid/04-context-management.md) · [05 Permissions & safety](docs/02-mid/05-permissions-and-safety.md) · [06 Errors & recovery](docs/02-mid/06-errors-and-recovery.md) · [07 Streaming & UX](docs/02-mid/07-streaming-and-ux.md) | [Lab 2: Harden it](docs/labs/lab-2-harden-your-harness.md) |
| **3 · Senior** | *Make it scale* | [08 Subagents](docs/03-senior/08-subagents-and-orchestration.md) · [09 Evals & observability](docs/03-senior/09-evals-and-observability.md) · [10 Cost & caching](docs/03-senior/10-cost-latency-caching.md) · [11 Extensibility](docs/03-senior/11-extensibility.md) | [Lab 3: Multi-agent + evals](docs/labs/lab-3-multi-agent-with-evals.md) |
| **4 · Staff** | *Make it right for the org* | [12 Architecture](docs/04-staff/12-architecture-and-tradeoffs.md) · [13 Production & security](docs/04-staff/13-production-ops-and-security.md) | [Capstone](docs/04-staff/capstone.md) |

**Appendix:** [Glossary](docs/appendix/glossary.md) · [Self-assessment & interview questions](docs/appendix/self-assessment.md) · [Reading list](docs/appendix/reading-list.md)

For study tips and the full syllabus, see [docs/README.md](docs/README.md).

## Quick start: run the reference harness

The Lab 1 reference solution, [`mini_harness.py`](docs/labs/code/mini_harness.py), is a working coding agent in about 150 lines. It has an agent loop, 5 tools, a path sandbox, output truncation, and a step limit.

```bash
git clone https://github.com/0xkaushik-ai/harness-engineering-course.git
cd harness-engineering-course
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

export ANTHROPIC_API_KEY=sk-ant-...        # from https://console.anthropic.com
mkdir -p /tmp/playground && cd /tmp/playground   # the agent works in the current directory
python ~/harness-engineering-course/docs/labs/code/mini_harness.py \
  "Create hello.py that prints today's date, then run it"
```

Optional: choose a model with `export HARNESS_MODEL=<model-id>`.

> ⚠️ The agent can run shell commands in your current directory. Run it in a scratch folder, not in your home directory or an important repo. Module 05 explains why, and shows how to make it safer.

## Run the tests

The test suite uses a scripted fake model, so it runs **offline with no API key**:

```bash
pip install -r requirements-dev.txt
pytest -v                       # harness tests: tools, sandbox, agent loop, step limit
python scripts/check_links.py   # every link in the course resolves
```

CI runs both on Python 3.11–3.13 for every push.

## Repository layout

```
.
├── docs/
│   ├── README.md              # syllabus & study guide
│   ├── 00-orientation/        # what a harness is
│   ├── 01-junior/             # loop, tools, context
│   ├── 02-mid/                # compaction, permissions, retries, streaming
│   ├── 03-senior/             # subagents, evals, caching, hooks/MCP/skills
│   ├── 04-staff/              # architecture, production, capstone
│   ├── labs/                  # hands-on labs + runnable code
│   │   └── code/mini_harness.py
│   └── appendix/              # glossary, self-assessment, reading list
├── tests/                     # offline tests for the reference harness
├── scripts/check_links.py     # Markdown link checker
└── .github/workflows/ci.yml
```

## How to study

1. **Read, then build.** Every module has exercises and every level ends with a lab.
2. **Keep one codebase.** Your Lab 1 harness grows through Labs 2 and 3.
3. **Use a real harness alongside.** For each module, ask how Claude Code (or your tool of choice) solves the same problem.
4. **Test yourself** with the [self-assessment](docs/appendix/self-assessment.md) at the end of each level.

Suggested pace: about 1 week per level if you study part-time, so 4 to 6 weeks in total.

## Contributing

Issues and pull requests are welcome: corrections, clearer explanations, new exercises, or lab solutions. Please make sure `pytest` and `python scripts/check_links.py` pass before you open a PR.

## License

[MIT](LICENSE)
