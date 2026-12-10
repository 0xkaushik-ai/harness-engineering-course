# Reading List

Ordered roughly by level. Search for these titles, since URLs change. Prefer the latest versions.

## Foundations (Junior)
- **Anthropic docs: "Tool use"**: how tool calling works in the Messages API
- **Anthropic docs: "Prompt engineering overview"**: writing clear instructions
- **Anthropic: "Building effective agents"**: workflows vs. agents, core patterns. **Read this first.**
- **Claude Code documentation**: a production harness to study (tools, permissions, hooks, settings)

## Reliability (Mid)
- **Anthropic: "Effective context engineering for AI agents"**: context as a scarce resource
- **Anthropic docs: "Prompt caching"**
- **Simon Willison: writing on prompt injection and "the lethal trifecta"**
- **OWASP Top 10 for LLM Applications**

## Scale (Senior)
- **Anthropic: "How we built our multi-agent research system"**: orchestration trade-offs, with real numbers
- **Anthropic: "Writing effective tools for agents"**
- **Anthropic: "Demystifying evals for AI agents"** (or the current equivalent): graders, pass^k
- **Model Context Protocol specification** (modelcontextprotocol.io)
- **Claude Agent SDK docs**: a harness you can build on instead of from scratch
- **SWE-bench** and **Terminal-Bench**: how public agent benchmarks are built and graded

## Architecture & Leadership (Staff)
- **Rich Sutton: "The Bitter Lesson"**: why scaffolding gets replaced by scale
- **Google SRE Book: chapters on release engineering and postmortems**: apply them to prompt and model deploys
- **Papers: ReAct (Yao et al.), Reflexion, Toolformer**: the academic roots of the agent loop

## Learn by reading code
- Open-source coding agents and agent SDKs on GitHub. Pick one and trace a single request from user input → loop → tool → output.
- Your own Lab 3 traces. Reading trajectories is the habit that matters most.
