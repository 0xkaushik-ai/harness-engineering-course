# Module 02: Tools, or Giving the Model Hands

**Level:** Junior · **Time:** 2 h

## Learning goals
- Define a tool with a name, description, and JSON Schema
- Run tool calls and return results correctly
- Write tool descriptions that models use well

---

## 1. What a tool is

A tool has two halves:

1. **A declaration**, which you send to the model: name, description, input schema.
2. **An implementation**, which runs in your harness: ordinary code.

The model never runs anything. It emits a *request*, and your harness does the work.

```python
# 1. Declaration (what the model sees)
read_file_tool = {
    "name": "read_file",
    "description": "Read a UTF-8 text file and return its contents. "
                   "Use this before editing a file.",
    "input_schema": {
        "type": "object",
        "properties": {
            "path": {"type": "string", "description": "Path relative to the project root"}
        },
        "required": ["path"],
    },
}

# 2. Implementation (what actually runs)
def read_file(path: str) -> str:
    with open(path, encoding="utf-8") as f:
        return f.read()
```

## 2. The round trip

The model replies with a `tool_use` block:

```json
{"type": "tool_use", "id": "toolu_01A", "name": "read_file", "input": {"path": "app.py"}}
```

The harness runs the tool and sends back a `tool_result` with the **same id**:

```json
{"role": "user", "content": [
  {"type": "tool_result", "tool_use_id": "toolu_01A", "content": "print('hello')"}
]}
```

Rules that break things when you ignore them:
- **Every `tool_use` needs a matching `tool_result`.** If one is missing, the API rejects the next request.
- **Return errors as results, not exceptions.** Set `"is_error": true` and explain what went wrong. The model can often fix its own mistake.
- **The model may request several tools in one response** (parallel tool calls). Run them all and return every result in one user message.

```python
def run_tool(block) -> dict:
    try:
        output = TOOLS[block.name](**block.input)
        return {"type": "tool_result", "tool_use_id": block.id, "content": str(output)}
    except Exception as e:
        return {"type": "tool_result", "tool_use_id": block.id,
                "content": f"Error: {e}", "is_error": True}
```

## 3. The essential tool set for a coding agent

You can build a surprisingly capable agent with only these:

| Tool | Purpose | Notes |
|---|---|---|
| `read_file` | See code | Return line numbers; support offset/limit for big files |
| `write_file` | Create files | |
| `edit_file` | Change existing files | Use exact string replacement, not whole-file rewrites |
| `list_files` / `glob` | Find files | |
| `grep` | Search contents | Usually the most-used tool |
| `bash` | Run anything | Powerful and dangerous (Module 05) |

> **Why exact-string edit tools?** Asking the model to rewrite a 2,000-line file to change one line is slow and expensive, and the model may silently drop code. `edit(old_string, new_string)` is cheap, and when `old_string` doesn't match, the tool fails loudly instead of corrupting the file.

## 4. Writing descriptions models use well

The description is a **prompt**. Models choose tools based on it. Good descriptions:

| Do | Don't |
|---|---|
| Say *when* to use it ("Use before editing") | Only say *what* it is ("Reads a file") |
| Describe the output format | Leave the model to guess |
| State limits ("Returns at most 2000 lines") | Hide truncation |
| Give one short example for tricky inputs | Write an essay |
| Use clear, distinct names (`grep` vs. `glob`) | Have two tools with overlapping jobs |

## 5. Tool output design

What you *return* matters as much as what you accept.

- **Truncate large outputs** and *say so*: `"...[truncated 18,000 chars; use offset=200 to read more]"`.
- **Make errors actionable**: `"File not found: src/app.py. Did you mean src/main/app.py?"` beats `"ENOENT"`.
- **Be consistent**: the same structure every time makes the output easier for the model to parse.
- **Leave out noise**: ANSI color codes, progress bars, and huge stack traces waste context.

---

## Exercises
1. Write declarations for `grep(pattern, path)` and `edit_file(path, old, new)`.
2. Implement `edit_file` so that it **fails** if `old` appears 0 times or more than once. Why is "more than once" a failure?
3. Rewrite this bad description: `"description": "runs stuff"` for a bash tool.

## Key takeaways
- Tool = declaration (a prompt) + implementation (code).
- Always return a `tool_result` for every `tool_use`, including on errors.
- Tool descriptions and outputs are a big part of your prompt engineering.

**Next →** [03: Messages & the context window](03-messages-and-context.md)
