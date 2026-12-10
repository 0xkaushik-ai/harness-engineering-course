# Self-Assessment & Interview Questions

Answer out loud, without notes. If you can't explain something simply, re-read that module.

## Level 1: Junior
1. What is the difference between a model, a harness, and an agent?
2. Write the agent loop from memory. What drives it?
3. What happens if a `tool_use` has no matching `tool_result`?
4. Why should tool errors be returned to the model instead of raised?
5. Why do tool results go in a `user` message?
6. What consumes most of the context window in a coding agent?
7. What belongs in an agent's system prompt? Why include the date and cwd?
8. Name 4 guards that should stop an agent loop.

## Level 2: Mid
1. Explain context rot. Why does it happen before the context limit?
2. Compare truncation, clearing, compaction, offloading, and delegation. When would you use each?
3. What does a compaction summary tend to lose, and how do you mitigate it?
4. Why isn't "don't do dangerous things" in a system prompt a security control?
5. Design allow/ask/deny rules for a coding agent. What does "fail closed" mean?
6. What is the lethal trifecta? Give a concrete attack.
7. Which errors does the harness retry, which go to the model, and which does the harness detect?
8. How do you keep the message list valid after a user interrupt?
9. Why separate the engine from the UI with events?

## Level 3: Senior
1. Give the three legitimate reasons to use subagents. What do they cost?
2. When should orchestration be deterministic rather than model-driven?
3. How do you stop a critic agent from rubber-stamping?
4. Design an eval suite for a coding agent. What graders do you use?
5. Your pass rate went from 62% to 66% on 50 cases. Ship it? What else do you check?
6. Why does agent cost grow quadratically with the number of steps?
7. Name 4 things that break prompt caching. How does clearing interact with caching?
8. Hooks vs. prompts: when must you use a hook?
9. What are the context and trust costs of adding 15 MCP servers?
10. How would you design cross-session memory? What about staleness?

## Level 4: Staff
1. Draw a reference harness architecture. Which invariants matter most?
2. How do you decide the autonomy level for a new agent product?
3. What is "the bitter lesson for harnesses", and how does it shape your design?
4. Build vs. buy: argue both sides for your company.
5. Threat-model an agent that can issue refunds. What is the worst case if it's fully injected?
6. Describe a release pipeline for a system-prompt change.
7. A model upgrade drops your pass rate by 5%. Walk through your response.
8. How would you raise harness engineering quality across 10 teams?

## Interview-style design prompts
- "Design a harness for an agent that fixes flaky tests in CI, unattended."
- "Design a research agent that reads 200 web pages and writes a report. Control cost and injection risk."
- "Our coding agent sometimes says tests pass when they don't. Diagnose and fix."
- "Users complain the agent asks for permission too often. Redesign the approval UX without reducing safety."
