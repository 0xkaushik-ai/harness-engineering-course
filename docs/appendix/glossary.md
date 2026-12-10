# Glossary

| Term | Definition |
|---|---|
| **Agent** | A model plus a harness, acting in a loop to complete a task |
| **Agent loop** | Call the model → run the requested tools → append the results → repeat until done |
| **Blast radius** | The worst-case damage an action could cause |
| **Cache hit rate** | Share of input tokens served from the prompt cache |
| **Compaction** | Replacing old conversation history with a summary to free context |
| **Context rot** | Quality degradation as context grows long or noisy |
| **Context window** | Maximum tokens per request (input + output) |
| **Deterministic orchestration** | Code defines the workflow; agents fill in the steps |
| **Eval** | A repeatable test that measures agent quality on a set of tasks |
| **Fail closed** | Unknown cases default to deny or ask, never allow |
| **Grader** | Code, model, or human that judges whether an eval passed |
| **Harness** | All the software around the model: loop, tools, context, safety, UI, state |
| **Hook** | User code run at a lifecycle event (PreToolUse, PostToolUse, Stop...) |
| **Human-in-the-loop** | Design where humans approve, steer, or correct the agent |
| **Idempotency key** | Identifier that makes repeating a side-effecting action safe |
| **Lethal trifecta** | Private data + untrusted content + external communication = an exfiltration risk |
| **MCP** | Model Context Protocol, an open standard for connecting harnesses to tool servers |
| **pass@k / pass^k** | Passes in at least one of k trials / passes in all k trials |
| **Permission mode** | Preset risk level (e.g. plan / default / auto) |
| **Progressive disclosure** | Showing only summaries up front and loading details on demand |
| **Prompt caching** | Provider reuses a previously processed request prefix, cheaper and faster |
| **Prompt injection** | Malicious instructions hidden in content the agent reads |
| **Sandbox** | Isolated environment limiting filesystem, network, and process access |
| **Skill** | Packaged instructions/scripts loaded only when relevant |
| **Step** | One model call plus its tool executions |
| **stop_reason** | Why the model stopped generating (end_turn, tool_use, max_tokens, ...) |
| **Subagent** | A child agent with fresh context, invoked like a tool |
| **System prompt** | Harness-supplied instructions sent with every request |
| **Token** | The unit models read and write, roughly 4 characters of English |
| **Tool** | A declaration (name, description, schema) plus an implementation the harness runs |
| **Trace / trajectory** | The full record of steps, tool calls, and results for one run |
